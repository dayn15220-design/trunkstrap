# -*- coding: utf-8 -*-
"""theme/style.py — OLED monochrome + Caelestia accent. Full mono typography."""

FONT = '"JetBrainsMono Nerd Font", "JetBrainsMono", monospace'

TEMPLATE = """
window {{ background: #{appBg}; }}
* {{ font-family: {font}; }}

.sidebar {{ background: #{sidebarBg}; border-right: 1px solid #{border};
            padding: 8px 6px; min-width: 230px; }}
.brand {{ font-size: 14px; font-weight: 800; color: #{accent};
          padding: 4px 10px 0 10px; font-family: {font}; }}
.brand-sub {{ font-size: 10px; color: #{subtext}; padding: 0 10px 12px 10px; }}
.sidebar listbox {{ background: transparent; }}
.sidebar row {{ padding: 7px 10px; margin: 1px 4px; border-radius: 3px; }}
.sidebar row label {{ color: #{subtext}; font-weight: 600; font-size: 12px; }}
.sidebar row:selected {{ background: transparent;
                         border: 1px solid #{accent}; }}
.sidebar row:selected label {{ color: #{accent}; }}
.sidebar row:hover:not(:selected) {{ background: #{cardBg}; }}

.h {{ padding: 14px 0 6px 0; }}
.h2 {{ font-size: 14px; font-weight: 800; color: #{text}; }}
.h3 {{ font-size: 11px; font-weight: 700; color: #{subtext}; }}
.sub {{ font-size: 11px; color: #{subtext}; }}

.card {{ background: transparent; border: 1px solid #{border};
         border-radius: 3px; padding: 10px; margin: 0 0 10px 0; }}
label {{ color: #{text}; font-family: {font}; font-size: 12px; }}
.name {{ font-weight: 700; color: #{accent}; font-size: 12px; }}
.mono {{ font-family: {font}; font-size: 12px; }}
.desc {{ color: #{subtext}; font-size: 11px; }}
.hint {{ color: #{hint}; font-size: 11px; }}
.status {{ color: #{subtext}; font-size: 11px; padding: 6px 14px;
           border-top: 1px solid #{border}; background: #{sidebarBg};
           font-family: {font}; }}
.banner {{ color: #{accent}; font-size: 12px; font-family: {font}; }}
.k {{ color: #{subtext}; }}
.v {{ color: #{text}; font-weight: 700; }}

button {{ background: transparent; color: #{text};
          border: 1px solid #{border}; border-radius: 3px;
          padding: 6px 14px; font-weight: 700; font-size: 11px;
          font-family: {font}; }}
button:hover {{ border-color: #{accent}; color: #{accent}; }}
button.launch {{ border-color: #{accent}; color: #{accent}; }}
button.launch:hover {{ background: #{accent}; color: #{onAccent}; }}
button.primary {{ background: #{accent}; color: #{onAccent};
                  border: 1px solid #{accent}; }}
button.primary:hover {{ opacity: 0.85; color: #{onAccent}; }}
button.warn {{ border-color: #{danger}; color: #{danger}; }}
button.warn:hover {{ background: alpha(#{danger}, 0.12); }}

entry, spinbutton {{ background: transparent; color: #{text};
                     border: 1px solid #{border}; border-radius: 3px;
                     padding: 5px; font-family: {font}; font-size: 12px; }}
entry:focus, spinbutton:focus {{ border-color: #{accent}; }}
dropdown {{ background: transparent; color: #{text};
            border: 1px solid #{border}; border-radius: 3px;
            font-family: {font}; }}
switch {{ }}
scrolledwindow {{ background: #{appBg}; }}
"""


def build_css(pal: dict) -> bytes:
    pal = dict(pal)
    pal["font"] = FONT
    pal["onAccent"] = "050505"  # dark text on accent buttons for contrast
    return TEMPLATE.format(**pal).encode()
