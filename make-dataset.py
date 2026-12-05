"""Assemble the open-data package for deposit (e.g. Harvard Dataverse).

Copies data, figures and the code needed to regenerate them into
dist/rydberg-space-figures-data/, writes a SHA-256 manifest and zips it.
Uploading the zip through the Dataverse web interface unpacks it and keeps
the folder structure. dataverse/dataset.json is the draft citation metadata
for the Dataverse native API; fill in the TODO fields before use.
"""

import hashlib
import shutil
import zipfile

from figcommon import ROOT

NAME = "rydberg-space-figures-data"
DIST = ROOT / "dist"
PKG = DIST / NAME

FILES = [
    "DATA.md",
    "Makefile",
    "figcommon.py",
    "fig-bandwidth-vs-efield.py",
    "fig-sensitivity-comparison.py",
    "fig-transitions.py",
    "make-dataset.py",
    "pyproject.toml",
    "uv.lock",
    ".python-version",
    "flake.nix",
    "flake.lock",
    "output.bbl",
]
DIRS = ["data/input", "data/output", "figures"]

if PKG.exists():
    shutil.rmtree(PKG)
PKG.mkdir(parents=True)

for f in FILES:
    dst = PKG / ("README.md" if f == "DATA.md" else f)
    shutil.copy2(ROOT / f, dst)
for d in DIRS:
    shutil.copytree(ROOT / d, PKG / d)

files = sorted(p for p in PKG.rglob("*") if p.is_file())
with open(PKG / "MANIFEST.sha256", "w", encoding="utf-8") as m:
    for p in files:
        m.write(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(PKG).as_posix()}\n")

zpath = DIST / f"{NAME}.zip"
with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
    for p in sorted(PKG.rglob("*")):
        if p.is_file():
            z.write(p, p.relative_to(PKG).as_posix())

print(f"wrote {PKG.relative_to(ROOT)}/ ({len(files) + 1} files) and {zpath.relative_to(ROOT)}")
