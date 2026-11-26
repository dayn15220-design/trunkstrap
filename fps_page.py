# -*- coding: utf-8 -*-
"""FPS module — FramerateCap editor для GlobalBasicSettings_13.xml (Sober appData)."""
import os, re

XML = os.path.expanduser(
    "~/.var/app/org.vinegarhq.Sober/data/sober/appData/GlobalBasicSettings_13.xml")
PATTERN = r'(<int name="FramerateCap">)(\d+)(</int>)'


def read_cap():
    try:
        data = open(XML).read()
        m = re.search(PATTERN, data)
        return int(m.group(2)) if m else None
    except FileNotFoundError:
        return None


def write_cap(value):
    if not os.path.exists(XML):
        return False, "GlobalBasicSettings_13.xml не найден — запусти Roblox один раз"
    with open(XML) as f:
        data = f.read()
    new, n = re.subn(PATTERN, rf"\g<1>{int(value)}\g<3>", data)
    if n != 1:
        return False, "FramerateCap не найден в XML"
    with open(XML, "w") as f:
        f.write(new)
    return True, f"FramerateCap = {int(value)} записан ✓"
