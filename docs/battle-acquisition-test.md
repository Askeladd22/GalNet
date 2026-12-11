# Battle tracker — acquisition baseline

Status: static contract corrected; in-game validation pending. Do not treat logbook output or the synthetic self-test as evidence of actual event coverage.

## Contract
References: [X4 9.00 destroyed-event contract](https://x4wiki.com/en/pages/api-mdevent-event-object-destroyed-31ba2d1a) and [script command index](https://chemodun.github.io/x4/modding-support/scripting-md-libraries-map/script-commands/).
Cross-check against the installed game's common.xsd / md.xsd before declaring version compatibility.
- event.object: victim; its sector, class and ownership must be observed.
- event.param: killer; ownership must be observed.
- event.param2: kill method (not an object).
- event.param3: parent-killed flag.
Missing victim sector is a rejection, not inferred from the killer's sector. Record kill method and parent-killed flag without filtering them until their actual values and semantics are verified.

## Independent killer-side probe

The native `event_object_killed_object` event is documented with killer in event.object, victim in event.param and kill method in event.param2. The development build listens to it only for comparison in battle/full debug with Battle debug trace enabled. It writes one [BattleCompare] line per received event; it does not update scores or publish news. Global delivery and metadata availability remain unverified.

Correlate [BattleCompare] with TrackDestroyed.EntryRaw by game age and victim/killer identity. Classify matching events, destroyed-only events and killed-only events separately. A killer-side event is a candidate alternative source only if it yields reliable victim data and demonstrates coverage in the required scenarios.

## Test protocol
1. Keep a backup of the save. Record exact X4 version, DLCs, active mods, save and test context. Use the same save/settings for comparison against main (dd9ed673).
2. Start X4 with `-debug scripts -logfile debuglog.txt`. In GNN Settings enable master, Battle Tracker, Debug mode battle or full, Battle debug trace. The settings menu requires SirNukes Mod Support APIs.
3. In a separate test save observe at least one independently confirmed destruction in each available scenario: player kills NPC in current sector; NPC kills NPC in current sector; NPC kills NPC in a remote sector (use an independent visible observation such as map/owned asset report, note its limitations); station destruction; noncombat removal; repeat after save/reload; SETA. Note game age, victim, killer if known, sector and source of independent observation. Do not count unobserved battles as missed events. Record unavailable scenarios as untested.
4. Save gnnlog.log and debuglog.txt for each run. Keep each run separate; use the game age field to correlate event traces. Do not use the [SELFTEST] as proof.
5. Turn debug off after testing.

## Diagnose
- No TrackDestroyed.EntryRaw for independently observed destruction: acquisition/cue subscription or engine coverage problem.
- EntryRaw then Drop/NoSector, NoVictimFaction, DestroyedObjectNoData, UnsupportedClass or NoEnemyFaction: acquisition data or filter issue; review raw fields.
- Accumulate then ScoreBelowThreshold: detected and aggregated, not a missing event.
- Accumulate/Update but no Publish: inspect editorial filters and cooldown separately.
- RawProbe is sampled (2 game minutes); use TrackDestroyed.EntryRaw for event-level counts.
- Compare counts and correct attribution per scenario; report missed/incorrect and unknown separately. Never infer the attacker or victim sector from unrelated fields.
- Gate: no new MD runtime errors, each independently observed supported kill has correct sector and victim/killer attribution or an explicitly documented limitation, noncombat removals and parent kills are checked for false positives, no new duplicate publications. Do not merge until the relevant test scenarios pass.

## Next decision
If the event arrives but victim metadata is unavailable, inspect vanilla destruction-related scripts and documented pre-destruction events to identify a justified source. If the event never arrives remotely, investigate low-attention simulation separately. Do not add a polling or native bridge without evidence.

## Localisation regression check

Test an English game and an existing backed-up 1.10 save. Check the welcome text, all desks, menu, footer, sample output and market digests. Historic stories may remain Italian. The English pass translated display-derived keys and missing-data sentinel strings consistently in code; persistent buffers and deduplication keys from older saves may still contain Italian values. Do not claim migration compatibility until these are tested.

## Upstream comparison — 11 December 2026

- [Event Driven News](https://github.com/mr-jonesandme/x4f_event_driven_news/blob/master/event_driven_news/md/event_driven_news.xml) uses an explicit sector group for ownership changes and targeted economic/piracy signals. It does not establish a general battle detector. GalNet retains the original MD script name and economic/piracy hooks.
- [DeadAir Dynamic Wars](https://github.com/DeadAirRT/deadairdynamicwars/blob/master/md/dynamicwarnews.xml#L6-L61) registers groups for major stations and sector ownership changes.
- [DeadAir Scripts](https://github.com/DeadAirRT/deadair_scripts/blob/master/md/deadairdynamicuniverse.xml#L927-L976) tracks participating factions with explicit military, civilian and station groups and adds newly activated job ships. This is a credible alternative to the unscoped listener, not proof that the latter fails.
- [Chem O'Dun](https://chemodun.github.io/x4/modding-support/scripting-md-libraries-map/script-commands/) documents the event payload; actual global delivery must be established on the installed build.

Next experiment: after examining local XSD definitions and vanilla examples, compare the unscoped victim and killer traces with an explicitly registered, bounded group in a controlled sector. Record membership, independently observed destructions and data availability in high and low attention. Do not add a galaxy-wide persistent fleet registry until measurements justify it. Check membership updates for built/job-activated ships and stations. Do not publish from the experimental listener.

## Local reference extraction

Use the official Egosoft X Catalog Tool (Steam X Tools or [Egosoft download](https://www.egosoft.com/download/x4/bonus_en.php)). Extract base-game numbered catalogues in ascending order into a separate directory, filtering MD, AI scripts, XSDs and scriptproperties HTML. Keep DLC catalogues separate. Inspect the effective vanilla versions of factionlogic_economy.xml and move.hack.station.storage.xml and all relevant XSD includes. Verify the selectors against the effective XML; an XSD pass alone cannot establish that diff selectors match. Keep extracted game assets out of the public repository. Record the exact installed game build.
