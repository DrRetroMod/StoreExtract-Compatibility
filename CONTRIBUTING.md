# Contributing

## Files

Each game is one file, `games/<id>.json`. The id matches the StoreExtract module id where there is one.

```json
{
  "id": "tmnt-cowabunga",
  "title": "TMNT: The Cowabunga Collection",
  "group": "Konami",
  "platform": "Steam",
  "notes": "",
  "code": { "status": "supported", "module": "tmnt-cowabunga.json", "since": "v0.0.1", "needs": [] },
  "releases": [
    {
      "label": "Steam",
      "ids": [],
      "result": "verified",
      "expected_roms": 20,
      "expected_bios": 0,
      "reports": [
        { "date": "2026-12-18", "storeextract": "v0.0.3", "result": "verified",
          "tester": "DrRetroMod", "found": "20/20", "notes": "" }
      ]
    }
  ]
}
```

- **`code`** is written by `tools/build.py` from the StoreExtract modules. Only set it by hand for a game without a module: `"generic"` (the general scanner may find the ROMs), `"needs-work"`, `"none"` or `"not-a-rom"`. Use the game's `notes` to say why.
- **`releases[].result`** is the latest result for that release: `verified`, `partial`, `broken` or `untested`.
- **`reports`** is the history. Add a new report at the end rather than editing old ones, and update `result` to match it. `found` is what the README shows, such as `13/13` or `34/34 + FDS BIOS`.

## Adding a test report

1. Run the release through StoreExtract and note how many expected ROMs and BIOS files came out verified.
2. Append a report to that release in `games/<id>.json`. If your release isn't listed, add it with its label and game ID.
3. Run `python3 tools/build.py --render-only` to refresh the README, then open a pull request.

Only report on copies you own. Never attach ROMs, keys or disc images to issues or pull requests.

## Updating from StoreExtract

After a StoreExtract release:

```bash
python3 tools/build.py --storeextract ../StoreExtract
```

This adds new modules, source port releases and releases, updates each module's status, and keeps every report. A release the module marks as tested gets a first report if it has none.

It also happens on its own: `.github/workflows/sync.yml` runs every 6 hours (and on demand), checks out StoreExtract and commits any change here. StoreExtract's own `update-compatibility` workflow can trigger it straight away after a release.

Reports made before StoreExtract was split from RomExtract have a `romextract` version; new ones use `storeextract`.

Source port games (`code.status` is `ports`) come from `storeextract/data/ports.json`: one game per title, one release per known version, and `expected_roms` is how many files StoreExtract should recognise.
