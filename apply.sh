#!/usr/bin/env bash
# kalango — write the KDE settings kalango owns, then reload what can reload live.
# Only touches specific keys; everything else in the KDE configs stays yours.
set -euo pipefail

kw() { kwriteconfig6 --file "$1" --group "$2" --key "$3" "$4"; }

echo ":: global theme"
# Registers kalango in System Settings > Global Theme and as the current theme
kw kdeglobals KDE LookAndFeelPackage org.kalango.desktop
plasma-apply-desktoptheme kalango >/dev/null
kw kwinrc org.kde.kdecoration2 library org.kde.kwin.aurorae
kw kwinrc org.kde.kdecoration2 theme __aurorae__svg__kalango
# Alt+Tab: kalango's switcher (the kalango-plasma-theme package), a vertical carousel
kw kwinrc TabBox LayoutName kalango

echo ":: colors"
plasma-apply-colorscheme kalango >/dev/null

echo ":: icons"
# The kalango-icon-theme package (Papirus-Dark + kalango folders); applies live
/usr/libexec/plasma-changeicons kalango >/dev/null 2>&1

echo ":: cursor"
# The kalango-cursors package; applies live
plasma-apply-cursortheme kalango-cursors >/dev/null

echo ":: app style"
# Kvantum replaces Breeze as the style of every Qt app. Back to Breeze:
# kwriteconfig6 --file kdeglobals --group KDE --key widgetStyle Breeze
# Glass: how solid app backgrounds are, in one place for every app (Kvantum and Konsole).
# The theme packages ship 50; another value makes personal copies of the two themes,
# which take precedence over the packages'
APP_OPACITY=50
kw kdeglobals KDE widgetStyle kvantum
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
"$HOME/.local/bin/kalango-font" "JetBrains Mono" 10 >/dev/null
kw kdeglobals General XftAntialias true
kw kdeglobals General XftHintStyle hintslight
kw kdeglobals General XftSubPixel rgb

echo ":: tiling (Krohnkite)"
kw kwinrc Plugins krohnkiteEnabled true
for k in screenGapLeft screenGapRight screenGapTop screenGapBottom screenGapBetween; do
    kw kwinrc Script-krohnkite "$k" 10
done
kw kwinrc Script-krohnkite noTileBorder true
kw kwinrc Script-krohnkite floatingTitle "Kalango Keys"
# Monocle fills the tiling area (gaps, bar, border stay); F11 is the real fullscreen
kw kwinrc Script-krohnkite monocleMaximize false
# KWin's own edge snapping fights the tiler
kw kwinrc Windows ElectricBorderMaximize false
kw kwinrc Windows ElectricBorderTiling false

echo ":: borders (KDE-Rounded-Corners)"
kw kwinrc Plugins kwin4_effect_shapecornersEnabled true
rc() { kw kwinrc Round-Corners "$1" "$2"; }
rc Size 6;                    rc InactiveCornerRadius 6;   rc UseSquircleShape false
rc OutlineThickness 2;        rc OutlineIsGradient true;   rc ActiveOutlineUseCustom true
rc OutlineColor 46,107,255;   rc OutlineColor2 61,255,154; rc OutlineGradientAngle 0
rc OutlineSpinSeconds 8       # kalango patch: seconds per rotation, 0 = static
rc InactiveOutlineThickness 2; rc InactiveOutlineIsGradient false
rc InactiveOutlineColor 12,50,44; rc InactiveOutlineUseCustom true
rc SecondOutlineThickness 0;  rc InactiveSecondOutlineThickness 0
rc ShadowSize 30;             rc InactiveShadowSize 15
rc DisableRoundTile false;    rc DisableOutlineTile false
rc DisableRoundMaximize true; rc DisableOutlineMaximize true
# kalango shell surfaces (launcher, ...) draw their own frames. Matches "<name> <class>":
# the calendar app is "quickshell kalango-calendar", so it keeps its borders
rc Exclusions "quickshell quickshell"

echo ":: open/close animation"
# Scale zooms new windows; kalango shell surfaces should only fade (see script)
"$(dirname "$0")/scripts/kwin-scale-fade-only.sh"

echo ":: blur"
kw kwinrc Plugins blurEnabled true
kw kwinrc Effect-blur BlurStrength 4
kw kwinrc Effect-blur NoiseStrength 2

