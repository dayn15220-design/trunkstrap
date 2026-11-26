# -*- coding: utf-8 -*-
"""core/config.py — Sober config.json load/save/backup/reset."""
import json, os, shutil, subprocess, time

SOBER_CFG = os.path.expanduser(
    "~/.var/app/org.vinegarhq.Sober/config/sober/config.json")

DEFAULTS = {
    "allow_gamepad_permission": False,
    "close_on_leave": False,
    "discord_rpc_enabled": True,
    "discord_rpc_show_join_button": False,
    "enable_gamemode": True,
    "enable_hidpi": False,
    "enable_mobile_home_screen": False,
    "fflags": {},
    "graphics_optimization_mode": "balanced",
    "server_location_indicator_enabled": False,
    "touch_mode": "off",
}


def load() -> dict:
    try:
        with open(SOBER_CFG) as f:
            return json.load(f)
    except Exception:
        return json.loads(json.dumps(DEFAULTS))


def save(cfg: dict):
    """Kill Sober (it rewrites config on exit), backup, write."""
    subprocess.run(["flatpak", "kill", "org.vinegarhq.Sober"], capture_output=True)
    time.sleep(1.2)
    shutil.copy2(SOBER_CFG, SOBER_CFG + ".bak")
    with open(SOBER_CFG, "w") as f:
        json.dump(cfg, f, indent=4)


def reset():
    """Reset to Sober defaults (delete file — Sober regenerates it)."""
    subprocess.run(["flatpak", "kill", "org.vinegarhq.Sober"], capture_output=True)
    time.sleep(1.0)
    try:
        os.remove(SOBER_CFG)
        return True, "Config reset — Sober will regenerate defaults"
    except FileNotFoundError:
        return True, "Already default"


def launch_roblox():
    subprocess.Popen(["flatpak", "run", "org.vinegarhq.Sober"],
                     stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                     start_new_session=True)


def kill_roblox():
    subprocess.run(["flatpak", "kill", "org.vinegarhq.Sober"], capture_output=True)
