# Quickshell runs kalango's top bar, launcher, notifications and calendar.
# It links Qt's private API, which openSUSE versions exactly
# (libQt6Core.so.6(Qt_6.x.y_PRIVATE_API)): rpm turns that into a requirement on the
# Qt it was built against, so zypper never pairs it with another Qt, and OBS
# rebuilds it when Qt changes.
%global revision 4f508be500dea6e5732cc3d50382a0048b17e7b1
%define __builder ninja
# openSUSE turns "control reaches end of non-void function" into an error. Several
# switch-on-enum functions in Quickshell trip it: GCC can't tell that every value is
# handled, or that qFatal() never returns. Keep it a warning, as in a plain build.
%global optflags %{optflags} -Wno-error=return-type

Name:           quickshell
Version:        0.3.2
Release:        0
Summary:        Toolkit for building desktop shells with QtQuick
License:        LGPL-3.0-only
URL:            https://quickshell.org
#!RemoteAsset:  sha256:946a27e2a276917a03c1079e5c60971af84ece73088c3661dee455d92eb420f7
Source0:        https://github.com/quickshell-mirror/quickshell/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
BuildRequires:  cli11-devel
BuildRequires:  cmake
BuildRequires:  cpptrace-devel
BuildRequires:  gcc-c++
BuildRequires:  glib2-devel
BuildRequires:  jemalloc-devel
BuildRequires:  libdrm-devel
BuildRequires:  libgbm-devel
BuildRequires:  libxcb-devel
BuildRequires:  ninja
BuildRequires:  pam-devel
BuildRequires:  pipewire-devel
BuildRequires:  polkit-devel
BuildRequires:  qt6-base-private-devel
BuildRequires:  qt6-declarative-private-devel
BuildRequires:  qt6-shadertools-devel
BuildRequires:  qt6-svg-devel
BuildRequires:  spirv-tools
BuildRequires:  vulkan-headers
BuildRequires:  wayland-devel
BuildRequires:  wayland-protocols-devel
BuildRequires:  hicolor-icon-theme
BuildRequires:  desktop-file-utils

%description
Quickshell is a toolkit for building desktop shells (bars, launchers, notification
popups) with QtQuick. kalango's top bar, launcher, notifications and calendar run
on it.

%prep
%autosetup -p1

%build
# The tarball has no Git history to read the revision from
# Qt's project setup adds an $ORIGIN runpath for bundled libraries; Quickshell has none
%cmake \
    -DGIT_REVISION=%{revision} \
    -DDISTRIBUTOR="kalango (OBS)" \
    -DCMAKE_SKIP_INSTALL_RPATH=ON
%cmake_build

%install
%cmake_install

%files
# LGPL-3.0 is written as additions to the GPL-3.0 text, so both files ship
%license LICENSE LICENSE-GPL
%doc README.md
%{_bindir}/quickshell
%{_bindir}/qs
%{_datadir}/applications/org.quickshell.desktop
%{_datadir}/icons/hicolor/scalable/apps/org.quickshell.svg
