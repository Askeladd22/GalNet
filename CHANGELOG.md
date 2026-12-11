# Changelog — Core branch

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
