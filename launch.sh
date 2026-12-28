#!/usr/bin/env bash
# Start FFXI (Windower) through Lumoria. Steam runs this, so that Steam Input works.
# SPDX-License-Identifier: GPL-3.0-or-later
set -euo pipefail

# Steam's overlay libraries don't exist inside the Flatpak sandbox, and can break the dialog below.
unset LD_PRELOAD LD_LIBRARY_PATH

# Warn when Proton VPN isn't connected. The dialog closes by itself once it is. If the dialog can't
# be shown, the game starts anyway.
vpn_device=${FFXI_VPN_DEVICE:-/sys/class/net/proton0}  # only exists while Proton VPN is connected
if [[ ! -e $vpn_device ]]; then
    echo "Proton VPN is not connected." >&2
    zenity --question --icon=dialog-warning --title="FFXI" --width=420 \
        --text="Proton VPN is not connected.\n\nConnect it now, and the game starts by itself." \
        --ok-label="Start without VPN" --cancel-label="Don't start" 2>/dev/null &
    dialog=$!
    while [[ ! -e $vpn_device ]] && kill -0 "$dialog" 2>/dev/null; do sleep 0.5; done
    if [[ -e $vpn_device ]]; then kill "$dialog" 2>/dev/null || true; fi
    answer=0
    wait "$dialog" || answer=$?
    if ((answer == 1)) && [[ ! -e $vpn_device ]]; then exit 0; fi
fi

# Proton VPN's split tunneling misses programs started by Steam's 32-bit "reaper". Restarting this
# script from (64-bit) bash makes Proton see it, and the game inherits that. Does nothing without
# Proton VPN, or when this script already uses it.
uses_vpn() {
    python3 -I - <<'PY'
import socket, subprocess, sys
vpn = subprocess.run(["ip", "-4", "-o", "addr", "show", "proton0"], capture_output=True, text=True).stdout
s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
s.connect(("1.1.1.1", 53))  # UDP: picks a route, sends nothing
sys.exit(f" {s.getsockname()[0]}/" not in vpn)
PY
}
vpn_try=${FFXI_VPN_TRY:-0}
if [[ -e $vpn_device ]] && ! uses_vpn; then
    if ((vpn_try < 5)); then
        export FFXI_VPN_TRY=$((vpn_try + 1))
        if ((vpn_try > 0)); then sleep 1; fi
        exec "$(readlink -f "$0")" "$@"
    fi
    echo "Proton VPN is connected, but the game will not use it." >&2
    notify-send "FFXI" "Proton VPN is connected, but the game will not use it." 2>/dev/null || true
fi
unset FFXI_VPN_TRY

# The first controller that connects after Steam has started can get the virtual pad of player 2
# ("pad 1"). The game only reads player 1, so it sees no controller. Steam moves the pad to player 1
# when the game closes, so close right away and let Steam start the game again. Only tried once in
# two minutes, so that this can't loop.
input_devices=${FFXI_INPUT_DEVICES:-/proc/bus/input/devices}  # both variables are for the tests
retry_mark=${FFXI_RETRY_MARK:-${XDG_RUNTIME_DIR:-/tmp}/ffxi-controller-retry}
pad_is_not_player_1() {
    grep -q 'Name="Microsoft X-Box 360 pad [1-9]' "$input_devices" 2>/dev/null &&
        ! grep -q 'Name="Microsoft X-Box 360 pad 0"' "$input_devices"
}
if [[ -n ${SteamGameId:-} ]] && pad_is_not_player_1; then
    if [[ -z $(find "$retry_mark" -newermt '2 minutes ago' 2>/dev/null) ]]; then
        touch "$retry_mark"
        # A timer of the user's systemd, because Steam waits for every child of this script.
        if systemd-run --user --collect --quiet --on-active=5 --timer-property=AccuracySec=1s \
            steam "steam://rungameid/$SteamGameId"; then
            echo "The controller is not player 1: starting the game again." >&2
            exit 0
        fi
    fi
    echo "The controller is not player 1, so the game may not see it." >&2
    notify-send "FFXI" "The controller is not player 1. If the game ignores it, restart the game." 2>/dev/null || true
fi

# Lumoria's prefix ID: from the environment, else from the untracked file "prefix-id", else "ffxi".
id_config=$(dirname "$(readlink -f "$0")")/prefix-id
prefix_id=${LUMORIA_PREFIX_ID:-$(cat "$id_config" 2>/dev/null || echo ffxi)}
prefix_dir=${FFXI_PREFIX:-/mnt/Games/Lumoria}
start_wait=${START_WAIT:-120}  # seconds to wait for Windower to appear
quit_wait=${QUIT_WAIT:-20}    # seconds without a game process before it counts as closed
pol_quit_wait=${POL_QUIT_WAIT:-3}  # the same, once PlayOnline (which becomes the game) has run
app=net.windower.Lumoria

# Sharper ground and walls at an angle (16x anisotropic filtering). The game inherits this.
export DXVK_CONFIG=${DXVK_CONFIG-"d3d9.samplerAnisotropy = 16"}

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
        if grep -qzxF "WINEPREFIX=$prefix_dir/pfx" "/proc/$p/environ" 2>/dev/null; then
            # Windower closes before PlayOnline opens; after PlayOnline there is no such gap.
            if [[ ${arg,,} == *pol.exe ]]; then quit_wait=$pol_quit_wait; fi
            return 0
        fi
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

# Lumoria's session manager keeps running, and Steam would show the game as running. The process
# started above usually ends with the game, so check the sandbox itself, not only that process.
instance=$(<"$id_file")
sandbox_running() {
    kill -0 "$sandbox" 2>/dev/null && return 0
    [[ -n $instance ]] && flatpak ps --columns=instance 2>/dev/null | grep -xF "$instance" > /dev/null
}
if sandbox_running; then
    timeout 15 flatpak run "$app" stop "$prefix_id" || true
    sleep 2
    if [[ -n $instance ]]; then flatpak kill "$instance" || true; fi
fi
wait "$sandbox" || true
