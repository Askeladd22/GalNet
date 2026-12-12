# Changelog — GalNet

## 1.33 RC18 — 2026-12-12

- Colour-code ticker category prefixes using native TextDB escapes with explicit reset; keep ordinary article text uncoloured.
- Shorten combat, political and security leads; show selected market quote quantity and unit price or route gross margin, with report order preserved.
- Separate military loss categories into readable report lines; keep full data and existing publication cadence.
- Add catalogue colour-span regression check. HUD rendering and wrapping still require playtest.

## 1.32 RC17 — 2026-12-12

- Recover sector/faction loss aggregation and military/economic ship breakdown from the March design, using existing accepted destruction events and window reset.
- Dynamic combat title, richer ticker and report; no inferred battles, recruitment or wars.
- Add five bilingual TextDB entries and one CombatSummary line per bulletin; extend diagnostic regression tests.
- No new global scans, timers, event subscriptions, publishers or mandatory dependencies. Runtime acceptance open; use fresh test game/logs.

## 1.31 RC16 — 2026-12-12

- Replace 17 XML newline entities per catalogue with native escaped line breaks; fix 5 affected text entries while retaining IDs and format arguments.
- Regression checks reject decoded newlines in TextDB strings, mismatched escape counts and GalNet page-specific debug errors.
- RC15 runtime confirms native Italian text and multiline HUD; one old buffered example remained unresolved before the next bulletin resolved it. New game/clean log retest required.
- Acquisition and publishing unchanged except Ready version. Optional companion unchanged.

## 1.30 RC15 — 2026-12-12

- Correct native text catalogue filenames to 0001-l044.xml and 0001-l039.xml; preserve page 9072813 and all 57 entry IDs.
- RC14 runtime evidence: 57 failed text references; three ticker headlines visible in HUD and activity log, three articles in Messages. No changes to acquisition, scheduling or publisher structure.
- Add a filename regression test and update version fixture. Runtime retest required.

## 1.29 RC14 — 2026-12-12

- Externalise 57 player-facing templates/labels into a shared native text page, with English base and Italian translation, identical IDs and numbered placeholders.
- Translate Core and optional companion extension metadata; companion 1.02 requires Core 129 for its shared text references.
- Keep diagnostic tags, internal event IDs, acquisition, market thresholds, publisher count and notification gate unchanged. Existing buffered and historical inbox text is not retroactively translated.
- Static reference and placeholder coverage checked; game TextDB loading, formatting and ticker display require a fresh runtime test.

## 1.28 RC13 — 2026-12-12

- Replace generic bulletin notification with native ticker headlines, one per published category, up to five; preserve Messages and companion mute gate. Add Ticker count diagnostic.
- Add first diplomacy event acquisition: significant NPC directional relation-band changes only; combine latest accepted transition with territory in existing foreign-affairs article. No new timer, formal treaty claims or artificial simulation.
- Runtime verification pending; prior RC12 naval fix retained.

## 1.27 RC12 — 2026-12-12

- RC11 in-game evidence: 13 native L/XL ship-build events returned Type=null. Use check_object with native match_content shiptype filters for battleship/carrier instead of reading the failed property. Use the actual ship display name, not a purported macro model name.
- Log both match flags and game age in ShipBuild, plus the observed ship name. No new timer, event subscription, dependency, search or change to market acquisition/publication.
- RC11 market acquisition confirmed in one bulletin, not full acceptance. RC12 requires runtime retest. See handoff.

## 1.26 RC11 — 2026-12-12

- Add bounded market acquisition telemetry (one MarketProbe line per existing bulletin): raw offer counts and mutually exclusive offer/stock classifications. Distinguish missing stock from unreadable target and invalid offer.
- Consolidate price/quantity validation and compute offer value once, before route/stock evaluation. Preserve sampling bounds, five articles, one timer and prior event subscriptions.
- Strengthen log acceptance to require one probe per scan/bulletin, accounted offers, at least one returned offer and one readable stock observation. Synthetic regression suite: three unittest methods, 22 negative subcases and two positive scenarios executed locally; published Python blob hashes must match the tested files.
- First game smoke test required now. No claim of X4 engine or installed XSD validation.

## Phase 0 — diagnostic acceptance hardening — 2026-12-12

- Reject empty or unrecognised debug logs, missing/zero registration groups, malformed bulletin counts, absent or out-of-order scans, zero sampled stations and inconsistent per-station offer counts.
- Include optional extension XML in parse checks and isolate engine error blocks by timestamped header. Report observable GalNet errors without attributing unrelated script lines.
- Add standard-library regression tests with synthetic logs. No game script or Core version change. Installed-schema and runtime validation remain open.

