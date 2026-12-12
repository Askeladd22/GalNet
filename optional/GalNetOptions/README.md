# GalNet Optional Settings — experimental 1.02

A separate experimental companion extension for GalNet Core 1.29 RC14 (version 129) and SirNukes Mod Support APIs. It is included in the unified main repository but must be installed separately. Core remains independent.

The companion uses the Core's English/Italian TextDB page; install Core 129 or later, including its t/ directory.

## Installation

1. Keep GalNet Core RC14 installed in the folder named exactly `GalNetCore`.
2. Copy only this `optional/GalNetOptions` folder into the game's `extensions` directory, alongside `GalNetCore` and the installed Mod Support APIs.
3. Enable the companion. Its manifest requires the upstream SirNukes ID `ws_2042901274` (version 195). If a different distribution uses a different ID or version, inspect its actual content.xml and adjust the dependency only after confirming API compatibility. Never install two competing copies of the API.
4. Open Extension Options after loading a game. Under GalNet, toggle Mute bulletin notifications. If the menu is missing, verify dependencies and API initialization; upstream notes a save/reload or /reloadui may be needed on existing saves.

The switch defaults to off (notifications enabled). The documented Simple_Menu_Options callback receives 0 or 1, including the initial registration. The upstream API owns its stored option; the companion mirrors it into one scalar. The patch changes only the notification condition inside News_Bulletin. Native Messages, startup announcement, events, counters, timer and economic hooks are unchanged. Native inbox notifications may still appear. No Lua, DLL, additional timer or scan. The companion's patch target uses the actual Core folder name, not merely its extension ID. Removing the companion removes its patch on the next load; test on a copied save first. No core-to-API references.

## Validation

Source-level selector review against RC14 XML and the earlier upstream Simple_Menu_Options review. Verify exactly one selector match, and notification gating only. Engine loading, save/reload, UI registration, different API distributions and uninstall behaviour remain untested. Test Core without companion, then with companion and switch off/on. Compare native Messages articles and ticker headlines; check debuglog for patch or callback errors. No bundled third-party code or assets.

Source references: https://github.com/bvbohnen/x4-projects/blob/master/extensions/sn_mod_support_apis/md/simple_menu_options.xml and https://github.com/bvbohnen/x4-projects/blob/master/extensions/sn_mod_support_apis/content.xml
