# -*- coding: utf-8 -*-
"""ui/pages/behaviour.py — Sober application settings."""
import gi
gi.require_version("Gtk", "4.0")
from gi.repository import Gtk

from ui import widgets


def build(app):
    sc, b = widgets.page()
    c = widgets.card(b, "Sober application settings")
    app.behaviour_widgets = {}
    for name, title, desc, extra in [
        ("graphics_optimization_mode", "Graphics optimization",
         "quality — desktop-like graphics; balanced — default; performance — max FPS, lower LOD/textures",
         ["quality", "balanced", "performance"]),
        ("enable_gamemode", "GameMode",
         "Performance boost while a game is running", None),
        ("enable_hidpi", "HiDPI scaling",
         "Scale the game window to the screen pixel density", None),
        ("close_on_leave", "Close on leave",
         "Close Sober when you leave an experience", None),
        ("server_location_indicator_enabled", "Server location popup",
         "Show the game server region on connect", None),
        ("use_opengl", "Force OpenGL",
         "OpenGL instead of Vulkan — workaround for OutOfMemory crashes", None),
        ("touch_mode", "Touch mode",
         "off — disabled; on — mobile UI; fake-off — touch on, desktop UI",
         ["off", "on", "fake-off"]),
    ]:
        if extra is None:
            w = widgets.switch(bool(app.cfg.get(name, False)))
            w.connect("notify::active", app.behaviour_changed)
        else:
            w = widgets.dropdown(extra, app.cfg.get(name, extra[0]))
            w.connect("notify::selected", app.behaviour_changed)
        app.behaviour_widgets[name] = w
        c.append(widgets.setting_row(title, desc, w))
    return sc
