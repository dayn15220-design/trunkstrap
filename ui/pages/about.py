# -*- coding: utf-8 -*-
"""ui/pages/about.py — version, credits, honest FPS notes."""
import gi
gi.require_version("Gtk", "4.0")

from ui import widgets


def build(app):
    sc, b = widgets.page()
    c = widgets.card(b, "TrunkStrap v3.0")
    c.append(widgets.lbl(
        "An open-source companion launcher & settings manager for Sober "
        "(Roblox on Linux). Built in the spirit of Fishstrap / Bloxstrap, "
        "redesigned for the Caelestia desktop.", "desc", wrap=True))
    c.append(widgets.lbl(
        "Features: allowlisted FastFlags editor, GlobalBasicSettings editor "
        "(experimental FramerateCap), asset overlay mods, config profiles.", "desc", wrap=True))

    f = widgets.card(b, "The honest FPS note")
    f.append(widgets.lbl(
        "Since September 2025 Roblox enforces a FastFlags allowlist: local flags "
        "outside the list are ignored by the client. The FPS flags were removed "
        "from the allowlist, so flag-based unlocks no longer work on any platform.", "desc", wrap=True))
    f.append(widgets.lbl(
        "The official ceiling is 240 FPS via the in-game setting. The experimental "
        "FramerateCap XML edit (Global Settings tab) may push past it — the engine "
        "may clamp it, and it is a grey zone: use at your own risk.", "hint", wrap=True))

    t = widgets.card(b, "Credits & stack")
    t.append(widgets.lbl("GTK4 + libadwaita · Python · Arch Linux · Caelestia desktop", "desc", wrap=True))
    t.append(widgets.lbl("Design language: Fishstrap / Bloxstrap (MIT) x GNOME HIG x Caelestia", "desc", wrap=True))
    t.append(widgets.lbl("Built together with OpenCode", "sub", wrap=True))
    return sc
