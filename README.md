# ffxi-on-linux

My working setup for Final Fantasy XI (EU) on Linux: [Lumoria](https://flathub.org/apps/net.windower.Lumoria) with Windower 4, started from Steam or Playnite, with a Steam Controller and macro bars for Thief and Warrior. Unofficial, not connected to Square Enix or Windower.

## Status (2026-12-24)

| Part | State |
| --- | --- |
| PlayOnline login | Works |
| Windower and add-ons | Load in-game |
| Start through Steam and Playnite's Steam bridge | Works, up to PlayOnline |
| Steam Controller | Works in-game |
| Macro bars | Installed; not tested in-game |
| FFXI update | Done |

## Setup

- Lumoria (Flatpak) 0.2.2, prefix in `/mnt/Games/Lumoria`, region EU, launcher Windower 4, runner GE-Proton.
- The Flatpak needs access to the folder: `flatpak override --user --filesystem=/mnt/Games net.windower.Lumoria`.
- Game data, Windower and saved PlayOnline logins were copied from the Steam version (`steamapps/common/FFXIPAL/SquareEnix`). That install is the untouched fallback.
- Game folder: `pfx/drive_c/Program Files (x86)/PlayOnline/SquareEnix/FINAL FANTASY XI`. Windower: `pfx/drive_c/Windower4`.

### PlayOnline refuses a correct password

After copying the login data from the Steam install, the Connect screen rejected the Square Enix password and one-time password. **Fix: enter the PlayOnline password again** for the member. That is a different password from the Square Enix account one.

### Fill in the Square Enix password

`type-password.py` types the password from the desktop keyring, so only the one-time password is left. **Not yet tested in PlayOnline itself.**

1. Run `./type-password.py --setup` once in a terminal. It asks for the password, stores it in the keyring and adds a GNOME shortcut.
2. In PlayOnline, click the password field, press Ctrl+Alt+P and let go within a second. Then enter the one-time password.

- It types into whichever window has focus, because GNOME doesn't tell scripts which one that is. It never presses Enter, and does nothing when PlayOnline isn't running or when it sees that the game itself is loaded.
- It needs a US keyboard layout, `secret-tool`, and write access to `/dev/uinput`. A virtual keyboard is used because `xdotool` can't type into native Wayland windows.
- Any program that runs as you can read the password while the keyring is unlocked. The one-time password still protects the account.
- To remove the password: `secret-tool clear service ffxi-on-linux account square-enix`. The shortcut is under Settings, Keyboard, Custom Shortcuts.

## Window size

Windower overrides the game's own display settings at every start, so set the size in Windower: in its profile, or in `Windower4/settings.xml` while Windower is closed. For a 1920x1080 picture, as in my old Windows setup, put this inside `<profile>`:

```xml
<windowmode>Window</windowmode>
<width>1920</width>
<height>1080</height>
<uiscale>1</uiscale>
```

Without these lines Windower uses a borderless window at the full display size. `windowmode` can also be `BorderlessWindow` or `Fullscreen`. Width and height are the picture without the window frame (12 pixels wide and 38 high in Wine). Resizing the window by hand or by tiling stretches the picture, so change the numbers here instead. A UI scale of 1 is the native menu size, as in my old Windows setup; 2 makes the menus twice as large. Tested in-game at 1920x1080. On a 1440-pixel-high screen, 2400x1350 is about the largest 16:9 picture that fits with the window frame and the GNOME top bar (not tested in-game yet). For more width, raise only `width`: Config's `AdjustAspectRatio` (in `plugins/settings/Config.xml`, on by default) works out the aspect ratio from the resolution. To fill the middle zone of a 22/56/22 snap layout on a 5120x1440 screen with a 48-pixel panel, I use 2856x1354 (not tested in-game yet). With supersampling 2 that renders at 5712x2708, so lower it to 1 if the game is slow or crashes.

To have the window open where you left it, GNOME needs help: the [Deja Window](https://extensions.gnome.org/) extension can do it. Started from Steam, the game's windows have the class `steam_app_<app ID>`, so a rule or exclusion for `^steam_app_` in its settings decides about them too. Add a rule for your shortcut's class with only **position** restored (restoring the size would stretch the picture) and overlap avoidance off (the PlayOnline and game windows share the class). Not tested yet with a real launch.

## Start from Steam

```bash
sed "s|@DIR@|$PWD|" ffxi-lumoria.desktop.in > ~/.local/share/applications/ffxi-lumoria.desktop
```

Then in Steam: Games > Add a Non-Steam Game, and pick FINAL FANTASY XI. For another setup, put your Lumoria prefix ID in a file named `prefix-id` next to `launch.sh` (default: `ffxi`) and change the folder at the top of `launch.sh`. Starting it outside Steam also works, but without Steam Input.

Lumoria shows the game in native Wayland windows, and Steam (at least on GNOME) doesn't see that such a window has focus. The controller then keeps Steam's desktop layout, where a trackpad is a mouse. `launch.sh` therefore forces the game's layout with `steam://forceinputappid/<app ID>` while the game runs, also when another window has focus, and releases it after the game closes. If the script was killed and the layout stays, run `steam steam://forceinputappid/0`.

The first controller that connects after Steam has started can become player 2: Steam's virtual pad is then named `Microsoft X-Box 360 pad 1`, and the game, which reads player 1, sees no controller. Steam makes it player 1 when the game closes. `launch.sh` therefore checks this before starting, and if needed closes and has Steam start the game again 5 seconds later (once in two minutes at most). Confirmed with the real controller.

Lumoria's session manager keeps running after the game closes, so Steam would show FFXI as running forever. `launch.sh` ends it once Windower, PlayOnline and the game have been closed for 20 seconds, or 3 seconds once PlayOnline has run. Lumoria's main process usually ends with the game while the session manager stays, so the script checks the Flatpak instance itself.

## Only FFXI through Proton VPN

In the Proton VPN app, turn on split tunneling in **include** mode, add `launch.sh`, and connect before starting the game.

If Proton VPN isn't connected, `launch.sh` shows a warning before Windower and PlayOnline start (needs `zenity`). Connect, and the warning closes and the game starts by itself; or choose **Start without VPN** or **Don't start**. Tested with a stand-in dialog, not yet with a real launch.

Proton's Linux app (daemon 0.14.4) doesn't notice programs started by 32-bit programs, and Steam starts games through its 32-bit `reaper`. `launch.sh` works around that by restarting itself once if it isn't using the connected VPN. If that fails, it shows a notification and starts the game without the VPN.

To check a running game, `ss -tnp | grep pol.exe` should show the VPN address (`ip -4 addr show proton0`) as the local address, not your LAN address.

## Start from Playnite

Works with [playnite-on-linux](https://github.com/DutchProcrastinator/playnite-on-linux), which passes `steam://` links to native Steam. If Play does nothing, update that project and run `./playnite-on-linux.sh fix`: versions before 2026-12-24 didn't register `steam://` links for Link actions.

1. Add game > Manually, name it `FINAL FANTASY XI`.
2. Actions tab: add a Play action, type **Link**, with `steam://rungameid/<ID>`. On my PC: `steam://rungameid/15189048539784151040`.
3. Installation tab: tick Installed.

The ID belongs to the Steam shortcut and changes if you add it again. It is `appid * 2^32 + 0x02000000`, with `appid` from `userdata/<you>/config/shortcuts.vdf`. Playnite doesn't track playtime for it; Steam does.

### Back up settings with Ludusavi

Ludusavi's own `Final Fantasy XI` entry has no save files. Add a custom game to `~/.config/ludusavi/config.yaml` (or in Ludusavi's Custom games tab), with **exactly the name the game has in Playnite**:

```yaml
customGames:
  - name: Final Fantasy XI Online
    files:
      - "/mnt/Games/Lumoria/pfx/drive_c/Program Files (x86)/PlayOnline/SquareEnix/FINAL FANTASY XI/USER"
      - "/mnt/Games/Lumoria/pfx/drive_c/Windower4/settings.xml"
      - "/mnt/Games/Lumoria/pfx/drive_c/Windower4/scripts"
      - "/mnt/Games/Lumoria/pfx/drive_c/Windower4/plugins/settings"
      - "/mnt/Games/Lumoria/pfx/drive_c/Windower4/addons/*/data/*.xml"
      - "/mnt/Games/Lumoria/pfx/drive_c/Windower4/addons/*/data/*.lua"
      - "/mnt/Games/Lumoria/pfx/drive_c/Windower4/addons/chronicle/data"
      - "/mnt/Games/Lumoria/pfx/drive_c/Windower4/addons/GearSwap/data"
      - "/mnt/Games/Lumoria/pfx/drive_c/Windower4/addons/organizer/data"
    registry: []
```

- This covers macros, character settings, and Windower and add-on settings (about 300 KB). Don't add all of `addons/*/data`: XIPivot's textures are there (about 2 GB here, far more with HD texture packs).
- Not included: saved PlayOnline logins, and graphics and gamepad settings (those are in the prefix's registry).
- Playnite thinks the game stops right after launch, so its backup runs at the **start** of a session and holds the files from the session before. For a backup right after playing, run `ludusavi backup --force "Final Fantasy XI Online"`.
- Close the game before restoring.

## Steam Controller

1. In Steam, open the game's controller layout and pick a **Gamepad** template.
2. In Lumoria, run **FFXI Gamepad Config**, enable the gamepad and XInput, and save. Check that the buttons are assigned: the tool can save every action as `-1` (none), and then the game receives the pad but should ignore it.

   The mapping is `padsin000` in `HKLM\Software\Wow6432Node\PlayOnlineEU\SquareEnix\FinalFantasyXI` ([meaning of the numbers](https://docs.ashitaxi.com/usage/configurations/)). An XInput mapping that works in-game:

   ```
   8,9,13,12,10,0,1,3,2,15,-1,-1,14,-33,-33,32,32,-36,-36,35,35,6,7,5,4,11,-1,-1,-1,-1,-1,-1
   ```

   Set it with Wine's `reg add` in the game's prefix, then restart the game. Saving in the config tool can overwrite it.

Macro menus on the trackpads were tried and removed: Steam's on-screen menu doesn't appear in the game, and the macros didn't work from the pads.

## Macro bars

On the controller, the left trigger opens the Ctrl bar and the right trigger the Alt bar:

| Set | Left trigger (Ctrl) | Right trigger (Alt) |
|---|---|---|
| 1 | Rings and mount | Attacks: weapon skills and the abilities used with them |
| 2 | Trust parties | Support: the job's other abilities, such as Defender and Flee |
| 3 | Empty | One trust each |

Hold a trigger and press up or down on the D-pad to change sets. This layout is not yet tested in-game.

`macros.json` holds an attack bar and a support bar for each job, plus the bar with rings and the trust bars. Edit it freely: names up to 8 characters, up to 6 lines of 60.

1. In the game, save any macro in **book 20** (the installer needs one real file to check the format), then log out and close the game.
2. Run `./install-macros.py`. Thief goes to book 1, Warrior to book 2, both in sets 1 to 3. Use `--thf` and `--war` for other books.
3. In the game: `/macro book 1` for Thief, `/macro book 2` for Warrior.

The Warrior bar is set up for level 84 with a great axe and Thief as subjob: Sturmwind, Keen Edge, Raging Rush (these need great axe skill) and Armor Break, plus Sneak Attack, Trick Attack and Flee. Alt 5 in set 2 equips the Jubilee Ring for faster skill gains. Not yet tested in-game.

The ring bar (Ctrl 1-5 in set 1) is Warp Ring, Echad Ring (XP), Trizek Ring (CP), Emperor Band (XP) and a macro that puts the normal rings back. A ring only works some seconds after you equip it (8 for the Warp Ring, 5 for the others), so the macros wait 11 and 7 seconds. Don't start another macro in that time: it cancels the first one. A macro can't remember what you wore, so the ring it puts back is fixed (Rajas Ring). This also works for Warp: changing zones doesn't stop a macro. It waits 25 seconds, for the 8-second cast and the loading screen; if your ring isn't back after a slow load, press Ctrl 5 or raise that wait. The Warp part is not yet tested in-game. Change the ring names in `macros.json` to your own.

Ctrl 7 in the ring bar is the Echad Ring again, but puts the Jubilee Ring back instead of the Rajas Ring, for leveling. Not yet tested in-game.

Ctrl 8 in the ring bar casts Retrace on yourself: it takes you to your nation of allegiance in the past. It needs Black Mage level 55, 150 MP and the learned spell; on other jobs the button does nothing useful. Not yet tested in-game.

Ctrl 9 in the ring bar uses a scroll of Instant Retrace, which holds the same spell. You need the scroll in your inventory. Not yet tested in-game.

Ctrl 6 in the ring bar is Mount: it calls a random mount you own, and dismounts if you are riding. It needs Windower's MountRoulette add-on. To leave a mount out, type `//mr blacklist add <mount>`. For one fixed mount, use `/mount "Raptor"` in `macros.json` instead. The macro first refreshes the add-on's mount list (`lua i MountRoulette update_allowed_mounts`): after a login the list can be empty, and `//mr` then does nothing, without a message. Reloading the add-on was tested in-game; the two-line macro was not.

The music while riding comes from another Windower add-on, MountMuzzle, which is silent by default. To hear the zone's own music, type `//mm set zone` once; it saves the choice. `//mm set mount` gives the normal mount music. Not yet tested in-game.

The trust party bar (left trigger, set 2) summons a party with one button. Each macro waits 6 seconds between casts, so it takes about half a minute; don't move or start another macro in that time. Not yet tested in-game.

| Button | Trusts |
| --- | --- |
| Ctrl 1 Party | Valaineral, Kupipi, Koru-Moru, Ulmia, Shantotto II |
| Ctrl 2 XPparty | The same, with Kupofried instead of Ulmia |
| Ctrl 3 Damage | The same, with Zeid II instead of Ulmia |
| Ctrl 4 Tough | Valaineral, Kupipi, Cherukiki, Koru-Moru, Joachim |
| Ctrl 5 NoTank | Kupipi, Koru-Moru, Ulmia, Joachim, Shantotto II |
| Ctrl 6 NoAoE | Amchuchu, Kupipi, Koru-Moru, Ulmia, Shantotto II; Amchuchu tanks because Valaineral's Circle Blade and Uriel Blade hit an area |
| Ctrl 0 Dismiss | Dismisses all trusts (not with a drawn weapon) |
| Alt 1-0 (set 3) | One trust each: Valaineral, Kupipi, Koru-Moru, Ulmia, Shantotto II, Zeid II, Joachim, Cherukiki, Naja Salaheem, Kupofried |

The macro file format is not officially documented. The installer checks its own knowledge of it against the game's files and stops if they differ. It skips sets that are already up to date and doesn't replace other macros unless you pass `--force`, and then keeps a backup.

## Map overlays

XIPivot (`Windower4/addons/XIPivot`) loads `remapster,XiView,ffxi-maps-upscaled,XIVision`. `ffxi-maps-upscaled` is a local test of a separate map mod: maps that Remapster lacks, enlarged from 512x512 to 2048x2048 (the size of Remapster's maps). The tools and status are in [ffxi-maps-upscaled](https://github.com/DutchProcrastinator/ffxi-maps-upscaled). If an overlay in that list has no folder in `data/DATs`, it shows an error at launch. [XIVision](https://github.com/Mr-Sithel/XIVision) is a pack of labeled maps: put its `ROM*` folders in `data/DATs/XIVision`. The first overlay with a file wins, so Remapster's maps win where both have one (360 of XIVision's 699 files). Put XIVision first in `data/settings.xml` to prefer its maps. Not yet tested in-game.

### Text and icon size
Balloon and XivParty store a size and position based on the window they first ran in, so they stay tiny after switching to a larger window.
- Balloon: `//bl scale 1.7` scales the text and the balloon together; `//bl reset` puts it back at the bottom center (after a reload).
- Balloon's scale back to small after login: `data/settings.xml` has a section per character that overrides `<global>`. Delete the `<Scale>` line in that section and run `//lua reload balloon`. `bl scale` in `scripts/init.txt` does not help, as nothing is saved before login.
- XivParty (party list with buff icons): set each `<scale>` in its `data/settings.xml` to `0,0` and run `//lua reload xivparty`; it then picks a scale for the current window. `//xp setup` and the mouse wheel change it by hand.
- XivBar (HP/MP/TP bar): it sits 60 pixels above the bottom edge, on top of the chat log in a large window. `<OffsetY>-150</OffsetY>` in its `data/settings.xml` puts it above the chat; then `//lua reload xivbar`.
- The game's own buff icons at the top left only grow with the whole interface (`uiscale`). BigBuffs, a small add-on of my own in `Windower4/addons/bigbuffs` (not in this repository), draws 40-pixel icons with timers over them, with XivParty's images. `//bb size 48`, `//bb pos 140 48` and `//bb timers` change it. It no longer loads at startup: the owner didn't like the look. `//lua load bigbuffs` still loads it.

### Missing symbols in Balloon
Symbols such as ♪ showed as a box in the speech balloons ([Balloon issue 7](https://github.com/StarlitGhost/Balloon/issues/7)). The themes use Meiryo. Here its files were in the prefix's `windows/Fonts`, but not registered, and Balloon then falls back to a font without those symbols. With the game closed, run `./register-fonts.py /mnt/Games/Lumoria/pfx` (your prefix folder); it keeps a backup, `system.reg.bak-fonts`. It also deletes `GDIPFONTCACHEV1.DAT` (in the prefix, under `drive_c/users/*/AppData/Local/`): Windower draws with Microsoft's GDI+, which keeps its own font list there and did not notice the new fonts. Balloon's text then also looks as its theme intends. Not yet tested in-game.

### XP bar
[BarFiller](https://github.com/Windower/Lua/tree/live/addons/barfiller), from Windower's own add-on collection, shows a bar at the top center with job, level, XP, XP to the next level and XP per hour. It loads through `lua load barfiller` in `Windower4/scripts/init.txt`. Tested with a stand-in Windower, not in-game yet.
- The bar centers itself but its text does not: in `data/settings.xml`, set X under `<Texts><Exp><Pos>` to half the window width minus 242 (958 for 2400 pixels, 1186 for 2856).
- It shows 0/0 until the game sends the XP numbers, for example after changing zones.
- Version 0.2.5 lets the bar drop back when you gain XP past half a level: `exp_msg` in `statics.lua` compares with the XP left instead of the level's total. Fixed in my copy only; a fresh download needs the fix again.
- `//bf visible` hides or shows it, `//bf clear` resets the counters.

### Show the current music track
NowPlaying, an add-on of my own, shows the title of the current track as draggable text. Its code and notes are in [ffxi-now-playing](https://github.com/DutchProcrastinator/ffxi-now-playing).

### Attack back automatically

AutoEngage, an add-on of my own, attacks monsters that act on you, so you don't have to select them. Its code, notes and risks are in [ffxi-auto-engage](https://github.com/DutchProcrastinator/ffxi-auto-engage).

### Export character data
Export, a small read-only add-on of my own in `Windower4/addons/export` (not in this repository), writes equipped gear, stats, job levels, skills, merits, job points, learned trusts, currencies, all bags, slips and key items to a file in its `data` folder. Works in-game (2026-12-25): every section is filled in, and the attribute bonuses equal the sum of the worn gear. The currency amounts have not been compared with the game's menus yet. The trusts section works in-game too (2026-12-26).
1. `//lua load export`
2. Open the Equipment screen and both Currencies menus once: the game only sends stats and currencies then.
3. `//export`

Total accuracy and evasion are not included; `/checkparam <me>` shows them in the chat. Don't commit the exported files.

### Better graphics
All of this is read at launch. Not yet tested in-game.
- Draw distance: `config ClippingPlane 20` in `Windower4/scripts/init.txt`. This needs Windower's own Config plugin: add `<plugin>Config</plugin>` to `<autoload>` in `Windower4/settings.xml`, and the launcher should download it at the next start. Without the plugin the line does nothing. The game's own maximum is 1; [a wiki](https://horizonffxi.wiki/Fundamental_Graphical_%26_Interface_Improvements) gives 20 as the maximum and warns that higher values can make the game unstable. Try it live with `//config ClippingPlane 5`. Monsters and players still only appear within 50 yalms: the server doesn't send them further away.
- Frame rate: keep `config FrameRateDivisor 2` (30 fps, the game's normal rate) in `init.txt`. The same plugin can do 60 fps with `1`, but that sometimes breaks cutscenes.
- Registry, in the same key as `padsin000`: `0011` = 2 (smooth environment animation), `0018` = 2 (uncompressed textures), `0036` = 2 (high-quality font). Saving in the config tool can overwrite these.
- `launch.sh` turns on 16x anisotropic filtering through `DXVK_CONFIG`, for sharper ground and walls at an angle.
- In the game's own menu (Config, Misc.): shadows on High, weather effects on.
- Supersampling stays at 2, which already renders at 4800x2700. Windower's MipmapFix plugin is not used: a [forum user](https://www.ffxiah.com/forum/topic/57268/mipmapping-windower) reports instability with it at mipmap level 3 or higher together with DXVK.

### Two chat windows side by side
The game can do this itself. Taken from player guides and wikis ([split](https://na.nasomi.com/forum/viewtopic.php?t=4342), [sizes](https://ffxi.gamerescape.com/wiki/Main_Menu/Config)), partly for private servers. Not yet tested in-game, and menu names may differ slightly.
- Config > Windows > Shared: set Multi-window to Horizontal, then set the width of Window 1 (left) and Window 2 (right).
- Config > Log: in Window 1, turn Chat on and For Self, For Others and System off. Do the opposite in Window 2, which then shows battle and system messages.
- To stop the windows from shrinking when chat is quiet: turn Reactive window sizing off for both windows. If they still shrink, set Minimum lines displayed equal to Maximum lines displayed.
- If this is too limited, the [RuptChat](https://github.com/erupt321/ruptchat) add-on has a movable second window, but was last updated in June 2022.

### Chronicle minimized when loaded
Chronicle is not loaded at startup; `//lua load chronicle` loads it.

Set `<collapsed_on_load>true</collapsed_on_load>` in `Windower4/addons/chronicle/data/settings.xml`, then run `//lua reload chronicle`. Chronicle then opens as only its title bar; `//cr compact` or the button in the title bar expands it. To not show it at all until `//cr`, use `//cr autoshow` instead.

Not yet tested in-game.

### Items don't stack
Turn on the game's own setting: Main Menu (second page) > Config > Gameplay > Inventory Sort. This fixed it for the owner on 2026-12-24; it was not caused by an add-on. A [player reports](https://forum.square-enix.com/ffxi/showthread.php?p=377187) that sorting only runs when the number of items in the bag goes up. To stack at once, use Sort > Auto in the Items menu.

## Crashes

FFXI is a 32-bit program with 2 GB of memory space, and Lumoria keeps no logs by default. Two settings help, both read at launch:

- Log files on (`logging.keep_files` in Lumoria's `preferences.json`): each run writes `logs/run-*.log` in the prefix folder, with Wine's errors.
- Large address aware on for the prefix (`large_address_aware` in `prefixes.json`): the game can use up to 4 GB.

Checked up to PlayOnline: the log is written and the game uses memory above 2 GB. It did not prevent the crash.

### Resource pool full
The crash of 2026-12-24 17:54 was a read at address `0x24` in `FFXiMain.dll` (offset `0x7141B`): the game asked its own resource pool for memory, got nothing, and used the result anyway. That pool is a fixed 192 MB, whatever the 4 GB setting. Shortly after a login with the AshenbubsHD-Prime overlay, about 119 MB was in use. The same crash came back at 19:11, at the same address, with the pool measured every 10 seconds: free space fell from 92 MB at 19:03 to 5.4 MB, with no free piece larger than 1.2 MB, one second before the game was gone. So the full pool is the cause. Without the HD textures, a session of 3 hours on the same day, with a crowded room in it, had no crash and never less than 110 MB free.

- `AshenbubsHD-Prime` is taken out of `<overlays>` in `Windower4/addons/XIPivot/data/settings.xml` (with the game closed), and its 27 GB folder in `data/DATs` is deleted. Other large texture packs could fill the pool in the same way.
- [LimitBreak](https://github.com/KraturLabs/LimitBreak) raises the pool to 320 MB, but works only with Ashita, not Windower.

### Windower's LuaCore
The crash of 2026-12-25 17:51, about 28 seconds after the add-ons loaded, is a different one: a read at `0x06E50000` from code at `0x0D5938F2`. That matches the byte search (`memchr`, offset `0x438F2`) in Windower's `LuaCore.dll`, which runs all Lua add-ons. The search ran into memory it could not read. Almost all its callers are LuaCore's own scanner, which looks for known code in the game's modules, and the address falls inside `FFXiMain.dll` if that was loaded at its usual `0x06640000`.

Not known: why that memory was unreadable, and which add-on, if any, started the search. Wine's debugger crashed too, so there is no stack trace. LuaCore's load address is derived from the match, not logged. It happened once; the same `LuaCore.dll` ran for 3 hours the day before. If it comes back at an address ending in `38F2`, turn off half of the add-ons to find the cause.

## Tests

```bash
python3 -B tests/test_macros.py
```

```bash
python3 -B tests/test_type_password.py
```

```bash
tests/test_launch.sh
```

Project notes: `AGENTS.md`, `TASKS.md`, `DECISIONS.md`, `HANDOFF.md`. License: GPL-3.0-or-later.
