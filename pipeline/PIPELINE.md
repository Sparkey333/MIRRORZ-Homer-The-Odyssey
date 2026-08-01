# The Script → Screen Pipeline

A repeatable process for taking a written scene, breaking it down into shots, and turning those shots into AI-generated video clips short enough to iterate on cheaply and long enough to actually direct — so a full sequence (and eventually a full film) can be previsualized, tested, and refined before spending real money on final-quality generations.

This adapts standard live-action previs/animatic practice (storyboard → animatic → previs → final plate) onto today's generative video tools, with three cost tiers standing in for "storyboard sketch → animatic → final render."

## 1. Script → Scenes

A **scene** is one continuous location-and-time dramatic unit — same rule as a screenplay slugline (`INT./EXT. LOCATION — TIME`). Split a new scene whenever the location changes, time jumps, or POV shifts (e.g., cutting from Ody's testimony to Leo's search back home). See `script/00-outline.md` for our beat-level breakdown and `script/01-sample-scene-polyphemus.md` for one scene taken all the way to shots.

**Getting from Homer to a scene in the first place is its own method** — the Trap / Trick / Cost / Icon frame for reducing an Odyssey book to its invariants and transposing them one at a time. That's `docs/04-adaptation-method.md`, and it's the stage that runs before this one.

## 2. Scenes → Shots

Break each scene into individual camera setups using standard shot grammar:

- **WIDE / ESTABLISHING** — orients the audience in space.
- **MEDIUM** — a character or two, body-language coverage.
- **CLOSE** — face/reaction, or a specific detail (hands, an object).
- **INSERT** — a detail cutaway (a switch, a wound, a screen).
- **OTS / TWO-SHOT** — conversation coverage.
- **POV** — what a character sees.

Rule of thumb: a dialogue scene needs one establishing shot plus 3–6 coverage shots; an action sequence needs more, and shorter, shots.

## 3. Shots → Clips (5s / 10s / 20s units)

Every shot becomes one clip-generation unit. Pick duration by what's actually happening, not by habit:

- **5s** — a single simple beat: a reaction, an insert, a held gesture. Cheapest and most reliable for AI video coherence — default here when in doubt.
- **10s** — one continuous camera move (push-in, pan, handheld drift) covering one clear action, or a short exchange.
- **20s** — reserved for a scene's master/establishing beat or a montage. **Every model we use caps at 15s** (verified against the live catalogue — see `docs/05-model-selection.md`), so a 20s beat is architected, not requested as one call: generate segment A, take its last frame, feed it back as the `start_image` of segment B, and cut on action between them. `break_script.py` does this splitting automatically and emits the chain wiring — a 20s shot becomes `S14_SH1A` + `S14_SH1B`, each 10s, with B's `chain_from` pointing at A. Segments are balanced deliberately (20s → 10+10, never 15+5) because two even halves cut together and a long take followed by a stub does not. Treat "one unbroken 20-second take" as a stitching problem, not a prompt problem.

  > **Unproven as of 2026-08-01.** Passing segment A's *job ID* as segment B's `start_image` — the obvious reading of the above — **fails**: the API resolves the video job to an image whose URL is an `.mp4` and the generation errors out (see `assets/LEDGER.md`, Finding 1). A frame-extraction step is missing: A's last frame has to be rendered to a real image first. Until that is verified, `break_script.py`'s `chain_from` field describes the intent, not a working call, and any 20s beat is really two independent 10s generations held together by prompt text.

### Shot annotation syntax (parsed by `pipeline/tools/break_script.py`)

```
## SCENE <id> — <SLUGLINE>

[SHOT <n> | <TYPE> | <duration>s | <tier: draft|refine|final> | <camera move (optional)>]
Action / prompt-seed text goes here. Can span multiple lines.
Mention CHARACTER_REF: <NAME> when a locked reference image should be attached.
```

## 4. Reference-locked consistency (the actual cost-and-continuity trick)

Generate each principal character and recurring location **once**, as a small still-image "reference sheet" (`generate_image` with `soul_cinematic` for cinema-grade stills, or `soul_cast` for a consistent reusable character identity). Save the resulting media ID. From then on, attach that reference to every `generate_video` call for that character or location.

