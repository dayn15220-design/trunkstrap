# -*- coding: utf-8 -*-
"""ui/pages/fastflags.py — whitelist flags + search/filter + custom flag + raw JSON."""
import gi, json
gi.require_version("Gtk", "4.0")
from gi.repository import Gtk

from ui import widgets
from core import flags_db


class FlagRow:
    def __init__(self, spec, fflags, on_change):
        self.name, self.kind, self.cat, self.desc, extra = spec
        self.on_change_cb = on_change
        self.box = widgets.card()
        top = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
        n = widgets.lbl(self.name, "name", wrap=True)
        n.set_hexpand(True)
        top.append(n)
        cur = fflags.get(self.name)
        if self.kind == "bool":
            self.widget = widgets.switch(bool(cur or False))
            self.widget.connect("notify::active", self.fire)
        elif self.kind == "int":
            lo, hi = extra
            self.widget = widgets.spin(int(cur) if cur is not None else lo, lo, hi)
            self.widget.connect("value-changed", self.fire)
        else:
            self.widget = widgets.dropdown(extra, cur)
            self.widget.connect("notify::selected", self.fire)
        top.append(self.widget)
        self.box.append(top)
        self.box.append(widgets.lbl(self.desc, "desc", wrap=True))

    def fire(self, *a):
        self.on_change_cb(self.name, self.value())

    def value(self):
        if self.kind == "bool": return self.widget.get_active()
        if self.kind == "int": return int(self.widget.get_value())
        return self.widget.get_selected_item().get_string()

    def set_value(self, v):
        if self.kind == "bool": self.widget.set_active(bool(v))
        elif self.kind == "int" and v is not None: self.widget.set_value(int(v))
        elif self.kind == "choice":
            try: self.widget.set_selected(self.widget.get_model().find_string(str(v)))
            except Exception: pass


def rebuild_rows(app):
    """Rebuild flag rows per current search/filter."""
    flt = (app.search_entry.get_text() or "").lower()
    cat = app.cat_drop.get_selected_item().get_string()

    while True:
        child = app.flags_box.get_first_child()
        if child is None:
            break
        app.flags_box.remove(child)

    fflags = app.user_flags  # source of truth
    all_specs = [(s[0], s[1], s[2], s[3], s[4]) for s in flags_db.FLAGS]
    all_specs += [(s[0], s[1], s[2] + " *", s[3], s[4]) for s in flags_db.EXPERIMENTAL]
    app.flag_rows = []
    cats = {}
    for spec in all_specs:
        if cat != "all" and not spec[2].startswith(cat):
            continue
        if flt and flt not in spec[0].lower():
            continue
        cats.setdefault(spec[2], []).append(spec)
    for cat_name, specs in sorted(cats.items()):
        c = widgets.card(app.flags_box, cat_name)
        for spec in specs:
            row = FlagRow(spec, fflags, app.on_flag_changed)
            app.flag_rows.append(row)
            c.append(row.box)

    db_names = {s[0] for s in flags_db.FLAGS} | {s[0] for s in flags_db.EXPERIMENTAL}
    customs = [k for k in fflags if k not in db_names]
    if customs:
        cc = widgets.card(app.flags_box, "Custom (persisted)")
        for name in customs:
            v = fflags[name]
            r = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
            r.append(widgets.lbl(name, "name", wrap=True))
            r.set_hexpand(True)
            w = widgets.switch(bool(v)) if isinstance(v, bool) else \
                widgets.lbl(str(v), "mono")
            if isinstance(v, bool):
                w.connect("notify::active", lambda sw, nm=name: app.on_flag_changed(nm, sw.get_active()))
            r.append(w)
            delb = Gtk.Button(label="DEL")
            delb.add_css_class("warn")
            delb.connect("clicked", lambda *_x, nm=name: app.remove_custom_flag(nm))
            r.append(delb)
            cc.append(r)


def build(app):
    sc, b = widgets.page()

    tools = widgets.card(None, None)
    srow = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
    app.search_entry = Gtk.Entry(placeholder_text="filter by name...")
    app.search_entry.set_hexpand(True)
    app.search_entry.connect("changed", lambda *_: rebuild_rows(app))
    srow.append(app.search_entry)
    app.cat_drop = widgets.dropdown(
        ["all", "Geometry", "Rendering", "Renderer API", "UI", "Experimental *"], "all")
    app.cat_drop.connect("notify::selected", lambda *_: rebuild_rows(app))
    srow.append(app.cat_drop)
    tools.append(srow)
    b.append(tools)

    app.flags_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=6)
    b.append(app.flags_box)
    rebuild_rows(app)

    btns = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
    b1 = Gtk.Button(label="SAVE FLAGS")
    b1.add_css_class("primary")
    b1.connect("clicked", lambda *_: app.apply_fflags())
    btns.append(b1)
    b2 = Gtk.Button(label="CLEAR ALL")
    b2.add_css_class("warn")
    b2.connect("clicked", lambda *_: app.clear_fflags())
    btns.append(b2)
    b.append(btns)

    cc = widgets.card(b, "Custom flag")
    crow = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
    app.custom_name = Gtk.Entry(placeholder_text="FlagName")
    app.custom_name.set_hexpand(True)
    crow.append(app.custom_name)
    app.custom_type = widgets.dropdown(["bool", "int", "string"], "bool")
    crow.append(app.custom_type)
    app.custom_value = Gtk.Entry(placeholder_text="value")
    crow.append(app.custom_value)
    cadd = Gtk.Button(label="ADD")
    cadd.connect("clicked", lambda *_: app.add_custom_flag(
        app.custom_name.get_text().strip(),
        app.custom_type.get_selected_item().get_string(),
        app.custom_value.get_text().strip()))
    crow.append(cadd)
    cc.append(crow)

    jc = widgets.card(b, "Raw JSON import")
    jrow = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
    app.json_view = Gtk.TextView()
    app.json_view.set_hexpand(True)
    app.json_view.set_size_request(-1, 60)
    jrow.append(app.json_view)
    jimp = Gtk.Button(label="IMPORT")
    jimp.set_valign(Gtk.Align.CENTER)
    jimp.connect("clicked", lambda *_: app.import_json_flags(
        app.json_view.get_buffer().get_text(
            app.json_view.get_buffer().get_start_iter(),
            app.json_view.get_buffer().get_end_iter(), False)))
    jrow.append(jimp)
    jc.append(jrow)
    return sc
