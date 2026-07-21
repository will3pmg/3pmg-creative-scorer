# creative-diversity-scorer

A [Claude Skill](https://support.claude.com/en/articles/12512142-getting-started-with-skills) that scores a Meta ad account's creative diversity, campaign by campaign, straight from live data via the Meta connector.

Part of [3PMG Creative Skills](../). Built by [Third Pillar Marketing Group](https://3pmg.co).

## What it does

Meta's Andromeda engine reads your creative and collapses near-duplicates into one entity, so fifty look-alike ads can compete like six. This skill measures the gap between your ad count and the distinct creative the auction actually sees.

With the Meta connector on, it pulls one campaign's live ads, collapses cosmetic variants to distinct concepts, and scores six layers: concept, copy angle, production style, creator, hook, and persona. It reports what the auction sees, where each number comes from, and the two lowest layers to fix first.

## Two things that make the score honest

- **Score by campaign, never by account.** Two ads that target different markets never compete, so scoring account-wide punishes correct localization. A consolidation campaign should score high; a single-market campaign can run leaner, and that is correct.
- **Diversity is a gate, not a strategy.** A varied library of things that do not convert is not the goal. Find the winners first, then build variety within them: new hooks, new styles, new pace. Variety still has to clear your CAC bar.

The full rubric and the concentration math are in [`references/rubric.md`](./references/rubric.md). Where each layer's data comes from, the token-light pixel-pass for static style, and the honest limits are in [`references/data-sources.md`](./references/data-sources.md).

## Install

1. Download `creative-diversity-scorer.skill` from the latest [release](../../../releases).
2. In [Claude](https://claude.ai), open the file and click **Save skill**.
3. Connect the Meta connector, then say: *"Score my [campaign name] creative diversity."*

## Requirements

- The **Meta (Facebook Ads) connector** enabled in Claude. Without it the skill has no data to read.
- Best results with a disciplined naming convention (see the companion [ad-naming-system](../ad-naming-system) skill) and a script/hook catalog for the hook layer.

## What's inside

```
creative-diversity-scorer/
├── SKILL.md                    # how Claude runs the skill, plus the portable prompt
└── references/
    ├── rubric.md               # the six layers, concentration math, tiers
    └── data-sources.md         # where each score comes from, the pixel pass, limits
```

## License

[MIT](../LICENSE).
