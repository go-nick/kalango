#!/usr/bin/env bash
# kalango — put kalango's KDE settings in your own config, then reload what can reload live.
# The settings are the kalango-settings package's (/etc/xdg/kalango): the defaults every
# new user starts with. kalango-apply writes them over yours; every other KDE setting
# stays yours. What's left here can't be a default: live reloads, shortcuts (through
# kglobalaccel), the default browser, and the APP_OPACITY knob.
set -euo pipefail

kw() { kwriteconfig6 --file "$1" --group "$2" --key "$3" "$4"; }

echo ":: settings"
kalango-apply >/dev/null

echo ":: look"
plasma-apply-desktoptheme kalango >/dev/null
plasma-apply-colorscheme kalango >/dev/null
/usr/libexec/plasma-changeicons kalango >/dev/null 2>&1
plasma-apply-cursortheme kalango-cursors >/dev/null

echo ":: app style"
# Kvantum replaces Breeze as the style of every Qt app. Back to Breeze:
# kwriteconfig6 --file kdeglobals --group KDE --key widgetStyle Breeze
# Glass: how solid app backgrounds are, in one place for every app (Kvantum and Konsole).
# The theme packages ship 50; another value makes personal copies of the two themes,
# which take precedence over the packages'
APP_OPACITY=50
if [[ $APP_OPACITY != 50 ]]; then
    mkdir -p "$HOME/.config/Kvantum/kalango"
    cp /usr/share/Kvantum/kalango/* "$HOME/.config/Kvantum/kalango/"
    sed -i "s/^reduce_window_opacity=.*/reduce_window_opacity=$((100 - APP_OPACITY))/" "$HOME/.config/Kvantum/kalango/kalango.kvconfig"
    install -Dm 644 /usr/share/konsole/kalango.colorscheme "$HOME/.local/share/konsole/kalango.colorscheme"
    kw "$HOME/.local/share/konsole/kalango.colorscheme" General Opacity "$(awk "BEGIN { print $APP_OPACITY / 100 }")"
else
    rm -rf "$HOME/.config/Kvantum/kalango" "$HOME/.local/share/konsole/kalango.colorscheme"
fi
dbus-send --session --type=signal /KGlobalSettings org.kde.KGlobalSettings.notifyChange int32:2 int32:0

echo ":: fonts"
# Applies the font live; it's already in the settings
kalango-font "JetBrains Mono" 10 >/dev/null

echo ":: open/close animation"
# Scale zooms new windows; kalango shell surfaces should only fade (see script)
"$(dirname "$0")/scripts/kwin-scale-fade-only.sh"

echo ":: desktop"
# New users get this from the Global Theme's layout; a running desktop needs it live.
# The kalango top bar (Quickshell) replaces Plasma's panels: bring one back any time,
# right-click the desktop > Add Panel. The slideshow crossfades kalango's wallpapers
# on every monitor (the kalango-wallpapers package; new ones join by themselves).
qdbus6 org.kde.plasmashell /PlasmaShell org.kde.PlasmaShell.evaluateScript \
    "panels().forEach(p => p.remove());
     $(cat /usr/share/plasma/look-and-feel/org.kalango.desktop/contents/layouts/org.kde.plasma.desktop-layout.js)" >/dev/null

echo ":: notifications"
# The kalango shell is the notification server. Its D-Bus auto-start file
# (~/.local/share/dbus-1/services) overrides Plasma's; reload so it counts now.
busctl --user call org.freedesktop.DBus /org/freedesktop/DBus org.freedesktop.DBus ReloadConfig

echo ":: shortcuts"
# Set live through kglobalaccel (no logout). The helper refuses keys another
# action owns, so free keys before binding them.
ks() { "$(dirname "$0")/scripts/kde-shortcut.py" "$@"; }
ks kwin "Show Desktop"                                     # frees Meta+D for Krohnkite
ks kwin "Edit Tiles"                                       # frees Meta+T for Krohnkite
ks plasmashell "manage activities"                         # frees Meta+Q
ks org.kde.krunner.desktop _launch Alt+Space Alt+F2 Search # frees Meta+Space
ks kalango-launcher.desktop _launch Meta+Space
ks plasmashell "activate application launcher" Alt+F1     # frees lone Meta; Kickoff keeps Alt+F1
ks kalango-hints.desktop _launch Meta                      # lone Meta tap: hint mode
ks org.kde.plasma-systemmonitor.desktop _launch Ctrl+Escape # frees Meta+Escape
ks ksmserver "Lock Session" Screensaver Meta+Escape        # frees Meta+L for Krohnkite
ks kwin "Window Close" Alt+F4 Meta+Q
ks kwin "Window Fullscreen" F11
ks kwin KrohnkiteFocusNext                                 # frees Meta+. (Meta+H/J/K/L navigate)
ks kwin KrohnkiteFocusPrev                                 # frees Meta+,
ks org.kde.plasma.emojier.desktop _launch Meta+. Meta+Ctrl+Alt+Shift+Space
ks systemsettings.desktop _launch Meta+,
ks kalango-keys.desktop _launch Meta+/

echo ":: default browser"
xdg-settings set default-web-browser zen.desktop
for mime in text/html application/xhtml+xml x-scheme-handler/http x-scheme-handler/https; do
    xdg-mime default zen.desktop "$mime"
done

echo ":: reload"
qdbus6 org.kde.KWin /KWin reconfigure >/dev/null 2>&1 || true
# Effects only re-read their settings when reconfigured individually
for fx in kwin4_effect_shapecorners blur; do
    qdbus6 org.kde.KWin /Effects org.kde.kwin.Effects.reconfigureEffect "$fx" >/dev/null 2>&1 || true
done
echo "done. Log out and back in once so KWin reloads scripts, effects and shortcuts."
