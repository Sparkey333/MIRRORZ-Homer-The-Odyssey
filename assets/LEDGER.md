# Generation ledger

Every generation this project has submitted, with its job ID, cost and outcome. Per `pipeline/PIPELINE.md` §6 ("keep a ledger"), this is the record that makes a sequence's real cost knowable before greenlighting the next one.

**The media itself is not in this repo.** Two reasons, one of them new:

1. `.gitignore` has always excluded generated media — clips and stills live in Higgsfield, not in git.
2. **The Higgsfield CDN host (`d8j0ntlcm91z4.cloudfront.net`) is denied by this session's egress policy.** Downloading the binaries was attempted and refused at the proxy with a 403 on CONNECT. That is an organisation policy denial, not a transient failure, so the files cannot be pulled into the repo from an agent session at all — only from a browser logged into the account.

The consequence worth stating: **nothing below has been visually inspected.** The clips were generated blind and reviewed only by their parameters. Every quality judgement is still outstanding.

---

## Run 001 — Polyphemus, Trap and Trick (2026-08-01)

Release-ladder rung 1: the first four shots of `script/01-sample-scene-polyphemus.md`, drafted.

| Clip | Job ID | Model | Dur | Credits | Status |
|---|---|---|---|---|---|
| ODY reference | `dc474a77-cfb7-45af-be34-397b221762b8` | `soul_cast` | — | **0.12** | completed |
| S14_SH1A | `3c297873-5d3c-4d5c-8598-4b2b593642b3` | `seedance_2_0_mini` | 10s | **10** | completed |
| S14_SH1B | `fe933a6d-071b-400b-be9d-b3019b671d84` | `seedance_2_0_mini` | 10s | **10** | completed, **unchained** |
| S14_SH2 | `3e76bd51-c46d-48b8-899a-8f887afe83bc` | `seedance_2_0_mini` | 5s | **5** | completed |
| S14_SH3 | `3b545543-5801-42e7-82ea-689f6ce9cbba` | `seedance_2_0_mini` | 5s | **5** | completed, prompt defect |
| S14_SH4 | `152bf72e-cfd8-4948-b281-b7d642e1ee9c` | `seedance_2_0_mini` | 5s | **5** | completed |
| — | `52efb685-a7b7-4e75-bb55-728c373bd3ea` | `seedance_2_0_mini` | 10s | 0 | **failed** (chain attempt) |

**Total: 35.12 credits.** Estimated 35 for the video; the character reference added 0.12, which is close enough to free that it should never again be a reason to skip locking identity.

Cost preflights confirmed the documented rates exactly: `seedance_2_0_mini` at 480p silent returned 10 credits for 10s — 1 cr/s, as recorded in `docs/05-model-selection.md`.

### Finding 1 — the documented chaining method does not work as written

`pipeline/PIPELINE.md` §3 says a 20s beat is handled by generating segment A, then feeding its last frame back as the `start_image` of segment B. Passing **segment A's job ID** as `start_image` is the obvious reading of that, and it **fails** — the API resolves the video job to an `image_job` whose URL is an `.mp4`, and the generation errors out (`52efb685`, no charge).

The missing step is frame extraction: the last frame has to be rendered to an actual image before it can seed segment B. Until that is proven, **`break_script.py`'s `chain_from` wiring describes an intent, not a working call.** SH1B here was generated unchained, with continuity carried by prompt text alone — which is exactly the "long take plus a stub" problem the balanced-split logic was written to avoid, one level up.

This is the highest-value thing to fix next, and it costs 10 credits to verify.

### Finding 2 — `image_references` is being coerced to `image`

Every call attaching the ODY reference requested `role: image_references`, which is the role `models.py` records Seedance as supporting and the role the whole identity-lock argument rests on. The API echoed back `role: "image"` on all three. Whether that is a synonym or a silent downgrade to first-frame-only pinning is **unverified**, and it matters: if it is a downgrade, the claim in `docs/05-model-selection.md` that faces can be locked upstream on Seedance needs revisiting.

Checkable for free the moment the clips can be viewed — if ODY's face drifts within a single 10s clip, it was a downgrade.

