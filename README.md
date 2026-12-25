# StoreExtract Compatibility Tracker

Tracks which games [StoreExtract](https://github.com/DrRetroMod/StoreExtract) can get ROMs and source port data out of, and which have been tested with a real copy. It updates itself from StoreExtract's releases.

## Progress

Up to date with **StoreExtract 0.0.18**. Tracking **142 games**.

| | | | |
|---|---|---:|---:|
| **Has a module or port data** | `███████████████░░░░░` | 109 of 141 | 77% |
| **Tested on a real copy** | `█░░░░░░░░░░░░░░░░░░░` | 6 of 109 | 6% |
| **Releases tested** (regions and revisions) | `█░░░░░░░░░░░░░░░░░░░` | 6 of 169 | 4% |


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

## Games with a module

| Game | Platform | Tested | ROMs found | Tested with | Releases | Module since |
|---|---|---|---|---|---|---|
| [ColecoVision Flashback](games/colecovision-flashback.json) | Steam | ✅ Yes | 40/40 + BIOS | RomExtract 0.0.10 | ✅ Installer (CV40-121514.exe)<br>⬜ Steam | 0.0.1 |
| [NEOGEO POCKET COLOR SELECTION Vol. 1](games/ngpc-selection-1.json) | Steam | ✅ Yes | 12/12 + 2 BIOS | RomExtract 0.0.5 | ✅ Steam | 0.0.1 |
| [NEOGEO POCKET COLOR SELECTION Vol. 2](games/ngpc-selection-2.json) | Steam | ✅ Yes | 15/15 + 2 BIOS | RomExtract 0.0.5 | ✅ Steam | 0.0.1 |
| [SNK 40th Anniversary Collection](games/snk-40th.json) | PC (Steam / Amazon Prime Gaming) | ✅ Yes | 18/18 | RomExtract 0.0.5 | ✅ PC (Steam / Amazon Prime Gaming) | 0.0.1 |
| [SNK VS. CAPCOM: THE MATCH OF THE MILLENNIUM](games/snk-vs-capcom-motm.json) | Steam | ✅ Yes | 1/1 | RomExtract 0.0.5 | ✅ Steam | 0.0.1 |
| [Disney Classic Games Collection (incl. Jungle Book DLC)](games/disney-classic-games.json) | Nintendo Switch (also Steam/GOG) | 🟡 Partly | 10/11 | RomExtract 0.0.5 | 🟡 Nintendo Switch<br>⬜ Steam / GOG | 0.0.1 |
| [A Boy and His Blob: Retro Collection](games/boy-and-his-blob-retro.json) | Steam / Switch | ⬜ Not yet | — | — | ⬜ Steam / Switch | 0.0.1 |
| [Atari Vault](games/atari-vault.json) | Steam | ⬜ Not yet | — | — | ⬜ Steam | 0.0.1 |
| [Blizzard Arcade Collection](games/blizzard-arcade-collection.json) | Battle.net | ⬜ Not yet | — | — | ⬜ Battle.net | 0.0.1 |
| [Bubsy Two-Fur](games/bubsy-two-fur.json) | Steam | ⬜ Not yet | — | — | ⬜ Steam | 0.0.1 |
| [Bubsy: The Purrfect Collection](games/bubsy-purrfect-collection.json) | Steam | ⬜ Not yet | — | — | ⬜ Steam | 0.0.1 |
| [Capcom Town](games/capcom-town.json) | Steam / web | ⬜ Not yet | — | — | ⬜ Steam / web | 0.0.1 |
| [Castlevania Advance Collection](games/castlevania-advance.json) | Steam | ⬜ Not yet | — | — | ⬜ Steam | 0.0.1 |
| [Castlevania Anniversary Collection](games/castlevania-anniversary.json) | Steam | ⬜ Not yet | — | — | ⬜ Steam | 0.0.1 |
| [COLLECTION of SaGa FINAL FANTASY LEGEND](games/saga-collection.json) | Steam / Switch | ⬜ Not yet | — | — | ⬜ Steam / Switch | 0.0.1 |
| [Contra Anniversary Collection](games/contra-anniversary.json) | Steam / GOG | ⬜ Not yet | — | — | ⬜ Steam / GOG | 0.0.1 |
| [Gimmick! Special Edition](games/gimmick-special-edition.json) | Steam | ⬜ Not yet | — | — | ⬜ Steam | 0.0.1 |
| [Intellivision Collection of Classic Games](games/intellivision-collection.json) | PC | ⬜ Not yet | — | — | ⬜ PC | 0.0.1 |
| [Jaws Retro Collection](games/jaws-retro.json) | Steam / Switch | ⬜ Not yet | — | — | ⬜ Steam / Switch | 0.0.1 |
| [Jurassic Park Classic Games Collection](games/jurassic-park-classic.json) | Steam / Switch | ⬜ Not yet | — | — | ⬜ Steam / Switch | 0.0.1 |
| [MARVEL MaXimum Collection](games/marvel-maximum-collection.json) | Steam / Switch | ⬜ Not yet | — | — | ⬜ Steam / Switch | 0.0.1 |
| [Mega Man Battle Network Legacy Collection Vol. 1](games/mega-man-battle-network-lc1.json) | Steam | ⬜ Not yet | — | — | ⬜ Steam | 0.0.1 |
| [Mega Man Battle Network Legacy Collection Vol. 2](games/mega-man-battle-network-lc2.json) | Steam | ⬜ Not yet | — | — | ⬜ Steam | 0.0.1 |
| [Mega Man Legacy Collection](games/mega-man-legacy-collection.json) | Steam | ⬜ Not yet | — | — | ⬜ Steam | 0.0.1 |
| [Mega Man X Legacy Collection](games/mega-man-x-legacy-collection.json) | Steam | ⬜ Not yet | — | — | ⬜ Steam | 0.0.1 |
| [Namco Museum Archives Vol. 1 & 2](games/namco-museum-archives.json) | Steam | ⬜ Not yet | — | — | ⬜ Steam | 0.0.1 |
| [Nickelodeon Splat Pack](games/nickelodeon-splat-pack.json) | Steam / Switch | ⬜ Not yet | — | — | ⬜ Steam / Switch | 0.0.1 |
| [Rayman 30th Anniversary Edition](games/rayman-anniversary.json) | Steam / consoles | ⬜ Not yet | — | — | ⬜ Steam / consoles | 0.0.1 |
| [Rugrats: Retro Rewind Collection](games/rugrats-retro-rewind.json) | Steam / Switch | ⬜ Not yet | — | — | ⬜ Steam / Switch | 0.0.1 |
| [SEGA Mega Drive & Genesis Classics (Steam)](games/sega-genesis-classics-steam.json) | Steam | ⬜ Not yet | — | — | ⬜ Steam | 0.0.1 |
| [Super Bomberman Collection](games/super-bomberman-collection.json) | Steam / Switch | ⬜ Not yet | — | — | ⬜ Steam / Switch | 0.0.1 |
| [Teenage Mutant Ninja Turtles: The Cowabunga Collection](games/tmnt-cowabunga.json) | Steam | ⬜ Not yet | — | — | ⬜ Steam | 0.0.1 |
| [The Disney Afternoon Collection](games/disney-afternoon-collection.json) | Steam | ⬜ Not yet | — | — | ⬜ Steam | 0.0.1 |
| [The Ren & Stimpy Show: Classic Collection](games/ren-and-stimpy.json) | Steam | ⬜ Not yet | — | — | ⬜ Steam | 0.0.1 |
| [Videopac Collection 1](games/videopac-collection-1.json) | Steam | ⬜ Not yet | — | — | ⬜ Steam | 0.0.1 |
| [Wonder Boy: The Dragon's Trap](games/wonder-boy-dragons-trap.json) | Epic Games / Steam | ⬜ Not yet | — | — | ⬜ Epic Games / Steam | 0.0.1 |
| [Zombies Ate My Neighbors and Ghoul Patrol](games/zombies-ate-my-neighbors.json) | Steam / GOG | ⬜ Not yet | — | — | ⬜ Steam / GOG | 0.0.1 |

## Source port game data

The original data files that source ports need (IWADs, GRPs, PAKs...), found in your installs by hash and copied out by StoreExtract. **Files found** counts the files StoreExtract recognised in the tested release.

| Game | Works with | Tested | Files found | Tested with | Releases | Since |
|---|---|---|---|---|---|---|
| [BLOOD: 1.0](games/port-blood-1-0.json) | EDuke32, NBlood, Raze | ⬜ Not yet | — | — | ⬜ Original | 0.0.4 |
| [BLOOD: 1.1](games/port-blood-1-1.json) | EDuke32, NBlood, Raze | ⬜ Not yet | — | — | ⬜ Original | 0.0.4 |
| [BLOOD: Cryptic Passage](games/port-blood-cryptic-passage.json) | EDuke32, NBlood, Raze | ⬜ Not yet | — | — | ⬜ Original | 0.0.4 |
| [BLOOD: One Unit Whole Blood](games/port-blood-one-unit-whole-blood.json) | EDuke32, NBlood, Raze | ⬜ Not yet | — | — | ⬜ Original | 0.0.4 |
| [Descent](games/port-descent.json) | DXX-Rebirth (D1X) | ⬜ Not yet | — | — | ⬜ v1.5 (GOG) · Chaos mission | 0.0.4 |
| [Descent II](games/port-descent-ii.json) | DXX-Rebirth (D2X) | ⬜ Not yet | — | — | ⬜ v1.2 (GOG) · Vertigo Series · Extra missions · Movies | 0.0.4 |
| [Doom](games/port-doom.json) | Chocolate Doom, Crispy Doom, DSDA-Doom, Eternity Engine | ⬜ Not yet | — | — | ⬜ v1.1 · v1.2 · v1.666 · v1.8 · v1.9 · KEX | 0.0.4 |
| [Doom - Legacy of Rust](games/port-doom-legacy-of-rust.json) | Chocolate Doom, Crispy Doom, DSDA-Doom, Eternity Engine | ⬜ Not yet | — | — | ⬜ Original | 0.0.4 |
| [Doom 3](games/port-doom-3.json) | dhewm3 | ⬜ Not yet | — | — | ⬜ GOG 1.3.1 | 0.0.4 |
| [Doom 3: BFG Edition](games/port-doom-3-bfg-edition.json) | RBDoom3BFG | ⬜ Not yet | — | — | ⬜ GOG 1.14 | 0.0.4 |
| [Doom 64](games/port-doom-64.json) | Doom64EX+, GZDoom | ⬜ Not yet | — | — | ⬜ 2020 · Epic update | 0.0.4 |
| [Doom II - Hell on Earth](games/port-doom-ii-hell-on-earth.json) | Chocolate Doom, Crispy Doom, DSDA-Doom, Eternity Engine | ⬜ Not yet | — | — | ⬜ Bethesda.net · BFG Edition · KEX · Unity · Unity, Update - September 3 · v1.666 · v1.666, German · v1.7 · v1.7a · v1.8 · v1.8, French · v1.9 · Unity (Update - September 3) · v1.666 (German) · v1.8 (French) | 0.0.4 |
| [Doom II - No Rest for the Living](games/port-doom-ii-no-rest-for-the-living.json) | Chocolate Doom, Crispy Doom, DSDA-Doom, Eternity Engine | ⬜ Not yet | — | — | ⬜ BFG Edition · KEX · Unity · Unity, Update - September 3 · Unity (Update - September 3) | 0.0.4 |
| [Duke Caribbean: Life's a Beach](games/port-duke-caribbean-life-s-a-beach.json) | EDuke32, Raze | ⬜ Not yet | — | — | ⬜ 1.3 · Original | 0.0.4 |
| [Duke it out in D.C.](games/port-duke-it-out-in-d-c.json) | EDuke32, Raze | ⬜ Not yet | — | — | ⬜ 1.3D · Original | 0.0.4 |
| [Duke Nukem 3D](games/port-duke-nukem-3d.json) | EDuke32, Raze | ⬜ Not yet | — | — | ⬜ Original | 0.0.4 |
| [Duke Nukem 3D: Atomic Edition](games/port-duke-nukem-3d-atomic-edition.json) | EDuke32, Raze | ⬜ Not yet | — | — | ⬜ Original · WT | 0.0.4 |
| [Duke Nukem 3D: Plutonium Pak](games/port-duke-nukem-3d-plutonium-pak.json) | EDuke32, Raze | ⬜ Not yet | — | — | ⬜ Original | 0.0.4 |
| [Duke!ZONE II](games/port-duke-zone-ii.json) | EDuke32, Raze | ⬜ Not yet | — | — | ⬜ 1.3D · Original | 0.0.4 |
| [Duke: Nuclear Winter](games/port-duke-nuclear-winter.json) | EDuke32, Raze | ⬜ Not yet | — | — | ⬜ Original | 0.0.4 |
| [Exhumed](games/port-exhumed.json) | PCExhumed, Raze | ⬜ Not yet | — | — | ⬜ Original | 0.0.4 |
| [Extreme Rise of the Triad](games/port-extreme-rise-of-the-triad.json) | Taradino, rottexpr | ⬜ Not yet | — | — | ⬜ Expansion | 0.0.4 |
| [Fallout](games/port-fallout.json) | Fallout CE | ⬜ Not yet | — | — | ⬜ GOG 1.2 | 0.0.4 |
| [Fallout 2](games/port-fallout-2.json) | Fallout 2 CE | ⬜ Not yet | — | — | ⬜ GOG 1.02 | 0.0.4 |
| [Final Doom - Evilution](games/port-final-doom-evilution.json) | Chocolate Doom, Crispy Doom, DSDA-Doom, Eternity Engine | ⬜ Not yet | — | — | ⬜ Original · id Anthology · KEX · Unity | 0.0.4 |
| [Final Doom - The Plutonia Experiment](games/port-final-doom-the-plutonia-experiment.json) | Chocolate Doom, Crispy Doom, DSDA-Doom, Eternity Engine | ⬜ Not yet | — | — | ⬜ Original · id Anthology · KEX · Unity | 0.0.4 |
| [Half-Life](games/port-half-life.json) | Xash3D-FWGS | ⬜ Not yet | — | — | ⬜ Original | 0.0.4 |
| [Half-Life: Blue Shift](games/port-half-life-blue-shift.json) | Xash3D-FWGS | ⬜ Not yet | — | — | ⬜ Original | 0.0.4 |
| [Half-Life: Opposing Force](games/port-half-life-opposing-force.json) | Xash3D-FWGS | ⬜ Not yet | — | — | ⬜ Original | 0.0.4 |
| [Heretic](games/port-heretic.json) | Chocolate Doom, Crispy Doom, DSDA-Doom, Eternity Engine | ⬜ Not yet | — | — | ⬜ Original · v1.2 · KEX | 0.0.4 |
| [Heretic - Faith Renewed](games/port-heretic-faith-renewed.json) | Chocolate Doom, Crispy Doom, DSDA-Doom, Eternity Engine | ⬜ Not yet | — | — | ⬜ Original | 0.0.4 |
| [Heretic - Shadow of the Serpent Riders](games/port-heretic-shadow-of-the-serpent-riders.json) | Chocolate Doom, Crispy Doom, DSDA-Doom, Eternity Engine | ⬜ Not yet | — | — | ⬜ v1.3 | 0.0.4 |
| [Hexen - Beyond Heretic](games/port-hexen-beyond-heretic.json) | Chocolate Doom, Crispy Doom, DSDA-Doom, Eternity Engine | ⬜ Not yet | — | — | ⬜ Original · v1.1 · KEX | 0.0.4 |
| [Hexen - Deathkings of the Dark Citadel](games/port-hexen-deathkings-of-the-dark-citadel.json) | Chocolate Doom, Crispy Doom, DSDA-Doom, Eternity Engine | ⬜ Not yet | — | — | ⬜ Original · v1.1 · KEX | 0.0.4 |
| [Hexen - Vestiges of Grandeur](games/port-hexen-vestiges-of-grandeur.json) | Chocolate Doom, Crispy Doom, DSDA-Doom, Eternity Engine | ⬜ Not yet | — | — | ⬜ Original | 0.0.4 |
| [Master Levels for Doom II](games/port-master-levels-for-doom-ii.json) | Chocolate Doom, Crispy Doom, DSDA-Doom, Eternity Engine | ⬜ Not yet | — | — | ⬜ Original · KEX | 0.0.4 |
| [Morrowind](games/port-morrowind.json) | OpenMW | ⬜ Not yet | — | — | ⬜ GOTY (GOG) | 0.0.4 |
| [NAM](games/port-nam.json) | EDuke32, Raze, Rednukem | ⬜ Not yet | — | — | ⬜ Original | 0.0.4 |
| [NAPALM](games/port-napalm.json) | EDuke32, Raze, Rednukem | ⬜ Not yet | — | — | ⬜ Original | 0.0.4 |
| [Platoon Leader](games/port-platoon-leader.json) | EDuke32, Raze, Rednukem | ⬜ Not yet | — | — | ⬜ Original | 0.0.4 |
| [Powerslave](games/port-powerslave.json) | PCExhumed, Raze | ⬜ Not yet | — | — | ⬜ Original | 0.0.4 |
| [Quake](games/port-quake.json) | Ironwail, QuakeSpasm, QuakeSpasm-Spiked, vkQuake | ⬜ Not yet | — | — | ⬜ v1.01 · v1.06 · 2021 re-release | 0.0.4 |
| [Quake II](games/port-quake-ii.json) | Q2PRO, Q2REPRO, Yamagi Quake II | ⬜ Not yet | — | — | ⬜ Original | 0.0.4 |
| [Quake III Arena](games/port-quake-iii-arena.json) | ioquake3 | ⬜ Not yet | — | — | ⬜ Original | 0.0.4 |
| [Quake Mission Pack 1: Scourge of Armagon](games/port-quake-mission-pack-1-scourge-of-armagon.json) | Ironwail, QuakeSpasm, QuakeSpasm-Spiked, vkQuake | ⬜ Not yet | — | — | ⬜ Original · 2021 re-release | 0.0.4 |
| [Quake Mission Pack 2: Dissolution of Eternity](games/port-quake-mission-pack-2-dissolution-of-eternity.json) | Ironwail, QuakeSpasm, QuakeSpasm-Spiked, vkQuake | ⬜ Not yet | — | — | ⬜ Original · 2021 re-release | 0.0.4 |
| [Quake Mission Pack 3: Dimension of the Past](games/port-quake-mission-pack-3-dimension-of-the-past.json) | Ironwail, QuakeSpasm, QuakeSpasm-Spiked, vkQuake | ⬜ Not yet | — | — | ⬜ Original · 2021 re-release | 0.0.4 |
| [Quake Mission Pack 4: Dimension of the Machine](games/port-quake-mission-pack-4-dimension-of-the-machine.json) | Ironwail, QuakeSpasm, QuakeSpasm-Spiked, vkQuake | ⬜ Not yet | — | — | ⬜ 2021 re-release | 0.0.4 |
| [Redneck Rampage](games/port-redneck-rampage.json) | Raze, Rednukem | ⬜ Not yet | — | — | ⬜ Original | 0.0.4 |
| [Redneck Rampage Rides Again](games/port-redneck-rampage-rides-again.json) | Raze, Rednukem | ⬜ Not yet | — | — | ⬜ Original | 0.0.4 |
| [Rise of the Triad: Dark War](games/port-rise-of-the-triad-dark-war.json) | Taradino, rottexpr | ⬜ Not yet | — | — | ⬜ GOG · Battle levels | 0.0.4 |
| [Shadow Warrior](games/port-shadow-warrior.json) | Raze, VoidSW (EDuke32) | ⬜ Not yet | — | — | ⬜ Original · Europe · UK · Censored | 0.0.4 |
| [Shadow Warrior: Twin Dragon](games/port-shadow-warrior-twin-dragon.json) | Raze, VoidSW (EDuke32) | ⬜ Not yet | — | — | ⬜ Original | 0.0.4 |
| [Shadow Warrior: Wanton Destruction](games/port-shadow-warrior-wanton-destruction.json) | Raze, VoidSW (EDuke32) | ⬜ Not yet | — | — | ⬜ Original | 0.0.4 |
| [SIGIL](games/port-sigil.json) | Chocolate Doom, Crispy Doom, DSDA-Doom, Eternity Engine | ⬜ Not yet | — | — | ⬜ KEX | 0.0.4 |
| [SIGIL II](games/port-sigil-ii.json) | Chocolate Doom, Crispy Doom, DSDA-Doom, Eternity Engine | ⬜ Not yet | — | — | ⬜ KEX | 0.0.4 |
| [Spear of Destiny Mission 1 - Spear of Destiny](games/port-spear-of-destiny-mission-1-spear-of-destiny.json) | ECWolf, Wolf4SDL | ⬜ Not yet | — | — | ⬜ Original | 0.0.4 |
| [Spear of Destiny Mission 2 - Return to Danger](games/port-spear-of-destiny-mission-2-return-to-danger.json) | ECWolf, Wolf4SDL | ⬜ Not yet | — | — | ⬜ Original | 0.0.4 |
| [Spear of Destiny Mission 3 - Ultimate Challenge](games/port-spear-of-destiny-mission-3-ultimate-challenge.json) | ECWolf, Wolf4SDL | ⬜ Not yet | — | — | ⬜ Original | 0.0.4 |
| [Star Wars Jedi Knight: Dark Forces II](games/port-star-wars-jedi-knight-dark-forces-ii.json) | OpenJKDF2 | ⬜ Not yet | — | — | ⬜ GOG 1.01 | 0.0.4 |
| [Star Wars Jedi Knight: Mysteries of the Sith](games/port-star-wars-jedi-knight-mysteries-of-the-sith.json) | OpenJKDF2 | ⬜ Not yet | — | — | ⬜ GOG 1.0 | 0.0.4 |
| [Strife](games/port-strife.json) | Chocolate Strife, GZDoom, Rogue Engine, UZDoom | ⬜ Not yet | — | — | ⬜ Original · v1.2 | 0.0.4 |
| [Strife - Veteran Edition](games/port-strife-veteran-edition.json) | Chocolate Strife, GZDoom, Rogue Engine, UZDoom | ⬜ Not yet | — | — | ⬜ Original · v1.1 · v1.2 | 0.0.4 |
| [Team Fortress Classic](games/port-team-fortress-classic.json) | Xash3D-FWGS | ⬜ Not yet | — | — | ⬜ Original | 0.0.4 |
| [The Elder Scrolls II: Daggerfall](games/port-the-elder-scrolls-ii-daggerfall.json) | Daggerfall Unity | ⬜ Not yet | — | — | ⬜ GOG 1.07 | 0.0.4 |
| [The Elder Scrolls: Arena](games/port-the-elder-scrolls-arena.json) | OpenTESArena | ⬜ Not yet | — | — | ⬜ GOG 1.07 | 0.0.4 |
| [Tomb Raider I](games/port-tomb-raider-i.json) | OpenLara | ⬜ Not yet | — | — | ⬜ Remastered (GOG 1.1.2a) | 0.0.4 |
| [Tomb Raider II](games/port-tomb-raider-ii.json) | OpenLara | ⬜ Not yet | — | — | ⬜ Remastered (GOG 1.1.2a) | 0.0.4 |
| [Tomb Raider III](games/port-tomb-raider-iii.json) | OpenLara | ⬜ Not yet | — | — | ⬜ Remastered (GOG 1.1.2a) | 0.0.4 |
| [Undertale](games/port-undertale.json) | Butterscotch, UndertaleNDS | ⬜ Not yet | — | — | ⬜ 1.08 (GOG) | 0.0.4 |
| [Wolfenstein 3D](games/port-wolfenstein-3d.json) | ECWolf, Wolf4SDL | ⬜ Not yet | — | — | ⬜ v1.1 · v1.4 | 0.0.4 |
| [WWII GI](games/port-wwii-gi.json) | EDuke32, Raze, Rednukem | ⬜ Not yet | — | — | ⬜ Original | 0.0.4 |

## Games without a module

The general scanner may still find ROMs in the 🔎 ones. A test report on any of these is especially useful.

| Game | Platform | Code | Tested | Notes |
|---|---|---|---|---|
| [Abarenbou Tengu & Zombie Nation](games/abarenbou-tengu-and-zombie-nation-pc.json) | PC | 🔎 Generic scan | ⬜ Not yet | Most releases like this ship the ROM as a plain file. |
| [Astebros](games/astebros-pc.json) | PC | 🔎 Generic scan | ⬜ Not yet | Most releases like this ship the ROM as a plain file. |
| [Atari Game Vault](games/atari-game-vault-pc.json) | PC | 🔎 Generic scan | ⬜ Not yet |  |
| [Clock Tower: Rewind](games/clock-tower-rewind-pc.json) | PC | 🔎 Generic scan | ⬜ Not yet | Most releases like this ship the ROM as a plain file. |
| [Demons of Asteborg](games/demons-of-asteborg-pc.json) | PC | 🔎 Generic scan | ⬜ Not yet | Most releases like this ship the ROM as a plain file. |
| [Dino Land](games/dino-land-pc.json) | PC | 🔎 Generic scan | ⬜ Not yet | Most releases like this ship the ROM as a plain file. |
| [Dorke and Ymp](games/dorke-and-ymp-pc.json) | PC | 🔎 Generic scan | ⬜ Not yet | Most releases like this ship the ROM as a plain file. |
| [Double Dragon Advance](games/double-dragon-advance-pc.json) | PC | 🔎 Generic scan | ⬜ Not yet | Most releases like this ship the ROM as a plain file. |
| [Earnest Evans](games/earnest-evans-pc.json) | PC | 🔎 Generic scan | ⬜ Not yet | Most releases like this ship the ROM as a plain file. |
| [Feudal Bros.](games/feudal-bros-pc.json) | PC | 🔎 Generic scan | ⬜ Not yet | Most releases like this ship the ROM as a plain file. |
| [Final Zone](games/final-zone-pc.json) | PC | 🔎 Generic scan | ⬜ Not yet | Most releases like this ship the ROM as a plain file. |
| [Gargoyles Remastered](games/gargoyles-remastered-pc.json) | PC | 🔎 Generic scan | ⬜ Not yet | Most releases like this ship the ROM as a plain file. |
| [Glover](games/glover-pc.json) | PC | 🔎 Generic scan | ⬜ Not yet | Most releases like this ship the ROM as a plain file. |
| [Griffin](games/griffin-pc.json) | PC | 🔎 Generic scan | ⬜ Not yet | Most releases like this ship the ROM as a plain file. |
| [Iron Commando](games/iron-commando-pc.json) | PC | 🔎 Generic scan | ⬜ Not yet | Most releases like this ship the ROM as a plain file. |
| [Jim Power](games/jim-power-pc.json) | PC | 🔎 Generic scan | ⬜ Not yet | Most releases like this ship the ROM as a plain file. |
| [Justice Ninja Casey](games/justice-ninja-casey-pc.json) | PC | 🔎 Generic scan | ⬜ Not yet | Most releases like this ship the ROM as a plain file. |
| [Legend](games/legend-pc.json) | PC | 🔎 Generic scan | ⬜ Not yet | Most releases like this ship the ROM as a plain file. |
| [Marron's Day](games/marrons-day-pc.json) | PC | 🔎 Generic scan | ⬜ Not yet | Most releases like this ship the ROM as a plain file. |
| [MediaKite releases](games/mediakite-releases-pc.json) | PC | 🔎 Generic scan | ⬜ Not yet |  |
| [Psycho Dream](games/psycho-dream-pc.json) | PC | 🔎 Generic scan | ⬜ Not yet | Most releases like this ship the ROM as a plain file. |
| [Rendering Ranger: R2](games/rendering-ranger-r2-pc.json) | PC | 🔎 Generic scan | ⬜ Not yet | Most releases like this ship the ROM as a plain file. |
| [Return of Double Dragon](games/return-of-double-dragon-pc.json) | PC | 🔎 Generic scan | ⬜ Not yet | Most releases like this ship the ROM as a plain file. |
| [River City Girls Zero](games/river-city-girls-zero-pc.json) | PC | 🔎 Generic scan | ⬜ Not yet | Most releases like this ship the ROM as a plain file. |
| [Route-16 Turbo](games/route-16-turbo-pc.json) | PC | 🔎 Generic scan | ⬜ Not yet | Most releases like this ship the ROM as a plain file. |
| [Scurge: Hive](games/scurge-hive-pc.json) | PC | 🔎 Generic scan | ⬜ Not yet | Most releases like this ship the ROM as a plain file. |
| [Sega Game Honpo](games/sega-game-honpo-pc.json) | PC | 🔎 Generic scan | ⬜ Not yet |  |
| [Snow Bros.](games/snow-bros-pc.json) | PC | 🔎 Generic scan | ⬜ Not yet | Most releases like this ship the ROM as a plain file. |
| [Sunsoft Is Back!](games/sunsoft-is-back-pc.json) | PC | 🔎 Generic scan | ⬜ Not yet | Most releases like this ship the ROM as a plain file. |
| [Super 3D Noah's Ark](games/super-3d-noahs-ark-pc.json) | PC | 🔎 Generic scan | ⬜ Not yet | Most releases like this ship the ROM as a plain file. |
| [Top Racer Collection](games/top-racer-collection-pc.json) | PC | 🔎 Generic scan | ⬜ Not yet | Most releases like this ship the ROM as a plain file. |
| [Traysia](games/traysia-pc.json) | PC | 🔎 Generic scan | ⬜ Not yet | Most releases like this ship the ROM as a plain file. |

## No ROMs inside

Listed so nobody has to check them again.

| Game | Platform | Why |
|---|---|---|
| [DOOM 64](games/doom-64.json) | Epic Games (Nightdive remaster) | Native remaster. |

_Generated by `tools/build.py`. Edit the files in `games/`, not these tables._
