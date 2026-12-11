<div align="center">

# GALNET
### Galaxy News Network

**The galaxy never stands still. Neither does the newsroom.**

An event-driven news and intelligence mod for **X4: Foundations**.

![Version](https://img.shields.io/badge/version-1.10-374151?style=flat-square)
![Development](https://img.shields.io/badge/status-active%20development-D97706?style=flat-square)
![Language](https://img.shields.io/badge/language-English%20%28UK%29-334155?style=flat-square)
![Runtime](https://img.shields.io/badge/runtime-Mission%20Director-475569?style=flat-square)

[Features](#features) · [Installation](#installation) · [Configuration](#configuration) · [Development](#development) · [Changelog](CHANGELOG.md)

</div>

---

## A living galaxy, reported

While fleets clash beyond your radar, trade networks shift and factions compete for territory. **GalNet** turns signals from X4's simulation into an editorial news service: reports in your logbook, live notifications for major developments, and a record of the events shaping your universe.

The project aims to make the sandbox more legible without taking control away from the player or changing the economy and combat simulation.

> **Development status:** the current development build is focused on event acquisition and validation. Battle tracking now registers operational ships and stations automatically across the galaxy. Actual coverage, performance and remote-sector delivery have not yet been established in-game. Some existing narrative reports infer developments from indirect signals; they should not be treated as verified intelligence. The development build is not a stable release.

## Features

| Desk | Coverage |
| :--- | :--- |
| **Foreign Affairs** | Sector ownership changes, faction headquarters relocations, strategic developments and war chronicles. |
| **Domestic Affairs** | Market digests, industrial demand, production surpluses and station expansion. |
| **Security** | Battle tracking, military activity trends, defence construction and piracy-related warrants. |
| **Tide Alerts** | Warnings and impact reports associated with Avarice. |
| **Uplink** | Recent sector history, optional organisational mentions and editorial updates. |

### Your own news feed

- **Logbook:** persistent news entries using the existing activity log.
- **Live footer:** configurable notifications for noteworthy developments.
- **Editorial controls:** channel density, cooldowns and battle thresholds.
- **Combat quiet mode:** suppresses selected visual notifications while under attack; audio suppression is not yet uniform.
- **Optional rumour mill:** fictional, unverified flavour reports; off for newly initialised settings.
- **Mission feed:** accepts explicit mission-event signals; no inference from changes in player credits.

## Installation

1. Download the source from the repository using **Code → Download ZIP** (choose the branch you intend to test).
2. Extract the mod into the game's `extensions/GalNet/` directory.
3. Ensure `content.xml`, `md/` and `aiscripts/` sit immediately inside that directory, without an extra nested folder.
4. Enable Galaxy News Network in X4's Extensions menu and load a backed-up save or start a test game.

```text
X4 Foundations/
└── extensions/
    └── GalNet/
        ├── content.xml
        ├── md/
        └── aiscripts/
```

### Requirements and optional integrations

| Component | Purpose |
| :--- | :--- |
| X4: Foundations | Required; exact supported build matrix is pending validation. |
| SirNukes Mod Support APIs (`ws_2042901274`) | Optional settings menu. The automatic battle registration and core use default settings without it. |
| kuertee UI Extensions and HUD | Optional UI enhancement; GalNet uses native logbook and notification actions. |
| Tides of Avarice DLC | Relevant to tide-related reports. |

The extension uses XML Mission Director and AI-script patches. No native DLL, external service, mandatory Lua bridge or additional executable is required. Advanced Dynamic War and campaign history coverage depends on DeadAir's external simulation state. Native channels do not depend on it. GalNet does not require SirNukes for its simulation code; absence of the optional UI APIs still needs an in-game compatibility check.

**Language:** British English is the editorial language of the development build. Game-provided faction, sector and ware names follow the game language. Existing saved news may retain its original language.

## Configuration

With SirNukes installed, open **Settings → GNN**.

| Setting | Purpose |
| :--- | :--- |
| General | Enable the mod, adjust live footer and logbook preferences, or enable diagnostics. |
| Editorial Priority | Select channel density and enable or disable individual desks. |
| Battle Tracker | Configure minimum and escalation scores and detailed tracing. |
| Market | Adjust digest frequency and suppress routine ware chatter. |
| Bounty | Set warrant feed density and notification cooldowns. |
| Diagnostics | Generate synthetic output samples. The synthetic self-test is not a live-event acquisition test. |

For a quieter experience, use **Important only** for live notifications and **Digest** for market reports.

## Troubleshooting

| Symptom | First check |
| :--- | :--- |
| No news | Confirm the extension is enabled; try the diagnostic output samples. |
| Logbook works, footer does not | Check footer settings and combat quiet mode. |
| Too many reports | Reduce channel density or disable optional flavour reports. |
| Battles not reported | Enable Debug mode and Battle debug trace; follow the acquisition test protocol. |
| Script errors | Capture the game debug log and the GalNet diagnostic log. |

Start X4 with `-debug scripts -logfile debuglog.txt -scriptlogfiles` for script diagnostics. GalNet writes `gnn/gnnlog.log` through the game's debug-file mechanism; search your X4 user-data logs directory for the file. The scriptlogfiles flag is required.

When reporting a problem, include the game version, active DLC and mods, whether the event occurred in a local or remote sector, and the relevant logs. The [battle acquisition test](docs/battle-acquisition-test.md) explains how to distinguish a missing event from a rejected report.

## Development

GalNet is built around a simple principle:

**Observe → validate → aggregate → report.**

```mermaid
flowchart TD
    A[X4 simulation] --> B[MD events and targeted script hooks]
    B --> C[Channel-specific detection and validation]
    C --> D[Aggregation and editorial rules]
    D --> E[Logbook]
    D --> F[Live notifications]
```

The current implementation is concentrated in `md/galaxy_news_network.xml`. An explicit object group is populated when the universe has been generated at game start or save load. Ship activation, creation and construction events and the vanilla station-initialisation signal maintain membership. There is no periodic galaxy-wide membership scan. Expiry of inactive battle records is handled by the existing maintenance pulse and a check of the affected record, rather than a full-table sweep for every destruction. Actual performance remains to be measured. The engine removes destroyed objects from the group. The two targeted vanilla script patches collect economic and piracy-related signals.

### Current priorities

| Phase | Objective |
| :--- | :--- |
| 0 | Verify engine event contracts and document reproducible scenarios. |
| 1 | Establish reliable battle acquisition in local and remote sectors. |
| 2 | Correct unsupported inferences and inconsistent editorial controls. |
| 3 | Simplify duplicated publication and diagnostic logic. |
| 4 | Measure performance, persistent state and compatibility. |
| 5 | Refine the narrative and prepare a validated release. |

Read the [version history and patch notes](CHANGELOG.md) for completed work. The main branch is the development baseline; Unreleased entries are not a stable release. Runtime validation is required before publishing a release.

## Credits

Developed by **Askeladd** for X4: Foundations, a game by Egosoft.

GalNet builds on [Event Driven News](https://github.com/mr-jonesandme/x4f_event_driven_news) by mr-jonesandme (MIT), with [DeadAir Dynamic Wars](https://github.com/DeadAirRT/deadairdynamicwars), [DeadAir Scripts](https://github.com/DeadAirRT/deadair_scripts) and [Chem O'Dun's modding documentation](https://chemodun.github.io/x4/modding-support/) as technical references.

See [third-party notices](THIRD_PARTY_NOTICES.md) for attribution and licence information. Thanks to the X4 modding community and the authors of the optional integrations.

---

<div align="center">

**GALNET · GALAXY NEWS NETWORK**

*Stay informed. Stay vigilant.*

</div>
