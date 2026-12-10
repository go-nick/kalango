# kalango's wallpapers. Every image in this folder is one: SVGs are rendered to
# 4K PNGs here (Plasma's SVG support skips the glow filters), PNG, JPG and WebP
# files are shipped as they are. Adding one is dropping the file in and merging:
# OBS rebuilds, and users get it with their next update. See README.md.

Name:           kalango-wallpapers
Version:        1.0
Release:        0
Summary:        Wallpapers of kalango
License:        Apache-2.0
URL:            https://github.com/go-nick/kalango
BuildRequires:  rsvg-convert
BuildArch:      noarch

%description
The wallpapers of kalango, an openSUSE Tumbleweed desktop with KDE Plasma:
drawings of the Brazilian cerrado, lizard scales and tracks, at 4K. kalango's
slideshow shows every wallpaper in this folder, including new ones.

%prep

%build
# The images aren't listed one by one as sources, so adding one needs no spec change
mkdir -p out
for svg in %{_sourcedir}/*.svg; do
    rsvg-convert --width 3840 --height 2160 --output "out/$(basename "${svg%.svg}").png" "$svg"
done
for img in %{_sourcedir}/*.png %{_sourcedir}/*.jpg %{_sourcedir}/*.jpeg %{_sourcedir}/*.webp; do
    if [ -e "$img" ]; then cp "$img" out/; fi
done
test -n "$(ls out)"

%install
install -d %{buildroot}%{_datadir}/wallpapers/kalango
install -m 644 out/* %{buildroot}%{_datadir}/wallpapers/kalango/

%files
# Plasma's own wallpapers own this folder too; folders may have several owners
%dir %{_datadir}/wallpapers
%{_datadir}/wallpapers/kalango
