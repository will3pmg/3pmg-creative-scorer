# 3PMG Creative Skills

Two free [Claude Skills](https://support.claude.com/en/articles/12512142-getting-started-with-skills) for running paid-social creative like the modern auction actually rewards it: a **high volume of genuinely varied ad units**, named and cataloged so the variety can be measured.

Built and maintained by [Third Pillar Marketing Group](https://3pmg.co).

## Why this exists

Meta's Andromeda retrieval engine reads your creative to decide who sees it, then collapses near-duplicate ads into a single entity. So fifty look-alike ads can compete like six. The platform still rewards volume, but a pile of the same thing gets counted once. The move is a lot of creative that is actually different from each other.

These two skills give you the foundation for that:

| Skill | What it does |
|-------|--------------|
| [**ad-naming-system**](./ad-naming-system) | Generates a working spreadsheet that names your creative on a disciplined convention and catalogs every asset, so variety becomes machine-readable. |
| [**creative-diversity-scorer**](./creative-diversity-scorer) | With the Meta connector, scores one campaign's live creative for variety across six layers and shows what the auction actually sees. |

The naming system builds the catalog. The scorer reads it. Use them together.

## Install a skill

Each skill ships as a `.skill` file (a zip Claude understands) under [Releases](../../releases), and as plain source in its folder here.

**The fast way:**
1. Download the `.skill` file from the latest [release](../../releases).
2. In [Claude](https://claude.ai), open the file and click **Save skill**.
3. Ask Claude to name your creative, or to score a campaign. It follows the skill from there.

**From source:** the folders (`SKILL.md` plus `references/` and `scripts/`) are the skill. Zip a folder into `name.skill` with `./build.sh`, or point any Claude surface that reads skills at the folder directly.

## Rebuild the `.skill` files

A `.skill` is just a zip of the skill folder. No special tooling.

```bash
./build.sh        # writes dist/ad-naming-system.skill and dist/creative-diversity-scorer.skill
```

The included GitHub Actions workflow does this automatically and attaches both files to a release whenever you push a tag like `v1.0.0`, so release download counts track real installs.

## Tracking usage

GitHub gives you three honest signals with no extra setup:

- **Stars** on the repo.
- **Traffic** under Insights, which shows views and clones over the last 14 days.
- **Release download counts** per asset, which is the closest thing to an install count for the `.skill` files.

Cutting each skill into its own repository gives per-skill stars and traffic if you want finer-grained numbers later. This monorepo keeps them together for now.

## The write-up

The full story behind these tools, including the campaign-scoping lesson and the "diversity is a gate, not a strategy" caveat, is on the [3PMG blog](https://3pmg.co).

## License

[MIT](./LICENSE). Use them, fork them, adapt them for your brand.

---

Built by [Third Pillar Marketing Group](https://3pmg.co) · Marketing leadership without the overhead.
