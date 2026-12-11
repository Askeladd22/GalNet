# Changelog

All notable changes to GalNet are recorded here. Entries are ordered by development chronology, because historical manifest versions were not monotonic. Dates are Git commit dates unless otherwise stated. Unreleased changes are not a validated release.

## Unreleased — December 2026

**Target:** next version to be assigned after runtime validation. The historical manifest already used 115, so the next public release must use a higher integer (proposed 116 / 1.16). Current development manifest remains 110.

### Added
- A repeatable battle acquisition test protocol covering local and remote NPC engagements, station losses, non-combat removals, SETA and save/reload.
- An opt-in killer-side diagnostic comparison using the native event_object_killed_object event. This writes BattleCompare records only; it does not feed scores or publish news.
- A dedicated changelog, an English project README and documented limitations.

### Changed
- British English editorial and settings copy (348 distinct literals, 511 occurrences; positional placeholders preserved).
- English extension metadata; no claim of support for other editorial languages.
- The redundant raw battle probe was removed; detailed battle traces are opt-in.
- Destruction traces now identify kill method, parent-killed flag and game age.
- Self-test wording now describes sample output, rather than claiming that synthetic entries verify live event acquisition.

### Fixed
- Removed invalid object-property reads from event.param2 (kill method).
- Removed attacker-sector inference when the victim sector is unavailable.
- Clarified the missing-victim-faction rejection reason.

### Research and attribution
- Compared explicit object-group subscriptions in Event Driven News and DeadAir against GalNet's unscoped battle listeners; runtime comparison remains pending.
- Added upstream credits and the original Event Driven News MIT notice; recorded the need for a historical code provenance audit.

### Installed-game contract corrections
- Replaced 1,217 occurrences of cue-relative namespace.static state access with a single explicit shared cue owner; previous cue-scoped save state may not migrate.
- Replaced unscoped battle subscriptions with a persistent group, initially tested as a manual sector cohort and subsequently changed to automatic registration. The killer-side probe is diagnostic only.
- Corrected the freighter hook to match the installed vanilla miner-role assignment exactly once.
- Documented the mandatory -scriptlogfiles launch option and corrected the mission-event cue namespace in the source comment.
- Verified 568 vanilla destruction/killed-object event declarations and all five targeted diff selector matches after the freighter correction.

### Event integrity and optional UI
- Removed the credit-delta mission polling loop, its state and three tuning parameters. Mission reports now require an explicit signal containing non-empty headline and body strings.
- Captured the desk-voice library return value explicitly at all four remaining call sites.
- The scoped battle detector now rejects parent destruction, unconfirmed combat methods and invalid faction pairs before writing trend/profile records or changing battle scores. The documented low-attention attack method remains eligible.
- Avoided redundant settings initialisation on each tracked destruction; initial registration initialises settings before populating the group.
- Defaulted fictional rumours to off for newly initialised settings; existing choices are preserved.
- Clarified that SirNukes provides optional configuration, not simulation events. Automatic registration no longer depends on the menu.
- No new dependencies or in-game tests performed.

### Automatic battle acquisition
- Populate a persistent object group across the galaxy at initialisation and game lifecycle events, including docked and undocked operational S/M/L/XL ships and stations.
- Maintain ship membership from job activation, God creation and construction events. Track operational stations through the vanilla 'init station' signal.
- Rely on engine-managed removal of destroyed objects. No periodic galaxy-wide membership scan.
- Removed the manual registration menu action and its dispatch. SirNukes remains optional for configuration.
- Keep the existing victim-side publication path and a diagnostic-only killer-side listener. Non-job ships created outside these events and any missed station signals remain coverage risks until tested.

### Battle tracker performance
- Consolidated full group refresh to the documented universe-generated event (new game and save load); removed the separate initial, game-started and game-loaded refresh paths.
- Removed sorting and sweeping the entire battle report table from every accepted destruction. Expire the affected record on access and move the full expiry check into the existing 15-minute decay pulse. Inactive records may now expire at the next maintenance tick rather than at an unrelated loss.
- Use unsorted keys for maintenance; ordering does not affect per-record decay.
- Check settings before instantiating the destruction-processing actions and reuse the per-event trace flag.
- Removed unused victim-faction counters, sector references and ranking entry references from new trend records. Existing saved fields may remain until their records expire.
- No change to group coverage, supported classes, scoring weights or editorial thresholds. No runtime FPS, memory or save-size measurement yet.

