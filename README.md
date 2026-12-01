# Gang Retaliation History

**History is now built into [Gang Retaliation](https://www.nexusmods.com/cyberpunk2077/mods/36235) (1.5.6 and
newer).** Open a Nemesis on the GANGS screen and use its **History** and **Gang History** tabs.

Version 1.3.0 of this mod is a **migration helper only**. It no longer records, tracks or shows anything. Its one
job is to hand the history you recorded with earlier versions over to Gang Retaliation, so you don't lose it.

## How to move your history over

1. Update **Gang Retaliation** to 1.5.6 or newer.
2. Update **this mod** to 1.3.0. Your recorded history (`data/history.log`) stays where it is.
3. Launch the game and load a save. Gang Retaliation imports the old history automatically, once.
4. Check a Nemesis's History tab, then **uninstall this mod**. Gang Retaliation remembers the import, so
   nothing is lost or duplicated.

Never used this mod before? You don't need it. Gang Retaliation records history on its own.

## Requirements

- **Gang Retaliation 1.5.6 or newer** and Cyber Engine Tweaks.
- Cyberpunk 2077 2.5.

## Installation

**Automatic:** update with Vortex Mod Manager.

**Manual:** extract the download into your Cyberpunk 2077 folder. It contains only
`bin\x64\plugins\cyber_engine_tweaks\mods\GangRetaliationHistory\` (an `init.lua` and an empty `data` folder).
If you are updating a manual install, also delete these old files, which 1.3.0 no longer uses:

- `r6\scripts\GangRetaliationHistory\` (the whole folder)
- `bin\x64\plugins\cyber_engine_tweaks\mods\GangRetaliationHistory\modules\`

**Do not delete `archive\pc\mod\GangRetaliationHistory.archive`.** Gang Retaliation now ships its own file with
that name for its History tabs.

Keep `bin\x64\plugins\cyber_engine_tweaks\mods\GangRetaliationHistory\data\history.log`: that is your history.

## Already uninstalled the old version?

If `history.log` is gone, there is nothing to import. If you still have a copy, put it in Gang Retaliation's own
folder as `bin\x64\plugins\cyber_engine_tweaks\mods\GangRetaliation\data\legacy_history.log` and load a save:
Gang Retaliation picks it up from there instead.

## How it works

Cyber Engine Tweaks doesn't let one mod read another mod's files. So this mod's `init.lua` returns a small
`getHistoryLines()` function, and Gang Retaliation calls it through CET's `GetMod("GangRetaliationHistory")`. It
reads `data/history.log.old` (if an earlier version rotated the log aside) and then `data/history.log`, and
returns the lines oldest first. That's all it does.

## Credits

- **NovaAntonsito**, for [Gang Retaliation](https://www.nexusmods.com/cyberpunk2077/mods/36235), and for taking
  History into the main mod.
- psiberx, for Codeware and TweakXL; jac3km4 and the redscript team; the Cyber Engine Tweaks and RED4ext teams;
  the WolvenKit team and the REDmodding wiki.
- The **Ping** mod by theCyanideX was a reference for the scroll widgets of the old History screen.
- Built by RedFalcon with AI assistance (Claude).

## License

All rights reserved, with terms kept in line with Gang Retaliation's own permissions: no reuploading, and
modification, reuse and porting only with permission. See `LICENSE`.
