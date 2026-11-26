# -*- coding: utf-8 -*-
"""ui/pages/home.py — fastfetch-style home: ASCII banner + stat block + launch."""
import gi, platform
gi.require_version("Gtk", "4.0")
from gi.repository import Gtk

from ui import widgets
from core import gbs, config as core_config

BANNER = (
    " _____ _             _                            \n"
    "|_   _| |_ _ _ _____| |___ _ _ __ _ __ ___ ___ \n"
    "  | | |  _| '_/ -_) \\ / -_) '_/ _` / _/ -_|_-< \n"
    "  |_|  \\__|_| \\___|_\\_\\___|_| \\__,_\\__\\___/__/"
)


def build(app):
    sc, b = widgets.page()

    banner = Gtk.Label(label=BANNER, xalign=0)
    banner.add_css_class("banner")
    b.append(banner)

    # ── fastfetch stat block ──
    cap = gbs.read_cap()
    gfx = app.cfg.get("graphics_optimization_mode", "balanced")
    nflags = len(app.cfg.get("fflags", {}))
    sober = app.sober_running()
    rows = [
        ("client", f"Sober ({'running' if sober else 'stopped'})"),
        ("fps_cap", f"{cap if cap is not None else '?'} (XML FramerateCap)"),
        ("graphics", gfx),
        ("flags", str(nflags)),
        ("system", f"Arch Linux · {platform.release()}"),
    ]
    stat = widgets.card(None, None)
    stat.set_margin_start(0)
    for k, v in rows:
        line = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
        key = widgets.lbl(f"{k:<10}", "k")
        key.set_width_chars(11)
        line.append(key)
        line.append(widgets.lbl(v, "v", wrap=True))
        stat.append(line)
    b.append(stat)

    # ── strict buttons ──
    btns = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
    b1 = Gtk.Button(label="LAUNCH ROBLOX")
    b1.add_css_class("launch")
    b1.connect("clicked", lambda *_: app.launch_roblox())
    btns.append(b1)
    b2 = Gtk.Button(label="STOP")
    b2.add_css_class("warn")
    b2.connect("clicked", lambda *_: app.kill_roblox())
    btns.append(b2)
    b.append(btns)

    hint = widgets.lbl(
        "Tip: Save and Launch (sidebar) applies every change and restarts Roblox.",
        "sub", wrap=True)
    b.append(hint)
    return sc