## Repository consolidation — 2026-12-12

- Main adopts Core 1.25 RC10 unchanged; the historical full implementation and earlier candidates are retained in Git ancestry.
- Merge the optional SirNukes notification companion as a separate extension. Update its minimum Core version to 125 and clarify Messages versus logbook behaviour. No new dependency on the Core.
- Preserve the existing five article publishers and one ten-minute timer. Confirm the companion selector has one intended source target. Engine, schema and save validation remain pending.
- Establish `docs/HANDOFF.md` as the single development handoff and validation gate. No stable release declared.

## 1.25 RC10 — 2026-12-11

- Exclude mission trade offers explicitly. Require cargo target/count properties to exist before interpreting stock quantities; zero stock remains a valid shortage candidate.
- Limit arbitrage candidates to two per station per direction, preserving the 48 x 48 comparison bound and preventing early stations from monopolising the entire sample. Shortage/surplus still inspect all returned offers.
- Preserve the sector cursor across load while in range; retain original timer, five articles and existing event subscriptions.
- Add a small local XML/log acceptance check. Core=125 identifies this candidate. Installed-schema validation, in-engine event delivery, performance and exact ship-order blockage remain unverified.


## 1.24 RC9 — 2026-12-11

- Correlate large combat-purpose NPC ship losses, itemised strategic launches and shipyard shortages by exact faction and the same bulletin window. Retain up to 32 loss factions and eight launch factions. Publish the strongest correlated yard report, suppress duplicate station/ware alerts, and add independent launch/loss context. No causal inference.
- Observe native event_build_added at NPC shipbuilding stations; retain up to 24 distinct yards per bulletin, log one trace per yard, and mention a new construction task only when the shortage refers to that exact station. Task type/status and material-induced ship-order blockage are not established.
- Preserve ten-minute cadence, five article categories, bounded market scan and previous loss/launch filters. Add WarIndustry, WarLaunch and ShipyardBuildAdded diagnostics. Core=124 identifies the candidate.
- Static checks and reference cases only. X4 schema and in-game delivery remain pending.


## 1.23 RC8 — 2026-12-11

- Extend the existing bounded sector sampler with one shipbuilding-station search per sector. Deduplicate identical station results and share one offer-acquisition library.
- Report the strongest evidenced shipyard/wharf supply shortage separately (stock, target, demand, unit price); suppress identical general shortage duplicates. No unverified assertion about blocked ship orders.
- Match at most 48 buy and 48 sell snapshots from the same bulletin across distinct sectors, identical ware, at least 10% price spread and at least 10,000 credits gross spread. Quantity is the smaller offer amount. No claim of guaranteed access or net profit.
- Retain the five-category, ten-minute publication cadence and prior acquisition cues. New diagnostics: MarketRoute, ShipyardShortage, extended MarketScan, Core=123. Engine and performance validation remain pending.


## 1.22 RC7 — 2026-12-11

- Add bounded live market sampling to the existing ten-minute bulletin: up to 12 sectors, one station per sector, reservation-aware offers, ware-specific stock target, price against ware average and a 10,000-credit offer-value floor. Publish the strongest shortage and surplus with actual quantities and price. Keep prior economy hooks and completed trades distinct from stock evidence.
- Capture NPC battleship and carrier launches only on completed ship construction. Include actual owner, model, builder and sector; eight distinct ships maximum per industry report and an overflow notice. GOD/job spawns do not generate launch news.
- Preserve the existing five-category publisher, original correspondents, military acquisition and optional-only external integrations. New fields initialise on universe generation/load. Add MarketScan, MarketShortage, MarketSurplus, ShipBuild and ShipLaunch diagnostics. Core=122 identifies this test build.
- Runtime and schema verification against the installed X4 build are pending; no claim of exhaustive market coverage, guaranteed player trade access or confirmed low-attention ship-build delivery.

## 1.21 RC6 — 2026-12-11

- RC3 log showed no economic hook/receiver traces; the root cause of their absence remains unconfirmed. Keep existing planning hooks and add a documented native event_trade_completed subscription scoped to player.galaxy, independent of those hooks.
- Use the completed trade order payload as in vanilla trade.station and rml_trade_wares. Require a positive paid transfer, no ware exchange or mission trade, NPC counterparties of distinct factions and at least one station. Sample the first qualifying transfer worth at least 100,000 credits per bulletin. No inference of shortages or failed trades.
- Two fixed scalar slots for trade sample and first-event trace, initialised on new game and load if absent. Reset at the existing ten-minute bulletin. No new timer, periodic scan, AI hook, or additional article category. All existing event subscriptions and economy/piracy hooks retained.
- Add MarketTradeProbe and MarketTrade markers, TradeSeen/TradeSelected to the bulletin, and Core=121 to Ready logs. Preserve military/editorial behaviour.
- Source-level verification only: installed common.xsd:16765–16789 and scriptproperties.xml:1505–1550; vanilla trade.station.xml:186–200 and rml_trade_wares.xml:205–224. Galaxy-wide event delivery, payload validity, filter coverage, native message publication, old-save migration and performance require in-game testing. If no qualifying transfer appears, inspect the first-event marker before changing thresholds.

