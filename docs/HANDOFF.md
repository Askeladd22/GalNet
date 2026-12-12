# GalNet — development handoff

Updated 2026-12-12. Active branch: main. Core version 1.33 RC18 (133), not stable.

## RC18 — ticker presentation

User screenshot shows three cyan multiline leads crowded into the cockpit HUD. Add native TextDB ARGB colour prefixes and explicit reset on ticker only, compact one-fact leads, and a market quote matching the first report item (no new search or changed selection threshold). Separate combat role breakdown into lines in Messages. Target two visual lines per lead but do not truncate names or promise a pixel cap. Explicitly test on bright and dark backgrounds, HUD and activity ticker, and verify no raw colour escape or TextDB error. RC17 aggregation and RC16 newline fix are not yet runtime-accepted. Preserve the existing five publishers, eight-second notification duration, single timer and companion mute selector. Static checks: both catalogues 65 IDs with identical placeholders, 11 closed colour spans per language, event and search statements unchanged, five publishers. Python suite not executed by remote connector; game test still open.

## RC17 — March feature recovery: combat editorial slice

Recover the useful Battle_Track_Loss idea from March commit 6c9ea9ab without its scans or recruitment inference. Aggregate already accepted attributed destruction events in the existing bulletin table by sector and victim faction; native primarypurpose identifies combat, trade, mining; other/unreadable explicitly counted. One per-window sector/faction summary, title and ticker identify the most affected recorded sector, report top victim faction across observed sectors and breakdown. Ties are described as among the most affected; no claim of an active battle or invasion, nor faction intent. Counters are keyed by sector/faction references and discarded at the existing reset; no extra timer, event subscription, universe query, UI, or persistent history. For an upgraded save, any pre-RC17 buffered events remain in the global totals but are not assigned invented sector/faction detail; use fresh game/logs for acceptance. CombatSummary checks reconcile ship, station, sector and faction totals on full windows. New text IDs 58–62 in both languages; companion unchanged. Native table syntax checked against Egosoft MD guide, engine semantics and purpose classification need runtime proof. RC16 newline fix, naval classification, route access remain open. Next recovery: dynamic market headlines, meaningful diplomatic operations and regional trends after runtime validation.

## RC16 — TextDB line breaks and runtime gate

RC15 is installed in the new debug log (extension version 1.30). Existing cumulative core log has no new Ready because the save retained the active cue; do not identify installed build solely from an old Ready marker. Two completed windows at age 1511.498 and 2111.5 published 3 articles and 3 ticker entries each. First window had one stored ReadText9072813-19 example (likely RC14 buffered state); second resolved the same template correctly. No new readtext lookup failure in debug. 17 startup TextDB newline errors across IDs 38,44,48,53,55: use native literal backslash-n escapes instead of XML numeric newline entities in both catalogues; retain all IDs and placeholders. See Egosoft Breaking Changes docs for escaped newline text conversion. Add catalogue and log regression checks. Optional companion is unchanged (compatible shared IDs). No acquisition changes. Retest on fresh logs/new game to establish Ready=131 and no page errors. Carrier/battleship flags remain false on Zeus E, Colossus E, Guppy and Asgard; investigate separately. Route raw Gross=13598793 corresponds to ~135987 credits, not 13.6 million. Route accessibility still unproven.

## Goal and scope

Native event-driven journalism for X4 Foundations: the game generates facts, GalNet reports them, the player decides. No artificial simulation, fabricated events or speculative causal claims. Keep KISS, YAGNI, DRY, bounded acquisition, no synthetic fallback. Core independent of SirNukes; companion optional. English and Italian articles, original correspondents, native Messages.

## Baseline and evidence

