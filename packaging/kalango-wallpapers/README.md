# kalango-wallpapers

Every image in this folder is a kalango wallpaper.

## Adding one

1. Drop the file here:
   - **SVG**: rendered to a 3840×2160 PNG when the package builds. Draw at 16:9;
     the slideshow crops to fill, so portrait monitors show the centre
   - **PNG, JPG or WebP**: shipped as it is. Use 3840×2160 or larger
2. Name it `kalango-<series>-<n>-<name>`, like `kalango-cerrado-4-ipe.svg`
3. Open a pull request and merge it

That's all. OBS sees the change on `main`, builds the package and publishes it;
users get the new wallpaper with their next update, and kalango's slideshow picks
it up by itself from `/usr/share/wallpapers/kalango`.

Each 4K PNG is about 4 MB in everyone's download.

## Trying it before merging

`make build PKG=kalango-wallpapers` in `packaging/` builds the RPM locally, as OBS
would. The PNGs are in its `.build` output.
