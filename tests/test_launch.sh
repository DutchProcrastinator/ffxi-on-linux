#!/usr/bin/env bash
# Runs launch.sh with a fake flatpak: Windower, a gap, PlayOnline, then a lingering session manager.
set -euo pipefail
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
        exec sleep 60 ;;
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
[[ ! -e $t/too-early ]] || { echo "FAIL: closed while the game was running"; exit 1; }
grep -qx 'kill 12345' "$t/log" || { echo "FAIL: session was not closed"; exit 1; }
[[ $(<"$t/steam-log") == $'steam://forceinputappid/42\nsteam://forceinputappid/0' ]] ||
    { echo "FAIL: controller layout was not forced and released"; exit 1; }
((SECONDS < 22)) || { echo "FAIL: closing took too long (${SECONDS}s)"; exit 1; }
echo "OK (${SECONDS}s)"