### Dead code and duplicate state
- Deleted 39 unused local variables, including unused ticker formatting, DeadAir loss breakdowns, strategic intermediates and unused player/Headhunter checks. Removed 99 assignment/cleanup actions and three now-empty conditions.
- Removed the write-only Recent news table (LastByKey remains the deduplication owner), the unused duplicate Current war-history snapshot (Previous remains the comparison owner), and the unused per-side battle score counters (total score remains the publication input).
- Total reduction for this pass: 142 MD lines. No new dependencies, no removed cue or library entrypoints, no changed event registrations or publication actions.
- Old saved records may retain unused fields until replaced or expired. No migration of external consumers is claimed; direct third-party access to private cue variables is unverified.
- Static reference and structural checks passed; no runtime validation performed.

### Scheduler and editorial consolidation
- Converted three fixed 15-minute self-signalling loops (battle decay, strategic wars, war history) into native Mission Director periodic cues using checkinterval. Removed the three associated running flags, manual startup signals, action delays and self-signals; first-run timing and saved-cue migration require runtime verification. Four variable-period loops remain unchanged because the installed schema requires constant checkinterval values.
- Consolidated nine identical news-key pruning blocks into one private library; preserved the 30-minute cleanup gate and 60-minute expiry, and removed unnecessary key sorting.
- Removed four duplicate initialisers of the built-in desk-name registry and its unused fallback. The existing resolver remains the single source of names for all five built-in categories. Custom external mutation of the retired private registry is not supported or tested.
- This pass removes 154 net MD lines. Existing cue names, battle event subscriptions and publication actions are unchanged. Static checks passed; no in-game or full-schema validation performed.

### Market and optional-backend data reduction
- Removed 21 unused field slots across market signal records, sector/ware/faction aggregates and digest state; preserved scoring, selection thresholds, relevant lists and buffer cap. Append each signal once after calculating its final score rather than writing its score twice.
- Trimmed 12 unused fields from DeadAir strategic/history snapshots and removed the unused private bounty-mode mirror.
- Both optional DeadAir periodic cues now require the backend table before instantiating actions. If the backend disappears, the last snapshot is retained rather than replaced by empty data; reappearance behaviour remains untested. When the backend exists, disabled editorial modes still maintain snapshots to preserve comparison semantics.
- Removed 43 net MD lines in this pass. No new dependencies or change to battle subscriptions/publication actions.
- The aggregate lifetime problem identified here is addressed in the bounded market batches change below. Old saves may retain unused fields until reset or replaced. No full schema or runtime validation.

### Bounded market batches
- Fixed aggregate/list divergence: individual signals are no longer evicted independently of the sector, ware and faction totals. Reuse the existing 80-signal capacity and 90-minute lifetime defaults.
- Expire the entire batch before accepting new signals or selecting a digest, even when publication is blocked by editorial cooldown. At capacity, retain the batch and ignore subsequent signals until publication or expiry. This deliberately sacrifices some coverage during bursts; it does not claim lossless ingestion. The publisher keeps its existing 15-minute cadence.
- Reset the signal list and all three aggregates together; preserve publication cooldown maps.
- Skip ware/faction and secondary sector selection passes after an earlier candidate has been selected; retain first-match priority and thresholds.
- Removed dead requester-name calculation. Focused source checks and an executable JavaScript policy model passed (fill, saturation, expiry, reset); no MD runtime execution. Existing inconsistent saved batches may persist until reset or expiry. Disabled-mode batches are checked on reactivation; cooldown-map size and runtime coverage still require investigation.

