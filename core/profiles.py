# -*- coding: utf-8 -*-
"""core/profiles.py — config snapshots."""
import json, os

APPDIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROFILES = os.path.join(APPDIR, "profiles")
os.makedirs(PROFILES, exist_ok=True)


def names() -> list:
    return sorted(os.path.basename(f)[:-5]
                  for f in glob_profiles())


def glob_profiles():
    import glob
    return glob.glob(os.path.join(PROFILES, "*.json"))


def save(name: str, cfg: dict):
    name = (name or "profile").replace("/", "_")
    with open(os.path.join(PROFILES, name + ".json"), "w") as f:
        json.dump(cfg, f, indent=4)
    return name


def load(name: str) -> dict:
    p = os.path.join(PROFILES, name + ".json")
    return json.load(open(p)) if os.path.exists(p) else None


def delete(name: str):
    p = os.path.join(PROFILES, name + ".json")
    if os.path.exists(p):
        os.remove(p)
