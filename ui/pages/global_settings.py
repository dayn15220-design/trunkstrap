# -*- coding: utf-8 -*-
"""ui/pages/gbs.py — Global Settings: GlobalBasicSettings_13.xml editor (FramerateCap)."""
import gi
gi.require_version("Gtk", "4.0")
from gi.repository import Gtk

from ui import widgets
from core import gbs


def build(app):
    sc, b = widgets.page()
    cap = gbs.read_cap()
    c = widgets.card(b, "GBS Editor — GlobalBasicSettings_13.xml")
    c.append(widgets.lbl(
        f"FramerateCap value right now: {cap if cap is not None else 'not found'}",
        "mono", wrap=True))
    row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
    app.cap_entry = widgets.spin(cap or 240, 10, 100000, step=10, page=100)
    app.cap_entry.set_hexpand(True)
    row.append(app.cap_entry)
    for v in (240, 480, 9999):
        pb = Gtk.Button(label=str(v))
        pb.connect("clicked", lambda *_x, val=v: app.cap_entry.set_value(val))
        row.append(pb)
    c.append(row)
    btns = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
    b1 = Gtk.Button(label="WRITE TO XML")
    b1.add_css_class("primary")
    b1.connect("clicked", lambda *_: app.apply_cap())
    btns.append(b1)
    b2 = Gtk.Button(label="RESET (.bak)")
    b2.connect("clicked", lambda *_: app.reset_cap(b))
    btns.append(b2)
    c.append(btns)
    c.append(widgets.lbl(
        "This edits the LOCAL client settings file (Fishstrap/Bloxstrap class of edits), "
        "not the binary.\n"
        "1. The engine may clamp the value on read — verify with MangoHud.\n"
        "2. The client overwrites this value if you change FPS in the in-game settings.\n"
        "3. The official Roblox ceiling is 240. Everything above is an unofficial "
        "grey zone at your own risk.", "hint", wrap=True))

    p = widgets.card(b, "File")
    p.append(widgets.lbl(gbs.GBS_XML, "mono", wrap=True))
    return sc
