# The Adaptation Method

**How any Book of the Odyssey becomes a NOSTOS scene, and any NOSTOS scene becomes clips.**

This is the repeatable loop. It exists so that adapting Book XII is the same job as adapting Book IX — not a fresh act of invention every time — and so that two people (or two sessions) breaking down different books produce compatible output.

The first four stages are standard adaptation and screenwriting practice. Stage E is where this deviates from a normal writers' room, because the thing we're feeding is a generative model with hard constraints, not a crew.

---

## Stage A — Extract the invariants

Before transposing anything, reduce the episode to what *must* survive for it to still be that episode. Every Odyssey episode answers the same four questions. Write down the four answers before writing a single line of new story.

| | The question | Why it's load-bearing |
|---|---|---|
| **1. The Trap** | What makes this situation inescapable by force? | If force would solve it, it isn't an Odyssey episode. |
| **2. The Trick** | How does cunning — not strength — get him out? | Odysseus is *polytropos*, "of many turns." The trick is the character. |
| **3. The Cost** | What does the escape take from him? | Episodes without a cost are set pieces. Episodes with one are story. |
| **4. The Icon** | The single image everyone remembers. | This is your establishing shot and your poster. Protect it. |

**The Cost is the one people drop, and dropping it is what makes an adaptation feel like a theme-park ride.** In Book IX, Odysseus escapes cleanly — and then shouts his real name at the cliff, which is the only reason Poseidon can curse him, which is the only reason the remaining fifteen books happen. Cut that beat and you have a monster fight. Keep it, and you have a tragedy about a man who cannot stop needing credit for his own cleverness.

### Worked example — Book IX, Polyphemus

- **Trap** — sealed in the cave behind a stone only the giant can move; the crew is being eaten one pair at a time. Killing him while he sleeps would entomb them all. Force is *specifically* off the table.
- **Trick** — the false name *Outis* ("Nobody"), so the neighbouring Cyclopes hear "Nobody is killing me" and go back to bed; then the blinding; then escaping strapped under the sheep, beneath the hands of a blind man who is checking their backs.
- **Cost** — he breaks his own discipline and shouts his true name and city from the departing ship, converting an anonymous escape into a named enemy and a decade-long curse.
- **Icon** — the single eye.

### The same frame, applied across the testimony books

| Book | Trap | Trick | Cost | Icon |
|---|---|---|---|---|
| IX Lotus | Contentment — nobody is held by force | Physical removal of his own men, against their will | He learns his crew's loyalty is chemical, not chosen | Men who won't stop smiling |
| IX Cyclops | Sealed cave, force is suicide | "Nobody" + blinding + the sheep | Shouts his name; earns the curse | The single eye |
| X Aeolus | The bag of winds — home is *visible* | None; he sleeps | Crew's greed undoes him within sight of Ithaca | The bag opening |
| X Circe | Transformation, no way to fight it | Moly; the sworn oath | A year lost willingly | Men becoming swine |
| XI Underworld | Knowledge only the dead hold | Blood offering, held at swordpoint | Learns his own death, sees his mother | The queue of the dead |
| XII Sirens | A song that cannot be resisted | Wax for them, the mast for him | He *chooses* to suffer it — hears it and can't have it | The bound man straining |
| XII Scylla/Charybdis | Two evils, no third option | Deliberately sacrifices six men | He *chose* who died and never tells them | Six men lifted screaming |
| XII Cattle | Starvation vs. sacrilege | None — he fails; the crew eats | Every remaining man dies | Meat that lows on the spit |

Two of those rows have **no trick** — Aeolus and the Cattle of the Sun. That is not a gap in the table; it is the point. Those are the episodes where Odysseus's cunning is absent (he is asleep; he is outvoted), and they are the two that cost him everything. An adaptation that gives him a clever escape in those episodes has broken the story's spine.

---

## Stage B — Transpose, invariant by invariant

Now move each of the four answers into the modern world — **separately**. Do not transpose "the Cyclops episode" as a unit; transpose the trap, then the trick, then the cost, then the icon. This is the step that keeps a modern retelling from becoming a costume change.

