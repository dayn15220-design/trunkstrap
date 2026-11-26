# -*- coding: utf-8 -*-
"""ui/window.py — main window frame: HeaderBar + sidebar + pages + status."""
import gi, subprocess
gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")
from gi.repository import Gtk, Adw, Gdk

from core import config as core_config
from core import gbs as gbs_core, overlay, profiles
from core import store as flag_store
from core.flags_db import PRESETS
from ui import widgets
from ui.pages import home, fastflags, global_settings, mods, behaviour, about

NAV = [
    ("go-home", "Home", "home"),
    ("starred", "FastFlags", "fastflags"),
    ("media-playback-start", "Global Settings", "gbs"),
    ("application-x-addon", "Mods", "mods"),
    ("preferences-other", "Behaviour", "behaviour"),
    ("help-about", "About", "about"),
]


class TrunkStrapApp(Adw.Application):
    def __init__(self):
        super().__init__(application_id="com.trunkist.trunkstrap")
        self.cfg = core_config.load()
        self.user_flags = flag_store.load()  # source of truth — Sober can't touch this
        self.cfg.setdefault("fflags", {}).update(self.user_flags)
        self.flag_rows = []
        self.behaviour_widgets = {}

    # ── shared actions ──
    def say(self, text):
        self.status.set_text(text)

    def launch_roblox(self):
        core_config.launch_roblox()
        self.say("Roblox launched")

    def kill_roblox(self):
        core_config.kill_roblox()
        self.say("Sober closed")

    def sober_running(self):
        r = subprocess.run(["pgrep", "-f", "sober"], capture_output=True)
        return r.returncode == 0

    def on_flag_changed(self, name, value):
        self.user_flags[name] = value
        flag_store.save(self.user_flags)  # AUTO-PERSIST on every change
        self.cfg.setdefault("fflags", {})[name] = value

    def apply_fflags(self):
        fflags = {}
        for r in self.flag_rows:
            v = r.value()
            if r.kind == "bool":
                if v:
                    fflags[r.name] = True
            elif v is not None:
                fflags[r.name] = v
        self.cfg["fflags"] = fflags
        core_config.save(self.cfg)
        self.say(f"Flags applied ({len(fflags)}) — Save and Launch to restart")

    def clear_fflags(self):
        for r in self.flag_rows:
            if r.kind == "bool":
                r.set_value(False)
            else:
                r.set_value(None)
        self.cfg["fflags"] = {}
        core_config.save(self.cfg)
        self.say("Flags cleared")

    def add_custom_flag(self, name, ftype, value):
        if not name:
            self.say("Custom flag: enter a name")
            return
        if ftype == "bool":
            self.user_flags[name] = (value.lower() == "true")
        elif ftype == "int":
            try:
                self.user_flags[name] = int(value or 0)
            except ValueError:
                self.say("Custom flag: int needs a number")
                return
        else:
            self.user_flags[name] = value
        flag_store.save(self.user_flags)
        self.cfg.setdefault("fflags", {}).update(self.user_flags)
        self.say(f"Custom flag {name} added + PERSISTED ✓")

    def remove_custom_flag(self, name):
        self.user_flags.pop(name, None)
        flag_store.save(self.user_flags)
        self.cfg.setdefault("fflags", {}).pop(name, None)
        self.say(f"Custom flag {name} removed")

    def import_json_flags(self, raw):
        try:
            data = json.loads(raw or "{}")
            if not isinstance(data, dict):
                raise ValueError("must be an object")
            self.user_flags.update(data)
            flag_store.save(self.user_flags)
            self.cfg.setdefault("fflags", {}).update(data)
        except Exception as e:
            self.say(f"JSON import error: {e}")
            return
        core_config.save(self.cfg)
        self.say("JSON flags imported ✓")

    def apply_cap(self):
        core_config.kill_roblox()
        try:
            before = gbs_core.read_cap()
            ok, msg = gbs_core.write_cap(int(self.cap_entry.get_value()))
            after = gbs_core.read_cap()
            line = f"GBS write: {msg} | before: {before} | now: {after}"
        except Exception as e:
            line = f"GBS error: {e}"
        if hasattr(self, "gbs_status"):
            self.gbs_status.set_text(line)
        self.say(line)

    def reset_cap(self, b):
        core_config.kill_roblox()
        ok, msg = gbs.reset_cap()
        self.say(("GBS reset: " + msg) if ok else ("GBS reset error: " + msg))

    def apply_preset(self, dropdown_item):
        name = dropdown_item.get_string()
        preset = PRESETS.get(name)
        if not preset:
            return
        for k, v in preset.items():
            if k == "framerate_cap":
                continue
            self.cfg[k] = v
        core_config.save(self.cfg)
        core_config.kill_roblox()
        ok, msg = gbs.write_cap(preset.get("framerate_cap", 240))
        self.say(f"Preset [{name}] applied — {msg}")

    def install_overlay_dialog(self):
        dlg = Gtk.FileDialog()
        flt = Gtk.FileFilter()
        flt.set_name("ZIP mod")
        flt.add_pattern("*.zip")
        dlg.set_default_filter(flt)
        dlg.open(self.win, None, self.on_overlay_pick)

    def on_overlay_pick(self, dlg, res):
        try:
            f = dlg.open_finish(res)
        except Exception:
            return
        path = f.get_path()
        if not path:
            return
        ok, msg = overlay.install_zip(path)
        self.say(("Overlay: " + msg) if ok else ("Overlay error: " + msg))
        self.refresh_overlay()

    def open_overlay_folder(self):
        subprocess.Popen(["xdg-open", overlay.OVERLAY], start_new_session=True)

    def clear_overlay(self):
        overlay.clear()
        self.refresh_overlay()
        self.say("Overlay cleared — assets revert after a Roblox restart")

    def behaviour_changed(self, *a):
        for name, w in self.behaviour_widgets.items():
            if isinstance(w, Gtk.Switch):
                self.cfg[name] = w.get_active()
            else:
                self.cfg[name] = w.get_selected_item().get_string()
        core_config.save(self.cfg)
        self.say("Behaviour applied")

    def save_profile(self, entry):
        name = entry.get_text().strip() or "profile"
        profiles.save(name, self.cfg)
        self.say(f"Profile [{name}] saved")

    def load_profile(self, dropdown):
        name = dropdown.get_selected_item().get_string()
        cfg = profiles.load(name)
        if cfg:
            self.cfg = cfg
            core_config.save(self.cfg)
            self.say(f"Profile [{name}] applied — Save and Launch to restart")

    def delete_profile(self, b):
        name = self.pdrop.get_selected_item().get_string()
        profiles.delete(name)
        self.refresh_profiles()
        self.say(f"Profile [{name}] deleted")

    def save_and_launch(self, b):
        # Re-apply the user flags (Sober strips them from its config on exit)
        self.cfg["fflags"] = dict(self.user_flags)
        core_config.save(self.cfg)
        core_config.launch_roblox()
        self.say("Flags re-applied from storage + launched 🚀")

    def refresh_overlay(self):
        files = overlay.list_files()
        if hasattr(self, "overlay_list"):
            self.overlay_list.set_text(
                "Overlay:\n" + ("\n".join("  " + f for f in files[:30]) or "  (empty)"))

    # ── window ──
    def do_activate(self):
        css = Gtk.CssProvider()
        css.load_from_data(self.css_bytes())
        Gtk.StyleContext.add_provider_for_display(
            Gdk.Display.get_default(), css, Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION)
        Adw.StyleManager.get_default().set_color_scheme(Adw.ColorScheme.FORCE_DARK)

        win = Adw.ApplicationWindow(application=self, title="TrunkStrap",
                                    default_width=960, default_height=660)
        self.win = win

        hb = Adw.HeaderBar()
        brand = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=0)
        brand.append(widgets.lbl("TrunkStrap", "brand"))
        brand.append(widgets.lbl("open-source companion for Sober", "brand-sub"))
        hb.set_title_widget(brand)

        self.stack = Gtk.Stack()
        self.stack.set_transition_type(Gtk.StackTransitionType.SLIDE_LEFT_RIGHT)
        self.stack.set_vexpand(True)
        builders = [
            ("go-home", "Home", "home", home),
            ("starred", "FastFlags", "fastflags", fastflags),
            ("media-playback-start", "Global Settings", "gbs", global_settings),
            ("application-x-addon", "Mods", "mods", mods),
            ("preferences-other", "Behaviour", "behaviour", behaviour),
            ("help-about", "About", "about", about),
        ]
        self.nav_names = [n[2] for n in builders]
        for icon, title, name, mod in builders:
            self.stack.add_titled(mod.build(self), name, title)

        side = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=4)
        side.add_css_class("sidebar")
        brand_side = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        brand_side.append(widgets.lbl("TrunkStrap", "brand"))
        brand_side.append(widgets.lbl("for Sober", "brand-sub"))
        side.append(brand_side)
        nav_list = Gtk.ListBox()
        nav_list.add_css_class("navigation-sidebar")
        for icon, title, name, _mod in builders:
            row = Gtk.ListBoxRow()
            h = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)
            h.append(Gtk.Image.new_from_icon_name(icon))
            h.append(Gtk.Label(label=title, xalign=0))
            row.set_child(h)
            nav_list.append(row)
        nav_list.connect("row-activated", self.on_nav)
        nav_list.select_row(nav_list.get_row_at_index(0))
        side.append(nav_list)

        spacer = Gtk.Box()  # expanding spacer — Save and Launch pinned to bottom
        spacer.set_vexpand(True)
        side.append(spacer)
        sl = Gtk.Button(label="SAVE AND LAUNCH")
        sl.add_css_class("primary")
        sl.set_hexpand(True)
        sl.connect("clicked", self.save_and_launch)
        side.append(sl)

        self.status = widgets.lbl("< ready", "status", wrap=False, xalign=0)

        lay = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=0)
        lay.append(side)
        lay.append(self.stack)
        lay.set_vexpand(True)

        tv = Adw.ToolbarView()
        tv.add_top_bar(hb)
        tv.set_content(lay)
        tv.add_bottom_bar(self.status)
        win.set_content(tv)
        win.present()

    def on_nav(self, listbox, row):
        idx = row.get_index()
        if 0 <= idx < len(NAV):
            self.stack.set_visible_child_name(NAV[idx][2])

    def css_bytes(self):
        from theme import palette, style
        return style.build_css(palette.palette())
