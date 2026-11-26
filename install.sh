#!/bin/bash
# TrunkStrap installer — Arch Linux (Sober must be installed via Flatpak)
set -e

echo "═══════════════════════════════════"
echo "  TrunkStrap installer (Sober companion)"
echo "═══════════════════════════════════"

# deps
echo "[1/4] Checking dependencies..."
for pkg in python python-gobject libadwaita gtk4 flatpak; do
    pacman -Q "$pkg" >/dev/null 2>&1 || MISSING="$MISSING $pkg"
done
if [ -n "$MISSING" ]; then
    echo "  installing:$MISSING"
    sudo pacman -S --needed $MISSING
fi

# app files
echo "[2/4] Installing to ~/.local/share/trunkstrap..."
mkdir -p ~/.local/share/trunkstrap
cp -r core ui theme trunkstrap.py README.md LICENSE ~/.local/share/trunkstrap/ 2>/dev/null || true

# desktop entry
echo "[3/4] Creating app menu entry..."
mkdir -p ~/.local/share/applications
cat > ~/.local/share/applications/trunkstrap.desktop << EOF
[Desktop Entry]
Type=Application
Name=TrunkStrap
GenericName=Sober FastFlags manager
Comment=FastFlags, texture mods and profiles for Roblox (Sober)
Exec=python3 $HOME/.local/share/trunkstrap/trunkstrap.py
Icon=applications-games
Terminal=false
Categories=Game;Utility;
EOF
update-desktop-database ~/.local/share/applications 2>/dev/null || true

echo "[4/4] Done."
echo ""
echo "Launch: app menu → TrunkStrap"
echo "       (or: python3 ~/.local/share/trunkstrap/trunkstrap.py)"
echo ""
echo "Requires Sober: flatpak install flathub org.vinegarhq.Sober"
