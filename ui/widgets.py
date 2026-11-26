# -*- coding: utf-8 -*-
"""ui/widgets.py — reusable GTK widgets: Card, SettingRow, page helpers."""
import gi
gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")
from gi.repository import Gtk, Adw


def lbl(text, cls="", wrap=False, xalign=0):
    l = Gtk.Label(label=text, xalign=xalign)
    if cls:
        l.add_css_class(cls)
    l.set_wrap(wrap)
    return l


def card(parent=None, title=None):
    c = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=8)
    c.add_css_class("card")
    if parent is not None:
        parent.append(c)
    if title:
        c.append(lbl(title, "h3"))
    return c


def setting_row(title, desc, widget=None):
    """GNOME HIG pattern: left title+desc (max 2 lines), right compact control."""
    row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=12)
    left = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=2)
    left.set_hexpand(True)
    left.set_valign(Gtk.Align.CENTER)
    t = lbl(title, "row-title", wrap=True)
    left.append(t)
    if desc:
        left.append(lbl(desc, "desc"))
    row.append(left)
    if widget is not None:
        widget.set_valign(Gtk.Align.CENTER)
        row.append(widget)
    return row


def page(max_w=780):
    """Scrolled page: Adw.Clamp constrains content to max_w (per spec)."""
    sc = Gtk.ScrolledWindow()
    sc.set_vexpand(True)
    sc.set_policy(Gtk.PolicyType.NEVER, Gtk.PolicyType.AUTOMATIC)
    inner = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=6)
    inner.set_hexpand(True)
    clamp = Adw.Clamp(maximum_size=max_w, tightening_threshold=620)
    clamp.set_child(inner)
    sc.set_child(clamp)
    return sc, inner


def spin(value, lo, hi, step=1, page=10):
    adj = Gtk.Adjustment(value=float(value), lower=lo, upper=hi,
                         step_increment=step, page_increment=page)
    return Gtk.SpinButton(adjustment=adj)


def dropdown(options, selected=None):
    d = Gtk.DropDown.new_from_strings([str(o) for o in options])
    if selected is not None and selected in options:
        d.set_selected(options.index(selected))
    return d


def switch(active=False):
    return Gtk.Switch(active=bool(active))
