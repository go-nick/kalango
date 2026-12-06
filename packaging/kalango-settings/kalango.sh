# kalango: KDE reads kalango's defaults (/etc/xdg/kalango) before openSUSE's
# (/etc/xdg). Your own settings in ~/.config still come first.
case ":${XDG_CONFIG_DIRS}:" in
    *:/etc/xdg/kalango:*) ;;
    *) export XDG_CONFIG_DIRS="/etc/xdg/kalango:${XDG_CONFIG_DIRS:-/etc/xdg}" ;;
esac