## 1.20 RC5 — 2026-12-11

- Move the five existing bulletin categories to native incoming messages. Use the same localised sender text reference as vanilla Heretic's End mail (setup.xml, lines 943–945).
- Recover original desk bylines: Eron Alba (Foreign Affairs), Yoyunis Tertasobas Zusilas IV (Domestic Affairs), Mek Kharn (Security). No tide channel added and no invented correspondents.
- High priority only for recorded territorial control changes; all other articles low priority. Preserve the ten-minute cadence, aggregate counts, non-empty market guard, and combined notification. Startup notice remains in the activity log.
- Use paragraph separators and explicitly limit claims to recorded events. No front aggregation, new acquisition paths, dependencies, random editorial claims or automatic message deletion.
- Static checks against the previous Core and installed schema; native inbox behaviour, sender resolution, market acquisition, save migration and compatibility with the optional notification mute are pending in-game validation.

## 1.19 RC4 — 2026-12-11

- RC3 screenshot confirms two military and security briefings exactly ten game minutes apart (234 ships / 4 stations, then 279 ships / 2 stations). Both market headlines lacked a body.
- Replace implicit string truth checks with explicit non-empty comparisons in the market publisher, matching the other textual categories. Require a non-empty assembled body before writing the article or incrementing the publication count.
- Include three market-slot presence indicators in the existing bulletin log. No acquisition, hook, timing or combat aggregation changes.
- Static structure and eight reference-model combinations of market slot presence checked. No new runtime logs received with the screenshot: economic acquisition, script errors and RC4 publication remain unverified.

## 1.18 RC3 — 2026-12-11

- Runtime evidence from X4 9.00 (634655), RC1: 11,192 objects and 152 sectors registered; 766 combat traces (760 low-attention attacks), 183 piracy signals, 954 published reports, no market/industry traces. The old publisher generated 949 failed writes to dynamic table keys (ship/station/piracy), and seven illegal return actions in cue contexts. RC2 replaced the dynamic-key publisher but retained those invalid cue returns.
- Remove illegal cue returns using explicit conditional blocks. The one remaining return is in a run_actions library, as permitted by the installed schema. Preserve all event subscriptions.
- Log raw destruction before classification, and reject initial ownership assignments at game age zero rather than reporting them as conquests. Refresh the groups as before; suppress repeated startup announcements.
- Add a diagnostic marker immediately before each economic hook signal and at each receiver before checking bulletin state. No new economic event or speculative report.
- RC2 fixed-size ten-minute bulletin retained. Actual timer cadence, aggregate writes, economic hook execution, save compatibility and performance remain unverified in-game.

## 1.17 RC2 — 2026-12-11

- RC1 screenshots confirm receipt and publication of NPC combat and station hacking events in distant sectors. They also show a flood of repetitive loss reports; the exact cause of the ineffective old cooldown is not yet established.
- Replace immediate publication with one native ten-minute bulletin cue. At most five category reports and one notification per tick, plus the separate startup notice.
- Count accepted ship and station losses and retain one representative example with class priority. Keep only the latest valid market report per request/action type and the latest territory, industry and security example. Fixed-size data; no galaxy scan or per-loss table iteration. Raw acquisition logs remain available.
- Security reports omit the attacker's potentially misleading cover name.
- Acquisition event subscriptions and XML hooks unchanged. Market reception and timer cadence still require in-game confirmation; old-save migration and performance unverified.

## 1.16 RC1 — 2026-12-11

- Isolated minimal acquisition build; new extension ID GalNetCore and MD namespace GalNet_Core. No saved-state migration.
- Native logbook and notifications for combat losses, territory, economic requests, station expansion and piracy.
- One publisher with fixed channel cooldowns; no scores, digests, simulated reports or third-party dependencies.
- Three economy XPath hooks and one piracy hook use isolated signal targets. Exclude rejected factory and production-pause requests; pause reports follow the actual pause action.
- Keep previous full implementation and historical changelog on main (base 368a0eb439033fd6bc8477e983395cc8394c7c42).
- Validation status: runtime and performance unverified; see README for test instructions.
