#!/bin/sh
# Installs MomoTube for the current user (no root needed).
# Usage: ./install.sh            install
#        ./install.sh --uninstall remove
set -e
here="$(CDPATH= cd -- "$(dirname -- "$0")" && pwd -P)"
bin="$HOME/.local/bin"
apps="${XDG_DATA_HOME:-$HOME/.local/share}/applications"
icons="${XDG_DATA_HOME:-$HOME/.local/share}/icons/hicolor/256x256/apps"

if [ "$1" = "--uninstall" ]; then
    rm -f "$bin/momotube" "$apps/momotube.desktop" "$icons/momotube.png"
    echo "MomoTube removed. Your data is still in ~/.local/share/MomoTube"
    exit 0
fi

mkdir -p "$bin" "$apps" "$icons"
install -m 755 "$here/momotube" "$bin/momotube"
install -m 644 "$here/momotube.png" "$icons/momotube.png"
sed "s|^Exec=momotube|Exec=$bin/momotube|" "$here/momotube.desktop" > "$apps/momotube.desktop"
command -v update-desktop-database >/dev/null 2>&1 && update-desktop-database "$apps" >/dev/null 2>&1 || true
# momotube:// links (the browser userscript) open the app
command -v xdg-mime >/dev/null 2>&1 && xdg-mime default momotube.desktop x-scheme-handler/momotube >/dev/null 2>&1 || true

echo "MomoTube installed to $bin/momotube"
if ! ldconfig -p 2>/dev/null | grep -q "libmpv\.so"; then
    echo
    echo "MomoTube plays video through libmpv, which isn't installed yet:"
    echo "  Debian/Ubuntu:  sudo apt install libmpv2   (Ubuntu 22.04: libmpv1)"
    echo "  Fedora:         sudo dnf install mpv-libs"
    echo "  Arch:           sudo pacman -S mpv"
fi
echo "Downloads above 360p use yt-dlp and FFmpeg. Install them with your package manager,"
echo "or let MomoTube fetch them (Settings -> Downloads)."
