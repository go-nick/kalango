# kalango's settings: the KDE defaults that make Plasma look and behave like kalango.
# KDE reads its defaults from XDG_CONFIG_DIRS, under each user's own config. openSUSE's
# are in /etc/xdg (plasma6-branding-openSUSE); kalango's go to /etc/xdg/kalango, which
# profile.d puts first. So new users start as kalango, openSUSE's other defaults stay,
# and anyone can still change anything. kalango-apply writes the same settings into an
# existing user's config.

Name:           kalango-settings
Version:        1.0
Release:        0
Summary:        KDE defaults that make Plasma kalango
License:        Apache-2.0
URL:            https://github.com/go-nick/kalango
# KDE configs, installed to /etc/xdg/kalango
Source0:        kdeglobals
Source1:        kwinrc
Source2:        kcminputrc
Source3:        plasmarc
Source4:        kscreenlockerrc
Source5:        konsolerc
Source6:        kwinrulesrc
# For new users' home folders: Kvantum doesn't read /etc/xdg, and only a user's
# D-Bus service file beats Plasma's notification server
Source10:       kvantum.kvconfig
Source11:       org.freedesktop.Notifications.service
# JetBrains Mono as the OS font, icons and braille after it
Source20:       60-kalango-fonts.conf
Source30:       kalango-apply
Source31:       build-kdeglobals.py
# Puts /etc/xdg/kalango first in XDG_CONFIG_DIRS
Source40:       kalango.sh
Source41:       kalango.csh
# kdeglobals gets the color scheme's colors at build time
BuildRequires:  kalango-plasma-theme
BuildRequires:  python3
# What the settings name. openSUSE wants theme packages required with a version
Requires:       saja-cascadia-code-fonts
Requires:       jetbrains-mono-fonts
Requires:       kalango-cursors
Requires:       kalango-icon-theme >= 1.0
Requires:       kalango-kvantum-theme >= 1.0
Requires:       kalango-plasma-theme >= 1.0
Requires:       kalango-shell
Requires:       kalango-wallpapers
Requires:       kde-rounded-corners
Requires:       krohnkite
Requires:       nerdfonts-symbolsonly-fonts
# kalango-apply
Requires:       kf6-kconfig
Requires:       python3
BuildArch:      noarch

%description
The settings of kalango, an openSUSE Tumbleweed desktop with KDE Plasma: the theme,
icons, cursor, fonts and colors, tiling with Krohnkite, the window borders, blur,
the lock screen, Konsole and window rules, as defaults for every user, read before
openSUSE's.
New users start as kalango; everyone can still change anything. kalango-apply
writes the same settings into an existing user's config.

%prep

%build
python3 %{SOURCE31} %{SOURCE0} %{_datadir}/color-schemes/kalango.colors kdeglobals

%install
install -Dm 644 kdeglobals %{buildroot}%{_sysconfdir}/xdg/kalango/kdeglobals
install -m 644 %{SOURCE1} %{SOURCE2} %{SOURCE3} %{SOURCE4} %{SOURCE5} %{SOURCE6} %{buildroot}%{_sysconfdir}/xdg/kalango/
install -Dm 644 %{SOURCE40} %{buildroot}%{_sysconfdir}/profile.d/kalango.sh
install -Dm 644 %{SOURCE41} %{buildroot}%{_sysconfdir}/profile.d/kalango.csh
install -Dm 644 %{SOURCE10} %{buildroot}%{_sysconfdir}/skel/.config/Kvantum/kvantum.kvconfig
install -Dm 644 %{SOURCE11} %{buildroot}%{_sysconfdir}/skel/.local/share/dbus-1/services/org.freedesktop.Notifications.service
install -Dm 644 %{SOURCE20} %{buildroot}%{_datadir}/fontconfig/conf.avail/60-kalango-fonts.conf
install -d %{buildroot}%{_sysconfdir}/fonts/conf.d
ln -s ../../..%{_datadir}/fontconfig/conf.avail/60-kalango-fonts.conf %{buildroot}%{_sysconfdir}/fonts/conf.d/60-kalango-fonts.conf
install -Dm 755 %{SOURCE30} %{buildroot}%{_bindir}/kalango-apply
# openSUSE wants the interpreter's real path, not env
sed -i '1s|^#!/usr/bin/env python3|#!/usr/bin/python3|' %{buildroot}%{_bindir}/kalango-apply

%files
%dir %{_sysconfdir}/xdg/kalango
%config %{_sysconfdir}/xdg/kalango/*
%config %{_sysconfdir}/profile.d/kalango.sh
%config %{_sysconfdir}/profile.d/kalango.csh
%config(noreplace) %{_sysconfdir}/skel/.config/Kvantum/kvantum.kvconfig
%config(noreplace) %{_sysconfdir}/skel/.local/share/dbus-1/services/org.freedesktop.Notifications.service
# fontconfig and the skel folders are other packages' too; folders may have several owners
%dir %{_sysconfdir}/skel/.config
%dir %{_sysconfdir}/skel/.config/Kvantum
%dir %{_sysconfdir}/skel/.local
%dir %{_sysconfdir}/skel/.local/share
%dir %{_sysconfdir}/skel/.local/share/dbus-1
%dir %{_sysconfdir}/skel/.local/share/dbus-1/services
%dir %{_sysconfdir}/fonts
%dir %{_sysconfdir}/fonts/conf.d
%dir %{_datadir}/fontconfig
%dir %{_datadir}/fontconfig/conf.avail
%{_datadir}/fontconfig/conf.avail/60-kalango-fonts.conf
%config %{_sysconfdir}/fonts/conf.d/60-kalango-fonts.conf
%{_bindir}/kalango-apply
