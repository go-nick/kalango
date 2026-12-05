# KDE-Rounded-Corners: a KWin effect that rounds window corners and draws the
# outline around every window; kalango's patch makes the gradient outline spin.
#
# KWin only loads effects built for its exact version, so this package requires
# the KWin it was built against. OBS rebuilds it whenever Tumbleweed updates KWin,
# and zypper never pairs a new KWin with an old build.

Name:           kde-rounded-corners
Version:        0.11.0
Release:        0
Summary:        KWin effect for rounded window corners and outlines
License:        GPL-3.0-only
URL:            https://github.com/matinlotfali/KDE-Rounded-Corners
#!RemoteAsset:  sha256:73833c9835262ad212075539edad771af75adc5be62ef027e55e09da2b97f0cb
Source0:        https://github.com/matinlotfali/KDE-Rounded-Corners/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
# kalango: the gradient outline spins on the active window
Patch0:         kde-rounded-corners-spin-gradient.patch
BuildRequires:  cmake
BuildRequires:  extra-cmake-modules
BuildRequires:  gcc-c++
BuildRequires:  kf6-kcmutils-devel
BuildRequires:  kf6-kconfigwidgets-devel
BuildRequires:  kf6-ki18n-devel
BuildRequires:  kf6-kwindowsystem-devel
BuildRequires:  kwin6
BuildRequires:  kwin6-devel
BuildRequires:  libepoxy-devel
BuildRequires:  libxcb-devel
BuildRequires:  qt6-core-private-devel
BuildRequires:  qt6-quick-devel
%requires_eq    kwin6

%description
A KWin effect that rounds the corners of windows and draws an outline around
them. Built with kalango's patch, which makes the gradient outline spin on the
active window.

%lang_package

%prep
%autosetup -p1 -n KDE-Rounded-Corners-%{version}

%build
%cmake
%cmake_build

%install
%cmake_install
%find_lang kcmcorners %{name}.lang

%files
%license LICENSE
%doc README.md
# No package owns these two folders; folders may have several owners
%dir %{_libdir}/qt6/plugins/kwin/effects/plugins
%dir %{_datadir}/kwin/shaders
%{_libdir}/qt6/plugins/kwin/effects/plugins/kwin4_effect_shapecorners.so
%{_libdir}/qt6/plugins/kwin/effects/configs/kwin_shapecorners_config.so
%{_datadir}/kwin/shaders/shapecorners.frag
%{_datadir}/kwin/shaders/shapecorners_core.frag

%files lang -f %{name}.lang
