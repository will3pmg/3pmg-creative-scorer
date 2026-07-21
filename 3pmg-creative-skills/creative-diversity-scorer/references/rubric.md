# The Rubric

Score variety, not volume. Every layer does the same thing: count the genuinely distinct variations, then dock points for concentration (how much sits in the single biggest bucket). Ten ads that are one concept score like one concept. This mirrors how Andromeda groups ads, so the score tracks real auction behavior, not vanity ad counts.

## The six layers

1. **Concept.** The most important one. After you collapse hook variants, ratio swaps, and asset reuse, how many truly different ideas are live? Most accounts find the number is a fraction of the ad count. This is the headline finding.

2. **Copy angle.** The argument, not the wording. "Skip the waitlist," "insurance covers it," and "watch your child progress" are three angles even if they share a headline. Thin angle variety is the most common hidden weakness.

3. **Production style.** The lever most accounts miss. Video and static are the workhorses and should carry most of the spend and volume; in practice the mix often skews static-heavy, around 60/40 static to video. That split is fine. The question is variety *within* each format. For video that means UGC and testimonial and explainer and founder and motion-graphic, not five cuts of one talking-head style. For static that means quote-card and photo and typographic and comparison and native-UI. An account can be deep on creators and angles yet score low here because it renders everything one way.

4. **Creator / source.** Distinct creators or visual sources. A deep bench that all films the same style still needs style variety on top of it.

5. **Hook.** The first three seconds. If every ad opens with the same announcement, the account is one mood. Hook scoring depends on a script/hook catalog (see data-sources.md).

6. **Persona.** How many distinct people the copy is written for. One default persona repeated is a ceiling on reach, because Andromeda uses creative to find audiences.

## The concentration math

For each layer:

- Count the distinct variations present.
- Compute the share held by the single largest bucket.
- Base score scales with distinct count against a sensible ceiling for that layer.
- Apply a penalty that grows as the top bucket dominates.
- Clamp to 1-10.

A layer with many even buckets scores high. A layer with many buckets but 80 percent in one still scores low, because the auction sees the concentration, not the count.

## Composite and tiers

Composite = average of the layers scored, to one decimal.

- **8.0 and up: Strong.**
- **5.0 to 7.9: Moderate,** real gaps to close.
- **Below 5.0: At risk,** the auction is likely collapsing the library into far fewer entities than the ad count implies.

Always read the tier against the campaign's job. A CBO consolidation campaign that lands Moderate has a real problem. A single-market geo campaign that lands Moderate is often perfectly healthy, because its job is to prove a proven angle locally, not to carry the full spread of the library.

## Presenting the score

- Lead with the concept-to-ad ratio and the "what Meta sees" line. That is the number that lands.
- Name the two lowest layers and give specific, buildable fixes: the exact angle, hook, style, or creator to add, not "add more variety."
- Flag any layer scored on partial data (see data-sources.md) so the score is honest.
- Restate that diversity is a gate, not a strategy: iterate the proven winners and build variety within them, rather than chasing variety for its own sake.
