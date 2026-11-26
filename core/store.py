# -*- coding: utf-8 -*-
"""core/store.py — TrunkStrap's OWN flag storage (source of truth).
Sober rewrites its config.json on exit and strips non-allowlisted flags.
This store lives outside Sober's reach: TrunkStrap re-applies the flags
on every launch, so nothing is ever lost."""
import json, os

STORE = os.path.expanduser("~/.config/trunkstrap/flags.json")


def load() -> dict:
    try:
        with open(STORE) as f:
            data = json.load(f)
            return data if isinstance(data, dict) else {}
    except Exception:
        return {}


def save(flags: dict):
    os.makedirs(os.path.dirname(STORE), exist_ok=True)
    with open(STORE, "w") as f:
        json.dump(flags, f, indent=4)


def update(name: str, value):
    flags = load()
    flags[name] = value
    save(flags)


def remove(name: str):
    flags = load()
    flags.pop(name, None)
    save(flags)
