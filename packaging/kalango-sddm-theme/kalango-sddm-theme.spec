# kalango's login screen: an SDDM theme with a card and the spinning window border,
# over kalango's wallpapers. Installing it makes it the login screen; removing it
# brings back openSUSE's.

Name:           kalango-sddm-theme
Version:        1.0
Release:        0
Summary:        The kalango login screen
License:        Apache-2.0
URL:            https://github.com/go-nick/kalango
Source0:        Main.qml
Source1:        SpinningBorder.qml
Source2:        theme.conf
Source3:        metadata.desktop
Source4:        10-kalango.conf
# What the login screen shows: wallpapers, cursor and font are packages too
Requires:       jetbrains-mono-fonts
Requires:       kalango-cursors
Requires:       kalango-wallpapers
# The Qt 6 greeter, and the QML modules the theme imports
Requires:       qt6-declarative-imports
Requires:       sddm-greeter-qt6
BuildArch:      noarch

%description
The login screen of kalango, an openSUSE Tumbleweed desktop with KDE Plasma: a
card with the spinning neon window border, over kalango's wallpapers, with
kalango's cursor and JetBrains Mono. Installing it makes it SDDM's theme;
removing it brings back openSUSE's.

%prep

%build

%install
install -d %{buildroot}%{_datadir}/sddm/themes/kalango
install -m 644 %{SOURCE0} %{SOURCE1} %{SOURCE2} %{SOURCE3} %{buildroot}%{_datadir}/sddm/themes/kalango/
# The theme, the cursor, and no on-screen keyboard: SDDM opens one over the card
# by default
install -Dm 644 %{SOURCE4} %{buildroot}%{_sysconfdir}/sddm.conf.d/10-kalango.conf

%files
# SDDM owns these folders too; folders may have several owners
%dir %{_datadir}/sddm
%dir %{_datadir}/sddm/themes
%dir %{_sysconfdir}/sddm.conf.d
%{_datadir}/sddm/themes/kalango
%config(noreplace) %{_sysconfdir}/sddm.conf.d/10-kalango.conf
