# -*- coding: utf-8 -*-
"""core/overlay.py — asset_overlay manager (texture/cursor mods)."""
import os, shutil, zipfile

OVERLAY = os.path.expanduser(
    "~/.var/app/org.vinegarhq.Sober/data/sober/asset_overlay")


def ensure():
    os.makedirs(OVERLAY, exist_ok=True)


def list_files() -> list:
    ensure()
    out = []
    for root, dirs, files in os.walk(OVERLAY):
        for f in files:
            out.append(os.path.relpath(os.path.join(root, f), OVERLAY))
    return sorted(out)


def install_zip(path: str) -> tuple:
    """Install a mod pack. Mirrors APK structure; strips a single root if it
    contains content/ (mod packs are usually zipped with one wrapper dir)."""
    ensure()
    with zipfile.ZipFile(path) as z:
        names = [n for n in z.namelist() if not n.endswith("/")]
        roots = {n.split("/")[0] for n in names}
        strip = None
        if len(roots) == 1 and any(n.startswith(list(roots)[0] + "/content") for n in names):
            strip = list(roots)[0]
        for n in names:
            rel = n[len(strip) + 1:] if strip and n.startswith(strip + "/") else n
            dst = os.path.join(OVERLAY, rel)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            with z.open(n) as src, open(dst, "wb") as out:
                shutil.copyfileobj(src, out)
        return True, f"{len(names)} files installed"


def clear():
    shutil.rmtree(OVERLAY, ignore_errors=True)
    ensure()
