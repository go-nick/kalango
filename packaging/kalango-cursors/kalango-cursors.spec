# kalango's cursor theme: KDE's Breeze cursors recolored to kalango's palette,
# by build-cursors.py. It's generated from the Breeze cursors installed in the
# build, so OBS rebuilds it whenever Tumbleweed updates them.

Name:           kalango-cursors
Version:        1.0
Release:        0
Summary:        Breeze cursors in the kalango palette
# Derived from Breeze's cursors
License:        GPL-2.0-or-later
URL:            https://github.com/go-nick/kalango
Source0:        build-cursors.py
BuildRequires:  breeze6-cursors
BuildRequires:  python3
BuildRequires:  rsvg-convert
BuildRequires:  xcursorgen
# Cursors the theme doesn't draw come from Breeze
Requires:       breeze6-cursors
BuildArch:      noarch

%description
The cursor theme of kalango, an openSUSE Tumbleweed desktop with KDE Plasma:
KDE's Breeze cursors with a neon green outline, and a dark spinner with blue
and green arcs. Scalable cursors for Plasma on Wayland, and classic Xcursor
files for XWayland apps.

%prep

%build
python3 %{SOURCE0} kalango-cursors

%install
install -d %{buildroot}%{_datadir}/icons
cp -a kalango-cursors %{buildroot}%{_datadir}/icons/

%files
%{_datadir}/icons/kalango-cursors
