#!/usr/bin/env python3
"""Build the kalango icon theme: Papirus-Dark with kalango's own folders.

A small overlay theme. Every Papirus folder and place icon gets kalango's design,
black glass with a glowing neon outline, keeping Papirus's symbol (documents, music,
home, ...) recolored to neon. Single-color interface icons (back, search, close, ...)
turn neon too. Everything else falls through to Papirus-Dark via
Inherits, so Papirus updates keep working.

The glow is layered translucent lines, not an SVG filter, because icon renderers
may ignore filters.

Generated from the installed Papirus (papirus-icon-theme, official repos) when the
kalango-icon-theme package builds; OBS rebuilds it whenever Papirus changes, so new
icons get kalango's style by themselves.

Papirus's links stay links: its @2x sizes and its icon aliases. Copying through
them would make thousands of duplicates.

Usage: build-icons.py <output folder>
"""
import configparser
import os
import re
import shutil
import sys
from pathlib import Path

PAPIRUS = Path("/usr/share/icons/Papirus")
INDEX = Path("/usr/share/icons/Papirus-Dark/index.theme")
DST = Path(sys.argv[1])

FRONT = "#5294e2"   # Papirus's blue folder front, which identifies the icons we replace
SYMBOL = "#1d344f"  # Papirus's symbol color on those icons
NEON = "#3DFF9A"

# Drawn on a 64 x 64 grid and scaled to each size
OUTLINE = "M9 11 H24 Q26 11 27.5 12.5 L32 17 H55 Q60 17 60 22 V49 Q60 54 55 54 H9 Q4 54 4 49 V16 Q4 11 9 11 Z"
FLAP = "M4 26 H60"


def folder(size):
    """The folder at one icon size; small sizes drop the glow, which would turn to mud."""
    k = 64 / size   # stroke widths below are in real pixels
    line = f'fill="none" stroke="{NEON}" stroke-linejoin="round"'
    glow = "" if size < 32 else (
        f'<path d="{OUTLINE}" {line} stroke-opacity=".12" stroke-width="{4 * k}"/>'
        f'<path d="{OUTLINE}" {line} stroke-opacity=".22" stroke-width="{2.5 * k}"/>')
    flap = "" if size < 22 else f'<path d="{FLAP}" {line} stroke-opacity=".35" stroke-width="{k}"/>'
    return (f'<g transform="scale({size / 64})"><path d="{OUTLINE}" fill="#000000" fill-opacity=".8"/>'
            f'{glow}{flap}<path d="{OUTLINE}" {line} stroke-width="{(1 if size < 32 else 1.25) * k}"/></g>')


# Trash can on the same grid: lid, handle, body, and contents when full
TRASH_LID = "M12 18 H52 M25 18 V13 Q25 10 28 10 H36 Q39 10 39 13 V18"
TRASH_BODY = "M16 18 L19 51 Q19.5 55 24 55 H40 Q44.5 55 45 51 L48 18"
TRASH_FULL = "M26 28 V46 M32 28 V46 M38 28 V46"


def trash(size, full):
    """The trash can at one size, drawn like the folders: glass, glow, neon line."""
    k = 64 / size
    line = f'fill="none" stroke="{NEON}" stroke-linecap="round" stroke-linejoin="round"'
    both = f"{TRASH_LID} {TRASH_BODY}"
    glow = "" if size < 32 else (
        f'<path d="{both}" {line} stroke-opacity=".12" stroke-width="{4 * k}"/>'
        f'<path d="{both}" {line} stroke-opacity=".22" stroke-width="{2.5 * k}"/>')
    contents = f'<path d="{TRASH_FULL}" {line} stroke-width="{k}"/>' if full else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}">'
            f'<g transform="scale({size / 64})"><path d="{TRASH_BODY} Z" fill="#000000" fill-opacity=".8"/>'
            f'{glow}<path d="{both}" {line} stroke-width="{(1 if size < 32 else 1.25) * k}"/>{contents}</g></svg>')


def redraw(svg):
    """Papirus's symbol, in neon, on kalango's folder."""
    size = int(re.search(r'<svg[^>]*\bwidth="(\d+)', svg).group(1))
    symbols = re.findall(rf'<(?:path|rect|circle|ellipse|g)\b[^>]*fill:{SYMBOL}[^>]*?/>', svg)
    symbols = "".join(s.replace(f"fill:{SYMBOL}", f"fill:{NEON}") for s in symbols)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}">'
            f'{folder(size)}{symbols}</svg>')


def size_link(directory):
    """The size a Papirus size folder links to (16x16@2x -> 16x16), or None."""
    if directory.is_symlink() and "/" not in str(directory.readlink()):
        return directory.readlink()
    return None


def link_sizes(theme):
    """Papirus's linked sizes become the same links here: no copies of whole sizes."""
    for size in theme.iterdir():
        target = size_link(size)
        if target and not (DST / size.name).exists(follow_symlinks=False):
            DST.mkdir(parents=True, exist_ok=True)
            (DST / size.name).symlink_to(target)


