# kalango's app style: a Kvantum theme with translucent black glass and neon
# selection, derived from Kvantum's default theme. It ships kalango's 50% glass;
# apply.sh's APP_OPACITY can make a personal copy with another value.

Name:           kalango-kvantum-theme
Version:        1.0
Release:        0
Summary:        Kvantum theme of kalango: black glass and neon
# Derived from Kvantum's default theme
License:        GPL-3.0-or-later
URL:            https://github.com/go-nick/kalango
Source0:        kalango.kvconfig
Source1:        kalango.svg
Source2:        COPYING
Requires:       kvantum-qt6
BuildArch:      noarch

%description
The app style of kalango, an openSUSE Tumbleweed desktop with KDE Plasma: a
Kvantum theme for every Qt app, with translucent black glass backgrounds, neon
selection and gradient scrollbars.

%prep
cp %{SOURCE2} .

%build

%install
install -d %{buildroot}%{_datadir}/Kvantum/kalango
install -m 644 %{SOURCE0} %{SOURCE1} %{buildroot}%{_datadir}/Kvantum/kalango/

%files
%license COPYING
# Kvantum's own themes own this folder too; folders may have several owners
%dir %{_datadir}/Kvantum
%{_datadir}/Kvantum/kalango
