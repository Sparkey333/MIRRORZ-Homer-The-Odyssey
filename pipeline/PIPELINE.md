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
- **20s** — reserved for a scene's master/establishing beat or a montage. `seedance_2_5` renders **up to 30s in one call** (verified 2026-12-18), so a 20s beat is now a single generation and needs no stitching at all. Beyond 30s, the join is `video_extension` mode: pass the finished clip as `video_references` with `extension_mode: 'forward'` and the model continues it natively. `break_script.py` still splits and emits the chain wiring for anything over the cap, and segments are balanced deliberately (40s → 20+20, never 30+10) because two even halves cut together and a long take followed by a stub does not.

  > **Resolved 2026-12-18.** The July failure — passing segment A's *job ID* as segment B's `start_image`, which resolved to an `.mp4` and errored — is no longer the method. `seedance_2_5` ships a first-class `video_extension` mode, so continuation is a documented parameter rather than the frame-extraction hack that was missing. The 15s cap that forced the split in the first place is also gone (30s). **The old workaround should not be reinstated; the frame-extraction step was never needed.**

### Shot annotation syntax (parsed by `pipeline/tools/break_script.py`)

```
## SCENE <id> — <SLUGLINE>

[SHOT <n> | <TYPE> | <duration>s | <tier: draft|finish_1080|finish_4k> | <camera move (optional)>]
Action / prompt-seed text goes here. Can span multiple lines.
Mention CHARACTER_REF: <NAME> when a locked reference image should be attached.
```

## 4. Reference-locked consistency (the actual cost-and-continuity trick)

Generate each principal character and recurring location **once**, as a small still-image "reference sheet" (`generate_image` with `soul_cinematic` for cinema-grade stills, or `soul_cast` for a consistent reusable character identity). Save the resulting media ID. From then on, attach that reference to every `generate_video` call for that character or location.

**Which role you attach it through is not a detail — it decides how well identity holds.**

- **`image_references`** is the real thing: a persistent identity signal applied across the whole clip, and `seedance_2_5` takes **up to 30 of them**. July recorded the API echoing back `role: "image"` and flagged a possible silent downgrade — **that is settled: it was a synonym.** The catalogue now documents `image_references` as the role and states that role `image` *maps there*. Nothing was ever downgraded.
- **`start_image`** is the fallback: it pins frame one and then lets identity drift as the clip runs.

This still has one consequence worth keeping: **`cinematic_studio_3_0` has no `image_references` role** — its media roles are `image`, `start_image`, `end_image`. But it is no longer the finish tier. Every tier now runs `seedance_2_5`, which keeps the full reference-role set at every resolution, so identity is locked once and holds from draft through delivery. Use `start_image` to open on an approved keyframe; use `image_references` to hold a face steady through a take. They are different jobs.

`break_script.py` resolves the correct role per model and warns whenever a shot carrying `CHARACTER_REF` lands on a tier that can only pin the first frame.

This keeps faces, costumes and sets consistent across dozens of independently-generated clips — which a text prompt alone will not reliably do — and means you never pay to re-invent a character's design in every shot.

## 5. Three-tier iteration loop

| Tier | Purpose | Model | Resolution | Audio | Measured cost |
|---|---|---|---|---|---|
| **`draft`** | Validate blocking, pacing, performance and dialogue — fail fast, fail cheap | `seedance_2_5`, identity via `image_references` | 480p | **on** | **3 cr/s** |
| **`finish_1080`** | Delivery for social and web. **Promotes an approved draft** | `seedance_2_5` + `draft_job_id` | 1080p | on | **16 cr/s** |
| **`finish_4k`** | Delivery for the film itself. Locked shots only. **Promotes a draft** | `seedance_2_5` + `draft_job_id` | 4K | on | **28 cr/s** |


The architecture changed in December and it matters more than the rates. The July ladder ran **a different model per tier**, so every step up re-rolled the shot and you lost the take you had approved. `seedance_2_5` **promotes a draft**: a 480p draft can be finalized at 1080p or 4K within **seven days**, rendering the same content. So the thing you approve is the thing that ships, and "watch the whole film before finishing any of it" is now a supported workflow rather than an aspiration. `final_budget` is gone with `kling3_0`, which was removed from the catalogue. Promotion is billed over the draft's full duration, so a promoted shot costs draft **+** finish — budget with `estimate_shot_lifecycle()`.

**Promotion rule:** a shot advances a tier only after an explicit "yes, this reads right" — never auto-promote a batch. Most of the iteration (and most of the failed attempts) should happen entirely in Tier 0, where a bad take costs almost nothing.

## 6. Cost strategy

- **Preflight, don't guess.** `estimate_video_cost` / `estimate_image_cost` price a request without submitting it (the old `get_cost: true` flag is accepted but does nothing). They are free and instant. Use one before any finish submission and before any batch over ~10 clips. `break_script.py` prints a whole-scene estimate up front, but it derives from measured rates — the quote is the authority. A quote returns a `quote_ref` you can submit directly.
- **Know what the scene costs before you start it.** Re-measured 2026-12-18: the nine-shot, 90-second Polyphemus scene runs **270 credits as all-draft** and **1,345 credits tiered as written** — up from 90 and 800 in July, because the draft rate tripled (1 → 3 cr/s). The 60-second trailer is **270 credits**, up from 90. Internalise the ratio, not the absolute: **per second, draft → 4K finish is a 9.3× multiplier** (3 → 28), and promoting rather than re-rolling means you pay 31 cr/s for a finished second, not 28. Re-run the tool after any scene edit.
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
- **segment chaining** for any shot over the 30s model cap, with each segment's `chain_from` wired to the previous segment for `video_extension`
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

- **Draft:** `seedance_2_5` — 4–30s, 480p/720p/1080p/4K, 21:9, native audio, full reference-role set including `image_references` (max 30). Promotable for 7 days.
- **Finish (1080p / 4K):** the same `seedance_2_5` draft, promoted via `draft_job_id`. Not a separate model and not a re-roll.
- **Retired:** `seedance_2_0_mini`, `seedance_2_0` and `kling3_0` were all removed from the catalogue between July and December 2026. `cinematic_studio_3_0` survives but is unused and its 24 cr/s rate is **unverified since July**.


`veo3_1_lite` was dropped from the draft tier back in July: its durations are the discrete set {4, 6, 8}, so it cannot render our 5s or 10s standard units.

Costs move with plan and load — treat the measured table as a planning tool and `get_cost: true` as the authority.
