# kalango: the one package that installs everything kalango is. It ships no files of
# its own besides a README: it requires kalango's packages and the openSUSE ones
# kalango uses.

Name:           kalango
Version:        1.0
Release:        0
Summary:        openSUSE Tumbleweed with KDE Plasma, the kalango way
License:        Apache-2.0
URL:            https://github.com/go-nick/kalango
Source0:        README.md
# kalango's packages. kalango-settings brings the themes, shell, wallpapers,
# cursors, borders, Krohnkite and fonts it names; they're listed here too, to read
# kalango's whole contents in one place
Requires:       kalango-cursors
Requires:       kalango-icon-theme >= 1.0
Requires:       kalango-kvantum-theme >= 1.0
Requires:       kalango-plasma-theme >= 1.0
Requires:       kalango-sddm-theme >= 1.0
Requires:       kalango-settings
Requires:       kalango-shell
Requires:       kalango-wallpapers
Requires:       kde-rounded-corners
Requires:       krohnkite
Requires:       quickshell
# The terminal and the browser
Requires:       waveterm
Requires:       zen-browser
# More monospace fonts to switch to with kalango-font, besides JetBrains Mono and Cascadia
Requires:       fira-code-fonts
Requires:       hack-fonts
Requires:       ibm-plex-mono-fonts
Requires:       iosevka-fonts
Requires:       meslo-lg-fonts
# To tweak the app style
Requires:       kvantum-manager
# Developer tools in the version each project asks for (Go, Node, ...)
Requires:       mise
# xdg-settings, xdg-mime: apply.sh sets the default browser
Requires:       xdg-utils
# The calendar (Flight Deck) keeps its sign-in tokens in the keyring
Requires:       secret-tool
BuildArch:      noarch

%description
openSUSE Tumbleweed with KDE Plasma, the kalango way: black glass and neon, a
Quickshell top bar and launcher, tiling with Krohnkite, and kalango's own window
borders, icons, cursor, wallpapers and login screen. This package installs all of
it.

%prep
cp %{SOURCE0} .

%build

%install

%files
%doc README.md
