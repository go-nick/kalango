# mise: the tools it installs (Go, Node, ...) come first in PATH, through its shims.
# A shim picks the version the current project asks for, in every shell and in apps
# started from the launcher.
case ":${PATH}:" in
    *:"${XDG_DATA_HOME:-$HOME/.local/share}/mise/shims":*) ;;
    *) export PATH="${XDG_DATA_HOME:-$HOME/.local/share}/mise/shims:${PATH}" ;;
esac
