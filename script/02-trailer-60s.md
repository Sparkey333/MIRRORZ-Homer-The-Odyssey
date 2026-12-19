# NOSTOS — 60-second trailer

**Purpose:** the fourth rung of the release ladder, built early because a trailer is the artifact that has to carry the *argument*, not the spectacle. Everything here is chosen for what it proves.

The trailer is cut in three movements that mirror the film's own structure: **the frame**, **the testimony**, **the contradiction**. That order is the whole pitch — a viewer who watches sixty seconds should come away knowing this is a deposition, not a voyage.

---

## The rule that shapes the cut

**Generated length ≠ cut length.** Our models floor at 4s (Seedance) and 3s (Kling), but trailer cuts run 1.5–3s. So every shot below is *generated* at 5s and *cut* to 2–4s in the edit. That has a budget consequence worth stating plainly:

> This 60-second trailer costs **90 generated seconds**, not 60 — a 1.5× multiplier. Credits track generated seconds, and anyone costing a trailer off its runtime is a third under.

Two beats are exceptions and are generated at 10s because they play long and unbroken: the detonation (SH9, slow motion) and the final tribunal line (SH15).

---

## Movement A — The frame (0:00–0:15)

Open on the room, not the ocean. The single most common note on every prior screen *Odyssey* is that the wanderings arrive without a reason to doubt them; we give the audience the reason first.

## SCENE 90 — INT. TRIBUNAL / RECORDING ROOM — DAY

[SHOT 1 | WIDE | 5s | draft | static, locked off]
A converted hospital-ship conference room in hard daylight. Rows of recording equipment, a stenographer's station, water bottles, a plastic chair. Institutional, underfunded, painfully ordinary. A man sits alone facing a panel we only see the backs of. CHARACTER_REF: ODY

[SHOT 2 | CLOSE | 5s | draft | slow push]
CHARACTER_REF: ODY, cleaned up, hair still wet, in borrowed clothes a size too big. He looks worse cleaned up than he did wrecked. He is being asked something and has not answered yet.

[SHOT 3 | INSERT | 5s | draft | static, tight on screen]
A transcript screen. A cursor blinks in an empty answer field beneath a typed question. Then characters begin appearing, one at a time, as someone off-screen types what he is starting to say.

---

## Movement B — The testimony (0:15–0:44)

The wanderings, escalating. Every shot in this block is something **only he witnessed**. Per the bible's coverage rule, the block narrows as it goes: it opens wide and ends in single-POV, so the grammar is already arguing before any line is spoken.

## SCENE 91 — EXT./INT. THE TESTIMONY — VARIOUS

[SHOT 4 | WIDE / ESTABLISHING | 5s | draft | slow drone push-in]
A derelict deep-sea rig looms out of heavy fog at night, one massive rust-streaked radar dome rotating on its crown like a single unblinking eye.

[SHOT 5 | INSERT | 5s | draft | static, tight on hands]
CHARACTER_REF: ODY's scarred hands close over the launch's transponder unit and rip the feed out of it. The status light dies. On the rig's distant threat display, a contact resolving into a vessel name blanks to UNIDENTIFIED.

[SHOT 6 | CLOSE | 5s | draft | static]
The radar dome's single armored lens irises open with a mechanical shriek and swivels toward the sound.

[SHOT 7 | WIDE | 5s | draft | whip pan then hold]
Floodlights slam on in sequence around the rig's perimeter, blinding white, as automated turret housings unfold from the hull like a body waking up.

[SHOT 8 | MEDIUM | 5s | draft | handheld, chaotic]
CHARACTER_REF: ODY's crew scrambles under strobing light and turret fire; two go down before the rest clear the blast doors.

[SHOT 9 | WIDE | 10s | draft | slow motion on detonation, then hard cut to black]
The sensor dome blows outward in a single violent flash; every floodlight on the rig dies at once and the ocean goes fully dark. **Slow motion — per the bible, this is a beat he has replayed in his own head, and the audience is being told so.**

[SHOT 10 | CLOSE | 5s | draft | handheld, single POV, no wide coverage exists]
The strait. A crewman's hand vanishes upward out of frame in one motion. Water, dark, close. We never see what took him and we never see the whole strait. **No wide shot of Scylla exists anywhere in this film.**

[SHOT 11 | MEDIUM | 5s | draft | slow drift]
A lab interior on an island, too clean for this world. On a monitor, something biological is doing something it should not be doing. Dr. Kirke Asteriou watches it, unbothered.

[SHOT 12 | WIDE | 5s | draft | static, held long]
A poached marine preserve at dawn, water flat and wrong-coloured, hulls dead in it. The stillness after the crew has doomed itself.

---

## Movement C — The contradiction (0:44–1:00)

The turn. Everything above was **claimed**; this block is **corroborated**, and it does not match. This is the beat no other screen *Odyssey* can do, because no other screen *Odyssey* kept the frame.

## SCENE 92 — INT. LEO'S TERMINAL / TRIBUNAL — INTERCUT

[SHOT 13 | INSERT | 5s | draft | static, tight on screen]
Leo Vassiliou's terminal. Archived vessel telemetry resolves into a track — a route, with timestamps. It is the wrong route.

[SHOT 14 | INSERT | 5s | draft | static, tight on screen]
The tribunal transcript, scrolled back. A sentence in his own testimony sits directly beside the telemetry, and the two do not agree.

[SHOT 15 | CLOSE | 10s | draft | slow push, hold on the silence after]
CHARACTER_REF: ODY in the tribunal room, and for the first time he is not performing. He says a true thing with nothing to gain by it — and the room, which has believed him all along, finally goes quiet.

[SHOT 16 | INSERT | 5s | draft | static]
Black. Title: **NOSTOS**. Beneath it, small: *the return.*

---

## Cost

Run the tool over this file for the authoritative figure:

```bash
python3 pipeline/tools/break_script.py script/02-trailer-60s.md \
    --out-csv  pipeline/example_output/trailer_shot_list.csv \
    --out-json pipeline/example_output/trailer_clip_prompts.json
```

Sixteen shots, **90 generated seconds**, 16 generation calls, all at draft: **90 credits** — confirmed against the tool's own output, not estimated by hand. That is the whole trailer blocked and timed.

Promotion is where it gets expensive, and the ladder answers it: draft everything, watch it cut together, and promote **only** the shots that survive. Realistically that is four — SH5 (the "Nobody" beat, which carries the differentiation), SH9 (the detonation, the only spectacle shot worth the money), SH10 (Scylla, because single-POV at 480p reads as a limitation and at 4K reads as a *choice*), and SH15 (the last line, which is the film's actual argument). Those four are 30 seconds between them.

| Stage | Approach | Credits | Cumulative |
|---|---|---|---|
| Whole trailer, drafted | 90s × 1 | **90** | 90 |
| Promote 4 hero shots to Kling 4K | 30s × 6 | **180** | **270** |
| Promote the same 4 to Cinema Studio 4K instead | 30s × 24 | 720 | 810 |

**Drafted trailer plus a Kling finish is 270 credits** — the honest target. The Cinema Studio version is 810 and buys native 21:9; that is a top-up decision, not a default.

Note what the tiering does to the ratio: the four promoted shots are a third of the runtime and two-thirds of the cost. That is the ladder working as designed — the expensive tier is reserved for the shots that have already earned it.

## What this trailer deliberately does not do

No shot here is trying to out-spectacle a $250M film, and the montage is not built to. The most expensive-looking beat is a detonation that plays for two seconds; the beat the trailer is actually *built around* is a hand pulling a cable out of a transponder. That is the argument — the cunning is the set-piece — and it costs five credits to draft.