**Which role you attach it through is not a detail — it decides how well identity holds.**

- **`image_references`** is the real thing: a persistent identity signal applied across the whole clip. Only the **Seedance 2.0 family** offers it among the models we use.
- **`start_image`** is the fallback: it pins frame one and then lets identity drift as the clip runs.

This has a consequence that runs against intuition: **`cinematic_studio_3_0` — our final tier — has no `image_references` role at all.** Its media roles are `image`, `start_image`, `end_image`. So the final tier is *not* where a character's look gets established. Lock the face at draft/refine on Seedance (Mini keeps the full reference-role set even at 480p, so drafts are identity-locked too), export a clean frame from the approved take, and hand *that frame* to Cinema Studio as `start_image`.

`break_script.py` resolves the correct role per model and warns whenever a shot carrying `CHARACTER_REF` lands on a tier that can only pin the first frame.

This keeps faces, costumes and sets consistent across dozens of independently-generated clips — which a text prompt alone will not reliably do — and means you never pay to re-invent a character's design in every shot.

## 5. Three-tier iteration loop

| Tier | Purpose | Model | Resolution | Audio | Measured cost |
|---|---|---|---|---|---|
| **`draft`** | Validate blocking, pacing, composition — fail fast, fail cheap | `seedance_2_0_mini`, identity-locked via `image_references` | 480p | off | **1 cr/s** |
| **`refine`** | Lock composition + character identity once blocking is approved | `seedance_2_0` (`mode: std`), `image_references` attached | 1080p | off | **9 cr/s** |
| **`final`** | Hero shots that survived refine — native 21:9 scope + genre control | `cinematic_studio_3_0`, `genre: epic`, identity via `start_image` | 4K | on | **24 cr/s** |
| **`final_budget`** | 4K volume work where scope framing matters less than shot count | `kling3_0` (`mode: '4k'`), identity via `start_image` | 4K | on | **6 cr/s** |

`final_budget` exists because the preflight numbers refused to follow intuition: **Kling at 4K with audio costs a quarter of Cinema Studio at 4K with audio**, and less per second than Seedance at 1080p. What it gives up is real — no 21:9 (needs a `reframe` pass) and no `image_references` — but for four shots instead of one, that trade is often correct. Full reasoning and the measured table are in `docs/05-model-selection.md`.

**Promotion rule:** a shot advances a tier only after an explicit "yes, this reads right" — never auto-promote a batch. Most of the iteration (and most of the failed attempts) should happen entirely in Tier 0, where a bad take costs almost nothing.

## 6. Cost strategy

- **Preflight, don't guess.** Every `generate_video`/`generate_image` call accepts `get_cost: true`, which returns the credit cost without submitting a job. It's free and instant. Use it before any `final` submission and before any batch over ~10 clips. `break_script.py` prints an estimate for a whole scene up front, but the estimate is derived from measured rates — the preflight is the authority.
- **Know what the scene costs before you start it.** The nine-shot, 90-second Polyphemus scene runs **90 credits as all-draft** and **800 credits tiered as written**. Those ratios, not the absolute numbers, are the thing to internalise: **per second, draft → final is a 24× multiplier**, and this scene's particular tier mix lands at ~9× its all-draft cost. Re-run the tool after any scene edit; these figures move whenever a shot is added or re-tiered.
- **Check the balance separately, and don't infer it from this page.** It has moved by an order of magnitude twice in two days (1,334 → 986 → 70.6) without anything in this repo touching it. At the balance last checked, even the all-draft scene is out of reach — so the affordable unit of work is a handful of shots, not a scene. See the reachability table in `docs/05-model-selection.md`, and re-check before trusting that too.
- **Silence is free-ish.** Keep Tier 0 audio off (`generate_audio: false` / `sound: 'off'`) — audio adds cost/complexity for zero benefit while you're only testing blocking.
- **Batch variations, don't loop calls.** Use the `count` parameter (up to 4) to get several attempts at a shot in a single call, then pick a winner, instead of firing sequential single-result calls.
- **Never re-design a character.** Reuse the locked reference stills from §4 — regenerating a face/costume from scratch every shot is both more expensive and less consistent than reusing a reference.
- **Default short.** 5s inserts/reaction shots are cheaper *and* more reliable than 15–20s continuous takes for current AI video models — cut around a limitation rather than fight the model for a long unbroken shot.
- **Keep a ledger.** Log every generation's clip ID and credit cost (see `pipeline/example_output/`) so a sequence's real cost is known before greenlighting the next one.

