# Generator prototype

Прототип `Generator Engine` — простой CLI для генерации `genesis.json`, скелета ноды и `Dockerfile`.


Запуск CLI:

```bash
python generator/generator.py --template bitcoin --name MyCoin --ticker MYC --max-supply 21000000
```

Результат: каталог `dist/MyCoin` с `genesis.json`, `node/`, `Dockerfile`.

Веб‑интерфейс (быстрый старт):

1. Установите зависимости:

```powershell
python -m pip install -r generator/requirements.txt
```

2. Запустите веб‑приложение:

```powershell
python generator/webapp/app.py
```

3. Откройте в браузере: `http://localhost:5000` и заполните форму для генерации ZIP‑пакета.

