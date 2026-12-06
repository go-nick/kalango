# kalango's shell: the Quickshell config for the top bar, the launcher and the
# notifications, and the tools around it (kalango-keys, kalango-font).
# The config goes to /etc/xdg/quickshell/kalango, where "qs -c kalango" finds it;
# a copy in ~/.config/quickshell/kalango takes precedence, to customize or develop.

Name:           kalango-shell
Version:        1.0
Release:        0
Summary:        Top bar, launcher and notifications of kalango
License:        Apache-2.0
URL:            https://github.com/go-nick/kalango
# The Quickshell config
Source0:        shell.qml
Source1:        Bar.qml
Source2:        Launcher.qml
Source3:        MenuModel.js
Source4:        Notifications.qml
Source5:        NotificationCard.qml
Source6:        NotificationList.qml
Source7:        NotificationPopups.qml
Source8:        KeyboardLayouts.qml
Source9:        Stats.qml
Source10:       Theme.qml
Source11:       GradientFrame.qml
Source12:       SpinningBorder.qml
# Tools
Source20:       kalango-keys
Source21:       keys.qml
Source22:       keys-favorites.json
Source23:       kalango-font
# Launchers, and the shell's start at login
Source30:       kalango-launcher.desktop
Source31:       kalango-hints.desktop
Source32:       kalango-keys.desktop
Source33:       kalango-shell-autostart.desktop
# rpmlint checks the launchers with desktop-file-validate, from this package
BuildRequires:  desktop-file-utils
Requires:       quickshell
# dbus-monitor: the top bar follows keyboard layout changes
Requires:       dbus-1-tools
# pw-play: notification sounds
Requires:       pipewire-tools
# kalango-keys: Python, and qml6 for its window
Requires:       python3
Requires:       qt6-declarative-tools
# kalango-keys and kalango-font pick with fzf in a terminal; less otherwise
Recommends:     fzf
BuildArch:      noarch

%description
The shell of kalango, an openSUSE Tumbleweed desktop with KDE Plasma: a
Quickshell top bar, an app launcher and the notification popups and history,
replacing Plasma's panel. With kalango-keys, a searchable list of every keyboard
shortcut, and kalango-font, to switch the desktop font live.

%prep

%build

%install
install -d %{buildroot}%{_sysconfdir}/xdg/quickshell/kalango
install -m 644 %{SOURCE0} %{SOURCE1} %{SOURCE2} %{SOURCE3} %{SOURCE4} %{SOURCE5} %{SOURCE6} \
    %{SOURCE7} %{SOURCE8} %{SOURCE9} %{SOURCE10} %{SOURCE11} %{SOURCE12} \
    %{buildroot}%{_sysconfdir}/xdg/quickshell/kalango/
install -Dm 755 %{SOURCE20} %{buildroot}%{_bindir}/kalango-keys
install -Dm 755 %{SOURCE23} %{buildroot}%{_bindir}/kalango-font
# openSUSE wants the interpreter's real path, not env
sed -i '1s|^#!/usr/bin/env python3|#!/usr/bin/python3|' %{buildroot}%{_bindir}/kalango-keys
sed -i '1s|^#!/usr/bin/env bash|#!/usr/bin/bash|' %{buildroot}%{_bindir}/kalango-font
install -Dm 644 %{SOURCE21} %{buildroot}%{_datadir}/kalango/keys.qml
install -Dm 644 %{SOURCE22} %{buildroot}%{_datadir}/kalango/keys-favorites.json
install -d %{buildroot}%{_datadir}/applications
install -m 644 %{SOURCE30} %{SOURCE31} %{SOURCE32} %{buildroot}%{_datadir}/applications/
install -Dm 644 %{SOURCE33} %{buildroot}%{_sysconfdir}/xdg/autostart/kalango-shell.desktop

%files
# Config, so updates replace it, and keep an edited copy as .rpmsave
%dir %{_sysconfdir}/xdg/quickshell
%dir %{_sysconfdir}/xdg/quickshell/kalango
%config %{_sysconfdir}/xdg/quickshell/kalango/*
%config %{_sysconfdir}/xdg/autostart/kalango-shell.desktop
%{_bindir}/kalango-keys
%{_bindir}/kalango-font
%{_datadir}/kalango
%{_datadir}/applications/kalango-launcher.desktop
%{_datadir}/applications/kalango-hints.desktop
%{_datadir}/applications/kalango-keys.desktop
