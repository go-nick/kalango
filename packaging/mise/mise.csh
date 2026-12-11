# mise: the tools it installs (Go, Node, ...) come first in PATH, through its shims.
# A shim picks the version the current project asks for.
if ( $?XDG_DATA_HOME ) then
    set _mise_shims = "$XDG_DATA_HOME/mise/shims"
else
    set _mise_shims = "$HOME/.local/share/mise/shims"
endif
if ( ":${PATH}:" !~ *:"${_mise_shims}":* ) setenv PATH "${_mise_shims}:${PATH}"
unset _mise_shims
