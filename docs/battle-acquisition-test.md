# Battle tracker — acquisition baseline

**Status:** source contract and vanilla XPath comparison complete; automatic galaxy-wide registration implemented; runtime coverage and performance unverified. Not a stable release.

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

## Development acquisition design

The shared state explicitly belongs to md.Event_driven_news.GNN_Init_Settings. GNN_Battle_Watch creates one persistent group. The universe-generated event refreshes its membership from operational S/M/L/XL ships (docked and undocked) and stations. The installed common.xsd documents this event at game start and save load; other startup refresh paths were removed to avoid redundant enumeration. Both victim-side and killer-side listeners refer to that group. The killer-side probe only records comparisons. The engine removes destroyed objects automatically (common.xsd:20798–20808).

Membership is maintained without a periodic galaxy-wide scan:

| Event | Payload | Reference |
|---|---|---|
| event_job_ship_activated | event.param = job ship | common.xsd:17291; md/encounters.xml:37 |
| event_god_created_ship | event.param = ship | common.xsd:14815 |
| event_object_built_ship | event.param = operational ship; event.object = builder | common.xsd:12428 |
| event_object_signalled, 'init station' | event.param2 = station | md/inituniverse.xml:162–178; aiscripts/build.buildstorage.xml:36–43 |

The construction listener subscribes to builders already in the group. God-created ships are admitted only when operational; job activation and construction cover additional cases. Direct script-created ships, non-operational objects becoming operational without these events, and unannounced stations may still be missed. Group delivery, initialisation ordering, memory and runtime cost are unverified.

## Future runtime test protocol

Deferred until requested by the maintainer. The development branch can be integrated without declaring a stable release.

1. Use a backed-up save and enable only one GalNet copy. SirNukes is optional for core operation; use its settings menu to enable detailed diagnostics for the comparison.
2. Launch with `-debug scripts -logfile debuglog.txt -scriptlogfiles`.
3. With Debug mode Battle only or Full and Battle debug trace enabled, check for [BattleWatch] Refresh lines at initialisation/load, and non-zero membership. No sector-registration button is required.
4. Observe independently confirmed local and remote losses, new job ships, newly built ships and stations, station destruction, non-combat removal, SETA and save/reload. Record victim ID, killer if known, sector, game age, game version and active DLC/mods. Note the limitations of independent observations.
5. Compare TrackDestroyed.EntryRaw and BattleCompare. The victim must belong to the group for the victim-side event; the killer must belong for the killer-side event. If coverage is missing, distinguish absent membership from absent event delivery.
6. Compare normal operation with and without SirNukes, record settings propagation and script errors, and measure group size, initialisation time, save size and frame-time impact in representative games.
7. Save gnnlog.log and debuglog.txt separately for each run. GalNet logs are beneath the X4 user-data logs directory. Disable detailed debugging after the run.

## Interpretation and release gate

- No raw trace for an independently observed registered loss: investigate subscription, cue lifecycle or engine coverage.
- EntryRaw followed by NoSector, NoVictimFaction, DestroyedObjectNoData, UnsupportedClass or NoEnemyFaction: acquisition data or filter issue.
- Accumulate with ScoreBelowThreshold: event received, editorial threshold not met.
- Accumulate or Update without publication: investigate renderer, deduplication and cooldown.
- The killer-side probe neither publishes nor modifies scores. Test whether metadata remains available and which event arrives in each attention regime.
- Do not infer the victim sector from the attacker or treat kill method as an object.
- Do not claim validated galaxy-wide coverage or publish a stable release until local/remote event delivery, registration lifecycle, performance and shared-state behaviour have been confirmed. The development merge does not waive the release gate.
- Check settings propagation, duplicated publications and old saves. Saved cue-scoped variables may not migrate to the new shared owner; old Italian display-derived keys may remain. No migration guarantee.
- Static checks and source comparisons passed. Full XSD compilation/validation and MD runtime execution have not passed yet; the local schema compilation attempt timed out. XML tag nesting is not equivalent to XSD or engine validation.

## Event classification policy

The raw destruction trace is recorded before classification. Parent destruction is rejected. Combat methods provisionally accepted from the installed common.xsd enumeration are hitbyareadamage, hitbybomb, hitbybullet, hitbymine, hitbymissile and lowattentionattack. The last is explicitly documented as an attack in low attention. Unknown, collided, contextkilled, removed, selfdestructed and other methods are not automatically treated as hostile losses. This is a conservative classification policy, not proof of the actual payloads received in every scenario. Compare rejected traces and revise only with observed evidence.

A missing, ownerless or same-faction attacker/victim pair is rejected before trends, profile output or score updates. The method is not inferred from other object properties.

SirNukes is optional for the core; the automatic detector does not require the Simple Menu API. The menu is useful for diagnostic settings. The synthetic self-test is a presentation check, not an acquisition test.

## Performance review

The group tracks native object references, not separate simulated ships. Neither its storage cost nor engine dispatch cost is known from the schema. Initial refresh has three existing searches (docked ships, undocked ships, stations) and a replace operation; it no longer has multiple refresh entry points. Membership updates do not enumerate the galaxy. The accepted destruction path formerly sorted and swept all B battle records for every loss. It now checks only the affected key for expiry; the existing 15-minute maintenance pulse sweeps B records once per tick with unsorted keys. Other per-event work and native group operations may still have costs. Preserve the 60-minute expiry predicate on the affected record. Periodic maintenance also applies it before decay; expiry of unrelated records is no longer tied to destruction frequency. This is a structural reduction in work, not a measured frame-time improvement. No artificial size cap or faction restriction introduced.

For later profiling, compare the same save and game build with GalNet disabled/enabled, debug off, and representative idle, combat and SETA periods. Record frame-time distribution, startup/load duration, group cardinality, process memory, save size, and independently confirmed event coverage. Do not equate group membership count to CPU cost or claim zero overhead.
