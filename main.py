"""News-image entry: copy the bundled poster to the output directory.

Deterministic: the same bytes every run. Standard library only.
Local run: MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import hashlib
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
SRC = os.path.join(HERE, "entry.png")
DST = os.path.join(OUT, "entry.png")


def _sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


os.makedirs(OUT, exist_ok=True)
shutil.copyfile(SRC, DST)
if _sha256(SRC) != _sha256(DST):
    raise SystemExit("entry.png copy failed integrity check")
