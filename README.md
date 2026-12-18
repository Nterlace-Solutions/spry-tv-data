# Spry TV data

The TV lists inside the Spry TV iPhone app, and its [privacy policy](PRIVACY.md). Each app version ships with a copy of these files.

Questions or problems? [Open an issue](https://github.com/Nterlace-Solutions/spry-tv-data/issues). Issues are public, so leave out anything private.

| File | What it holds |
|---|---|
| `data/tv-database.json` | One entry per TV brand, system and year range (US, 2016–2026): how Spry TV finds it, developer-mode steps, what Spry TV can do |
| `data/debloat-lists.json` | Per brand and system: packages safe to turn off, grouped in tiers, plus a never-touch list |
| `data/debloat-models.json` | Per-model lists tested by TV owners |
| `data/launchers.json` | Optional Home-screen apps, each pinned to a version, APK SHA-256 and signing certificate |
| `manifest.json` | Version and SHA-256 of every file above; for checking a copy |

Spry TV only turns apps off (`pm disable-user --user 0`) and can turn every one back on.

## Credits
- Debloat lists are derived from [CleanYourTV](https://github.com/Gathin23/cleanyourtv) (MIT License, Copyright (c) 2026 Gathin), commit `2dddc26058c59f5b308a4064d20b17be1346b105`.
- Launcher data refers to [OmarchyTV](https://github.com/piermark/omarchytv) (MIT License). Spry TV downloads its official releases; it does not redistribute them.

## Changing the data
1. Edit the JSON in `data/`.
2. Run `python3 tools/make_manifest.py --bump` to refresh `manifest.json`.
3. Copy the files into the app.