## 7. Naming & versioning

`{scene_id}_SH{shot}_v{n}` — e.g. `S14_SH06_v1`, then `S14_SH06_v2` for a redo. Never overwrite a version; keep prior takes until a shot is locked, so a director can go back.

## 8. Assembly

Approved Tier 2 clips get pulled into a rough-cut timeline (any NLE) with placeholder music/SFX before anything gets called "the trailer" or "the movie." This pipeline produces *shots* — the edit is a separate, human pass on top of it.

## 9. Tooling

`pipeline/tools/break_script.py` parses the shot-annotation syntax from §3 out of a screenplay-markdown file and emits:

- a **shot list** (CSV) — flat and human-scannable, one row per shot
- **per-clip generation payloads** (JSON) — the exact `params` dict to hand to `generate_video`, with model, resolution, aspect ratio, audio and genre already resolved from the tier
- **segment chaining** for any shot over the 15s model cap, with each segment's `chain_from` wired to the previous segment
- a **cost estimate** per tier and per scene, from the measured rates in `models.py`
- **warnings** where a shot collides with a real model constraint — an unsupported duration, a missing 21:9, or a character reference landing on a tier that can only pin the first frame

`CHARACTER_REF: NAME` markers are extracted into a structured `character_refs` field and *stripped from the prompt text* — the reference travels as a media attachment, so leaving the literal marker in the prompt would just feed the model a token it cannot act on.

```bash
python3 pipeline/tools/break_script.py script/01-sample-scene-polyphemus.md \
    --out-csv pipeline/example_output/shot_list.csv \
    --out-json pipeline/example_output/clip_prompts.json
```

See `pipeline/example_output/` for this run against our worked sample scene.

`pipeline/tools/render_board.py` renders that JSON as a **shot board** — a single self-contained HTML page carrying the per-shot cards, prompts, configs and constraint warnings, the cost-by-tier table, and the scene's cost against the credit balance. It is the artifact to put in front of anyone who is not going to read a CSV.

```bash
python3 pipeline/tools/render_board.py pipeline/example_output/clip_prompts.json \
    --out pipeline/example_output/board.html \
    --balance 70.6
```

The board restates nothing: shot numbers come from the JSON and per-second rates from `models.py`, so it cannot drift from the tool that produced it. The one figure it cannot derive is the credit balance, which is why that is a flag rather than a constant — pass the live number, and treat the default as stale.

## Models this pipeline currently targets

Verified against the live catalogue and priced with real `get_cost` preflights on **2026-07-26**. Constraints and measured rates live in `pipeline/tools/models.py`; the reasoning behind each choice is in `docs/05-model-selection.md`. Re-verify with `models_explore` before any large batch.

- **Draft:** `seedance_2_0_mini` — 4–15s, 480p/720p, 21:9, full reference-role set including `image_references`
- **Refine:** `seedance_2_0` at `mode: std` — 4–15s, up to 4K (we hold at 1080p to keep the tier cheap), 21:9, `image_references`
- **Final:** `cinematic_studio_3_0` — 4–15s, up to 4K, 21:9, `genre` hint; **`start_image` only, no `image_references`**
- **Final (budget):** `kling3_0` at `mode: '4k'` — 3–15s, 4K, **16:9 only**, `start_image` only

`veo3_1_lite` was dropped from the draft tier: its durations are the discrete set {4, 6, 8}, so it cannot render our 5s or 10s standard units, and it has no `image_references`.

Costs move with plan and load — treat the measured table as a planning tool and `get_cost: true` as the authority.
