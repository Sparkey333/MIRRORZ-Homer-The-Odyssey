# MIRRORZ — Homer's Odyssey

A serious attempt at an AI-generated epic retelling of the *Odyssey*, built to be shown — clips and proof-of-work released strategically rather than a deck full of promises.

**Working title of the adaptation: *NOSTOS*.**

## Creative intent

- **Uncensored, but truthful and tasteful.** The ancient world was brutal and its sexual mores were not ours; the retelling doesn't sand that off, and it doesn't leer at it either. Depict what the source depicts, with the weight it actually carried.
- **Brutal war, honestly staged.** Violence with consequence and aftermath, not choreography.
- **Technique as an argument.** Slow motion, unusual coverage, and the layered-reveal structure that made the *Matrix* script land — the form should be doing work, not decorating.
- **A modern transposition, not a costume drama.** Full genre-shift to a near-future maritime thriller, in the tradition of what *O Brother, Where Art Thou?* did with the Depression-era Delta — the "monsters" rebuilt as institutions.

## Repository map

| Path | What's in it |
|---|---|
| `docs/01-source-analysis.md` | What the two uploaded Odyssey editions actually are, and how they're being used |
| `docs/02-adaptation-landscape.md` | Every prior screen *Odyssey*, what Nolan's 2026 film cut, and where that leaves a lane |
| `docs/03-story-bible.md` | **The bible** — the tribunal frame, the world, the cast, the content rules, the look |
| `docs/04-adaptation-method.md` | **The method** — Trap / Trick / Cost / Icon, the repeatable Homer → scene loop |
| `docs/05-model-selection.md` | Live-verified Higgsfield models, measured credit costs, budget reality |
| `script/00-outline.md` | *NOSTOS* treatment — logline, cast mapping, Books I–XXIV beat sheet |
| `marketing/one-pager.md` | The pitch, with the honest numbers and the release ladder |
| `script/01-sample-scene-polyphemus.md` | One scene taken all the way to annotated shots |
| `script/02-trailer-60s.md` | The 60-second trailer, shot by shot and costed |
| `docs/06-dual-render-mechanic.md` | **The dual render** — animation as the unreliable register |
| `docs/07-competitive-parity.md` | **Parity** — the 2026 film's 10 strengths and 10 criticisms, sourced, each answered |
| `assets/LEDGER.md` | Every generation submitted, with job IDs, costs and findings |
| `pipeline/PIPELINE.md` | Script → scenes → shots → clips, with the three-tier iteration ladder |
| `pipeline/tools/break_script.py` | Parses annotated scenes into shot lists, costs and generation payloads |
| `pipeline/tools/render_board.py` | Renders that breakdown as a self-contained HTML shot board |
| `pipeline/tools/models.py` | Verified model constraints and measured credit rates |
| `pipeline/example_output/` | The sample scene, broken down end-to-end, plus the rendered board |

## The process in one line

Reduce a Book to **Trap / Trick / Cost / Icon** → transpose each invariant separately → break into scenes by location-and-time → break into shots by coverage grammar → generate cheap at draft, promote only on an explicit yes, finish only the survivors.

## Quick start

```bash
python3 pipeline/tools/break_script.py script/01-sample-scene-polyphemus.md \
    --out-csv  pipeline/example_output/shot_list.csv \
    --out-json pipeline/example_output/clip_prompts.json
```

Prints a per-tier cost estimate and flags every shot that collides with a real model constraint. The JSON rows carry a `generation_payload` that can be handed straight to Higgsfield `generate_video`.

```bash
python3 pipeline/tools/render_board.py pipeline/example_output/clip_prompts.json \
    --out pipeline/example_output/board.html --balance 70.6
```

Renders the same breakdown as a shot board — one HTML file, no assets, openable in a browser. Every number on it is read from the JSON or from `models.py`; the credit balance is a flag because it is the one figure here that moves on its own.

## The differentiation, in one paragraph

Nolan's *The Odyssey* opened 17 July 2026 to $263.7M worldwide and 95% on Rotten Tomatoes. It is the definitive period-spectacle version, and it **cut the Phaeacians** — and with them the frame in which Books IX–XII are not narration but *Odysseus talking*, to hosts he needs passage from, about events no surviving witness can corroborate. A classicist's review listed what was missing as "no 'Noman' trick, no rapt Phaeacian audience, and no Cretan tales." Those are the three things this project is built on, and no screen *Odyssey* — 1954, 1997, 2000, 2024, 2026 — has kept them. See `docs/02-adaptation-landscape.md`.

## Status

The method, the tooling, the model economics, the adaptation-landscape research, the story bible and the pitch are done — the research verified against live sources in July 2026, the economics against the live API.

**First clips generated 2026-08-01** — the Trap and the Trick of the Polyphemus scene, four shots, five calls, 35.12 credits. Job IDs, costs and findings are in `assets/LEDGER.md`. Two of those findings matter more than the footage: the documented segment-chaining method **does not work as written**, and `image_references` is being silently coerced to `image`, which puts the identity-lock claim in question.

The clips themselves have **not been viewed** — this session's egress policy denies the Higgsfield CDN, so they can only be reviewed from a browser logged into the account.

The balance moves faster than anything else here — **1,334 → 986 → 70.6 → 236.06** across three days, the last of those a top-up. The measured per-second rates have not moved at all. Re-check the balance with `balance` before planning any batch, and treat every percentage in these docs as of its stated date rather than as current.

Next: the 60-second trailer in `script/02-trailer-60s.md`, drafted end to end for 90 credits.
