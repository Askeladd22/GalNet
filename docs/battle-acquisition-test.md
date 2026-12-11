# Battle tracker — acquisition baseline

**Status:** source contract and vanilla XPath comparison complete; bounded diagnostic build ready for in-game testing. Not a release or a galaxy-wide battle tracker.

## Evidence from installed X4 reference (11 December 2026)

The supplied base-game reference archive contained 582 files; the original assets are not included in this repository. Installed executable build number and DLC catalogues were not supplied.

| Source | Finding |
|---|---|
| libraries/common.xsd:7155–7165 | Object event source requires object if group is not supplied. |
| libraries/common.xsd:1027–1035 | Existing groups can be empty, and members can be added/removed after registration. |
| libraries/common.xsd:13910–13922 | Destroyed-event payload: victim, killer, kill method, parent-killed flag. |
| libraries/common.xsd:14445–14457 | Killed-object payload: killer, killed object/component, kill method. |
| libraries/common.xsd:26000–26040 | debug_to_file requires -scriptlogfiles and writes below the game logs directory. |
| libraries/md.xsd:1052–1080 | Root cue default namespace is static; child cues inherit parent namespace by default. |
| libraries/scriptproperties.xml:2194–2220 | .static means instantiating cue if applicable, otherwise null; it is not a shared global data store. |

Across the extracted 221 MD and 178 AI XML scripts: 453 MD destroyed-event declarations (316 object, 137 group), 109 AI destroyed-event declarations (94 object, 15 group), and six MD killed-object declarations (all group). No unscoped declaration among these 568 occurrences.

Vanilla examples include md/setup.xml:1042 and 1056 (killer-side group subscriptions) and md/rml_protect_object.xml:303 and 336 (victim-side group subscriptions). [Event Driven News](https://github.com/mr-jonesandme/x4f_event_driven_news), [DeadAir Dynamic Wars](https://github.com/DeadAirRT/deadairdynamicwars), and [DeadAir Scripts](https://github.com/DeadAirRT/deadair_scripts) also use explicit groups for their tracked objects. See [third-party notices](../THIRD_PARTY_NOTICES.md).

The old freighter XPath matched zero nodes in md/factionlogic_economy.xml. The new selector matches the miner-role assignment at line 2081 once, within the valid JobZone branch. The other three economic selectors matched once (2944, 2277, 2293), as did the piracy selector (aiscripts/move.hack.station.storage.xml:191). This establishes anchor existence, not signal delivery or semantic correctness at runtime.

## Development experiment

The shared state now explicitly belongs to md.Event_driven_news.GNN_Init_Settings. No automatic global fleet scan. The new GNN_Battle_Watch creates one initially empty group. Register a fixed cohort of operational S/M/L/XL undocked ships and stations in your current sector using the settings action. Both victim-side and killer-side listeners refer to that group. The raw duplicate probe was removed; the existing victim-side tracker still processes scoped events and the killer-side listener only logs comparisons. Objects can leave the original sector; the group follows object identities, not geography. New arrivals, newly built objects and previously docked ships are not automatically registered. Registering again replaces the cohort. This deliberately incomplete battle coverage is for validation only.

## Test protocol

1. Use a backed-up save. Install SirNukes Mod Support APIs to access Settings > GNN. Test the branch diagnostics/battle-event-contract in a separate game extension folder; disable any other GalNet copy.
2. In Steam launch options set `-debug scripts -logfile debuglog.txt -scriptlogfiles`. All three flags matter for collecting the available logs.
3. Enter a contested sector (for example Hatikvah's Choice I). Enable GNN, Battle tracker, Battle debug trace and Debug mode Battle only or Full.
4. Select Diagnostics > Register current sector for battle test. Verify a [BattleWatch] Register line with a non-zero member count and roster in gnnlog.log. If absent, investigate initialisation/menu routing before assuming missed destruction events.
5. Observe a known tracked ship loss locally. Record the victim ID, killer if known, sector, game age and evidence independently of GalNet. Leave the sector without re-registering, and observe a subsequent loss involving a registered object remotely. Use map observations where possible, noting the limits of independent observation.
6. Compare TrackDestroyed.EntryRaw and BattleCompare. The victim must belong to the cohort to expect a victim-side event; the killer must belong to it to expect a killer-side event. Do not treat unregistered objects as missed events. The two sets of eligible events need not be identical.
7. Test noncombat removal, station loss, SETA and save/reload where possible. Record unavailable cases as untested. Repeat registration after reload only if intentionally starting a new cohort; record it.
8. Send gnnlog.log and debuglog.txt plus the exact X4 version/build and enabled DLC/mods. Search the X4 user-data logs directory for gnnlog.log; the file resides beneath logs/gnn, not the save directory. Turn debugging off afterwards.

## Interpretation and release gate

- No raw trace for an independently observed registered loss: investigate subscription, cue lifecycle or engine coverage.
- EntryRaw followed by NoSector, NoVictimFaction, DestroyedObjectNoData, UnsupportedClass or NoEnemyFaction: acquisition data or filter issue.
- Accumulate with ScoreBelowThreshold: event received, editorial threshold not met.
- Accumulate or Update without publication: investigate renderer, deduplication and cooldown.
- The killer-side probe neither publishes nor modifies scores. Test whether metadata remains available and which event arrives in each attention regime.
- Do not infer the victim sector from the attacker or treat kill method as an object.
- Do not claim galaxy-wide coverage or merge until local and remote cohort tests, registration lifecycle and shared-state behaviour have been confirmed. Next assess how to maintain membership without unnecessary global scans.
- Check settings propagation, duplicated publications and old saves. Saved cue-scoped variables may not migrate to the new shared owner; old Italian display-derived keys may remain. No migration guarantee.
- Static checks and source comparisons passed. Full XSD compilation/validation and MD runtime execution have not passed yet; the local schema compilation attempt timed out. XML tag nesting is not equivalent to XSD or engine validation.

## Event classification policy

The raw destruction trace is recorded before classification. Parent destruction is rejected. Combat methods provisionally accepted from the installed common.xsd enumeration are hitbyareadamage, hitbybomb, hitbybullet, hitbymine, hitbymissile and lowattentionattack. The last is explicitly documented as an attack in low attention. Unknown, collided, contextkilled, removed, selfdestructed and other methods are not automatically treated as hostile losses. This is a conservative classification policy, not proof of the actual payloads received in every scenario. Compare rejected traces and revise only with observed evidence.

A missing, ownerless or same-faction attacker/victim pair is rejected before trends, profile output or score updates. The method is not inferred from other object properties.

SirNukes is optional for the core, but the development build's manual registration button uses its Simple Menu API. No new UI dependency is needed for a future automatic detector. The synthetic self-test is a presentation check, not an acquisition test.
