#!/usr/bin/env python3
"""Add the kalango color scheme's colors to kalango's kdeglobals.

KDE apps read their colors from kdeglobals, not from the color scheme's name, so
the defaults for new users need the colors themselves, as plasma-apply-colorscheme
writes them. Usage: build-kdeglobals.py <kdeglobals> <kalango.colors> <output>
"""
import sys

def read(path):
    """Sections in order, as (header, [lines])."""
    sections, current = [], None
    for line in open(path, encoding="utf-8"):
        line = line.rstrip("\n")
        if line.startswith("["):
            current = (line, [])
            sections.append(current)
        elif current is not None and "=" in line:
            current[1].append(line)
    return sections

base, colors, out = sys.argv[1:]
merged = {header: lines for header, lines in read(base)}
order = [header for header, _ in read(base)]
for header, lines in read(colors):
    # The scheme's [General] holds its own name and metadata, not settings
    if header == "[General]":
        continue
    if header not in merged:
        merged[header], order = [], order + [header]
    keys = {l.split("=", 1)[0] for l in merged[header]}
    merged[header] += [l for l in lines if l.split("=", 1)[0] not in keys]
with open(out, "w", encoding="utf-8") as f:
    f.write("\n\n".join(header + "\n" + "\n".join(merged[header]) for header in order) + "\n")
