# Model Selection — Verified Against the Live Catalogue

Everything here was read off the live Higgsfield catalogue (`models_explore`) and priced with real `get_cost` preflights, which return a price without submitting a job. **Rates verified 2026-07-26.**

**Balance: 986 credits, Ultra plan — checked 2026-07-27.** It was 1,334 the day before, and the percentages in the budget table below are computed against 986. Re-check the balance before planning any batch; unlike the per-second rates, it moves on its own.

Re-verify before any large batch. Catalogues and prices move, and the numbers below drive real spending decisions.

---

## The three models this pipeline runs on

### 1. Seedance 2.0 (+ Mini) — the identity spine

`seedance_2_0` / `seedance_2_0_mini`, Bytedance.

This is the backbone, and the reason is one capability the others don't have: it accepts **`image_references`** — a persistent identity signal applied across the whole clip. Its media roles are `start_image`, `end_image`, `image_references`, `video_references`, `audio_references`.

Nothing else in our shortlist can do this. That single fact decides the architecture: a character's face is locked here, at draft and refine, not at final.

- Duration 4–15s continuous · 480p/720p/1080p/4K (1080p and 4K require `mode: std`) · supports **21:9**
- Mini is capped at 480p/720p but keeps the full reference-role set — so **drafts can already be identity-locked**, which is the whole trick.

### 2. Cinema Studio Video 3.0 — the finish

`cinematic_studio_3_0`, Higgsfield. "Most advanced cinema-grade model."

- Duration 4–15s · up to 4K · **21:9** · `genre` hint (`epic`, `action`, `drama`, `noir`, `horror`) matching our register exactly
- Media roles: `image`, `start_image`, `end_image`

**Constraint that matters: it has no `image_references` role.** Identity at this tier can only be pinned through `start_image`, which fixes frame one and then lets identity drift as the clip runs. Any doc claiming we pass `image_references` to the final tier is wrong; the tool now emits a warning whenever a shot with character references lands here.

The practical consequence: **the final tier is not where you discover what a character looks like.** Lock the face in Seedance, export a clean frame, and hand that frame to Cinema Studio as `start_image`.

### 3. Kling v3.0 — the cost lever

`kling3_0`, Kling. Multi-shot, audio sync, motion transfer.

- Duration 3–15s · `mode: std | pro | 4k` · `sound: on | off`
- Media roles: `start_image`, `end_image` only — **no `image_references`**
- Aspect ratios **16:9 / 9:16 / 1:1 only — no 21:9**

Kept specifically because of what the preflight turned up, below.

---

## Measured costs

Every row is a real `get_cost` response, not an estimate.

| Model | Configuration | 10s cost | Per second |
|---|---|---|---|
| `seedance_2_0_mini` | 480p, silent | **10 cr** | 1.0 |
| `seedance_2_0_mini` | 480p, silent (5s = 5 cr) | 5 cr | 1.0 |
| `seedance_2_0` | 1080p, `mode: std`, silent | **90 cr** | 9.0 |
| `cinematic_studio_3_0` | 1080p, silent | **100 cr** | 10.0 |
| `cinematic_studio_3_0` | 4K, audio on | **240 cr** | 24.0 |
| `kling3_0` | 4K, sound on | **60 cr** | 6.0 |

**Cost is strictly linear in duration.** Checked with a second preflight per model against the derived rate: `seedance_2_0` at 1080p for 15s came back at exactly 135 (15 × 9), and `cinematic_studio_3_0` at 4K with audio for 5s at exactly 120 (5 × 24). Both matched to the credit, so `rate × seconds` is a sound estimator and the scene totals `break_script.py` prints can be trusted for planning.

### The finding that changes the plan

**Kling 3.0 at 4K with audio costs 60 credits per 10s. Cinema Studio 3.0 at 4K with audio costs 240 — four times more for the same resolution and duration.**

Kling at full 4K is also *cheaper per second than Seedance at 1080p* (6 vs 9). The intuitive ladder — cheap draft, mid refine, expensive final — is not what the price list actually says.

What Kling gives up for that 4× saving is real, though, and it is why it isn't simply the default final tier:

- **No 21:9.** Our project framing is cinemascope. Kling output is 16:9 and needs a crop or a `reframe` pass to match.
- **No `image_references`.** Identity must arrive as a locked `start_image`.

So Kling is registered as **`final_budget`**: the right call for 16:9 action coverage where 4K matters more than scope framing, and for volume work where four Kling shots beat one Cinema Studio shot. Cinema Studio stays the choice for hero shots that need native scope and genre control.

### Draft is effectively free

At 1 credit per second, the entire nine-shot, 90-second Polyphemus scene generates as draft for **90 credits** — about 9% of the current balance. There is no economic reason to be careful in draft, and every reason to be ruthless: generate four variations, throw three away, iterate blocking until it's right, and only then spend.

---

## Budget reality check

Run the numbers before promising a feature film, because they are sobering.

| Target | Approach | Credits | vs. 986 balance |
|---|---|---|---|
| One 9-shot scene (90s), all draft | Seedance Mini 480p | **90** | 9% |
| One 9-shot scene (90s), tiered as written | draft + refine + final | **800** | **81%** |
| 2-min trailer, all Cinema Studio 4K | 120s × 24 | **2,880** | 292% — out of reach |
| 2-min trailer, all Kling 4K | 120s × 6 | **720** | 73% — reachable, but it is the whole budget |
| 90-min feature, all Cinema Studio 4K | 5,400s × 24 | **129,600** | ~131× the balance |

Two conclusions worth stating plainly:

1. **Generating a full feature at final quality is not financially reachable** at these rates, now or after a top-up of any reasonable size. The realistic deliverable is a fully drafted film — every shot blocked and timed at draft tier — with final quality spent only on the sequences that actually get shown.
2. **A 4K trailer is reachable today** — but only just, and only one way: cut on Kling and reframed to scope, it costs 720 against a 986 balance. That is 73% of everything available for a single deliverable, so it is a decision to make deliberately rather than drift into. Generated on Cinema Studio instead, the same trailer costs three times the balance.

A third conclusion follows from the first two: **one tiered scene (800) and one 4K trailer (720) cannot both be paid for.** At the current balance they are alternatives, not a sequence.

The tiering in `pipeline/PIPELINE.md` exists to make that split explicit rather than discovering it halfway through a batch.

---

## Deliberately not used

- **`veo3_1_lite`** — previously listed as a draft option. Dropped: its durations are the discrete set **{4, 6, 8}**, so it cannot render our 5s or 10s standard units at all, and its media roles (`start_image`, `end_image`) exclude `image_references`. Seedance Mini is cheaper to reason about, hits any duration 4–15s, and keeps identity locking. No reason to carry both.
- **`cinematic_studio_video` / `_v2`** — superseded by 3.0; v2 caps at 12s and v1 at fixed 5/10s.
- **`marketing_studio_video`** — product-ad workflow, wrong shape for narrative.

## Supporting tools

- `generate_image` with `soul_cinematic` (cinema-grade stills, concept art, 21:9) or `soul_cast` (consistent cinematic character identity) — builds the reference sheets that everything downstream depends on.
- `upscale_video` / `topaz_video` — finishing pass to 2160p, cheaper than regenerating at 4K.
- `reframe` — the 16:9 → 21:9 conversion that makes the Kling cost saving usable.
