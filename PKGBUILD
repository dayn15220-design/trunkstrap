# Maintainer: trunkist <trunkist@users.noreply.github.com>
pkgname=trunkstrap-git
pkgver=r3.c3483e5
pkgrel=1
pkgdesc="Companion launcher & FastFlags manager for Sober (Roblox on Linux)"
arch=('any')
url="https://github.com/trunkist/trunkstrap"
license=('MIT')
depends=('python' 'python-gobject' 'gtk4' 'libadwaita' 'flatpak')
optdepends=('mangohud: FPS overlay')
source=("git+https://github.com/trunkist/trunkstrap.git")
md5sums=('SKIP')

pkgver() {
    cd "$srcdir/trunkstrap"
    printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

package() {
    cd "$srcdir/trunkstrap"
    install -Dm644 -t "$pkgdir/usr/lib/trunkstrap" core/*.py ui/*.py ui/pages/*.py theme/*.py trunkstrap.py
    install -Dm644 README.md LICENSE -t "$pkgdir/usr/share/doc/trunkstrap"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/trunkstrap/LICENSE"

    # entry point
    install -d "$pkgdir/usr/bin"
    cat > "$pkgdir/usr/bin/trunkstrap" << 'EOF'
#!/bin/sh
exec python3 /usr/lib/trunkstrap/trunkstrap.py "$@"
EOF
    chmod 755 "$pkgdir/usr/bin/trunkstrap"

    # desktop entry
    install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/trunkstrap.desktop" << EOF
[Desktop Entry]
Type=Application
Name=TrunkStrap
GenericName=Sober FastFlags manager
Comment=FastFlags, texture mods and profiles for Roblox (Sober)
Exec=trunkstrap
Icon=applications-games
Terminal=false
Categories=Game;Utility;
EOF
}