- Core RC10: [3b100ab](https://github.com/Askeladd22/GalNet/commit/3b100abf05c5024458ab140c2388bc666c95a733). Earlier RCs form its history. Previous full implementation: [368a0eb](https://github.com/Askeladd22/GalNet/commit/368a0eb439033fd6bc8477e983395cc8394c7c42). Do not restore its legacy pipeline indiscriminately.
- Optional companion: [151d81c](https://github.com/Askeladd22/GalNet/commit/151d81c62d2c37a297236ec405cac21d59afe277), forked from RC4, merged with RC10 as a separate extension. The Core files remain unchanged.
- See README.md and CHANGELOG.md for implemented acquisition paths, limits and known uncertainties. Earlier playtests confirmed combat/low attention and piracy; this does not establish RC10 regression freedom.
- Merge checks: exactly one notification selector target, five native incoming-message actions, one ten-minute cue. Runtime, installed XSD and option registration not tested. No background agent or external CLI executed.

## Phase 0 progress — 2026-12-12

Main is the only remote branch. The diagnostic checker was hardened; synthetic regression suite executed locally (three unittest methods, 17 negative subcases and two positive scenarios). No game MD changed. Run `python -m unittest discover -s tools -v` before using the checker on fresh runtime logs.

Public source cross-check: the X4 9.00 command catalogue documents event_object_built_ship (builder, ship, build task), event_build_added (generic build task), and find filters canbuildships/hastradeoffer. The public schema type index documents find_buy_offer excludemissions. These references confirm command/filter contracts, not MD expression semantics or actual event delivery. See https://chemodun.github.io/x4/modding-support/scripting-md-libraries-map/script-commands/ and https://x4wiki.com/en/pages/schema-booleanexpression-1c6e91c7 . Do not infer queue blockage from the generic task event.

Next gate: fresh paired Core/debug logs with at least two completed bulletins and installed schema/property reference; no direct access to local X4 or its schemas in this session. No new feature before that evidence. The checker cannot establish that both logs came from the same run; use fresh files from one session.

## Phase 0.2 — RC11 test gate

Market diagnostic now distinguishes returned offers, invalid payloads, missing cargo fields, invalid stock/target and usable stock. One MarketProbe line per bulletin, no extra market query, event subscription or timer. Validator requires scan/probe/bulletin sequence and reconciled counters. Existing price validation consolidated. Public find_buy_offer schema confirms optional tradepartner, not runtime semantics. See README RC11 for exact test sequence.

The Python regression suite was executed in the local container on the exact file contents (verified Git blob hashes); 3 unittest methods cover 24 synthetic scenarios. The GStack workflow was used as guidance; the native CLI and X4 runtime were not available. No agent is running asynchronously.

Historical RC11 test instruction: Core 126 only, fresh paired logs, backed-up save, three game-time windows (30 minutes; checker needs two), inspect first scan and inbox. Stop immediately on errors and send both logs. No diplomacy until the first smoke test is analysed. Exact ship-order state and MD property semantics remain pending.

## Phase 0.3 — first runtime evidence and RC12 fix

User supplied galnet-core(4).log and debuglog(3).txt. Latest Ready marker at line 3385 is Core=126; do not aggregate the older sessions. X4 9.00 (634655), new creative game. Latest recorded age 928.906s; one complete bulletin (600.003s). 11,286 objects, 166 sectors. 442 Combat traces, 57 Piracy traces, 35 ShipyardBuildAdded traces (station-deduplicated per window), 13 ShipBuild traces, all Type=null, no ShipLaunch. 6 Territory raw traces, mostly initial ownership, not confirmed published territorial changes. No MarketTradeProbe/MarketTrade or economy-hook traces. MarketScan: 13 stations, 2 yards, 26 buy/4 sell candidates, no route; MarketProbe: 105 offers, 73 readable, 32 invalid stock/target, 0 bad or missing. First Bulletin: Ships=260 Stations=6 Published=4. No debug error explicitly names GalNet; other mod errors exist, including missing text pages. No UI or performance proof.

Fix only strategic classification using native check_object/match_content shiptype filters (two checks per observed large build); use knownname as display name. No guessed property or fallback. Core 127. Source-level structure checks only for this patch; no installed schema or engine. Market logic unchanged. The fixture version in the existing Python tests is updated to 127; no claim of execution in this session.

NEXT: user test RC12 with fresh paired logs (archive old files); three complete game-time windows; inspect flags, names and launch messages. No diplomacy until regression evidence. Exact ship-order blockage, market routes, trade completion delivery, actual territorial changes and war correlation still unverified.

## Phase 0.4 / Phase 1 pilot — RC13

User screenshots show native Messages articles in two groups ten minutes apart; requested actual HUD footer news. Use native show_notification headlines at existing publication gate (five max); native queue/display remains runtime test. Optional mute selector retained. User explicitly requested further implementation; begin diplomacy with native event_faction_relation_changed, editorial relation thresholds, directional wording, one latest transition in existing foreign-affairs desk. Do not equate relation values to formal treaties. RC12 classification fix preserved; user has not supplied its logs yet.

Next: Core=128, fresh paired logs; three game-time windows; screenshot ticker while menu closed, compare Ticker count and Messages. Inspect Diplomacy only if native transition observed; validate ShipBuild flags/ShipLaunch, market and existing categories. Phase 0 remains OPEN. No schema or runtime validation on RC13; version fixture updated, not executed. No asynchronous agent.

## RC14 — native localisation

User requested Italian in addition to English. All 57 Core/companion player-facing templates and labels now use TextDB page 9072813. English base and L039 Italian catalogue have matching IDs/placeholders; diagnostics and event identifiers remain stable. Companion version 102 requires Core 129. Install t/ with the Core; do not install optional/ inside Core. No runtime tests performed for RC14. Static checks cover reference mapping, placeholders, and unchanged action structure. Existing messages/buffered strings are not translated retroactively.

Previous supplied logs were still Core 126, not RC13. NEXT: install Core 129 with fresh logs and Italian text language, verify native Messages/ticker and no missing page or formatting errors; then test English and optional companion separately. RC12 naval classification and RC13 diplomacy/ticker are still unverified in-game. No new acquisition features in this patch.

## RC15 — TextDB discovery repair

RC14 confirmed by debug extension list and Ready Core=129 at age 1573.957. New log slice ends age 2296.903 (about 12 min); one complete bulletin, Published=3, Ticker Headlines=3. Screenshots confirm native HUD and activity ticker plus Messages delivery; text unresolved. Debug contains 57 Property lookup failed: readtext.{9072813L} entries. Correct filename convention to 0001-l044.xml and 0001-l039.xml, retaining page/entries and MD behavior. Do not claim engine fix until retested. 195 offers, 153 readable stocks, 42 invalid targets/stock, zero missing/bad, 14 stations/2 yards, route gross 1066464 recorded (access not established). 375 Combat traces, 38 Piracy traces, 12 ShipyardBuildAdded traces, 6 ShipBuild traces, all flags false including 3 Guppy named carrier. Native classification is not validated; investigate type taxonomy separately. No Diplomacy observed. Keep scope to TextDB in RC15.

Next: replace installed Core folder, restart X4, fresh paired logs; verify Core=130, newly published text and ticker after one window, then two or three windows for regression. Old stored broken strings may persist. No additional feature before this retest. Filename static check added, Python suite not executed here. See README RC15.

## Current phase 0 — validation and consolidation (OPEN)

1. Obtain fresh RC15 logs from X4 9.00 or record the installed build, DLC and mod list. Use a disposable or backed-up save. Install Core alone first, then test the companion separately.
2. Run `python tools/check_core_logs.py --core-log PATH --debug-log PATH` on at least two completed reporting windows. Review raw logs even if script passes. Distinguish missing event observations from errors and from unsupported API.
3. Validate against the installed md.xsd/common.xsd/scriptproperties.xml and actual vanilla usage. Priority: event_object_built_ship, event_build_added, event_trade_completed, shiptype/macro.name/primarypurpose, canbuildships, find_station filters, find_buy/sell_offer, cargo count/target, list/table mutation and library scope. No guessed replacement APIs.
4. Verify startup, save/reload, high/low attention, actual shortage/surplus/launch, native messages, and no new GalNet engine errors. Measure CPU/event volume on an advanced save; compare against baseline. Verify optional selector and menu registration/off/on/uninstall.
5. Fix reproduced issues in small commits with before/after evidence. Phase 0 exits only when agreed runtime checks pass; absent event categories stay unvalidated. Exact ship-order blockage remains open.

## Backlog after phase 0

| Phase | Scope | Gate |
|---|---|---|
| 1 P0 | Diplomacy and geopolitics: war/peace/alliance transitions, contested sectors | Native observable relationship transitions, no invented treaties |
| 2 P0 | Battles, invasions and fronts | Attribute faction/sector/time; do not infer invasion solely from casualties |
| 3 P1 | Market trends and persistent shortages | Same ware/location repeated observations; bounded history |
| 4 P1 | Industry, shipyards, strategic ships | Native ship-order status/resource evidence before blockage claims |
| 5 P1 | Piracy and regional security | Actual attacks by sector, distinguish victim type |
| 6 P2 | Resources, mining, Tide | Confirm native/DLC availability |
| 7 P2 | Story events and gates | Public completed events only; no spoilers |
| 8 P2 | Editorial reports and priority | Reuse existing timer where appropriate; avoid spam |
| 9 P0 | Performance, compatibility and stable release | Regression evidence and installation tests |

## Suggested skills

- Matt Pocock handoff: update this concise handoff after verified work.
- Safe Refactor / Simplify Codebase: identify and prove redundant ownership before deleting; preserve working paths.
- Caveman Review / ECC: focused bug and architecture review; use findings as hypotheses until verified.
- GStack Build Check: execute available real checks; report missing runtime honestly.
- Game Design Lab: only for player-facing information value and editorial priorities.

## Working rules

Work from main with small scoped commits; no new permanent RC branches. Before implementation, inspect current main and latest evidence; after implementation, verify commit and update this file with facts, outstanding risks and next step. Do not declare runtime success from XML well-formedness or reference arithmetic. Preserve the optional companion as its own installed extension. Do not claim a fresh agent is running unless a real agent runtime is available.