### Finding 3 — prompt defect in SH3

A stray CJK character survived into the submitted prompt: `"Cold industrial menace, no人 visible."` The clip generated and was charged. Whether it degraded the result is unknown until it can be viewed. Re-rolling costs 5 credits.

### Finding 4 — where the balance went

Generation history shows two unrelated jobs on 2026-07-27: `e4c23ece` and `cb35f87a`, both `seedance_2_0` at **4K, 15s, audio on**, for a civil-engineering advertisement. At the premium end of the measured rates those two account for the great majority of the 986 → 70.6 drop that this session opened by investigating. They are not NOSTOS work.

The balance was subsequently topped up mid-session and stood at **236.06** after this run.

---

## Run 002 — the virality slate (2026-12-18)

Twelve stills and eight clips covering canonical *Odyssey* beats, in and out of the 2026 film.
Planned and reasoned in `docs/08-virality-slate.md`.

**Opening balance 3,000 — closing balance 2,732. Measured spend: 268 credits.**

### Stills — 28 credits across 13 jobs

The server routes by `use_case`, which is how the dual-render split is actually enforced:
`film_story` → `seedream_5_5`, `illustration` → `nano_banana_3`. Do not pin these models by
hand or the split is lost.

| # | Beat | Job ID | Model | Status |
|---|---|---|---|---|
| 1 | Tribunal, eating badly | `624c2d5c-d1d2-41af-8694-2b5c69f93407` | `seedream_5_5` | completed |
| 2 | Argos | `f5d5ca6a-992d-4a5a-86ea-985252e8f325` | `seedream_5_5` | completed |
| 3 | The scar | `b68c152b-5344-4194-91d2-64d3fc277213` | `seedream_5_5` | completed |
| 4 | Nausicaa — **first attempt** | `c4c656a7-eb09-4641-b41f-96c01de378f5` | `seedream_5_5` | **nsfw, 0 cr** |
| 4 | Nausicaa — reworded | `4bb5062e-dcc9-4918-8bf6-273f6584fb77` | `seedream_5_5` | completed |
| 5 | The covered face (Phaeacians) | `13c801a3-5b51-4c83-b51d-90bb88283924` | `seedream_5_5` | completed |
| 6 | Penelope unpicking the shroud | `a8710199-cc5e-422d-9447-436cbd9f8079` | `seedream_5_5` | completed |
| 7 | The bow | `7b1290f8-6d91-465a-90b6-c580039771fd` | `seedream_5_5` | completed |
| 8 | The stake (anime) | `0c92b9e4-25ff-4af1-8a11-bd0ad0f28221` | `nano_banana_3` | completed |
| 9 | Scylla (anime) | `a05fa01a-f989-4d21-96da-c995365c9e65` | `nano_banana_3` | completed |
| 10 | Circe's pigs (anime) | `9952f33d-092a-4545-825f-08729a17fa4e` | `nano_banana_3` | completed |
| 11 | **"Nobody"** — 9:16 | `b7d7fce6-8240-48d5-b40d-b45d209c4c7b` | `seedream_5_5` | completed |
| 12 | **"Nobody is killing me"** — 9:16 | `6d1314d5-0086-4d2b-a0df-3bf3d717d9d0` | `nano_banana_3` | completed |

`seedream_5_5` at 4K was quoted at **2.5 cr** (2k: 1.5 cr). **`nano_banana_3` was never
individually quoted** — the 28-credit stills total is measured by balance difference, so the
per-model split is inferred, not priced. Quote it before relying on it.

### Clips — 240 credits, 8 jobs, all 480p/10s/audio-on drafts

Each opens on its approved still via `start_image` in `mode: omni_reference`. Quoted at exactly
30 cr each before submission and billed at exactly that.

