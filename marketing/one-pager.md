# NOSTOS

### A modern *Odyssey* built around the one thing the 2026 film left out.

---

**Logline** — A special-operations commander, presumed dead after a black-ops raid earns him a powerful enemy, spends a decade fighting his way home across a fractured, climate-stressed world. He returns alone, out of eleven vessels and several hundred people, and has to explain that to a tribunal before they'll let him go home. Meanwhile his wife stalls a hostile takeover of everything he built, and his son goes looking for proof his father is still alive — and finds proof his father lied.

---

## The opening

Christopher Nolan's *The Odyssey* opened 17 July 2026 to $263.7M worldwide, 95% on Rotten Tomatoes, an A CinemaScore, and the best second weekend of his career. It is the definitive period-spectacle version and it is not worth arguing with.

It also cut the Phaeacians.

Which means it cut the **frame** — Books IX–XII as Odysseus *talking*, out loud, to hosts he needs passage from, about ten years of events for which every corroborating witness is conveniently dead. In its place Nolan put amnesia: a man recovering his past from a fog rather than performing it for a room that has to decide whether to believe him.

A classicist reviewing the film for the Society for Classical Studies listed what was missing as **"no 'Noman' trick, no rapt Phaeacian audience, and no Cretan tales."**

Those three things are what this project was already built on. And no screen *Odyssey* — 1954, 1997, 2000, 2024, 2026 — has ever kept them.

## The swing

| | The field | NOSTOS |
|---|---|---|
| Register | Period, in all but one | Full modern transposition — near-future maritime thriller |
| The wanderings | Narrated, or re-ordered into chronology | **Sworn testimony**, transcribed, to a tribunal |
| Odysseus's cunning | "Dumbed down" — SCS, on the 2026 film | The Trick is a required invariant of every episode |
| "Nobody" | Absent | Load-bearing: they kill the transponder and run unregistered, so the rig's threat-classifier logs an intrusion by *no one* |
| The gods | Literal, or excised | Institutions. A defence AI, a lab, a data broker, a private military — things you cannot negotiate with, only find the seam in |
| Penelope | Waiting | Fighting a slower, less filmable, more consequential war than his |

The full genre-transposition swing that *O Brother, Where Art Thou?* took with the Depression-era Delta — but at feature scale, across all 24 books, and played straight.

## What already exists

This is a working repository, not a deck.

- **A repeatable adaptation method** — Trap / Trick / Cost / Icon. Reduce any Book to four invariants, transpose each separately. Applied across Books IX–XII. It is the frame that *produced* the "Nobody" transposition rather than one we had to invent.
- **A story bible** — the tribunal frame and the six devices that stage its seams, including the rule that slow motion means memory rather than event, and the rule that coverage narrows toward single-POV as corroboration disappears. The Scylla sequence has no wide shot, because he has never let himself see the whole of it.
- **A working script→shots→clips pipeline**, with a tool that parses annotated scenes into shot lists and submit-ready generation payloads, splits over-length shots into balanced chained segments, and flags collisions with real model constraints.
- **Verified generation economics.** Every model constraint read off the live catalogue, every credit rate measured with a real preflight — not estimated.

## The numbers, honestly

| | Credits | Note |
|---|---|---|
| Draft tier | **1 cr/s** | Iteration is effectively free — a 9-shot, 90-second scene drafts for 90 |
| 4K final, budget tier | **6 cr/s** | Kling at 4K — a quarter the cost of the premium tier |
| 4K final, premium | **24 cr/s** | Native 21:9 scope |
| **2-minute 4K trailer** | **~720** | Not reachable at the current balance — see below |
| 90-minute feature at premium 4K | ~129,600 | Not reachable, and we say so |

The honest deliverable is a **fully drafted film** — every shot blocked and timed at draft tier — with final quality spent only on what actually gets shown. Anyone promising you a AI-generated feature at finish quality has not run the preflight.

**The balance, as of the last check: 70.6 credits.** It was 1,334 two days ago and 986 earlier the same day. At 70.6 the whole ladder below shifts down a rung — the drafted scene alone is 90 credits, which no longer fits — so what ships first is a **handful of shots chosen for what they prove**. The rates are measured and stable; the balance is the variable, and it is currently the binding constraint on everything here.

## Release ladder

Proof-of-work released in order of what it proves, not what looks best. Costs are against the rates above; reachability is against the 70.6 balance.

1. **The Trap and the Trick, drafted** — the first four shots (35 seconds, **35 credits**): the rig looming out of fog, the engines cut, the sensor eye opening, and the transponder ripped out. Proves the method and the pipeline end-to-end, and leaves enough balance to iterate every shot once. **Reachable now.**
2. **The "Nobody" beat at 4K** — the transponder kill and the threat display blanking to UNIDENTIFIED, promoted to Kling 4K for **30 credits**. The single shot that carries the entire differentiation argument. **Reachable now, but not alongside (1).**
3. **The full Polyphemus scene, drafted** — nine shots, 90 seconds, the whole Trap/Trick/Cost/Icon arc, for **90 credits**. Needs a top-up.
4. **The testimony bracket** — one wandering, cut against the tribunal room, with the transcript diverging. Proves the frame, which is the thing nobody else is doing.
5. **The 2-minute trailer** — 720 credits on Kling. Roughly ten times the current balance.

## What we're not claiming

We will not out-shoot IMAX 70mm, and no clip goes out whose only claim is that it looks expensive. On image quality against a $250M film we lose, and pretending otherwise would waste the one real advantage here: at a credit per second, we can afford to be wrong forty times on a shot, and a film crew cannot.

The argument is the structure, the transposition, and the cunning. The clips are there to show the argument is real.

---

*Repository, method and tooling: see `README.md`. Figures verified July 2026 — re-check before quoting.*