### Cooldown lifecycle and redundant claim removal
- Removed the cross-channel claim library, its private state writes, tuning parameter and single caller. The only internal caller was the battle renderer, and same-channel claims were always accepted. Actual battle logbook deduplication remains unchanged. External access to undocumented private state is not verified; old saves may retain unused state.
- Prune seven timestamp maps (three market digest cooldowns, market footer, industrial/defence source keys and battle logbook) in the two existing 15-minute maintenance cues. Expiry uses the same strict age comparison and duration as the original eligibility checks; no new periodic cue or galaxy scan. The market cleanup also runs while publishing is disabled, without initialising absent maps.
- Removed 43 net MD lines in claim retirement; added 66 in explicit bounded-lifecycle maintenance (net +23 this pass). Other cooldown tables and battle-record timestamp semantics need separate review.
- Static checks and 15 cases in a JavaScript cooldown reference model passed; no X4 runtime or complete schema validation. Older unused fields in saves are not migrated or purged.

### Battle and chronicle lifetime corrections
- Separate the last actual loss timestamp from the score-decay cursor. Reuse one decay routine on maintenance ticks and before adding a new loss; inactivity expiry remains 60 game minutes (strict greater-than boundary), independent of decay. No new timer.
- Existing records without a decay cursor initialise it from their saved LastUpdate; older builds may have advanced that timestamp during decay, so historical loss times cannot be recovered exactly.
- Start a fresh chronicle episode after resolution or the configured silence interval, resetting the count and publishing its opening. Prevent escalation after the silence threshold. Chronicle counts describe recorded battle reports, not a census of all independent engagements. Adjusted UK English text accordingly.
- Check the existing chronicle history cleanup threshold before insertion using >=; it still only removes resolved records, so this is not a hard cap on concurrent active episodes. Remove the unused LastStageEmittedAt field.
- Net +7 MD lines; 10 battle and 7 chronicle reference-model assertions passed, alongside focused source checks. These are not Mission Director runtime tests; table-parameter mutation, timer ordering and old-save behaviour require engine verification.

### Validation status
- Static scope and placeholder checks completed; installed XSD contracts and XPath anchors inspected. Full schema compilation timed out; game XSD validation and in-game execution remain pending.
- Registered-group delivery and metadata availability for both destruction event streams remain unverified. The unscoped listeners violated the installed XSD documentation.
- Existing saves may contain Italian display-derived keys, sentinel values and archived stories. Test a backed-up save before releasing. The development merge is not a runtime validation.

## 1.10 (manifest 110) — April 2026

Manifest date: 14 April 2026. Recorded in Git by 29 April.

- Removed native bridge in favour of Mission Director-only execution.
- Centralised tuning and editorial desk resolution.
- Added battle publication claim mechanism and combat quiet-mode visuals.
- Added market digests, settings UI revisions and synthetic self-test.
- Added a versioned welcome headline and reduced raw-probe logbook spam.
- Added mission-feed and desk-voice work in the 30 April commit.
- Removed local backup and agent files from Git.

References: [29 April market/settings commit](https://github.com/Askeladd22/GalNet/commit/ba320cc7), [30 April feature commit](https://github.com/Askeladd22/GalNet/commit/c80a2ca8), [30 April cleanup](https://github.com/Askeladd22/GalNet/commit/dd9ed673).

## 1.09 (manifest 109) — 12 April 2026

Manifest date: 3 April 2026.

- Repository reorganised: previous UI, text and script directories removed or replaced; updated Mission Director and AI-script implementation uploaded.
- Manifest version decreased relative to the original March snapshot. No complete release notes were present in the inspected historical record.

Reference: [April upload](https://github.com/Askeladd22/GalNet/commit/30c795a6).

## 1.15 (manifest 115) — 25 March 2026

Manifest date: 21 March 2026.

- Initial repository snapshot and README.
- Manifest described an editorial newscast covering military, economic, political and faction events, with throttled notifications and logbook integration.
- This is a historical development snapshot; the manifest's advertised features are not independent proof of runtime functionality.

Reference: [initial upload](https://github.com/Askeladd22/GalNet/commit/2e18cb14).

## Versioning policy

- Keep new work under Unreleased until validated.
- On release, update content.xml version/date, the in-game welcome version and the README badge together.
- Move the completed entries under the release version and date.
- Record breaking changes, known limitations and save compatibility explicitly.
- Never reuse or decrease an already used public version number.
