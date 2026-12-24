# DECISIONS.md — Architecture Decision Log

- [2026-12-23] Lumoria with its own prefix, not the Steam version of FFXI — the Steam install stays as a fallback.
- [2026-12-23] FFXI starts through a Steam shortcut, also from Playnite — Steam Input only works for games started by Steam.
- [2026-12-23] Hotbars are the game's own macro bars, not the XIVCrossbar add-on — no extra software. XIVCrossbar has a real on-screen crossbar, but was last updated in 2022 and needs AutoHotkey or a separate input script. Can be reconsidered.
- [2026-12-23] `launch.sh` watches the prefix and ends its Lumoria sandbox when the game is gone — the session manager otherwise keeps Steam's "running" state alive.
- [2026-12-23] The macro installer checks the game's own files before writing — the format is not officially documented and was not yet compared with a real file.
- [2026-12-24] `install-controller.py` edits the layout file Steam saved, instead of shipping a full layout — it keeps the owner's other buttons, and layout files hold a Steam ID and home path.
- [2026-12-24] `launch.sh` forces the controller layout while the game runs — Steam doesn't detect focus of Lumoria's native Wayland windows. Side effect: the layout also applies when another window has focus.
- [2026-12-24] Touching a trackpad holds Ctrl or Alt, so that the game shows its own macro bar — Steam's ring needs the overlay, which can't load inside the Flatpak sandbox. Running the game with Steam's own Proton, outside Lumoria, might bring the ring back; not tried.
- [2026-12-23] The Lumoria prefix ID lives in the untracked file `prefix-id`, not in `launch.sh` — personal values stay out of the public repository.
