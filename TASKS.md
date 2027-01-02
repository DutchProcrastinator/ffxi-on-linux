# TASKS.md — Project State & Continuity Tracker

## Current Focus
- Test the macros and XIVision in-game.

## Immediate Next Steps
1. Test the macros in-game (the owner): Thief is book 1, Warrior book 2. Left trigger: rings and mount in set 1, trust parties in set 2. Right trigger: attacks in set 1, support in set 2, single trusts in set 3. Check above all the Warp, XP and CP macros, and whether the 6-second waits in the trust macros are long enough.
2. Check that the XIVision message at launch is gone and the maps show (the owner).
3. Test the Warrior bar (the owner): book 2, set 1, with a great axe and Thief subjob. At level 99, put Upheaval, Ukko's Fury, Fell Cleave, Blood Rage, Brazen Rush, Tomahawk and Warrior's Charge back once they are unlocked.
4. Check the 2856x1354 window (the owner): it fills the middle snap zone (drag it there once so the position is remembered), characters and the compass are not stretched, and XivBar, Balloon, XivParty and the XP bar sit well. If it is slow or crashes, set `supersampling` to 1. Undo: the `.bak-width3980` files.
5. Test the mount macro (the owner): Ctrl 6 in set 1 should mount, and dismount on a second press. The zone's music should keep playing (type `//mm set zone` once if the game was already running on 2026-12-24).
6. Check the updated add-ons (the owner): no errors at launch, the XIPivot overlays still show, `//sbl list` shows the block list, and, after `//lua load chronicle`, `//cr` opens Chronicle. Balloon and Chronicle were updated again on 2027-01-02.
7. Check the larger Balloon text and XivParty buff icons (the owner): `//lua reload balloon` and `//lua reload xivparty`, or restart the game. Balloon should sit at the bottom center.
8. Check the raised XivBar (the owner): it should sit just above the chat.
9. Check that Steam stops showing FFXI as running within about 20 seconds after closing the game (the owner). Only counts for a game started after 22:20 on 2026-12-24.
10. Test the password shortcut (the owner): `./type-password.py --setup`, then Ctrl+Alt+P in PlayOnline's password field. Also check in-game that it refuses to type (the check for `FFXiMain.dll` is not tested against the real game).
11. Check that Chronicle starts minimized (the owner): `//lua load chronicle`.
12. Check the graphics settings (the owner): restart the game, `//config ClippingPlane 20` should give no error and distant scenery should show. If the game crashes, first lower ClippingPlane to 5, then set registry value `0018` back to 1 (see `README.md`, Better graphics).
13. Set up two chat windows that don't shrink (the owner): see `README.md`, Two chat windows side by side. Check that the menu names match and that XivBar and Balloon don't overlap the chat.
14. Test the new macros (the owner): Alt 6 in Thief set 1 (Berserk, Aggressor, Warcry), and that the Warp, XP, CP and XP Band macros put the Rajas Ring back. For Warp, check that 25 seconds is long enough for the loading screen.
15. In the game (the owner): see `PLAYING.md`, Next in the game.
16. Check the VPN warning (the owner): disconnect Proton VPN and start the game. A warning should show before Windower; after connecting it should close and the game should start through the VPN.
17. Compare a few currency amounts in the export with the game's Currencies menus (the owner). The rest of the Export add-on works.
18. Map upscaling moved to [ffxi-maps-upscaled](https://github.com/DutchProcrastinator/ffxi-maps-upscaled); its tasks are there.
19. Check the XP bar (the owner): `//lua load barfiller`, change zones once, then gain some XP. The text should sit right under the bar at the top center. At the next start, the day and moon bar (GameTime) should be gone.

20. Check the symbols in Balloon (the owner; the first try on 2026-12-28 still showed a box, the stale GDI+ font cache was then removed): close the game, start it again, and talk to someone whose line ends in ♪. It should show as a note, in the Meiryo font. See `README.md`, Missing symbols in Balloon.

21. NowPlaying moved to [ffxi-now-playing](https://github.com/DutchProcrastinator/ffxi-now-playing); its tasks are there.
22. AutoEngage moved to [ffxi-auto-engage](https://github.com/DutchProcrastinator/ffxi-auto-engage); its tasks are there.
23. Silence the sound effects mounts make (postponed by the owner). MountMuzzle only handles music, and no ready add-on or mod was found. Plan: with the game running, log which `sound*/win/se/*.spw` files open (Linux inotify, read-only) while the owner zones, mounts, rides and dismounts; ask which sounds bother them; put silent copies in an XIPivot overlay, added with the game closed (XIPivot calls sound overlays experimental).
24. Check the window position (the owner): start the game, drag the window, close the game, start it again. It should open in the same spot.

## Active Bugs / Blockers
- One crash in Windower's `LuaCore.dll` on 2026-12-25, cause only partly known (see `README.md`, Windower's LuaCore). Only act on it if it comes back.
- The Config plugin is in the autoload list, but `Config.dll` is not in `Windower4/plugins` and the game does not load it, so `ClippingPlane 20` does nothing yet.
- The crashes of 2026-12-24 came from the AshenbubsHD-Prime textures filling the game's 192 MB resource pool (see `README.md`, Crashes).

## Recently Completed
- [2027-01-02] Balloon updated to 0.13.2 and Chronicle to 2.3.7 (not tested in-game). XivParty, superwarp, SpamBlock, Remapster, XIVision and the add-ons from own projects were current. XIPivot stays on 0.4.7: 0.4.8 adds `//pivot query`, which the installed DLL does not seem to have. Backup: `~/.local/state/ffxi-on-linux/addons-backup-2027-01-02/`.
- [2026-12-29] AutoEngage add-on written: attacks back when a monster acts on you (tested with a stand-in Windower, not in-game).
- [2026-12-29] NowPlaying add-on written and added to `init.txt`: shows the current music track, draggable (tested with a stand-in Windower, not in-game).
- [2026-12-29] Trust macro Ctrl 6 NoAoE added: Amchuchu, Kupipi, Koru-Moru, Ulmia, Shantotto II. Installed, not tested in-game yet.
- [2026-12-29] The restart for a controller that is not player 1 works with the real controller (confirmed by the owner).
- [2026-12-28] Balloon still showed ♪ as a box: GDI+ kept an old font list. The cache was set aside and `register-fonts.py` now deletes it (tested in a temporary prefix, not in-game).
- [2026-12-27] `register-fonts.py` registers Meiryo, so Balloon can show ♪ (tested on a copy of the registry, not in-game).
- [2026-12-27] Macro bars split by trigger: left for rings and mount, right for attacks (set 1) and support (set 2). Not tested in-game yet.
- [2026-12-27] XP bar added with the BarFiller add-on, with a bug fixed in the local copy (tested with a stand-in Windower, not in-game).
- [2026-12-27] GameTime (clock, day and moon) taken out of Windower's autoload list. Not seen in-game yet.
- [2026-12-26] Ring set Ctrl 9 added: uses an Instant Retrace scroll. Installed, not tested in-game yet.
- [2026-12-26] Ring set Ctrl 8 added: Retrace on yourself (Black Mage 55). Installed, not tested in-game yet.
- [2026-12-26] Ring set Ctrl 7 added: Echad Ring, then back to the Jubilee Ring. Not tested in-game yet.
- [2026-12-26] Warrior bar changed for level 84 with a great axe and Thief subjob. Installed, not tested in-game yet.
- [2026-12-26] Export add-on lists learned trusts (run in-game: the section is filled in).
- [2026-12-25] Export add-on written: saves gear, stats, currencies and items to a file (run in-game: all sections filled in, attributes match the worn gear).
- [2026-12-25] `launch.sh` warns when Proton VPN isn't connected, before Windower and PlayOnline start (tested with stand-ins).
- [2026-12-24] AshenbubsHD-Prime files deleted from XIPivot's `data/DATs`, in Lumoria and in the Steam install (27 GB each, probably sharing disk space).
- [2026-12-24] Ludusavi backup of the game's and Windower's settings works from Playnite, through a custom entry (`README.md`, Back up settings with Ludusavi). Tested through Playnite's Ludusavi bridge; all copied files match. Restoring was only previewed.
- [2026-12-24] The Warp macro also puts the Rajas Ring back, 25 seconds after using the ring. Installed, not tested in-game yet.
- [2026-12-24] Crash solved: 3 hours without AshenbubsHD-Prime, at least 110 MB of the pool free, clean exit.
- [2026-12-24] `launch.sh` also cleans up when Lumoria's main process ended with the game (tested with stand-ins).
- [2026-12-24] Items not stacking: fixed by the owner with the game's Inventory Sort setting; written down in `README.md`.
- [2026-12-24] Thief macro Alt 6 is now Berserk, Aggressor and Warcry (Warrior subjob) instead of Accomplice; ring macros put the Rajas Ring back instead of the Jubilee Ring. Installed, not tested in-game yet.
- [2026-12-24] `PLAYING.md` added: how to play Thief, gear, items to keep or drop.
- [2026-12-24] Looked up how to split the chat into two windows that don't shrink; steps are in `README.md`. Not tried in-game yet.
- [2026-12-24] Graphics raised: draw distance 20 with the Config plugin, uncompressed textures, smooth animation, better font, 16x anisotropic filtering. Not seen in-game yet.
- [2026-12-24] AshenbubsHD-Prime taken out of XIPivot's overlay list.
- [2026-12-24] `launch.sh` closes 3 seconds after the game instead of 20 (tested with stand-ins).
- [2026-12-24] MountMuzzle set from `silent` to `zone`, so the zone's music plays while riding. Not heard in-game yet.
- [2026-12-24] Chronicle set to start minimized through its own `collapsed_on_load` setting (not seen in-game yet).
- [2026-12-24] `type-password.py` types the Square Enix password from the keyring (tested with stand-ins, not in PlayOnline).
- [2026-12-24] Lumoria log files and large-address support turned on, checked up to PlayOnline; BigBuffs taken out of `scripts/init.txt`.
- [2026-12-24] XivBar raised 150 pixels; BigBuffs add-on written for larger buff icons (tested with a stand-in Windower, not in-game).
- [2026-12-24] Balloon scaled to 1.7 and moved to the bottom center; XivParty set to scale itself to the window (0.47 becomes 0.94). Not seen in-game yet.
- [2026-12-24] Chronicle, XIPivot, XivParty and XiView updated; FuckOff replaced by SpamBlock. Remapster, XIVision, Balloon and Windower's own add-ons were already current.
- [2026-12-24] Mount macro added to the ring set and installed in set 2 of both books.
- [2026-12-24] Trust macros added and installed in set 3 of both books.
- [2026-12-24] FFXI added to Playnite; its Link action now reaches Steam (fixed in `playnite-on-linux`).
- [2026-12-24] Only FFXI goes through Proton VPN's split tunnel; confirmed with the real game.
- [2026-12-24] Macros installed; Thief set adjusted to level 99 with daggers, ring set added.
- [2026-12-24] XIVision overlay installed.
- [2026-12-24] The owner confirmed in-game: controller, 1920x1080 window, add-ons, and closing.
- [2026-12-24] `launch.sh` forces the FFXI controller layout (tested with stand-ins).
- [2026-12-24] Macro menus on the trackpads tried, didn't work, removed; the owner's own Steam layout is restored.
- [2026-12-24] FFXI updated, gamepad with XInput enabled, macro file format confirmed against a real file.
- [2026-12-23] Windower profile set to a 1920x1080 window, UI scale 1.
- [2026-12-23] Launch through Steam and Playnite's Steam bridge works up to PlayOnline; the prefix opens Steam's virtual pad.
- [2026-12-23] Thief and Warrior macro bars with a tested installer.
- [2026-12-23] PlayOnline login fixed by entering the PlayOnline password again.
- [2026-12-23] Initialized project scaffold and repository.
