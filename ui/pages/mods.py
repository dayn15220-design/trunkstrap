# -*- coding: utf-8 -*-
"""ui/pages/mods.py — asset overlay manager (texture/cursor mods)."""
import gi
gi.require_version("Gtk", "4.0")
from gi.repository import Gtk

from ui import widgets
from core import overlay


def build(app):
    sc, b = widgets.page()
    c = widgets.card(b, "Asset Overlay — texture & cursor mods")
    c.append(widgets.lbl(
        "Files inside the overlay folder replace client assets. Structure must mirror "
        "the APK layout (e.g. content/textures/...). Applies after a Roblox restart; "
        "revert by clearing the overlay.", "desc", wrap=True))
    btns = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
    b1 = Gtk.Button(label="INSTALL ZIP MOD")
    b1.add_css_class("primary")
    b1.connect("clicked", lambda *_: app.install_overlay_dialog())
    btns.append(b1)
    b2 = Gtk.Button(label="OPEN FOLDER")
    b2.connect("clicked", lambda *_: app.open_overlay_folder())
    btns.append(b2)
    b3 = Gtk.Button(label="CLEAR")
    b3.add_css_class("warn")
    b3.connect("clicked", lambda *_: app.clear_overlay())
    btns.append(b3)
    c.append(btns)
    app.overlay_list = widgets.lbl("", "mono", wrap=True, xalign=0)
    c.append(app.overlay_list)
    app.refresh_overlay()
    return sc
