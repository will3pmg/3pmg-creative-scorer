# Where Each Layer's Data Comes From

Every score has one honest source. Badge it in the report so a reader always knows what is measured versus inferred. Read this before running a pixel pass.

## The sources

**Concept, angle, creator, format.** Read in full from the naming convention plus the Meta API. This is the backbone, and it is why a disciplined naming system matters so much. An account named "Copy of Copy of final_v3" can only be scored on the API fields.

**Copy and CTA.** Read in full from the API. Primary text, headline, and CTA come straight back on the creative.

**Hook.** The honest ceiling. No available tool transcribes the first seconds of a video, and Meta does not return a transcript. Hook scoring works only for ads whose script or hook copy already lives in a catalog. Coverage is partial and human-maintained. Report the coverage (for example, "hooks scored on 6 of 13 concepts") rather than pretending it is complete.

**Static style.** Readable from the pixels. See the pixel-pass method below.

**Ad Library.** The connector's Ad Library search confirms active-ad counts, titles, and snapshot links, but returns no body copy or media. It is thinner than the account API for your own ads. Its real value is competitor accounts you do not own.

## The pixel pass (static style)

A real way to score static visual style from the actual image, not the name.

1. **Pull fresh.** Ask the Meta connector for `image_url` on the static creative_ids. The URL is signed and expires within minutes.
2. **Download immediately.** Fetch the image to disk in the same tight sequence, because the signature expires fast. A gap of a few minutes will return a signature mismatch.
3. **Downsize and tile.** Resize each image and tile several into one contact sheet, then read the sheet in a single vision pass. This keeps it token-light: a set of statics costs about one image read instead of one per ad.
4. **Classify.** Tag each static's style (text-card, photo, quote-card, comparison, native-UI, and so on) and score the variety.

## Honest limits

- Cannot read the first seconds of a video. Hook scoring needs a script catalog and coverage will be partial.
- Cannot judge video visual style frame by frame. Production style for video is inferred from format and naming; only static style is read from pixels.
- The pixel pass covers directly-hosted statics only. Catalog-dynamic ads (the `{{product.name}}` type) expose just a 64px thumbnail through the API, too small to classify.
- Signed image URLs expire in minutes, so the pull and download must run together, per campaign, not batched loosely.
- The Ad Library route is title-and-link only, so it does not fill the hook or copy gaps.

Concept, copy angle, and production style are where the real signal lives, and those are fully readable. Hook and static style are the layers that depend on inputs or a pixel pass.
