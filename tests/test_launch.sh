#!/usr/bin/env bash
# Runs launch.sh with a fake flatpak: Windower, a gap, PlayOnline, then a lingering session manager.
# Two cases side by side: the main process stays (attached), or ends with the game (detached).
set -euo pipefail
if [[ -z ${1:-} ]]; then
    "$0" attached & a=$!
    "$0" detached & b=$!
    status=0
    wait "$a" || status=1
    wait "$b" || status=1
    exit "$status"
fi
export CASE=$1
root=$(cd "$(dirname "$0")/.." && pwd)
t=$(mktemp -d)
trap 'rm -rf "$t"' EXIT
mkdir "$t/bin"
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
T=$t FFXI_PREFIX=$t SteamAppId=42 PATH=$t/bin:$PATH QUIT_WAIT=20 timeout 45 "$root/launch.sh"
[[ ! -e $t/too-early ]] || { echo "FAIL $CASE: closed while the game was running"; exit 1; }
grep -qx 'kill 12345' "$t/log" || { echo "FAIL $CASE: session was not closed"; exit 1; }
[[ $(<"$t/steam-log") == $'steam://forceinputappid/42\nsteam://forceinputappid/0' ]] ||
    { echo "FAIL $CASE: controller layout was not forced and released"; exit 1; }
((SECONDS < 22)) || { echo "FAIL $CASE: closing took too long (${SECONDS}s)"; exit 1; }
if kill -0 "$(<"$t/pid")" 2>/dev/null; then echo "FAIL $CASE: session manager still runs"; exit 1; fi
echo "OK $CASE (${SECONDS}s)"
