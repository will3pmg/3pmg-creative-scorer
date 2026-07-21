---
name: ad-naming-system
description: Build a brand's ad/creative file naming convention and a functional Excel catalog that generates filenames automatically. Use this whenever someone wants to standardize how paid-media creative is named, set up or clean up a creative naming convention, build a creative catalog or asset database, tag ads by format/style/angle/hook/creator, or prep a creative library so it can be scored for diversity. Trigger on phrases like "naming convention," "how should we name our ads," "creative catalog," "ad file names," "asset taxonomy," "organize our creative library," "tag our creative," or when a brand's Meta/TikTok/paid-social assets need consistent, machine-readable names. Works for any brand; ask for the brand's context first, then generate a customized workbook.
---

# Ad Naming System

Build a paid-media creative naming convention plus a working Excel workbook that any brand's team can use to name assets consistently and keep a catalog that a creative-diversity tool can read.

The output is one `.xlsx` with four tabs: a Convention guide, a live Name Builder (dropdowns that auto-build the filename), a Catalog (the working database, one row per hook variant), and a Taxonomy (every dropdown value, editable). The filename builds itself from the selected fields.

## Why the design is the way it is

Two ideas drive every decision. Explain them to the user so the convention sticks.

**Machine-readability.** Modern ad platforms (Meta's Andromeda retrieval, for one) read creative to decide who sees it and collapse near-duplicates into a single entity. A disciplined name that encodes format, style, creator, angle, and market lets a diversity tool score the library straight from the filename. Names like "Copy of final_v3" can't be scored on anything.

**Folder adjacency.** Filenames sort left to right. So the concept identity goes first and the render attributes (Geo, then Ratio) go last. That way every size and market cut of one ad shares an identical prefix and lands together in a sorted folder.

## The convention

```
Format_Lang_Style_Creator_Angle_Month_ID_Geo_Ratio
```

Example: `VIDEO_EN_UGC_Winnie_Searching_Jul26_UGC210-2_HOU_9x16`

Segments join with underscores, no spaces. Full segment definitions, rules, and the reasoning are in `references/convention.md` — read it before generating a workbook so you can explain any field.

Two rules that are easy to get wrong:

- **Hook type is NOT in the filename.** Teams keep a row per hook variant, and each variant is a different hook. If hook were in the name, variants would differ in two places and scatter in the folder. Hook type lives as a Catalog column instead, so variants stay adjacent and the tool still reads the hook from the sheet. The variant number rides on the ID (`UGC210-2`).
- **Style depends on Format.** Video styles and static styles are different lists. The workbook wires this with a dependent dropdown, so picking VIDEO shows video styles and STATIC shows static styles.

## Workflow

### 1. Gather the brand's context

Before generating anything, ask the user for what makes their taxonomy specific. Keep it to a short back-and-forth; sensible defaults exist for everything.

- Brand name (used in the filename of the workbook).
- Which formats they run (default: VIDEO, STATIC, CAROUSEL, GIF).
- Production styles they use, split by format if they know them (e.g. video: UGC, testimonial, commercial, explainer, founder; static: quote-card, photo, typographic, native-UI). Defaults are in `references/taxonomy.md`.
- Their common angles / messaging territories.
- Their creators or asset sources (people, stock, AI, designer).
- Their markets — do they use city or region codes? Bilingual?
- Whether they keep scripts and hooks (so the Catalog includes those columns, which it does by default).

If the user has an existing catalog or asset list, read it and infer their real styles, creators, angles, and markets from it rather than asking cold. Mirror their existing vocabulary.

### 2. Build a brand config

Translate the answers into a JSON config the generator reads. The full schema and every default is in `references/taxonomy.md`. Minimum viable config is just `{"brand": "..."}` — everything else falls back to defaults. Override only what the brand actually uses. Seed a handful of the brand's real assets into `examples` so the workbook opens populated, not blank.

### 3. Generate the workbook

```bash
pip install openpyxl --break-system-packages -q
python scripts/build_naming_system.py --config brand.json --out /mnt/user-data/outputs/
```

Or with pure defaults and no config:

```bash
python scripts/build_naming_system.py --brand "BrandName" --out /mnt/user-data/outputs/
```

The script writes `<Brand>_Ad_Naming_System.xlsx`. It always recalculates cleanly; the filename cells use `TEXTJOIN` and the Style column uses an `INDIRECT` dependent dropdown.

### 4. Verify, then deliver

After generating, load the file back and confirm the example filenames build correctly and the dependent-style validation is present (the script prints a check). Then present the file and briefly explain the four tabs and the two rules above. Offer to seed more of the brand's real assets or to hand the Catalog to a creative-diversity scorer next.

## Customizing the convention itself

The segment order is a strong default, not a law. If a brand has a real reason to change it (for example, they never localize, so Geo is pointless), you can adjust the `ORDER` list in the generator. Keep identity segments first and render attributes (Geo, Ratio) last, or you lose folder adjacency. Never put a per-variant field (like hook) into the name.

## Files

- `references/convention.md` — the full convention: every segment, the rules, the reasoning. Read before generating.
- `references/taxonomy.md` — default deep option sets (formats, styles by format, the 16-hook taxonomy, angles, etc.) and the config schema for customizing per brand.
- `scripts/build_naming_system.py` — the workbook generator. Brand-agnostic; driven by a config or CLI flags.
