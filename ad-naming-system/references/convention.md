# The Naming Convention

Full definition of the convention the generator produces. Read this before building a workbook so you can explain any field to the user.

## The name

```
Format_Lang_Style_Creator_Angle_Month_ID_Geo_Ratio
```

Example: `VIDEO_EN_UGC_Winnie_Searching_Jul26_UGC210-2_HOU_9x16`

Segments join with a single underscore. No spaces anywhere. Empty segments are skipped, so a name with no ratio just ends after Geo.

## Segments, in order

| # | Segment | What it is | In the filename? |
|---|---------|-----------|------------------|
| 1 | Format | VIDEO / STATIC / CAROUSEL / GIF | Yes |
| 2 | Lang | EN / SP / ES (or the brand's languages) | Yes |
| 3 | Style | Production style, and it depends on Format | Yes |
| 4 | Creator | Person or source (StockLib, AIGen, Designer) | Yes |
| 5 | Angle | The argument the ad makes | Yes |
| 6 | Month | MonYY, e.g. Jul26 | Yes |
| 7 | ID | Code plus variant, e.g. UGC210-2 | Yes — variant lives here |
| 8 | Geo | 3-letter market or region code, or a service line | Yes — near the end |
| 9 | Ratio | 9x16 / 1x1 / 4x5 / 16x9 | Yes — last |
| — | Hook type | The first-3-seconds mechanic | No — a Catalog column |

## The two rules that are easy to get wrong

### Hook type is not in the filename

Teams keep one row per hook variant, because a single concept is usually shot with several different opening hooks (-1, -2, -3). Each variant is a different hook. If hook type were a name segment, the variants of one concept would differ in two places (hook and variant number) and scatter when the folder sorts.

So hook type is a Catalog column, not a name segment. The variant number rides on the ID (`UGC210-1`, `UGC210-2`). A diversity tool still reads hook type, just from the sheet the team hands it, not from the filename.

### Style depends on Format

Video styles and static styles are different vocabularies. A quote-card is a static style; a founder video is a video style. The workbook enforces this with a dependent dropdown: choosing VIDEO in the Format cell makes the Style cell offer video styles; choosing STATIC offers static styles. Pick Format first.

## Why Geo and Ratio go last

Filenames sort left to right. Put the concept identity first (Format through ID) and the render attributes last (Geo, then Ratio). Then every market and size cut of one concept shares an identical prefix and lands adjacent in a sorted folder.

```
..._Winnie_Searching_Jul26_UGC210-2_HOU_1x1
..._Winnie_Searching_Jul26_UGC210-2_HOU_9x16   ← same ad, sizes adjacent
```

If Geo or Ratio sat mid-name, changing a market or a size would jump the whole entry to a different part of the sort. Ratio is dead last so the size cuts of one ad sit right next to each other.

## Geo is a write-in

Markets change constantly, so Geo is a suggestion dropdown that accepts any typed value. Teams that use 3-letter city codes (HOU, DAL, SAT) just type them. Common values (ALL, Virtual, InHome, and a few codes) are offered but never enforced. Creator and Angle are write-in for the same reason.

## The ID and variant

ID is free text and carries the variant after a dash: `UGC210-2`, `TES001`, `CLD001-3`. This is deliberate. Because the variant is part of the ID and everything after the ID (Geo, Ratio) is identical across variants, the variants of one concept sort together. It is also what lets a diversity tool collapse `-1 / -2 / -3` back into a single concept when it dedupes.

## Adjusting the order

The order is a strong default. Adjust only for a real reason, and keep two invariants:

- Identity segments first, render attributes (Geo, Ratio) last, or folder adjacency breaks.
- Never move a per-variant field (hook) into the name.
