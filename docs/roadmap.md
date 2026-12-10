# Roadmap

From one packaged laptop to a kalango anyone can install. In order; each step builds on
the one before. Nothing here is started until it's its turn.

## Where things stand (December 2026)

Everything kalango needs is an RPM on OBS
([`home:go-nick:kalango`](https://build.opensuse.org/project/show/home:go-nick:kalango)),
and the `kalango` package installs it all: settings, themes, shell, icons, cursors,
wallpapers, login screen, Quickshell, KDE-Rounded-Corners, Wave and Zen. Krohnkite and
the fonts come from openSUSE. Only Flight Deck is still installed by script.

kalango-tui ([go-nick/kalango-tui](https://github.com/go-nick/kalango-tui)) installs,
updates and dry-runs through zypper, and lets an AI agent watch or drive it over MCP,
with the person typing every password.

All of it has only ever run on one machine, the dev laptop.

## 1. Logout test

The first logout since kalango's settings became system defaults. It checks:

- Krohnkite from openSUSE (kalango#65): tiling, gaps, Meta+H/J/K/L across both monitors
- The packaged login screen, and the lock screen's slideshow
- The first session with `/etc/xdg/kalango` loaded before openSUSE's defaults
- Shortcuts finding the packaged launcher entries; then the temporary links in
  `~/.local/share/applications` go

## 2. Automated update and build pipeline

Keep what's packaged current without hand work.

- Version bumps from upstream releases (kalango#36): Zen releases about weekly and its own
  updater is off, so it falls behind without this; Wave, Quickshell, KDE-Rounded-Corners too
- The pipeline itself (kalango#55): bump, build on OBS, rpmlint at 0 errors
- Robust updates (kalango#6): catch breakage when Tumbleweed moves KWin or Qt
- kalango-tui on OBS, with its releases going straight to OBS (planned for after the logout)

## 3. Automated clean-install test

On top of the pipeline: a fresh Tumbleweed KDE in a VM, `install.sh`, then checks
(kalango#18). Every build gets tested the way a new user meets kalango.

Known gaps it has to cover:

- Shortcuts for a user created after install: `apply.sh` sets them live today (kalango#52)
- The notification server for new users, through `/etc/skel` (kalango#45)
- The default browser as a default, not only through `apply.sh`
- Nothing built or downloaded on the machine itself

## 4. The rest of the apps

- Bitwarden (kalango#63): openSUSE dropped it; decide how kalango ships it
- A calendar: Flight Deck is likely to go (kalango#40, kalango#30)
- The apps used on the personal machine, Syncthing among them

## 5. Recipes

A recipe system for kalango's software, likely its own tool, with a way for kalango-tui
to read and act on recipes (kalango-tui#5, kalango-tui#14).

## 6. Backup before the move (personal, not kalango work)

Syncthing, installed in step 4, keeps a backup of the work on the dev laptop before
kalango goes onto the personal machine. If anything goes wrong there, work goes on here.

## 7. The ISO

A kalango image anyone can install. Pieces nobody has started:

- The image build: KIWI on OBS, from Tumbleweed, KDE, kalango's repository and package
- An installer: openSUSE's Agama, or a live ISO with one
- Everything `apply.sh` still does live becomes a default, so the system is kalango from
  its first boot
- Branding: the system's name, boot menu and splash, kalango's repository key trusted
- Relies on steps 2 and 3, so what the ISO ships keeps updating and keeps being tested