def link_aliases(aliases):
    """Papirus's icon aliases, as links to the icon they name. An alias can name
    another alias, so this goes round until nothing more links. What's left names an
    icon kalango doesn't restyle (Papirus's panel icons, say): it gets its own copy,
    in kalango's style, as it always had."""
    while aliases:
        left = []
        for alias in aliases:
            out, target, _, _ = alias
            if (out.parent / target).exists():
                out.symlink_to(target)
            else:
                left.append(alias)
        if len(left) == len(aliases):
            break
        aliases = left
    for out, _, source, style in aliases:
        out.write_text(style(source.read_text()))


def neon(text):
    """A single-color interface icon in neon. KDE repaints the ColorScheme-Text class
    with the color scheme's text color, so the class is renamed."""
    text = re.sub(r"\.ColorScheme-Text\s*\{\s*color:\s*#[0-9a-fA-F]+",
                  f".KalangoIcon {{ color:{NEON}", text)
    return text.replace("ColorScheme-Text", "KalangoIcon")


def neon_interface(dirs, papirus):
    """Copy Papirus's single-color interface icons in neon.

    KDE repaints the ColorScheme-Text class with the color scheme's text color, so the
    class is renamed. Warning colors (ColorScheme-Negative*, ...) stay as they are.
    """
    dark = INDEX.parent
    aliases = []
    for source in sorted([*dark.glob("*/actions"), *dark.glob("*/symbolic/*")]):
        name = str(source.relative_to(dark))
        if not papirus.has_section(name) or not source.is_dir():
            continue
        # A linked size (16x16@2x -> 16x16) is already a link here: nothing to copy
        if size_link(dark / name.split("/")[0]):
            if (DST / name).exists() and name not in dirs:
                dirs.append(name)
            continue
        out = DST / name
        for icon in source.iterdir():
            if icon.suffix != ".svg" or not icon.exists():
                continue
            text = icon.read_text()
            if "ColorScheme-Text" not in text:
                continue
            out.mkdir(parents=True, exist_ok=True)
            if icon.is_symlink():  # an alias stays an alias, once its target is here
                aliases.append((out / icon.name, icon.readlink(), icon, neon))
                continue
            (out / icon.name).write_text(neon(text))
        if out.exists() and name not in dirs:
            dirs.append(name)
    link_aliases(aliases)


def main():
    if DST.exists():
        shutil.rmtree(DST)

    papirus = configparser.ConfigParser(interpolation=None, strict=False)
    papirus.optionxform = str
    papirus.read(INDEX)

    dirs = []
    link_sizes(PAPIRUS)
    link_sizes(INDEX.parent)
    aliases = []
    # Real directories first: big sizes are symlinks to them (96 -> 48, 128 -> 64)
    for places in sorted(PAPIRUS.glob("*/places"), key=Path.is_symlink):
        name = f"{places.parent.name}/places"
        out = DST / name
        if size_link(places.parent):  # a linked size: already a link here
            if out.exists() and papirus.has_section(name):
                dirs.append(name)
            continue
        if places.is_symlink():
            target = places.readlink()
            # normpath: the size directory doesn't exist yet, so stat can't walk "../"
            if Path(os.path.normpath(out.parent / target)).exists() and papirus.has_section(name):
                out.parent.mkdir(parents=True, exist_ok=True)
                out.symlink_to(target)
                dirs.append(name)
            continue
        for icon in places.iterdir():
            if icon.suffix != ".svg" or not icon.exists():
                continue
            text = icon.read_text()
            if FRONT not in text:
                continue
            out.mkdir(parents=True, exist_ok=True)
            if icon.is_symlink():  # an alias stays an alias, once its target is here
                aliases.append((out / icon.name, icon.readlink(), icon, redraw))
                continue
            (out / icon.name).write_text(redraw(text))
        for icon in ("user-trash", "user-trash-full"):
            source = places / f"{icon}.svg"
            if source.exists():
                size = int(re.search(r'<svg[^>]*\bwidth="(\d+)', source.read_text()).group(1))
                out.mkdir(parents=True, exist_ok=True)
                (out / source.name).write_text(trash(size, icon.endswith("full")))
        if out.exists() and papirus.has_section(name):
            dirs.append(name)
    link_aliases(aliases)

    neon_interface(dirs, papirus)

    theme = configparser.ConfigParser(interpolation=None)
    theme.optionxform = str
    theme["Icon Theme"] = {
        "Name": "kalango",
        "Comment": "Papirus-Dark with kalango's own folders",
        "Inherits": "Papirus-Dark,breeze-dark,hicolor",
        "Example": "folder",
        "Directories": ",".join(dirs),
    }
    for name in dirs:
        theme[name] = dict(papirus[name])
    with open(DST / "index.theme", "w") as f:
        theme.write(f, space_around_delimiters=False)

    print(f"   {DST} ({sum(1 for _ in DST.rglob('*.svg'))} icons)")


if __name__ == "__main__":
    main()