| # | Beat | Job ID | Opens on | Ratio |
|---|---|---|---|---|
| 101 | **"Nobody."** | `e030b614-6bc1-4e44-8042-561cc7f5dafa` | still 11 | 9:16 |
| 102 | **"Nobody is killing me!"** | `846a136e-1fe1-4fdb-974d-ada49184254c` | still 12 | 9:16 |
| 103 | The covered face | `6a2b6a43-9549-4ac7-b2e3-b9328de27da2` | still 5 | 21:9 |
| 104 | Argos | `c3258102-9657-47b3-87c2-9b1feacb9480` | still 2 | 21:9 |
| 105 | Scylla, no wide shot | `62b505a5-7ba5-45da-b4b5-6eaa0bdcc4ea` | still 9 | 21:9 |
| 106 | Tribunal, "I don't remember" | `7b66d88b-f870-4e3e-aae0-9ba59bb97d05` | still 1 | 21:9 |
| 107 | The scar | `1ff1e65e-e7e0-455d-83fc-5caf93bb417b` | still 3 | 21:9 |
| 108 | The stake, cut to black | `3ded4412-adc3-4ebf-a5a0-ed2c20140a09` | still 8 | 21:9 |

**All eight are promotable to 1080p or 4K until 2026-12-25** via `draft_job_id`. After that the
window closes and a finish means re-rolling the shot. That is a hard deadline on reviewing them.

### Virality Predictor — both attempts failed

| Target | Job ID | Status |
|---|---|---|
| clip 101 | `520c6ab4-d32f-49fb-b1d1-a6f13b85638b` | **failed** — "Something went wrong" |
| clip 102 | `d26198ab-3e83-4ba0-b352-b0d10e0359a5` | queued, then abandoned unresolved |

It runs on a `brain_activity` model and returned a generic error on the first clip; the second sat
queued without reaching a terminal state. **No virality score exists for any asset in this repo.**
The untested hypothesis is that it rejects 480p input, in which case it cannot be run until a clip
is promoted — which would make scoring cost ~190 credits per clip (30 draft + 160 finish), not 30.
Verify that before promoting anything *in order to* score it.

### Finding 5 — two July defects were closed by the platform, not by us

- **Chaining.** Finding 1 recorded that feeding job A's ID in as B's `start_image` resolves to an
  `.mp4` and errors. `seedance_2_5` has a native `video_extension` mode, and the 15s cap that
  forced splitting is now 30s. The missing frame-extraction step was never needed.
- **`image_references`.** Finding 2 flagged a possible silent downgrade to first-frame pinning.
  **It was a synonym.** The catalogue documents `image_references` as the role and states that
  role `image` maps there. No quality was ever lost, and the identity-lock claim in
  `docs/05-model-selection.md` stands.

### Finding 6 — every price in the repo was wrong by 3× in one direction

Drafts went **1 → 3 cr/s**; 1080p went **9 → 16**; 4K finish went **24 → 28**. The Polyphemus
scene reprices from 800 to **1,345** credits and the trailer from 90 to **270**. The direction is
not uniform: drafting got *more* expensive while finishing got *relatively* cheaper, which
inverts the old advice to draft everything indiscriminately. Rates were re-measured
2026-12-18 and `pipeline/tools/models.py` now carries them.

### Finding 7 — the content filter rejects Homer before it rejects us

Still 4 was refused for the word "naked" in a scene whose literal Homeric content is a naked
castaway appearing before Nausicaa and her companions (*Od.* VI.127–141). Rewriting to "wrapped
only in a torn strip of sailcloth" passed and lost nothing, because the scene's point is
destitution, not nudity. **Expect this on Kalypso and on Book XXII.** Budget a rewrite pass, and
note that the rejection is free — a refused job costs 0.

### Finding 8 — the CDN is still blocked, four months on

Unchanged from Run 001: `d8j0ntlcm91z4.cloudfront.net` returns **403 on CONNECT** at the agent
proxy. **None of these 20 assets has been seen by the agent that made them.** Every judgement in
`docs/08-virality-slate.md` is a judgement of the prompt. Twenty assets now sit unreviewed with a
seven-day promotion clock on eight of them, which makes a human review pass the single highest-value
action available to this project.

---

## Ledger discipline

One row per submitted job, including failures — a failed job that cost nothing still cost *time*, and the pattern of failures is the more useful record. Cost column is the measured estimate; where a `get_cost` preflight was run, it is the preflight figure.
