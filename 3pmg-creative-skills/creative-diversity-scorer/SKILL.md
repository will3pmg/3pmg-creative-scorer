---
name: creative-diversity-scorer
description: Score a Meta ad account's creative diversity, campaign by campaign, straight from live data via the Meta connector. Use whenever someone wants to measure creative variety, diagnose creative fatigue or rising CPMs, understand what Meta's Andromeda engine "collapses," audit an ad library for sameness, or figure out why a high ad count is underperforming. Trigger on phrases like "score our creative," "are our ads diverse enough," "creative diversity," "creative similarity," "why are our CPMs climbing," "audit our Meta creative," "how many distinct ads do we really have," or when a paid-social account needs a variety diagnosis. Produces a per-campaign scorecard with a visual report. Requires the Meta connector.
---

# Creative Diversity Scorer

Grade a Meta campaign's creative on variety, not volume, and show where the score comes from. Meta's Andromeda engine reads creative to decide who sees it, then collapses near-duplicates into a single entity. So fifty look-alike ads can compete like six. This measures the gap between the ad count and the distinct creative the auction actually sees.

## The one rule: score by campaign, never by account

This is what makes the number honest. Collapse happens inside a retrieval pool, and two ads that target different markets never compete, so they cannot collapse into each other. Scoring account-wide punishes a brand for correctly localizing.

Score one campaign at a time. A consolidation or CBO campaign is the test bench and should score high. A single-market campaign should run leaner, and that is correct. Judge each campaign against its job, not against the others.

## Diversity is necessary, not sufficient

Say this out loud when presenting a score, so no one over-rotates on it. Variety is a gate, not a strategy. The winning loop is: find what actually works (pull cost-per-result), lean into that, then build variety *within* the winner, new hooks, new styles, new pace. Iterate the proven concepts and introduce experiments around them. A diverse library of things that do not convert is not the goal. Never recommend diluting spend into variety that has not cleared the CAC bar.

## Workflow (MCP-fed, not hand-entered)

The tool runs on live data pulled through the Meta connector. Nothing is typed in by hand.

1. **Pull.** With Meta connected, list the campaign's active ads and their creative_ids. Read the ad names (they usually encode creator, angle, format), then pull creative details (object_type, body, title, call_to_action_type, image_hash, video_id, thumbnail_url, child_attachments) for a sample spanning every distinct concept. Use the full listing for the concept-to-ad ratio.
2. **Dedupe to concepts.** Group by concept = creator x angle x production-style. Hook variants (-1, -2), date swaps, ratio swaps, and reused assets are the same concept. Report total active ads vs. distinct concepts; this ratio is the headline.
3. **Score six layers** (see `references/rubric.md` for the full rubric). Each layer counts distinct variations, then docks for concentration.
4. **Report.** Present a scorecard, the concept-to-ad ratio, the two lowest layers with specific buildable fixes, and a "what Meta sees" line (distinct entities vs. raw count). Optionally render a visual HTML report.

## The prompt

Paste this into a chat with Meta connected. It drives steps 1 to 4.

```
You are my Meta creative diversity analyst. Use the Meta connector to pull my
live creatives and score them against the rubric. Score ONE CAMPAIGN, not the
whole account. Do not guess at data you can pull. Pull it.

INPUTS
- Ad account: [ACCOUNT NAME OR ID]
- Campaign: [CAMPAIGN NAME OR ID, or "list my active campaigns first"]

STEP 1  Pull the campaign's active ads with creative_ids. Read the ad names.
        Pull creative details for a sample spanning every distinct concept.
STEP 2  Dedupe to concepts (creator x angle x production-style). Hook variants,
        date/ratio swaps, and reused assets are the SAME concept. Report total
        ads vs. distinct concepts.
STEP 3  Score six layers 1-10, variety then concentration penalty:
        concept, copy angle, production style, creator/source, hook, persona.
STEP 4  Composite = average. 8.0+ Strong, 5.0-7.9 Moderate, <5.0 At risk.
        Judge against the campaign's role.
STEP 5  Output: scorecard (dimension, score, one-line reason); concept-to-ad
        ratio; the two lowest layers with specific buildable fixes; a
        "what Meta sees" line (distinct entities vs. raw ad count).

Rules: be specific, quote real repetition, don't inflate thin layers,
short paragraphs, bold lead-ins, no em dashes.
```

## The six layers, in one line each

Full definitions and the concentration math are in `references/rubric.md`.

1. **Concept** — distinct ideas after dedupe. The headline.
2. **Copy angle** — the argument, not the wording.
3. **Production style** — variety *within* video and static. The lever most accounts miss.
4. **Creator / source** — distinct creators or visual sources.
5. **Hook** — the first-3-seconds mechanic.
6. **Persona** — how many distinct audiences the copy speaks to.

## Where each score comes from

Every layer has one honest source, and the report should badge it. Concept, angle, creator, and format read from the naming convention plus the API. Copy and CTA read from the API. Hook can only be scored for ads whose script or hook copy lives in a catalog, because nothing transcribes the first seconds of a video. Static style is read from the pixels with a quick vision pass; video style cannot be read frame by frame. Full detail, including the token-light pixel-pass method and its limits, is in `references/data-sources.md`. Read it before running a pixel pass.

## What a brand needs to run this well

- **A disciplined naming convention.** Concept, creator, angle, and format read from names that encode them. Names like "Copy of final_v3" can only be scored on the API fields. (The companion ad-naming-system skill builds this.)
- **A script and hook catalog.** The hook layer is only as deep as the sheet a brand maintains, keyed by filename with hook copy per row. It is always partial and always needs upkeep.

Static style is the one deep layer that needs no upkeep, since it reads from pixels on demand.

## Cadence

Run per campaign, weekly or biweekly, same scope each time, and track each composite as a trend line. A rising number means a refresh added variety, not just volume. Pair it with Meta's own Creative Fatigue and Creative Similarity metrics and the Opportunity Score, which drops when diversity is the constraint.

## Files

- `references/rubric.md` — the six layers in full, the concentration math, tiers.
- `references/data-sources.md` — where each layer's data comes from, the pixel-pass method, and the honest limits. Read before a pixel pass.
