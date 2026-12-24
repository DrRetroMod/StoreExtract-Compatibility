# StoreExtract Compatibility Tracker

Tracks which games [StoreExtract](https://github.com/DrRetroMod/StoreExtract) can get ROMs and source port data out of, and which have been tested with a real copy. It updates itself from StoreExtract's releases.

<!-- progress -->

## What the columns mean

Two things are tracked separately, because having code for a game doesn't prove it works.

**Code**: does StoreExtract have something for this game?

| | |
|---|---|
| 🧩 Module | It has a module with a checklist of what should come out. |
| 🎮 Port data | It recognises the game's data files (WAD, GRP, PAK...) by hash and copies them out for source ports such as GZDoom, EDuke32 and QuakeSpasm. |
| 🔎 Generic scan | No module. The general scanner may find the ROMs. |
| 🛠️ Needs work | The ROMs are converted or packed in a way StoreExtract can't undo yet. |
| ➖ No ROMs inside | The games are ports or rewrites, so there is nothing to extract. |

**Tested**: what happened when someone scanned a real copy?

| | |
|---|---|
| ✅ Yes | At least one release gave everything on its checklist. |
| 🟡 Partly | Some of it came out, or the full count wasn't recorded. |
| ⛔ Fails | Nothing came out. |
| ⬜ Not yet | No one has reported a test. |

Regions, store builds and revisions are tracked one by one, since the Steam, GOG and re-release versions of a game can differ. **Found** is the count from the tested release. Open a game's file for its full test history.

Tests marked *RomExtract* were run before StoreExtract was split from it.

## Help test

- **Own one of these games?** Run it through StoreExtract and open a [test report](../../issues/new?template=test-report.yml).
- **Know a game that's missing?** Open a [game request](../../issues/new?template=game-request.yml).

[CONTRIBUTING.md](CONTRIBUTING.md) explains the files if you'd rather open a pull request.

## What's tracked

- **In:** games installed from a PC store (Steam, Epic Games, GOG, Battle.net and similar) that hold retro ROMs, and games whose data files source ports use.
- **Out:** games on a disc, cartridge or console only; those are tracked in [RomExtract's tracker](https://github.com/DrRetroMod/RomExtract-Compatibility). Arcade sets, mini consoles and console firmware are out too.
