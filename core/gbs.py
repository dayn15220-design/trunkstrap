# -*- coding: utf-8 -*-
"""core/gbs.py — GlobalBasicSettings_13.xml FramerateCap editor.
Local client settings file (Fishstrap/Bloxstrap class of edits), not the binary.
Verified empirically: values above 240 are applied by the engine (MangoHud)."""
import os, re, shutil

GBS_XML = os.path.expanduser(
    "~/.var/app/org.vinegarhq.Sober/data/sober/appData/GlobalBasicSettings_13.xml")
PATTERN = r'(<int name="FramerateCap">)(\d+)(</int>)'


def read_cap():
    try:
        m = re.search(PATTERN, open(GBS_XML).read())
        return int(m.group(2)) if m else None
    except FileNotFoundError:
        return None


def write_cap(value: int):
    if not os.path.exists(GBS_XML):
        return False, "GlobalBasicSettings_13.xml not found — launch Roblox once"
    shutil.copy2(GBS_XML, GBS_XML + ".bak")  # backup before overwrite
    data = open(GBS_XML).read()
    new, n = re.subn(PATTERN, rf"\g<1>{int(value)}\g<3>", data)
    if n != 1:
        return False, "FramerateCap entry not found in XML"
    with open(GBS_XML, "w") as f:
        f.write(new)
    return True, f"FramerateCap = {int(value)} (backup: .bak)"


def reset_cap():
    """Restore from .bak or set to the official 240."""
    bak = GBS_XML + ".bak"
    if os.path.exists(bak):
        shutil.copy2(bak, GBS_XML)
        return True, "Restored from .bak"
    return write_cap(240)
