# Sample Scene — "Polyphemus" (Book IX beat)

*Illustrative worked example for `pipeline/PIPELINE.md` — written so it can be run directly through `pipeline/tools/break_script.py`. One scene from NOSTOS's Book IX beat (see `script/00-outline.md`).*

**Context:** Ody's testimony continues. His crew, starving, has taken shelter inside the perimeter of a rig that looks abandoned — Polyphemus — not knowing it's still live, still watching, and very much not empty.

**Invariants carried over from Book IX** (per `docs/04-adaptation-method.md`):

- **Trap** — a sealed automated fortress where returning fire is suicide. Force is specifically off the table, exactly as the cave was.
- **Trick** — they kill the transponder and run unregistered, so the rig's threat-classifier logs an intrusion by *no one*. This is *Outis*: an identification system defeated by being unnameable.
- **Cost** — clearing the zone, Ody breaks his own discipline and puts his real callsign on the open channel. Marr's people now have a name, a voice print and a date. Everything after this scene proceeds from that transmission.
- **Icon** — the single rotating dome. One lens.

## SCENE 14 — EXT./INT. POLYPHEMUS RIG — NIGHT

[SHOT 1 | WIDE / ESTABLISHING | 20s | draft | slow drone push-in]
A derelict deep-sea rig looms out of fog, one massive rust-streaked radar dome rotating on its crown like a single unblinking eye. CHARACTER_REF: ODY's launch idles below it, dwarfed by the structure.

[SHOT 2 | MEDIUM | 5s | draft | handheld]
CHARACTER_REF: ODY signals his crew to cut engines. Nobody speaks. Water slaps the hull.

[SHOT 3 | CLOSE | 5s | draft | static]
The radar dome's single lens irises open with a mechanical shriek, swiveling toward the sound.

[SHOT 4 | INSERT | 5s | draft | static, tight on hands]
CHARACTER_REF: ODY's hand closes over the launch's transponder unit and rips the feed out of it. The status light dies. On the rig's distant threat display, the contact that was resolving into a vessel name blanks to UNIDENTIFIED.

[SHOT 5 | WIDE | 15s | refine | whip pan then hold]
Floodlights slam on in sequence around the rig's perimeter, blinding white, as automated turret housings unfold from the hull like a body waking up.

[SHOT 6 | CLOSE | 10s | refine | handheld, chaotic]
CHARACTER_REF: ODY's crew scrambles for the launch under strobing light and turret fire; two crew members go down before the rest clear the blast doors into the rig's dark understructure.

[SHOT 7 | MEDIUM | 10s | final | steady, low angle]
Inside, in the dark, CHARACTER_REF: ODY finds the rig's exposed cooling core — the one unshielded point beneath that single sensor eye — and jams a charge into it by hand while the whole structure groans awake around him.

[SHOT 8 | WIDE | 10s | final | slow motion on detonation, then hard cut to black]
The sensor dome blows outward in a single violent flash; every floodlight on the rig dies at once, and the ocean goes fully dark and silent.

[SHOT 9 | MEDIUM | 10s | final_budget | slow push, handheld]
Half a mile out and safe, CHARACTER_REF: ODY takes the handset and puts his real callsign on the open channel — deliberately, unhurried, so the dying rig's recorders will have it. His second-in-command stares at him. The channel hisses. Somewhere on the far end of it, someone writes the name down.

---

`CHARACTER_REF: NAME` marks where a locked reference image (see `pipeline/PIPELINE.md` section 4) gets attached at generation time. The marker is stripped from the prompt text by `break_script.py` — the reference travels as a media attachment, not as prose.
