from flask import Flask, render_template, request, send_file, redirect, url_for
import tempfile
import shutil
import os
import zipfile

from generator import generator as gen

app = Flask(__name__, template_folder="templates")


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/generate", methods=["POST"])
def generate():
    name = request.form.get("name")
    ticker = request.form.get("ticker")
    max_supply = request.form.get("max_supply")
    template = request.form.get("template") or "bitcoin"
    halving = request.form.get("halving") or None

    out_root = tempfile.mkdtemp(prefix="chain_")
    try:
        args = {
            "name": name,
            "ticker": ticker,
            "max_supply": max_supply,
            "halving": halving,
        }
        tpl = gen.load_template(template)
        genesis = gen.render_genesis(tpl.get("genesis", {}), args)
        chain_dir = os.path.join(out_root, name)
        gen.generate_package(chain_dir, genesis)

        zip_path = os.path.join(out_root, f"{name}.zip")
        with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
            for root, _, files in os.walk(chain_dir):
                for f in files:
                    full = os.path.join(root, f)
                    arc = os.path.relpath(full, chain_dir)
                    zf.write(full, arc)

        return send_file(zip_path, as_attachment=True)
    finally:
        # cleanup will be handled by OS later; we don't remove immediately to allow download
        pass


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
