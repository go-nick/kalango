# kalango: KDE reads kalango's defaults (/etc/xdg/kalango) before openSUSE's
# (/etc/xdg). Your own settings in ~/.config still come first.
if ( ! $?XDG_CONFIG_DIRS ) setenv XDG_CONFIG_DIRS /etc/xdg
if ( ":${XDG_CONFIG_DIRS}:" !~ *:/etc/xdg/kalango:* ) setenv XDG_CONFIG_DIRS "/etc/xdg/kalango:${XDG_CONFIG_DIRS}"
