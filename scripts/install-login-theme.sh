#!/usr/bin/env bash
# Install the kalango login screen (needs sudo). SDDM runs as its own user and can't
# read $HOME, so the theme goes to a system folder. Its font, wallpapers and cursor
# are packages: JetBrains Mono from openSUSE, kalango-wallpapers and kalango-cursors
# from kalango's repository.
#
# Back to the stock theme: sudo rm /etc/sddm.conf.d/10-kalango.conf
# (from a text console, Ctrl+Alt+F3, if the login screen itself is the problem)
set -euo pipefail

REPO=$(cd "$(dirname "$0")/.." && pwd)
THEME=/usr/share/sddm/themes/kalango
FONTS=/usr/share/fonts/kalango

# $FONTS held a copy of the font before openSUSE shipped it; it goes too. The cursor
# folder is the kalango-cursors package's now, so it stays
sudo rm -rf "$THEME" "$FONTS"
sudo install -d "$THEME" /etc/sddm.conf.d
sudo install -m 644 "$REPO"/sddm/kalango/* "$THEME/"
# InputMethod: SDDM defaults to the on-screen keyboard, which would open over the card
printf '[General]\nInputMethod=\n\n[Theme]\nCurrent=kalango\nCursorTheme=kalango-cursors\n' \
    | sudo tee /etc/sddm.conf.d/10-kalango.conf >/dev/null
echo "   login screen installed; see it at your next logout"
