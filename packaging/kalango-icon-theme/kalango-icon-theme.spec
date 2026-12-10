# kalango's icon theme: Papirus-Dark with kalango's folders and trash, and its
# single-color interface icons in neon, by build-icons.py. It's generated from the
# Papirus installed in the build, so OBS rebuilds it whenever Papirus changes, and
# new icons get kalango's style by themselves. Everything else falls through to
# Papirus-Dark.

Name:           kalango-icon-theme
Version:        1.0
Release:        0
Summary:        Papirus-Dark with kalango's folders and neon interface icons
# Derived from Papirus
License:        GPL-3.0-only
URL:            https://github.com/go-nick/kalango
Source0:        build-icons.py
BuildRequires:  fdupes
BuildRequires:  papirus-icon-theme
BuildRequires:  python3
# The icons kalango doesn't redraw come from Papirus-Dark, at least as new as the
# one the theme was built from
%requires_ge    papirus-icon-theme
BuildArch:      noarch

%description
The icon theme of kalango, an openSUSE Tumbleweed desktop with KDE Plasma:
Papirus-Dark, with folders and trash drawn as black glass with a glowing neon
outline, and Papirus's single-color interface icons in neon.

%prep

%build
python3 %{SOURCE0} kalango

%install
install -d %{buildroot}%{_datadir}/icons
cp -a kalango %{buildroot}%{_datadir}/icons/
%fdupes -s %{buildroot}%{_datadir}/icons/kalango

%files
# The icon cache is made at install, by the trigger of the icon tools, as for Papirus
%{_datadir}/icons/kalango
