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
