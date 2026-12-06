# Repackages Zen Browser's official release for kalango.
# Builds have no network: each #!RemoteAsset line makes the build tools download the
# Source below it and check its checksum first. Zen updates through this package, so
# its own updater is off (policies.json).

# Prebuilt Firefox-based browser: nothing to strip or debug. rpm works out the system
# libraries it needs by itself; its bundled libraries are neither offered to the
# system nor required from it.
%global debug_package %{nil}
%global __provides_exclude_from ^%{_libdir}/zen/.*$
%global __requires_exclude ^lib(xul|moz[a-z0-9]*|nss3|nssutil3|nspr4|plc4|plds4|smime3|ssl3|softokn3|freeblpriv3|gkcodecs|lgpllibs|onnxruntime)\\.so.*$

Name:           zen-browser
Version:        1.25.1b
Release:        0
Summary:        Zen Browser, a Firefox-based browser
License:        MPL-2.0
URL:            https://zen-browser.app
#!RemoteAsset:  sha256:366cc544f6b4b041815e7f4752edc2b491e6a8b0a943d2bcb04fe7cd945aff29
Source0:        https://github.com/zen-browser/desktop/releases/download/%{version}/zen.linux-x86_64.tar.xz#/zen-%{version}.linux-x86_64.tar.xz
#!RemoteAsset:  sha256:c76f740d1521b9bed9ca7a04ad526c310493c62621b1341d623b431736533b30
Source1:        https://raw.githubusercontent.com/zen-browser/desktop/%{version}/LICENSE
Source2:        zen-browser.desktop
Source3:        policies.json
# Owns the /usr/share/icons/hicolor folders the icons go into
BuildRequires:  hicolor-icon-theme
# rpmlint checks the launcher entry with desktop-file-validate, from this package
BuildRequires:  desktop-file-utils
BuildRequires:  fdupes
ExclusiveArch:  x86_64

%description
Zen Browser, a Firefox-based browser, repackaged from the official release for
kalango. It updates with the system, not by itself.

%prep
%setup -q -n zen
cp %{SOURCE1} .

%build

%install
install -d %{buildroot}%{_libdir}/zen
cp -a . %{buildroot}%{_libdir}/zen/
rm %{buildroot}%{_libdir}/zen/LICENSE
# Updates come from zypper; Zen's updater would fight it
install -Dm644 %{SOURCE3} %{buildroot}%{_libdir}/zen/distribution/policies.json
# The updater's own files, and the empty list it keeps of files it removed
rm -f %{buildroot}%{_libdir}/zen/updater %{buildroot}%{_libdir}/zen/updater.ini \
      %{buildroot}%{_libdir}/zen/update-settings.ini %{buildroot}%{_libdir}/zen/removed-files
install -d %{buildroot}%{_bindir}
ln -s ../%{_lib}/zen/zen %{buildroot}%{_bindir}/zen
install -Dm644 %{SOURCE2} %{buildroot}%{_datadir}/applications/zen-browser.desktop
for s in 16 32 48 64 128; do
    install -Dm644 browser/chrome/icons/default/default$s.png \
        %{buildroot}%{_datadir}/icons/hicolor/${s}x${s}/apps/zen-browser.png
done
# The release ships some files twice: link the copies
%fdupes %{buildroot}%{_libdir}/zen

%files
%license LICENSE
%{_libdir}/zen
%{_bindir}/zen
%{_datadir}/applications/zen-browser.desktop
%{_datadir}/icons/hicolor/*/apps/zen-browser.png
