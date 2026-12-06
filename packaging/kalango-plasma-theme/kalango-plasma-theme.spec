# kalango's look for Plasma itself: the Global Theme, the Plasma style, the window
# decoration, the Alt+Tab switcher, the color scheme and the Konsole profile.
# The files sit side by side here (OBS packages are flat); %install puts each one
# where Plasma looks for it.

Name:           kalango-plasma-theme
Version:        1.0
Release:        0
Summary:        The kalango look for KDE Plasma
# The Alt+Tab switcher is based on KDE's Sidebar switcher (GPL-2.0-or-later);
# everything else is kalango's own (Apache-2.0)
License:        Apache-2.0 AND GPL-2.0-or-later
URL:            https://github.com/go-nick/kalango
# Global Theme
Source0:        global-theme.json
Source1:        global-theme-defaults
Source2:        preview.png
Source3:        fullscreenpreview.jpg
# The desktop new users start with: no panel, the wallpaper slideshow
Source4:        global-theme-layout.js
# Plasma style: Breeze's shapes with kalango's colors
Source10:       plasma-style.json
# Window decoration (Aurorae)
Source20:       decoration-metadata.desktop
Source21:       kalangorc
Source22:       decoration.svg
Source23:       close.svg
Source24:       maximize.svg
Source25:       minimize.svg
Source26:       restore.svg
# Alt+Tab
Source30:       alt-tab.json
Source31:       alt-tab.qml
# Colors, and Konsole at 50% glass
Source40:       kalango.colors
Source41:       kalango.colorscheme
Source42:       kalango.profile
BuildArch:      noarch

%description
The look of kalango, an openSUSE Tumbleweed desktop with KDE Plasma, for Plasma
itself: black glass and neon. The kalango Global Theme, a Plasma style, a window
decoration with a black title bar and neon buttons, an Alt+Tab switcher with live
previews, the kalango color scheme and a Konsole profile.

%prep

%build

%install
d=%{buildroot}%{_datadir}
install -Dm 644 %{SOURCE0} $d/plasma/look-and-feel/org.kalango.desktop/metadata.json
install -Dm 644 %{SOURCE1} $d/plasma/look-and-feel/org.kalango.desktop/contents/defaults
install -Dm 644 %{SOURCE2} $d/plasma/look-and-feel/org.kalango.desktop/contents/previews/preview.png
install -Dm 644 %{SOURCE3} $d/plasma/look-and-feel/org.kalango.desktop/contents/previews/fullscreenpreview.jpg
install -Dm 644 %{SOURCE4} $d/plasma/look-and-feel/org.kalango.desktop/contents/layouts/org.kde.plasma.desktop-layout.js
install -Dm 644 %{SOURCE10} $d/plasma/desktoptheme/kalango/metadata.json
install -Dm 644 %{SOURCE20} $d/aurorae/themes/kalango/metadata.desktop
install -m 644 %{SOURCE21} %{SOURCE22} %{SOURCE23} %{SOURCE24} %{SOURCE25} %{SOURCE26} $d/aurorae/themes/kalango/
install -Dm 644 %{SOURCE30} $d/kwin/tabbox/kalango/metadata.json
install -Dm 644 %{SOURCE31} $d/kwin/tabbox/kalango/contents/ui/main.qml
install -Dm 644 %{SOURCE40} $d/color-schemes/kalango.colors
install -Dm 644 %{SOURCE41} $d/konsole/kalango.colorscheme
install -Dm 644 %{SOURCE42} $d/konsole/kalango.profile

%files
# Plasma, KWin and Konsole own these folders too; folders may have several owners
%dir %{_datadir}/aurorae
%dir %{_datadir}/aurorae/themes
%dir %{_datadir}/color-schemes
%dir %{_datadir}/konsole
%dir %{_datadir}/kwin
%dir %{_datadir}/kwin/tabbox
%dir %{_datadir}/plasma
%dir %{_datadir}/plasma/desktoptheme
%dir %{_datadir}/plasma/look-and-feel
%{_datadir}/aurorae/themes/kalango
%{_datadir}/color-schemes/kalango.colors
%{_datadir}/konsole/kalango.colorscheme
%{_datadir}/konsole/kalango.profile
%{_datadir}/kwin/tabbox/kalango
%{_datadir}/plasma/desktoptheme/kalango
%{_datadir}/plasma/look-and-feel/org.kalango.desktop
