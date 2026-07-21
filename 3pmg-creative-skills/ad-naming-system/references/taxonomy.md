# Taxonomy Defaults and Config Schema

The generator ships with sensible defaults for every list. Override only what a brand actually uses. Mirror the brand's own vocabulary wherever possible; if they have an existing catalog, pull their real styles, creators, angles, and markets from it.

## Config schema

Pass a JSON file with any subset of these keys. Anything omitted uses the default below.

```json
{
  "brand": "BrandName",
  "langs": ["EN", "SP", "ES"],
  "styles": {
    "VIDEO": ["UGC", "Testimonial", "..."],
    "STATIC": ["QuoteCard", "PhotoCard", "..."],
    "CAROUSEL": ["Testimonial", "ShowDontTell", "..."],
    "GIF": ["MotionGfx", "..."]
  },
  "creators": ["StockLib", "AIGen", "Designer"],
  "angles": ["Waitlist", "Convenience", "..."],
  "hooks": ["Question", "Stat", "..."],
  "geos": ["ALL", "Virtual", "InHome"],
  "ratios": ["9x16", "1x1", "4x5", "16x9"],
  "statuses": ["Example", "Active", "Deployed", "..."],
  "examples": [
    {
      "Concept": "...", "Status": "Example", "Format": "VIDEO", "Lang": "EN",
      "Style": "UGC", "Creator": "...", "Angle": "...", "Hook": "Confession",
      "Month": "Jul26", "ID": "UGC001-1", "Geo": "ALL", "Ratio": "9x16",
      "Campaign": "...", "Hook Copy": "..."
    }
  ]
}
```

Only `brand` is required. `styles` can override one format and leave the others as defaults.

## Default formats

`VIDEO`, `STATIC`, `CAROUSEL`, `GIF`, `CATALOG`

## Default styles, by format

Video and static are the workhorses; the diversity that matters is variety *within* each, so keep these lists deep.

**VIDEO:** UGC, Testimonial, Commercial, BrandHero, HowTo, Explainer, Illustrated, AIGen, EDU, ExampleSession, Mashup, Yapper, MotionGfx, StockVideo, GreenScreen, Founder, Screencast, NativeUI-Chat, NativeUI-Search, BoldPoster, BenefitsCard, EligibilityCard

**STATIC:** QuoteCard, PhotoCard, TypographicCard, Comparison, NativeUI-Chat, NativeUI-Search, BoldPoster, EligibilityCard, BenefitsCard, SplitLayout, FullBleed, Testimonial, WaitlistCard, HonestCard, SummerCard, StatCard, CarouselFrame

**CAROUSEL:** Testimonial, ShowDontTell, WaitlistDisruptor, Summer4Reasons, Comparison, BenefitsCycle, HowItWorks, MythVsFact

**GIF:** MotionGfx, NativeUI, BoldPoster, StatLoop

**CATALOG:** DynamicProduct, Carousel, Collection, Overlay, LifestyleFrame, GridCollection, InstantStorefront, CatalogUGC

Catalog (dynamic product) ads are their own format. If the brand is ecommerce, this format matters: catalog ads are a distinct lever from prospecting creative, and an ecommerce account under-using them is leaving performance on the table. For pure service or lead-gen brands, CATALOG can be ignored.

## Default hook taxonomy (16 mechanics)

These are the standard direct-response opening mechanics. This list rarely needs changing per brand; it is meant to be comprehensive.

Question, Stat, PatternInterrupt, DirectCallout, Confession, Authority, Curiosity, ProblemAgitation, Announcement, SocialProof, Contrarian, BoldClaim, RelatableScenario, MythBust, Command, Reassurance

Quick guide to disambiguate the tricky ones:

- **PatternInterrupt** — "stop scrolling," a hard visual or verbal break.
- **DirectCallout** — names the audience: "Autism parents, listen up."
- **Confession** — vulnerable first person: "I was at my wit's end."
- **Authority** — cites an expert or credential: "Every specialist says the same thing."
- **Contrarian** — rejects the category norm: "Everyone makes this sound easy. I won't."
- **BoldClaim** — a strong assertion: "This is the biggest window of the year."
- **RelatableScenario** — a specific everyday picture: "Three kids, one minivan."
- **MythBust** — corrects a belief: "Don't wait until X."
- **Command** — imperative: "Listen up," "Do not wait."
- **Reassurance** — "you're not alone."

## Default angles

Waitlist, Convenience, Insurance, Switcher, Searching, ClinicalTeam, SummerUrgency, Transformation, MythBuster, SocialProof, ParentPartner, Honest, Protective, Mashup, Show, NoCommute, Eligibility, BenefitsCycle, Authority, Belonging, Validation, Generalization, Launch, BrandStory, Access, Cost

These lean toward one brand's world. Replace them with the brand's real messaging territories; angle is a write-in field, so the list is a starting menu, not a cage.

## Default markets (Geo)

ALL, Virtual, InHome, HOU, DAL, SAT, AUS

Geo accepts write-ins. Swap in the brand's own market codes, or leave the defaults if they mostly run national creative (ALL).

## Default ratios

9x16, 1x1, 4x5, 16x9

## Default statuses

Example, Active, Deployed, Ready to Deploy, In Production, Paused, Archived, Draft

## Catalog columns (fixed)

The Catalog always has these columns in this order:

Concept, Status, Format, Lang, Style, Creator, Angle, Hook, Month, ID, Geo, Ratio, Filename (auto), Campaign, Spend $ (MCP), Hook Copy, Full Body Script, Script link, Asset link

`Filename (auto)` is a `TEXTJOIN` formula. `Spend $ (MCP)` is left blank on purpose; performance data is meant to join later from the ad platform, not be typed by hand. Hook Copy, Full Body Script, and the links are where the deep hook/script layer lives, one row per variant.
