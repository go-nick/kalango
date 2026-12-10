#!/usr/bin/env bash
# kalango installer — openSUSE Tumbleweed + KDE Plasma 6.
# Safe to re-run: every step skips or overwrites what is already there.
set -euo pipefail

REPO=$(cd "$(dirname "$0")" && pwd)

echo ":: kalango repo (sudo)"
zypper lr kalango >/dev/null 2>&1 ||
    sudo zypper ar -f https://download.opensuse.org/repositories/home:/go-nick:/kalango/openSUSE_Tumbleweed/ kalango
sudo zypper --gpg-auto-import-keys refresh kalango

echo ":: old copies (sudo)"
# Before they were packages, the login screen and its font were copied in by hand,
# with a copy of the wallpapers. Removed while no package owns them
for d in /usr/share/sddm/themes/kalango /usr/share/fonts/kalango; do
    if [[ -d "$d" ]] && ! rpm -qf "$d" >/dev/null 2>&1; then
        sudo rm -rf "$d"
    fi
done

echo ":: kalango (sudo)"
# The kalango package installs everything kalango is (see packaging/kalango)
sudo zypper --non-interactive install --no-recommends kalango

echo ":: files -> \$HOME"
# Copy home/ into $HOME, filling in @HOME@ placeholders
(cd "$REPO/home" && find . -type f) | while read -r f; do
    dest="$HOME/${f#./}"
    mkdir -p "$(dirname "$dest")"
    # Dev setups symlink repo dirs into $HOME; writing a file onto itself would empty it
    [[ "$(realpath -m "$dest")" == "$(realpath "$REPO/home/$f")" ]] && continue
    sed "s|@HOME@|$HOME|g" "$REPO/home/$f" > "$dest"
    [[ -x "$REPO/home/$f" ]] && chmod +x "$dest"
done
kbuildsycoca6 >/dev/null 2>&1 || true

echo ":: fonts"
# They come from openSUSE now: the Nerd Font copies the old download left behind
# would show up twice in kalango-font. The font settings are kalango-settings' now,
# system-wide: the old personal copy goes
rm -rf "$HOME/.local/share/fonts/NerdFonts" "$HOME/.config/fontconfig/conf.d/60-kalango-fonts.conf"
fc-cache -f >/dev/null

echo ":: krohnkite"
# It comes from openSUSE now: an older copy in the home folder would hide it
if [[ -d "$HOME/.local/share/kwin/scripts/krohnkite" ]]; then
    kpackagetool6 -t KWin/Script -r krohnkite
fi

echo ":: wallpapers"
# They come from the kalango-wallpapers package now: the old rendered copies go
rm -rf "$HOME/.local/share/wallpapers/kalango"

echo ":: icons"
# They come from the kalango-icon-theme package now: the old generated copy would hide it
rm -rf "$HOME/.local/share/icons/kalango"

echo ":: open/close animation"
# kalango's shell surfaces now tell KWin what they are, so its own Scale effect leaves
# them alone: the old patched copy of the effect goes
rm -rf "$HOME/.local/share/kwin/effects/scale"

echo ":: shell"
# The top bar, launcher, tools and their launchers come from the kalango-shell package
# now: the old copies would hide it. A linked config (development) stays
rm -f "$HOME/.local/bin/kalango-keys" "$HOME/.local/bin/kalango-font" \
    "$HOME/.local/share/kalango/keys.qml" \
    "$HOME/.local/share/applications/kalango-launcher.desktop" \
    "$HOME/.local/share/applications/kalango-hints.desktop" \
    "$HOME/.local/share/applications/kalango-keys.desktop" \
    "$HOME/.config/autostart/kalango-shell.desktop"
[[ -L "$HOME/.config/quickshell/kalango" ]] || rm -rf "$HOME/.config/quickshell/kalango"

echo ":: plasma theme"
# It comes from the kalango-plasma-theme package now: the old copies would hide it
rm -rf "$HOME/.local/share/aurorae/themes/kalango" \
    "$HOME/.local/share/plasma/desktoptheme/kalango" \
    "$HOME/.local/share/plasma/look-and-feel/org.kalango.desktop" \
    "$HOME/.local/share/kwin/tabbox/kalango" \
    "$HOME/.local/share/color-schemes/kalango.colors" \
    "$HOME/.local/share/konsole/kalango.colorscheme" \
    "$HOME/.local/share/konsole/kalango.profile"

echo ":: app style"
# The Kvantum theme comes from the kalango-kvantum-theme package now: the old copy would
# hide it (apply.sh makes a personal one again if APP_OPACITY asks for other glass)
rm -rf "$HOME/.config/Kvantum/kalango"

echo ":: cursors"
# They come from the kalango-cursors package now: the old generated copy would hide it
rm -rf "$HOME/.icons/kalango-cursors"

echo ":: calendar"
"$REPO/scripts/install-calendar.sh"

echo ":: zen browser"
# It comes from the zen-browser package now. First the package's Zen gets your profile
# (it would make a new, empty one otherwise), then the old copy goes. If Zen is open,
# this waits for another run
if [[ -d "$HOME/.local/opt/zen" ]] && "$REPO/scripts/zen-keep-profile.sh"; then
    rm -rf "$HOME/.local/opt/zen" "$HOME/.local/share/applications/zen.desktop"
fi

"$REPO/apply.sh"
