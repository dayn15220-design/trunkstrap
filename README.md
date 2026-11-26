# TrunkStrap

```
 _____ _             _
|_   _| |_ _ _ _____| |___ _ _ __ _ __ ___ ___
  | | |  _| '_/ -_) \ / -_) '_/ _` / _/ -_|_-<
  |_|  \__|_| \___|_\_\___|_| \__,_\__\___/__/
```

An open-source companion launcher & settings manager for **Sober**
(Roblox on Linux). Built in the spirit of **Fishstrap / Bloxstrap**,
redesigned as a native GTK4/libadwaita app for the Caelestia desktop.

![platform](https://img.shields.io/badge/platform-Linux-black)
![lang](https://img.shields.io/badge/code-Python%20%2B%20GTK4-blue)
![license](https://img.shields.io/badge/license-MIT-green)

![demo](demo.gif)

## Features

- **FastFlags editor** — only flags from the official Roblox allowlist
  (Sept 2025), with categories, search and descriptions
- **GBS Editor** — experimental `FramerateCap` edit in
  `GlobalBasicSettings_13.xml` (grey zone: the engine may clamp it)
- **Asset Overlay** — install texture/cursor mods from ZIP packs
  (Sober's `asset_overlay` mechanism)
- **Profiles** — full config snapshots, save / apply / delete
- **Behaviour** — graphics optimization mode, GameMode, HiDPI, touch mode,
  OpenGL fallback
- Monospace OLED-minimal UI, dynamic accent colour from the Caelestia scheme

## Requirements

- Arch Linux (or derivative) with `python`, `python-gobject`, `libadwaita`
- [Sober](https://vinegarhq.org) installed via Flatpak
- `flatpak` + Flathub remote configured

## Install / Run (Arch Linux)

```sh
git clone https://github.com/dayn15220-design/trunkstrap.git
cd trunkstrap
python3 trunkstrap.py
```

Optional: add it to your app menu

```sh
mkdir -p ~/.local/share/applications
cat > ~/.local/share/applications/trunkstrap.desktop << 'EOF'
[Desktop Entry]
Type=Application
Name=TrunkStrap
Comment=FastFlags and mods manager for Sober
Exec=python3 PATH_TO_REPO/trunkstrap.py
Icon=applications-games
Terminal=false
Categories=Game;Utility;
EOF
```

## Disclaimer

TrunkStrap only edits **local configuration files** (Sober `config.json`,
`GlobalBasicSettings_13.xml`, the `asset_overlay` folder). It does not
modify the Roblox client binary and does not inject anything into the game.

FastFlags outside the official Roblox allowlist are ignored by the client.
The maximum official FPS is 240. Everything above that is an unofficial grey
zone — use at your own risk.

## License

MIT — see [LICENSE](LICENSE)
