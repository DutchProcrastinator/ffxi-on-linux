#!/usr/bin/env bash
# Runs launch.sh with a fake flatpak: Windower, a gap, PlayOnline, then a lingering session manager.
# Two cases side by side: the main process stays (attached), or ends with the game (detached).
# A third case checks the Proton VPN warning, with a fake dialog.
set -euo pipefail
if [[ -z ${1:-} ]]; then
    "$0" attached & a=$!
    "$0" detached & b=$!
    "$0" vpn & c=$!
    status=0
    wait "$a" || status=1
    wait "$b" || status=1
    wait "$c" || status=1
    exit "$status"
fi
export CASE=$1
root=$(cd "$(dirname "$0")/.." && pwd)
t=$(mktemp -d)
trap 'rm -rf "$t"' EXIT
mkdir "$t/bin"
if [[ $CASE == vpn ]]; then
    # check <case> <should the game start?> <what the dialog does>
    printf '#!/bin/sh\necho run >> "$T/started"\n' > "$t/bin/flatpak"
    printf '#!/bin/sh\nexit 0\n' > "$t/bin/python3"  # stands in for "the game uses the VPN"
    chmod +x "$t/bin/flatpak" "$t/bin/python3"
    check() {
        rm -f "$t/started" "$t/shown" "$t/proton0"
        if [[ $1 == connected ]]; then touch "$t/proton0"; fi
        printf '#!/bin/bash\ntouch "$T/shown"\n%s\n' "$3" > "$t/bin/zenity"
        chmod +x "$t/bin/zenity"
        T=$t FFXI_PREFIX=$t FFXI_VPN_DEVICE=$t/proton0 SteamAppId='' PATH=$t/bin:$PATH QUIT_WAIT=1 \
            timeout 10 "$root/launch.sh" 2> /dev/null || { echo "FAIL vpn $1: exit $?"; exit 1; }
        local started=no shown=no
        if [[ -e $t/started ]]; then started=yes; fi
        if [[ -e $t/shown ]]; then shown=yes; fi
        [[ $started == "$2" ]] || { echo "FAIL vpn $1: game started: $started"; exit 1; }
        [[ $1 == connected && $shown == no || $1 != connected && $shown == yes ]] ||
            { echo "FAIL vpn $1: warning shown: $shown"; exit 1; }
        echo "OK vpn $1"
    }
    check connected yes 'exit 1'
    check start-anyway yes 'exit 0'
    check dont-start no 'exit 1'
    check connects-later yes 'sleep 1; touch "$T/proton0"; exec sleep 30'
    check dialog-fails yes 'exit 255'
    exit 0
fi
touch "$t/proton0"
printf '#!/bin/sh\nexit 0\n' > "$t/bin/python3"
chmod +x "$t/bin/python3"
cat > "$t/bin/flatpak" <<'F'
#!/usr/bin/env bash
echo "$*" >> "$T/log"
case "$*" in
    run*launch*)
        echo 12345 >&9
        echo $$ > "$T/pid"
        export WINEPREFIX=$FFXI_PREFIX/pfx
        (exec -a 'C:\windows\system32\explorer.exe' sleep 60) & echo $! > "$T/explorer"
        (exec -a "$WINEPREFIX/drive_c/Windower4/Windower.exe" sleep 3) || true
        sleep 2
        (exec -a 'C:\Program Files (x86)\PlayOnline\pol.exe' sleep 4) || true
        touch "$T/game-closed"
        if [[ $CASE == attached ]]; then exec sleep 60; fi
        setsid sleep 60 > /dev/null 2>&1 9>&- &
        echo $! > "$T/pid" ;;
    ps*) if kill -0 "$(<"$T/pid")" 2>/dev/null; then echo 12345; fi ;;
    kill*) [[ -e $T/game-closed ]] || touch "$T/too-early"
        kill "$(<"$T/pid")" "$(<"$T/explorer")" ;;
esac
F
cat > "$t/bin/steam" <<'F'
#!/usr/bin/env bash
echo "$*" >> "$T/steam-log"
F
chmod +x "$t/bin/flatpak" "$t/bin/steam"
SECONDS=0
T=$t FFXI_PREFIX=$t FFXI_VPN_DEVICE=$t/proton0 SteamAppId=42 PATH=$t/bin:$PATH QUIT_WAIT=20 timeout 45 "$root/launch.sh"
[[ ! -e $t/too-early ]] || { echo "FAIL $CASE: closed while the game was running"; exit 1; }
grep -qx 'kill 12345' "$t/log" || { echo "FAIL $CASE: session was not closed"; exit 1; }
[[ $(<"$t/steam-log") == $'steam://forceinputappid/42\nsteam://forceinputappid/0' ]] ||
    { echo "FAIL $CASE: controller layout was not forced and released"; exit 1; }
((SECONDS < 22)) || { echo "FAIL $CASE: closing took too long (${SECONDS}s)"; exit 1; }
if kill -0 "$(<"$t/pid")" 2>/dev/null; then echo "FAIL $CASE: session manager still runs"; exit 1; fi
echo "OK $CASE (${SECONDS}s)"
