# ffxi-on-linux

My working setup for Final Fantasy XI (EU) on Linux: [Lumoria](https://flathub.org/apps/net.windower.Lumoria) with Windower 4, started from Steam or Playnite, with a Steam Controller and macro bars for Thief and Warrior. Unofficial, not connected to Square Enix or Windower.

## Status (2026-12-23)

| Part | State |
| --- | --- |
| PlayOnline login | Works |
| Windower and add-ons | Windower sees all 15 add-ons; not tested in-game |
| Start through Steam and Playnite's Steam bridge | Works, up to PlayOnline |
| Steam Controller | Steam's virtual Xbox 360 pad is opened by the game's Wine prefix; not tested in-game |
| Macro bars | Ready; the format matches the game's own file; not installed or tested in-game |
| FFXI update | Done |

## Setup

- Lumoria (Flatpak) 0.2.2, prefix in `/mnt/Games/Lumoria`, region EU, launcher Windower 4, runner GE-Proton.
- The Flatpak needs access to the folder: `flatpak override --user --filesystem=/mnt/Games net.windower.Lumoria`.
- Game data, Windower and saved PlayOnline logins were copied from the Steam version (`steamapps/common/FFXIPAL/SquareEnix`). That install is the untouched fallback.
- Game folder: `pfx/drive_c/Program Files (x86)/PlayOnline/SquareEnix/FINAL FANTASY XI`. Windower: `pfx/drive_c/Windower4`.

### PlayOnline refuses a correct password

After copying the login data from the Steam install, the Connect screen rejected the Square Enix password and one-time password. **Fix: enter the PlayOnline password again** for the member. That is a different password from the Square Enix account one.

## Window size

Windower overrides the game's own display settings at every start, so set the size in Windower: in its profile, or in `Windower4/settings.xml` while Windower is closed. For a 1920x1080 picture, as in my old Windows setup, put this inside `<profile>`:

```xml
<windowmode>Window</windowmode>
<width>1920</width>
<height>1080</height>
<uiscale>1</uiscale>
```

Without these lines Windower uses a borderless window at the full display size. `windowmode` can also be `BorderlessWindow` or `Fullscreen`. Width and height are the picture without the window frame (12 pixels wide and 38 high in Wine). Resizing the window by hand or by tiling stretches the picture, so change the numbers here instead. A UI scale of 1 is the native menu size, as in my old Windows setup; 2 makes the menus twice as large. Windowed mode works in-game; the 1920x1080 size is not tested yet.

## Start from Steam

```bash
sed "s|@DIR@|$PWD|" ffxi-lumoria.desktop.in > ~/.local/share/applications/ffxi-lumoria.desktop
```

Then in Steam: Games > Add a Non-Steam Game, and pick FINAL FANTASY XI. For another setup, put your Lumoria prefix ID in a file named `prefix-id` next to `launch.sh` (default: `ffxi`) and change the folder at the top of `launch.sh`. Starting it outside Steam also works, but without Steam Input.

Lumoria shows the game in native Wayland windows, and Steam (at least on GNOME) doesn't see that such a window has focus. The controller then keeps Steam's desktop layout, where a trackpad is a mouse. `launch.sh` therefore forces the game's layout with `steam://forceinputappid/<app ID>` while the game runs, also when another window has focus, and releases it after the game closes. If the script was killed and the layout stays, run `steam steam://forceinputappid/0`.

Lumoria's session manager keeps running after the game closes, so Steam would show FFXI as running forever. `launch.sh` ends it once Windower, PlayOnline and the game have been closed for 20 seconds.

## Start from Playnite

Works with [playnite-on-linux](https://github.com/DutchProcrastinator/playnite-on-linux), which passes `steam://` links to native Steam.

1. Add game > Manually, name it `FINAL FANTASY XI`.
2. Actions tab: add a Play action, type **Link**, with `steam://rungameid/<ID>`. On my PC: `steam://rungameid/15189048539784151040`.
3. Installation tab: tick Installed.

The ID belongs to the Steam shortcut and changes if you add it again. It is `appid * 2^32 + 0x02000000`, with `appid` from `userdata/<you>/config/shortcuts.vdf`. Playnite doesn't track playtime for it; Steam does.

## Steam Controller

1. In Steam, open the game's controller layout, pick a **Gamepad** template and change any setting, so that Steam saves a layout file.
2. In Lumoria, run **FFXI Gamepad Config**, enable the gamepad and XInput, and save. With XInput the game uses a fixed layout, so change buttons in Steam instead.
3. Close the layout editor and the game, then run `./install-controller.py`. It puts a ring of ten macros on each trackpad: left `Ctrl+1` to `Ctrl+0`, right `Alt+1` to `Alt+0`. The rest of the layout stays, and a backup goes to `~/.local/state/ffxi-on-linux`.

To use a ring: slide to a number and click the pad; 1 should be at the top, the rest clockwise. The ring itself stays invisible: Steam draws it with its overlay, which doesn't work in Lumoria's Flatpak sandbox. Instead, touching a pad holds Ctrl or Alt, so that the game shows its own macro bar. The touch part and the macros are not tested in-game yet.

## Macro bars

`macros.json` holds one Ctrl bar and one Alt bar for each job. Edit it freely: names up to 8 characters, up to 6 lines of 60.

1. In the game, save any macro in **book 20** (the installer needs one real file to check the format), then log out and close the game.
2. Run `./install-macros.py`. Thief goes to book 1, Warrior to book 2, set 1. Use `--thf` and `--war` for other books.
3. In the game: `/macro book 1` for Thief, `/macro book 2` for Warrior.

The macro file format is not officially documented. The installer checks its own knowledge of it against the game's files and stops if they differ. It doesn't replace macros unless you pass `--force`, and then keeps a backup.

## Tests

```bash
python3 -B tests/test_macros.py
```

```bash
python3 -B tests/test_controller.py
```

```bash
tests/test_launch.sh
```

Project notes: `AGENTS.md`, `TASKS.md`, `DECISIONS.md`, `HANDOFF.md`. License: GPL-3.0-or-later.
