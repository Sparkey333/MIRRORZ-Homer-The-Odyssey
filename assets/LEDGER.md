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

## Ledger discipline

One row per submitted job, including failures — a failed job that cost nothing still cost *time*, and the pattern of failures is the more useful record. Cost column is the measured estimate; where a `get_cost` preflight was run, it is the preflight figure.