echo ":: top bar"
# The kalango top bar (Quickshell) replaces Plasma's panels. Bring one back
# any time: right-click the desktop > Add Panel.
qdbus6 org.kde.plasmashell /PlasmaShell org.kde.PlasmaShell.evaluateScript \
    'panels().forEach(p => p.remove())' >/dev/null

echo ":: notifications"
# The kalango shell is the notification server. Its D-Bus auto-start file
# (~/.local/share/dbus-1/services) overrides Plasma's; reload so it counts now.
busctl --user call org.freedesktop.DBus /org/freedesktop/DBus org.freedesktop.DBus ReloadConfig

echo ":: wallpapers"
# Plasma's slideshow crossfades between the kalango wallpapers on every monitor
# (the kalango-wallpapers package; new ones join by themselves). FillMode 2 = crop
# to fill, so the portrait monitor gets the centre of each drawing.
WALLS=/usr/share/wallpapers/kalango
qdbus6 org.kde.plasmashell /PlasmaShell org.kde.PlasmaShell.evaluateScript "
    desktops().forEach(d => {
        d.wallpaperPlugin = 'org.kde.slideshow';
        d.currentConfigGroup = ['Wallpaper', 'org.kde.slideshow', 'General'];
        d.writeConfig('SlidePaths', ['$WALLS/']);
        d.writeConfig('SlideInterval', 600);   // seconds
        d.writeConfig('FillMode', 2);
        d.reloadConfig();
    })" >/dev/null

echo ":: lock screen"
# Settings only: KDE's lock screen itself stays stock so updates can't break unlocking.
# Colors and font already follow the desktop.
lk() { kwriteconfig6 --file kscreenlockerrc --group Greeter "$@"; }
lk --key WallpaperPlugin org.kde.slideshow
for kv in "SlidePaths $WALLS/" "SlideInterval 600" "FillMode 2"; do
    lk --group Wallpaper --group org.kde.slideshow --group General --key ${kv% *} "${kv#* }"
done

echo ":: konsole"
kw konsolerc "Desktop Entry" DefaultProfile kalango.profile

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

echo ":: window rules"
R=kwinrulesrc id=kalango-keys-popup
kw $R $id Description "Kalango Keys popup"
kw $R $id title "Kalango Keys";              kw $R $id titlematch 1
kw $R $id wmclass org.qt-project.qml6;  kw $R $id wmclassmatch 1
kw $R $id size 1100,650;                kw $R $id sizerule 3
kw $R $id placement 5;                  kw $R $id placementrule 3
kw $R $id above true;                   kw $R $id aboverule 3
kw $R $id skiptaskbar true;             kw $R $id skiptaskbarrule 3
kw $R $id decorationpolicy none;        kw $R $id decorationpolicyrule 3
rules=$(kreadconfig6 --file $R --group General --key rules)
case ",$rules," in
    *",$id,"*) ;;
    *) rules="${rules:+$rules,}$id"
       kw $R General count "$(( $(kreadconfig6 --file $R --group General --key count --default 0) + 1 ))" ;;
esac
kw $R General rules "$rules"

# Wave runs under XWayland (see kalango-wave), where it isn't given focus and picks its
# own position. Focus comes from this rule, the monitor from the kalango-wave-placement script.
kw kwinrc Plugins kalango-wave-placementEnabled true
id=kalango-wave
kw $R $id Description "Wave Terminal"
kw $R $id wmclass wave;                 kw $R $id wmclassmatch 1
kw $R $id fsplevel 0;                   kw $R $id fsplevelrule 2
rules=$(kreadconfig6 --file $R --group General --key rules)
case ",$rules," in
    *",$id,"*) ;;
    *) rules="${rules:+$rules,}$id"
       kw $R General count "$(( $(kreadconfig6 --file $R --group General --key count --default 0) + 1 ))" ;;
esac
kw $R General rules "$rules"

echo ":: reload"
qdbus6 org.kde.KWin /KWin reconfigure >/dev/null 2>&1 || true
# Effects only re-read their settings when reconfigured individually
for fx in kwin4_effect_shapecorners blur; do
    qdbus6 org.kde.KWin /Effects org.kde.kwin.Effects.reconfigureEffect "$fx" >/dev/null 2>&1 || true
done
echo "done. Log out and back in once so KWin reloads scripts, effects and shortcuts."
