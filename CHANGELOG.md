# Changelog — Core branch

## 1.16 RC1 — 2026-12-11

- Isolated minimal acquisition build; new extension ID GalNetCore and MD namespace GalNet_Core. No saved-state migration.
- Native logbook and notifications for combat losses, territory, economic requests, station expansion and piracy.
- One publisher with fixed channel cooldowns; no scores, digests, simulated reports or third-party dependencies.
- Three economy XPath hooks and one piracy hook use isolated signal targets. Exclude rejected factory and production-pause requests; pause reports follow the actual pause action.
- Keep previous full implementation and historical changelog on main (base 368a0eb439033fd6bc8477e983395cc8394c7c42).
- Validation status: runtime and performance unverified; see README for test instructions.
