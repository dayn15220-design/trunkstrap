# TrunkStrap — an open-source companion for Sober (Roblox on Linux)

**TL;DR: your FastFlags keep disappearing on Sober? TrunkStrap stores them
outside Sober's reach and re-applies them on every launch. Plus a GUI for the
allowlisted flags, texture mods and profiles.**

I kept losing my FastFlags on Sober — the client rewrites its config on exit
and strips everything outside the allowlist. So I built a small GTK4/libadwaita
companion that fixes the workflow:

- **Persistent FastFlags** — stored outside Sober, re-applied on every launch
- **Whitelist flag editor** — only flags that actually work (Roblox allowlist,
  Sept 2025), with search, categories and descriptions
- **Asset overlay manager** — install texture/cursor mods from ZIP packs
- **GBS editor** — experimental FramerateCap edit (grey zone, may be clamped)
- **Profiles** — Balanced / Competitive FPS / Stock, or your own snapshots
- Native GTK4 + libadwaita, dark OLED-minimal design, dynamic accent from your
  Caelestia scheme

**Install (Arch):**

```sh
git clone https://github.com/trunkist/trunkstrap
cd trunkstrap && ./install.sh
```

Requires Sober (`flatpak install flathub org.vinegarhq.Sober`).

It only edits local config files — nothing is injected into the game. The max
official FPS is 240 (in-game setting); the FramerateCap XML edit is an
experimental grey zone.

Repo: https://github.com/trunkist/trunkstrap
Issues and feature requests welcome.
