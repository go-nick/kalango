// kalango's desktop for new users, who start with this Global Theme: no Plasma panel
// (kalango's top bar replaces it), and kalango's wallpapers as a slideshow on every
// desktop, cropped to fill, so a portrait monitor gets the centre of each drawing.
var desktops = desktopsForActivity(currentActivity());
for (var i = 0; i < desktops.length; i++) {
    var d = desktops[i];
    d.wallpaperPlugin = "org.kde.slideshow";
    d.currentConfigGroup = ["Wallpaper", "org.kde.slideshow", "General"];
    d.writeConfig("SlidePaths", ["/usr/share/wallpapers/kalango/"]);
    d.writeConfig("SlideInterval", 600);
    d.writeConfig("FillMode", 2);
}
