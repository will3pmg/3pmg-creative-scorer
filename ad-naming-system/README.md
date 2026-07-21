# ad-naming-system

A [Claude Skill](https://support.claude.com/en/articles/12512142-getting-started-with-skills) that builds a brand's paid-social creative naming convention and a working Excel catalog that generates filenames automatically.

Part of [3PMG Creative Skills](../). Built by [Third Pillar Marketing Group](https://3pmg.co).

## What it does

Ask Claude to set up ad naming for your brand and this skill runs the interview, then generates `<Brand>_Ad_Naming_System.xlsx` with four tabs:

- **Convention** — the naming rules, explained.
- **Name Builder** — pick from dropdowns and the filename writes itself with a live formula.
- **Catalog** — the working database, one row per hook variant, doubling as your script and hook store.
- **Taxonomy** — every dropdown value, editable, so the lists grow with your brand.

Style options change based on the format (video styles vs. static styles). Hooks come from a 16-mechanic taxonomy. Markets are free write-ins. It works for any brand.

## The convention

```
Format_Lang_Style_Creator_Angle_Month_ID_Geo_Ratio
```

Example: `VIDEO_EN_UGC_Winnie_Searching_Jul26_UGC210-2_HOU_9x16`

Two rules the generator enforces:

- **Render attributes go last.** Geo then Ratio sit at the end so every size and market cut of one concept shares an identical prefix and stays adjacent in a sorted folder.
- **Hook type is not in the filename.** You keep a row per hook variant, so hook type lives as a catalog column. That keeps variants adjacent and still lets a scorer read the hook from the sheet.

Full detail in [`references/convention.md`](./references/convention.md). Default option sets and the config schema are in [`references/taxonomy.md`](./references/taxonomy.md).

## Install

1. Download `ad-naming-system.skill` from the latest [release](../../../releases).
2. In [Claude](https://claude.ai), open the file and click **Save skill**.
3. Say: *"Set up an ad naming system for my brand."*

## Use it

The generator is brand-agnostic and driven by an optional JSON config. Minimum is just a brand name:

```bash
pip install openpyxl
python scripts/build_naming_system.py --brand "Acme" --out ./out/
```

Override any taxonomy list with a config (see [`references/taxonomy.md`](./references/taxonomy.md) for the schema):

```bash
python scripts/build_naming_system.py --config brand.json --out ./out/
```

## What's inside

```
ad-naming-system/
├── SKILL.md                     # how Claude runs the skill
├── references/
│   ├── convention.md            # the full naming convention and its rules
│   └── taxonomy.md              # default option sets + config schema
└── scripts/
    └── build_naming_system.py   # the workbook generator
```

## Requirements

- To run the generator directly: Python 3 and `openpyxl`.
- To use as a skill: a Claude surface that supports Skills.

## License

[MIT](../LICENSE).
