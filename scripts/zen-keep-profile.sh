#!/usr/bin/env bash
# Keep your Zen profile when Zen moves from ~/.local/opt/zen to the zen-browser package.
#
# Zen, like Firefox, ties each profile to the folder it runs from, by a code computed
# from that folder. Started from a new folder, it would make a new, empty profile:
# yours would still be there, but look gone. This maps the package's folder to the
# profile the old folder used, before Zen first starts from it. The profile itself
# isn't touched. Zen must be closed: it rewrites its profile list when it exits.
set -euo pipefail

CFG="${XDG_CONFIG_HOME:-$HOME/.config}/zen"
OLD="$HOME/.local/opt/zen/zen"
NEW=/usr/lib64/zen/zen

[[ -f "$CFG/installs.ini" && -x "$NEW" ]] || exit 0
if pgrep -u "$USER" -f "zen/zen-bin|zen/zen( |$)" >/dev/null; then
    echo "   close Zen first, then run this again" >&2
    exit 1
fi

# The code of a Zen folder: start it once, headless, with a throwaway home, and read
# the code it writes there
code() {
    local tmp
    tmp=$(mktemp -d)
    HOME=$tmp XDG_CONFIG_HOME=$tmp/.config MOZ_NO_REMOTE=1 timeout 20 "$1" --headless --new-instance about:blank >/dev/null 2>&1 || true
    sed -n 's/^\[\([0-9A-F]\{16\}\)\]$/\1/p' "$tmp/.config/zen/installs.ini" 2>/dev/null | head -1
    rm -rf "$tmp"
}

new=$(code "$NEW")
[[ -n "$new" ]] || { echo "   couldn't learn the package's Zen code" >&2; exit 1; }
if grep -q "^\[$new\]" "$CFG/installs.ini"; then
    echo "   already mapped"
    exit 0
fi
old=""
[[ -x "$OLD" ]] && old=$(code "$OLD")

python3 - "$CFG" "$old" "$new" <<'PY'
import configparser, sys
cfg, old, new = sys.argv[1:]

def load(path):
    c = configparser.ConfigParser(interpolation=None)
    c.optionxform = str
    c.read(path)
    return c

installs = load(f"{cfg}/installs.ini")
# The old folder's profile; with no old folder, the only one there is
section = old if old in installs else (installs.sections()[0] if len(installs.sections()) == 1 else None)
if section is None:
    sys.exit("   can't tell which profile is yours: several installs and no old Zen folder")
profile = installs[section]["Default"]

installs[new] = {"Default": profile, "Locked": "1"}
with open(f"{cfg}/installs.ini", "w") as f:
    installs.write(f, space_around_delimiters=False)

profiles = load(f"{cfg}/profiles.ini")
profiles[f"Install{new}"] = {"Default": profile, "Locked": "1"}
with open(f"{cfg}/profiles.ini", "w") as f:
    profiles.write(f, space_around_delimiters=False)
print(f"   the package's Zen uses your profile {profile}")
PY
