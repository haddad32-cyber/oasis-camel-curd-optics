"""Build a reproducible standalone kit download using only the standard library."""
import zipfile
from pathlib import Path

project = Path(__file__).resolve().parents[1]
page = project / "website/products/camel-curd-optics"
with zipfile.ZipFile(page / "bench-kit-v1.zip", "w") as bundle:
    home = zipfile.ZipInfo("index.html")
    bundle.writestr(home, '<!doctype html><html lang="en"><meta charset="utf-8"><title>Camel Curd Optics kit</title><h1>Camel Curd Optics bench kit</h1><p><a href="kit/index.html">Build the bench</a> &middot; <a href="kit/trial.html">Research protocol</a> &middot; <a href="recovery/index.html">Synthetic recovery example</a></p><p>The video lab is included in the full project download.</p></html>')
    for group in ("kit", "recovery", "fonts"):
        for path in sorted((page / group).glob("*")):
            if path.is_file():
                entry = zipfile.ZipInfo(path.relative_to(page).as_posix())
                entry.compress_type = zipfile.ZIP_DEFLATED
                bundle.writestr(entry, path.read_bytes())