The test for each: **does the modern version fail in the same way for the same reason?**

Book IX, transposed:

- **Trap** → an automated defence rig with sealed blast doors and a single sensor mast. Shooting at it makes it worse; it is armoured and they are not. Force is still specifically off the table.
- **Trick** → they kill their transponder and run unregistered. To the rig's threat-classifier they return **no ID at all** — the system logs an intrusion by no one. *Outis*, exactly: a hostile identification system defeated by being unnameable, and neighbouring assets that never get scrambled because there is no name to scramble against.
- **Cost** → clearing the exclusion zone, Ody breaks discipline and puts his real callsign on the open channel. Marr's people now have a name, a voice print, and a date. The rest of the film proceeds from that transmission.
- **Icon** → the rotating radar dome. One lens. Keep it.

The "Nobody" transposition is the one to be proud of, and it's the one the four-question frame *produced* rather than something we had to invent: once you write down "the trick is defeating an identification system by being unnameable," the modern equivalent is nearly forced.

**Where transposition legitimately fails, say so and keep the original.** The olive-tree bed in Book XXIII survives modernization untouched — a house built around a living tree, a fact only two people could know — so we don't modernize it. Not everything needs updating; the method is there to tell you *which* things do.

---

## Stage C — Break into scenes

A **scene** is one continuous location-and-time dramatic unit, same rule as a screenplay slugline (`INT./EXT. LOCATION — TIME`). Start a new scene when the location changes, time jumps, or POV shifts.

Each of the four invariants usually wants its own scene or scene-section, in order: establish the trap → attempt and fail → execute the trick → pay the cost. If your scene breakdown has no beat that pays the cost, go back to Stage A; you've adapted a set piece.

## Stage D — Break into shots

Standard coverage grammar — WIDE/ESTABLISHING, MEDIUM, CLOSE, INSERT, OTS/TWO-SHOT, POV. A dialogue scene runs one establishing shot plus 3–6 coverage setups; an action sequence runs more shots, each shorter.

Annotate in the syntax `pipeline/tools/break_script.py` parses:

```
## SCENE <id> — <SLUGLINE>

[SHOT <n> | <TYPE> | <duration>s | <tier> | <camera move>]
Action / prompt-seed text, one or more lines.
Mention CHARACTER_REF: NAME where a locked reference still should attach.
```

Duration is chosen by what happens in the shot, not by habit:

- **5s** — one simple beat: a reaction, an insert, a held gesture. Cheapest, most reliable, and the right default when unsure.
- **10s** — one continuous camera move covering one clear action, or a short exchange.
- **20s** — a scene's master/establishing beat, or a montage. **Every model we use caps at 15s**, so a 20s beat is a stitching problem: the tool automatically splits it into balanced chained segments (20s → 10+10, never 15+5, because two even halves cut together and a long take plus a stub does not) and wires each segment's `start_image` to the previous segment's last frame.

## Stage E — Generate, review, promote

Run the breakdown through the tool, then work the three-tier ladder in `pipeline/PIPELINE.md`. The single rule that keeps this affordable: **a shot advances a tier only on an explicit "yes, this reads right."** Never auto-promote a batch. Nearly all iteration — and nearly all failed takes — should happen in draft, where a bad take costs about one credit per second.

## Stage F — Feed the failures back

When a shot repeatedly fails to generate as written, that is usually a *writing* note, not a prompting note. Shots that ask for two simultaneous actions, an off-screen referent, or an abstract state ("he realises she lied") fail consistently. Rewrite the shot to be photographable and re-run. This is the loop that actually improves the script.

---

## The one-page version

1. Four questions: **Trap, Trick, Cost, Icon.**
2. Transpose each one separately; keep what doesn't need updating.
3. Scenes by location-and-time.
4. Shots by coverage grammar; 5s default, 10s for a move, 20s only for a master.
5. Draft cheap → promote on an explicit yes → final only on survivors.
6. Failed generations are script notes.
