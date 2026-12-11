# GALNET — Core 1.21 RC6

A minimal British-English acquisition test build for X4: Foundations. This is a release candidate, not an engine-validated stable release. The previous full implementation remains on main, and RC1–RC5 remain on their own branches.

## What it reports

- Combat: attributed ship and station losses, including the documented low-attention attack method. No inferred attacker, fictional battle or casualty score.
- Territorial control changes.
- Market: native completed trade orders plus priority transport, factory requests and actual production pauses from the vanilla economy scripts. These are economic actions or requests, not proof of market-wide shortage or surplus.
- Industry: station expansion signals.
- Security: station hacking reported by the existing piracy hook.

Every ten game minutes, one native timer publishes at most five briefings: military, market, territory, industry and security, with one combined notification. Combat counts accepted losses and includes one representative loss, preferring stations and large ships. The market keeps the latest valid example of each of its three request/action types and the first qualifying NPC transaction in each window; the other categories keep their latest example. Empty market categories are checked using explicit non-empty string comparisons; a market article requires a non-empty assembled body. The bulletin log reports which economic slots are populated, including TradeSeen and TradeSelected. A Ready line now contains Core=121 to identify the running build. Raw acquisition logging remains separate. The new native trade subscription uses space=player.galaxy (common.xsd:16765–16789); global delivery is unverified. Only completed paid non-mission, non-exchange NPC orders involving a station and two distinct factions, with transferred value at least 100,000 credits, qualify. This is an editorial sampling threshold, not a shortage indicator. Once a sample is selected, further trade cue actions are gated until the existing bulletin resets the slot. The engine's event dispatch cost is not measured. One first-event probe and one selected-transaction trace at most per window distinguish receipt from filtering. No AI script patch added. These are selected reports, not a complete account. The startup notice is separate and remains in the activity log.

Articles now appear in the native Messages inbox instead of the activity log, with the sender text reference used by the vanilla Heretic's End mail (`{30253,10051}`). Territorial updates use high priority; other categories use low priority. Byline assignments are recovered from the original GalNet desk resolver: Eron Alba (Foreign Affairs), Yoyunis Tertasobas Zusilas IV (Domestic Affairs), and Mek Kharn (Security). Grim Reaper is reserved for the currently absent tide channel. No invented quotes, named sources or strategic conclusions. Article prose is British English; native names and sender follow the game's language. No automatic deletion of inbox messages; sustained play can accumulate articles. The optional RC4 notification-mute add-on targets the unchanged summary notification condition, but compatibility with RC5 and any native message-generated notifications is not runtime validated.

One native object group for existing operational S–XL ships and stations, refreshed at universe generation; lifecycle events add new objects. Separate sector group. No periodic galaxy scan, complex digest, war chronicle, synthetic rumour, player profile, DeadAir, UI API or external dependency. Registry cost and event coverage are not yet measured. Script-created ships not covered by the registered lifecycle events may be missed.

## Install

Download the ZIP for this branch, extract it, and rename the extracted directory to `GalNetCore`. Place it in `X4 Foundations/extensions/GalNetCore` so content.xml is directly inside it. Disable the previous GalNet extension, do not enable both. Replace the previous Core folder rather than installing a second Core copy. Prefer a new game for RC6 validation or a separate backed-up save. Migration from RC1 is not runtime validated; there is no migration from the old full script/extension ID. Do not overwrite your main save.

Start with Steam launch options:

`-debug scripts -logfile debuglog.txt -scriptlogfiles`

Look for the uplink-online notification and logbook entry, then for `[Ready]` with nonzero object/sector counts in `logs/gnn/galnet-core.log` under the X4 user-data directory. Open Messages (both priority tabs) after ten game minutes and confirm sender, complete paragraphs, bylines and no duplicate logbook articles. Observe local and remote combat independently, market requests, ownership changes, industry and piracy. Compare `[Destruction]`, `[Combat]`, `[MarketHook]`, `[MarketSignal]`, `[Market]`, `[MarketTradeProbe]`, `[MarketTrade]`, `[Territory]`, `[Industry]`, `[Piracy]`, `[Bulletin]` and `[Rejected]`. No observation is not proof of a missed event. Record game build and DLC/mod list. Report galnet-core.log and debuglog.txt, plus observed events. Diagnostic logging may add overhead; disable the launch flag after the test.

## Scope and credit

This branch intentionally removes the advanced features rather than maintaining two code paths in the same mod. Main preserves earlier work. See THIRD_PARTY_NOTICES.md for Event Driven News and upstream references. No extracted game files are distributed.
