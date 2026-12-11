# Repackages mise's official release for kalango: one binary that installs developer
# tools (Go, Node, Python, ...) in whatever version each project asks for, into the
# user's home. Builds have no network: the #!RemoteAsset line makes the build tools
# download the Source below it and check its checksum first. mise updates through
# this package, so its own self-update is off.

%global debug_package %{nil}

Name:           mise
Version:        2026.12.6
Release:        0
Summary:        Developer tool version manager
License:        MIT
URL:            https://mise.jdx.dev
#!RemoteAsset:  sha256:073b574ef96a105ce36b0a7cfd714f5f2030b4da6639a5189e08cf95d32377a8
Source0:        https://github.com/jdx/mise/releases/download/v%{version}/mise-v%{version}-linux-x64.tar.gz
# The shims in PATH for every shell
Source1:        mise.sh
Source2:        mise.csh
ExclusiveArch:  x86_64

%description
mise installs developer tools such as Go, Node and Python, and switches to the
version each project asks for (mise.toml, .tool-versions). Repackaged from the
official release for kalango: the tools it installs come first in PATH, through
its shims, in every shell. It updates with the system, not by itself.

%prep
%setup -q -n mise

%build

%install
install -Dm755 bin/mise %{buildroot}%{_bindir}/mise
install -Dm644 man/man1/mise.1 %{buildroot}%{_mandir}/man1/mise.1
install -Dm644 share/fish/vendor_conf.d/mise-activate.fish %{buildroot}%{_datadir}/fish/vendor_conf.d/mise-activate.fish
install -Dm644 %{SOURCE1} %{buildroot}%{_sysconfdir}/profile.d/mise.sh
install -Dm644 %{SOURCE2} %{buildroot}%{_sysconfdir}/profile.d/mise.csh
# mise updates itself unless this file is next to it: zypper updates it instead
install -d %{buildroot}%{_prefix}/lib/mise
echo "mise is updated by its package, with zypper" > %{buildroot}%{_prefix}/lib/mise/.disable-self-update

%files
%license LICENSE
%doc README.md
%{_bindir}/mise
%{_mandir}/man1/mise.1%{?ext_man}
%config %{_sysconfdir}/profile.d/mise.sh
%config %{_sysconfdir}/profile.d/mise.csh
%{_prefix}/lib/mise
# fish owns these, but isn't needed to build; folders may have several owners
%dir %{_datadir}/fish
%dir %{_datadir}/fish/vendor_conf.d
%{_datadir}/fish/vendor_conf.d/mise-activate.fish
