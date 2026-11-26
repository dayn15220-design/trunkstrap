# -*- coding: utf-8 -*-
"""theme/palette.py — dynamic palette from the Caelestia scheme.
Reads ~/.config/hypr/scheme/current.lua (matugen output) and exposes
Material You tokens. Falls back to a calm Catppuccin-Mocha-like default."""
import os, re

SCHEME_FILE = os.path.expanduser("~/.config/hypr/scheme/current.lua")

FALLBACK = {
    "background": "11111b",
    "surface": "181825",
    "surfaceDim": "14141c",
    "surfaceContainer": "1b1b27",
    "surfaceContainerLow": "16161f",
    "surfaceContainerHigh": "232332",
    "onSurface": "cdd6f4",
    "onSurfaceVariant": "a6adc8",
    "outline": "45475a",
    "outlineVariant": "313244",
    "primary": "89b4fa",
    "onPrimary": "11111b",
    "surfaceTint": "89b4fa",
}


def load_scheme() -> dict:
    """Parse hex colour assignments from the Caelestia scheme lua."""
    colors = {}
    try:
        with open(SCHEME_FILE) as f:
            for m in re.finditer(r'(\w+)\s*=\s*"([0-9a-fA-F]{6})"', f.read()):
                colors[m.group(1)] = m.group(2)
    except OSError:
        pass
    return colors


def palette() -> dict:
    scheme = load_scheme()
    out = dict(FALLBACK)
    out.update({k: v for k, v in scheme.items() if re.fullmatch(r"[0-9a-fA-F]{6}", v)})
    # derived tones
    out.setdefault("surfaceContainerLowest", "0d0d12")
    out["appBg"] = out.get("background", out["surface"])
    out["sidebarBg"] = out.get("surfaceDim", out["surface"])
    out["cardBg"] = out.get("surfaceContainer", out["surface"])
    out["cardBorder"] = out.get("outlineVariant", out["outline"])
    out["border"] = out["cardBorder"]
    accent = out.get("primary", out["surfaceTint"])
    # clamp: on a dark UI the accent must not be too light (white-on-white bug)
    r, g, b = (int(accent[i:i+2], 16) / 255 for i in (0, 2, 4))
    lum = 0.2126 * r + 0.7152 * g + 0.0722 * b
    if lum > 0.45:
        k = 0.45 / lum
        accent = "".join(f"{min(255, int(int(accent[i:i+2], 16) * k)):02x}" for i in (0, 2, 4))
    out["accent"] = accent
    out["onAccent"] = out.get("onPrimary", out["appBg"])
    out["text"] = out.get("onSurface", "cdd6f4")
    out["subtext"] = out.get("onSurfaceVariant", "a6adc8")
    out["hint"] = out.get("tertiary", "f9e2af")
    out["danger"] = "f38ba8"
    out["success"] = "a6e3a1"
    return out
