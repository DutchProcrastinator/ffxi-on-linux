#!/usr/bin/env bash
# Start FFXI (Windower) through Lumoria. Steam runs this, so that Steam Input works.
# SPDX-License-Identifier: GPL-3.0-or-later
set -euo pipefail
# Lumoria's prefix ID: from the environment, else from the untracked file "prefix-id", else "ffxi".
id_config=$(dirname "$(readlink -f "$0")")/prefix-id
prefix_id=${LUMORIA_PREFIX_ID:-$(cat "$id_config" 2>/dev/null || echo ffxi)}
prefix_dir=${FFXI_PREFIX:-/mnt/Games/Lumoria}
start_wait=${START_WAIT:-120}  # seconds to wait for Windower to appear
quit_wait=${QUIT_WAIT:-20}    # seconds without a game window's process before it counts as closed
app=net.windower.Lumoria

# Steam's overlay libraries don't exist inside the Flatpak sandbox.
unset LD_PRELOAD LD_LIBRARY_PATH

# True while a Windows program that isn't part of Wine itself runs in the prefix.
game_running() {
    local p arg
    for p in $(pgrep -if '\.exe'); do
        IFS= read -r -d '' arg 2>/dev/null < "/proc/$p/cmdline" || continue
        case ${arg,,} in
            c:\\windows\\*) continue ;;
            *.exe) ;;
            *) continue ;;
        esac
        if grep -qzxF "WINEPREFIX=$prefix_dir/pfx" "/proc/$p/environ" 2>/dev/null; then return 0; fi
    done
    return 1
}

# Lumoria's windows are native Wayland, so Steam doesn't see that the game has focus and keeps
# the desktop layout. Force the controller layout of this app ID instead (0 = back to automatic).
force_layout() {
    if [[ -n ${SteamAppId:-} ]]; then
        timeout 10 steam "steam://forceinputappid/$1" > /dev/null 2>&1 || true
    fi
}

id_file=$(mktemp)
trap 'rm -f "$id_file"; force_layout 0' EXIT
flatpak run --instance-id-fd=9 "$app" launch "$prefix_id" "$@" 9> "$id_file" &
sandbox=$!

for ((i = 0; i < start_wait; i++)); do
    if game_running; then break; fi
    if ! kill -0 "$sandbox" 2>/dev/null; then break; fi
    sleep 1
done

force_layout "${SteamAppId:-}"

# Windower closes before PlayOnline opens, so a short gap is normal.
idle=0
while ((idle < quit_wait)); do
    if game_running; then idle=0; else idle=$((idle + 1)); fi
    sleep 1
done

# Lumoria's session manager keeps running, and Steam would show the game as running.
if kill -0 "$sandbox" 2>/dev/null; then
    timeout 15 flatpak run "$app" stop "$prefix_id" || true
    sleep 2
    flatpak kill "$(<"$id_file")" || true
fi
wait "$sandbox" || true
