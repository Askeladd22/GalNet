# GALNET — Core 1.16 RC1

A minimal British-English acquisition test build for X4: Foundations. This is a release candidate, not an engine-validated stable release. The previous full implementation remains on main.

## What it reports

- Combat: attributed ship and station losses, including the documented low-attention attack method. No inferred attacker, fictional battle or casualty score.
- Territorial control changes.
- Market: priority transport, factory requests and actual production pauses from the vanilla economy scripts. These are economic actions or requests, not proof of market-wide shortage or surplus.
- Industry: station expansion signals.
- Security: station hacking reported by the existing piracy hook.

Every published report uses the native logbook (tips) and notification. Fixed global cooldowns per channel: ships/stations 3 game minutes each, market request types and industry 10, piracy 5; territory unthrottled. Suppressed events are logged for diagnostic comparison, not queued. The first accepted event in a window wins; this is intentionally lossy.

One native object group for existing operational S–XL ships and stations, refreshed at universe generation; lifecycle events add new objects. Separate sector group. No periodic galaxy scan, timer, digest, war chronicle, synthetic rumour, player profile, DeadAir, UI API or external dependency. Registry cost and event coverage are not yet measured. Script-created ships not covered by the registered lifecycle events may be missed.

## Install

Download the ZIP for this branch, extract it, and rename the extracted directory to `GalNetCore`. Place it in `X4 Foundations/extensions/GalNetCore` so content.xml is directly inside it. Disable the previous GalNet extension, do not enable both. Use a new game or a separate copy of a save; there is no migration from the old script/extension ID. Do not overwrite your main save.

Start with Steam launch options:

`-debug scripts -logfile debuglog.txt -scriptlogfiles`

Look for the uplink-online notification and logbook entry, then for `[Ready]` with nonzero object/sector counts in `logs/gnn/galnet-core.log` under the X4 user-data directory. Observe local and remote combat independently, market requests, ownership changes, industry and piracy. Compare `[Combat]`, `[Market]`, `[Territory]`, `[Industry]`, `[Piracy]`, `[Published]`, `[Suppressed]` and `[Rejected]`. No observation is not proof of a missed event. Record game build and DLC/mod list. Report galnet-core.log and debuglog.txt, plus observed events. Diagnostic logging may add overhead; disable the launch flag after the test.

## Scope and credit

This branch intentionally removes the advanced features rather than maintaining two code paths in the same mod. Main preserves earlier work. See THIRD_PARTY_NOTICES.md for Event Driven News and upstream references. No extracted game files are distributed.
