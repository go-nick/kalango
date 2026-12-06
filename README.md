# kalango

A beginner-friendly, Omarchy-inspired rice for **openSUSE Tumbleweed + KDE Plasma 6**.
Tiling with gaps and no title bars, a spinning blue→green border on the focused window,
and searchable shortcuts — while the mouse keeps working for everything.

## Palette

| Name | Hex | Role |
|---|---|---|
| Void | `#0A0F14` | background |
| Neon green | `#3DFF9A` | primary (60%) |
| Electric blue | `#2E6BFF` | secondary (30%) |
| Solar yellow | `#FFD23F` | accent (10%) |
| Pine | `#0C322C` | panels |
| Brazil blue | `#002776` | deep panels |
| SUSE green | `#30BA78` | soft green |
| Text | `#E6F1EC` | body text |

Gradient: `#2E6BFF → #3DFF9A`, left to right.

## What's in it

| Piece | What it does |
|---|---|
| **kalango color scheme** | Flat dark KDE colors from the palette |
| **Fonts + `kalango-font`** | JetBrains Mono as the OS font, with `->` ligatures; Fira Code, IBM Plex Mono, Iosevka, Meslo, Hack and Cascadia Code to switch to live. All openSUSE packages; icons from the Nerd Font symbols |
| **Krohnkite** (patched) | Auto-tiling, 10px gaps, borderless tiles; Meta+H/J/K/L focus also crosses monitors |
| **KDE-Rounded-Corners** (patched) | 2px gradient border that slowly rotates on the active window |
| **kalango Konsole** | Translucent, blurred terminal with palette ANSI colors |
| **Kalango Keys** (`Meta+/`) | Popup that searches every shortcut, with favorites pinned on top |
| **kalango launcher** (`Meta+Space`, tap `Meta`) | Omarchy-style menu of openSUSE/KDE tools; a tap of Meta shows the main shortcuts |
| **Notifications** | kalango's own notification server: popups under the bell, and a list with every unread notification, its app, date and time. History survives logout, sounds and Do not disturb are buttons in the list |
| **Top bar** | Slim bar on every monitor. Left: notification bell with unread count, date and time. Middle: CPU, RAM, network, battery. Right: keyboard layout menu, audio, Wi-Fi, Bluetooth. Replaces the Plasma panel |
| **Icons and cursor** | Papirus-Dark with kalango's own neon folders and interface icons; Breeze cursor with a neon outline |
| **Wallpapers** | 24 original drawings (calango, scales, trails, cerrado), crossfading every 10 minutes on every monitor |
| **Login and lock screen** | kalango SDDM theme with a card and the window border (see [docs/login-screen.md](docs/login-screen.md)); the lock screen crossfades the wallpapers |
| **App style** | Kvantum theme: glass backgrounds, neon selection, gradient scrollbars. 50% glass; `APP_OPACITY` in `apply.sh` sets another |
| **kalango in System Settings** | Global Theme, Colors, Plasma Style and Window Decorations all under the kalango name |
| **KRunner** (`Alt+Space`) | Search apps, files, settings, math |

See [docs/shortcuts.md](docs/shortcuts.md) for the cheat sheet, and
[docs/software.md](docs/software.md) for everything kalango installs.

## Install

```bash
git clone https://github.com/go-nick/kalango.git
cd kalango
./install.sh      # asks for sudo for packages and the border effect
```

Then log out and back in once.

Re-apply only the KDE settings (no downloads, no sudo): `./apply.sh`

## Layout

```
home/        files copied into $HOME (@HOME@ is replaced with your home path)
apply.sh     puts kalango's settings (kalango-settings) in your config, then reloads live:
             shortcuts, default browser, APP_OPACITY
install.sh   kalango repo → the kalango package → files → apply.sh
packaging/   kalango's packages, built on OBS; packaging/kalango installs them all
scripts/     one installer per third-party piece
patches/     kalango's changes to Krohnkite
```

## After a Plasma update

The border effect is compiled against your exact KWin version. It comes from kalango's OBS
repo, which rebuilds it whenever KWin changes, so `zypper dup` updates both together; the new
borders show after you log out and back in. If `zypper dup` offers to remove
`kde-rounded-corners`, the rebuild for a brand-new KWin isn't published yet: cancel and update
a bit later.

`scripts/kwin-scale-fade-only.sh` keeps a patched copy of KWin's Scale animation so the
launcher fades instead of zooming. Re-run it after a Plasma update so the copy tracks upstream;
it stops with an error if upstream changed too much to patch.

## Upstream projects

- [Krohnkite](https://github.com/anametologin/krohnkite) 0.9.9.2
- [KDE-Rounded-Corners](https://github.com/matinlotfali/KDE-Rounded-Corners) v0.11.0
