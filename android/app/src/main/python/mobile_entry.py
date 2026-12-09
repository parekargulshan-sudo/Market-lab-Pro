import os, sys, runpy, threading, traceback
from pathlib import Path
from zipfile import ZipFile
root = None
def prepare(base, archive):
    global root
    root = Path(base) / "marketlab"
    root.mkdir(parents=True, exist_ok=True)
    with ZipFile(archive) as z:
        z.extractall(root)
    (root / "data").mkdir(exist_ok=True)
    sys.path.insert(0, str(root))
    os.chdir(root)
def serve():
    runpy.run_path(str(root / "app.py"), run_name="__main__")
def setup():
    runpy.run_module("lab.setup", run_name="__main__")
