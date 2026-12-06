#!/usr/bin/env bash
# Install the kalango login screen (needs sudo). SDDM runs as its own user and can't
# read $HOME, so the theme and cursor go to system folders. Its font and wallpapers
# are packages: JetBrains Mono from openSUSE, kalango-wallpapers from kalango's
# repository. Run build-cursors.py first.
#
# Back to the stock theme: sudo rm /etc/sddm.conf.d/10-kalango.conf
# (from a text console, Ctrl+Alt+F3, if the login screen itself is the problem)
set -euo pipefail

REPO=$(cd "$(dirname "$0")/.." && pwd)
THEME=/usr/share/sddm/themes/kalango
FONTS=/usr/share/fonts/kalango
CURSORS=/usr/share/icons/kalango-cursors

# $FONTS held a copy of the font before openSUSE shipped it; it goes too
sudo rm -rf "$THEME" "$FONTS" "$CURSORS"
sudo install -d "$THEME" /etc/sddm.conf.d
sudo install -m 644 "$REPO"/sddm/kalango/* "$THEME/"
sudo cp -r --no-preserve=ownership "$HOME/.icons/kalango-cursors" "$CURSORS"
sudo chmod -R a+rX "$CURSORS"
# InputMethod: SDDM defaults to the on-screen keyboard, which would open over the card
printf '[General]\nInputMethod=\n\n[Theme]\nCurrent=kalango\nCursorTheme=kalango-cursors\n' \
    | sudo tee /etc/sddm.conf.d/10-kalango.conf >/dev/null
echo "   login screen installed; see it at your next logout"
