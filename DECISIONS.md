# DECISIONS.md — Architecture Decision Log

- [2026-12-23] Lumoria with its own prefix, not the Steam version of FFXI — the Steam install stays as a fallback.
- [2026-12-23] FFXI starts through a Steam shortcut, also from Playnite — Steam Input only works for games started by Steam.
- [2026-12-23] Hotbars are the game's own macro bars, not the XIVCrossbar add-on — no extra software. XIVCrossbar has a real on-screen crossbar, but was last updated in 2022 and needs AutoHotkey or a separate input script. Can be reconsidered.
- [2026-12-23] `launch.sh` watches the prefix and ends its Lumoria sandbox when the game is gone — the session manager otherwise keeps Steam's "running" state alive.
- [2026-12-23] The macro installer checks the game's own files before writing — the format is not officially documented and was not yet compared with a real file.
- [2026-12-24] `launch.sh` forces the controller layout while the game runs — Steam doesn't detect focus of Lumoria's native Wayland windows. Side effect: the layout also applies when another window has focus.
- [2026-12-24] No macro menus on the trackpads — tried and removed at the owner's request: Steam's menu doesn't appear in the game, and the setup didn't work in-game. Don't try again unless the owner asks.
- [2026-12-24] The game's button mapping is set in the registry — the config had every action unassigned.
- [2026-12-23] The Lumoria prefix ID lives in the untracked file `prefix-id`, not in `launch.sh` — personal values stay out of the public repository.

- [2026-12-24] Rings are a separate macro set (set 2) in both books — the job bars stay free for abilities.
- [2026-12-24] The game's default macros in book 1 are replaced, at the owner's request — a backup is next to the file.
- [2026-12-24] The installer ignores header bytes 4-7 — the game leaves junk there in empty sets; the checksum still guards the format.
- [2026-12-24] XIVision stays last in the overlay list — that was the existing order, so Remapster wins where both have a map.
- [2026-12-24] `launch.sh` restarts itself to get into Proton VPN's split tunnel — Proton only watches the 64-bit exec call and Steam's `reaper` is 32-bit. If it fails, the game still starts, with a notification.
- [2026-12-24] Trusts are macro set 3 in both books, 5 casts per macro with `<wait 6>` at the end of the line — a separate `/wait` line would not fit in 6 lines. The installer now skips sets that are up to date, so adding a set needs no `--force`.
- [2026-12-24] Trust parties follow a trust guide the owner supplied — Shantotto II is the standard damage dealer, Kupipi the main healer (Cherukiki runs out of MP in long fights), and Ulmia the standard bard (keeps haste songs up better than Joachim).
- [2026-12-24] The mount macro uses the MountRoulette add-on, which was already loaded — one button mounts and dismounts, and no mount name has to be known. It sits in the ring set because the job bars are full.
- [2026-12-24] SpamBlock instead of FuckOff — it is maintained and updates its own filters. Its custom words are plain text, so the old two-part patterns (such as `Aeonic.*Clear Mind`) were not moved over; editing its Lua file instead would be undone by its auto-update.
- [2026-12-24] Larger buff icons come from an own add-on, BigBuffs, not from `uiscale` — `uiscale` enlarges the whole interface. It draws over the game's icons, which stay underneath. It lives only in the Windower folder, because add-ons are not committed here.
- [2026-12-24] BigBuffs no longer loads at startup — the owner finds it ugly. The add-on's files stay in the Windower folder.
- [2026-12-24] Large-address support and log files are on in Lumoria — the game crashed without a trace, and running out of its 2 GB memory space is a suspect.
- [2026-12-24] The Square Enix password is in the desktop keyring, not in a file — a plain file is readable by backups and every program, and could end up in Git. It is typed on a shortcut, not automatically, because GNOME doesn't tell scripts which window has focus.
- [2026-12-24] Zone music while riding is a MountMuzzle setting (`zone`), not a change to MountRoulette — MountMuzzle was already loaded and caused the silence, and edits to an add-on's code are lost when it updates.
- [2026-12-24] `launch.sh` waits 20 seconds without a game process only until PlayOnline has run, then 3 — the gap between Windower and PlayOnline is the only one, and Steam showed the game as running for too long.
- [2026-12-24] AshenbubsHD-Prime is no longer loaded — the game's fixed resource pool filled up and crashed it, and the owner finds the textures ugly anyway. The files stay on disk.
- [2026-12-24] Draw distance through Windower's Config plugin at 20 — the existing `config` lines in `init.txt` did nothing, because the plugin was not installed. No HD textures, higher supersampling or MipmapFix: the first filled the resource pool, the second already renders at twice the window size, the third is reported unstable with DXVK.
- [2026-12-24] The game stays at 30 fps (`FrameRateDivisor 2`) — the owner's choice: 60 fps sometimes breaks cutscenes.
