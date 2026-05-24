#!/usr/bin/env python3
"""Simple blockchain generator prototype.

Generates a genesis.json, node skeleton, Dockerfile and deployment scripts
for basic templates (bitcoin, ton).
"""
import argparse
import json
import os
from datetime import datetime

TEMPLATES_DIR = os.path.join(os.path.dirname(__file__), "templates")


def load_template(name: str):
    path = os.path.join(TEMPLATES_DIR, f"{name}_template.json")
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def render_genesis(template: dict, params: dict) -> dict:
    g = template.copy()
    # Simple parameter substitutions
    g["name"] = params.get("name")
    g["ticker"] = params.get("ticker")
    g["max_supply"] = int(params.get("max_supply"))
    g["created_at"] = datetime.utcnow().isoformat() + "Z"
    if params.get("halving") is not None:
        g["halving_interval"] = int(params.get("halving"))
    return g


def write_file(path: str, content: str):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)


def generate_package(outdir: str, genesis: dict):
    os.makedirs(outdir, exist_ok=True)
    # genesis.json
    write_file(os.path.join(outdir, "genesis.json"), json.dumps(genesis, indent=2))

    # node skeleton
    node_dir = os.path.join(outdir, "node")
    os.makedirs(node_dir, exist_ok=True)
    write_file(os.path.join(node_dir, "README.md"), "# Node skeleton\nRun the node binary here. Replace with real implementation.")
    write_file(os.path.join(node_dir, "config.yaml"), "p2p:\n  listen_addr: \"0.0.0.0:30303\"\n")

    # Dockerfile
    dockerfile = '''FROM alpine:3.18
WORKDIR /app
COPY node /app/node
COPY genesis.json /app/genesis.json
CMD ["/bin/sh", "-c", "echo 'Replace with node binary run command' && sleep infinity"]
'''
    write_file(os.path.join(outdir, "Dockerfile"), dockerfile)

    # deploy script
    write_file(os.path.join(outdir, "start_local.sh"), "#!/bin/sh\n# Start a local node (placeholder)\necho 'Starting local node...'\n")


def main():
    parser = argparse.ArgumentParser(description="Blockchain generator prototype")
    parser.add_argument("--template", choices=["bitcoin", "ton"], default="bitcoin")
    parser.add_argument("--name", required=True)
    parser.add_argument("--ticker", required=True)
    parser.add_argument("--max-supply", required=True)
    parser.add_argument("--halving", required=False, help="Halving interval (blocks)")
    parser.add_argument("--out", default="dist")

    args = parser.parse_args()

    tpl = load_template(args.template)
    params = {
        "name": args.name,
        "ticker": args.ticker,
        "max_supply": args.max_supply,
        "halving": args.halving,
    }

    genesis = render_genesis(tpl.get("genesis", {}), params)

    chain_dir = os.path.join(args.out, args.name)
    generate_package(chain_dir, genesis)

    print(f"Generated chain package in: {chain_dir}")


if __name__ == "__main__":
    main()
