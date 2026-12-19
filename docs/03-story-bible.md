# NOSTOS — Story Bible

**The full world, character and tone documentation.** `script/00-outline.md` is the treatment; this is the reference that keeps every scene written from here consistent with every other one, and it is the document a shot is checked against before it gets generated.

It is written *after* `docs/02-adaptation-landscape.md` and takes a position from it: the thing no screen *Odyssey* has kept is **the testimony frame**, and Nolan's 2026 film actively replaced it. So the frame is not a structural nicety here. It is the spine, and most of what follows is downstream of it.

---

## 1. The spine — Odysseus is a witness, not a narrator

In Homer, Books IX–XII are not the story being told to us. They are **Odysseus talking**, out loud, to hosts he needs passage from, about ten years of events for which every corroborating witness is dead. He is a famously persuasive man giving an uncorroborated account of how he came to be the only survivor.

Every screen version has smoothed that away. We build on it.

### The frame, concretely

Ody washes up on **Phaiakia** — not a country, a **relief flotilla and maritime tribunal**, a converted hospital ship and its escorts operating under a thin scrap of international law in contested water. They pull half-drowned people out of the sea, and they are also a **body of record**: a claims court for a stretch of ocean where no state's writ runs.

He wants three things from them, and he can only get them by talking:

1. **Passage home** — they control the only lawful transit corridor left.
2. **Repatriation papers** — a legal identity, without which he cannot walk back into his own company.
3. **Not to be handed to Marr**, whose people have standing claims filed with this same tribunal.

He left with eleven vessels and several hundred people. He came back alone. That is the fact on the table, and the tribunal's job is to establish what happened to everyone else.

**Everything he says is being transcribed.** That single production detail does most of the work: the audience is never watching "the wanderings." They are watching a deposition, with the deposing room one cut away at all times.

### What this changes

- **The tribunal is not hostile.** They feed him, treat his wounds, and mostly believe him. Hostility would make it a courtroom thriller and let the audience off the hook by giving them a side. The room's scepticism is procedural, tired, and kind — which is far more unsettling, because it means the pressure to shape the story is coming from *inside him*.
- **Some of it is true. Some of it is shaped. One thing is a lie.** The film should let the audience catch the lie roughly forty minutes before the tribunal does.
- **The Cretan tales get a home.** Homer's Odysseus lies constantly in Books XIII–XIX — inventing whole Cretan biographies for Eumaeus, for Penelope, for Athena, who laughs at him for it. Cut the testimony frame and those lies are just plot mechanics. Keep it, and they are the same man doing the same thing, and Movement IV becomes a rhyme instead of an epilogue.

### Staging the seams — technique as argument

The README asks for form that does work rather than decorating. These are the six devices, and they are **rules**, not options. Any scene that uses one uses it this way.

1. **Re-takes.** A beat plays; a tribunal member interjects with a question; the beat re-plays *differently*. The second version is the corrected testimony. The film never adjudicates which is true.
2. **The transcript diverges.** On-screen transcript text occasionally lags, drops a clause, or renders something slightly other than what we heard him say. Used sparingly — four times in the film, and the fourth one matters.
3. **Coverage grammar is the reliability signal.** Events with surviving corroboration get normal coverage. Events only he witnessed drift toward single-POV — his eyeline becomes the only camera. **The Scylla sequence, where he chose which six men died, has no wide shot at all.** You never see the whole strait, because he has never once let himself see the whole of it.
4. **The dead have no faces.** Throughout the testimony, lost crew are shot from behind, obscured, backlit, or racked out of focus. They get faces exactly once — in the Underworld sequence — and the reveal is not supernatural. It is that he has been avoiding looking at them for two hours of screen time.
5. **Slow motion is a lie-detector, not a spectacle setting.** It is reserved for beats he has replayed in his own head. When time dilates, we are in **memory, not event**. This is the discipline that keeps the technique argumentative: the audience learns the grammar early, and by Movement III a slow-motion shot is an admission.
6. **The layered reveal.** The film is built to read differently the second time. The Cattle of the Sun testimony, as given, blames the crew — they ate what they were forbidden to eat while he slept. In Movement IV, Leo recovers the actual vessel telemetry, and the timestamps do not support the account. This is not a twist that invalidates him. It is a **crack**: he shaped it. He has been shaping it since the first scene. The audience is left holding the question of whether they would have shaped it too.

---

## 2. The world

Roughly 10–15 years out. **Nothing here is science fiction.** Every piece of hardware should read as "five years from a trade show" — scuffed, bolted-on, running software three versions behind. If a prop looks like concept art, it is wrong.

**What broke.** Coastal climate migration and a decade of insurance collapse did to maritime law what nobody quite decided to do on purpose. Sea-level displacement moved tens of millions; the states that could afford hard borders bought them, and the sea between became a jurisdiction gap. Navies contracted out. Salvage, escort, interdiction, rescue and detention are all now private, and often the same company doing all five with the same hull.

**Who runs it.**

- **Contractor fiefdoms** — maritime security firms holding stretches of water under lease, flying whatever flag is cheapest that quarter. Ody's own company, **Vassiliou Maritime**, is one of the respectable ones, which is a relative term.
- **Registry havens** — a handful of rigs and unregulated islands where a vessel's identity can be rewritten in an afternoon. Identity is *paperwork*, and paperwork is *purchasable*, which is what makes the "Nobody" trick work.
- **The transponder regime.** Every hull broadcasts identity continuously. Going dark is the single most illegal thing a vessel can do, and the most useful. This is the world's central rule and it exists to serve Book IX.
- **Phaiakia and its kind** — NGO and treaty-body flotillas doing rescue and adjudication in the gap. Underfunded, over-mandated, the only thing resembling law.

**Texture rules.** Salt corrosion on everything. Screens are the primary light source at night. Nobody is ever fully dry. Weather is a commodity — forecast data is bought, and Aeolus is a **data broker**, not a wind god. The ocean is not beautiful; it is a workplace, and it is full of debris.

### The rule for the gods

**No god is a person. A god is a system with an interest.** A defence AI that cannot be reasoned with, a research lab that will change what you are, a data broker who sells you the route home, a private military with a grievance and a budget. What makes them divine is not power — it is that **you cannot negotiate with them, only find the seam.**

**Athena is the deliberate exception.** Dr. Athena Kallas is a person, inside a system, choosing to break protocol. She is the only "god" you can talk to, and that is the film's actual theology: *the only help you will get is a human being deciding to take a risk for you.* Every time she intervenes, it costs her something at her own institution, and the film shows the cost.

---

## 3. Principal characters

Each entry carries a **reference-sheet note** — the locked visual identity that `generate_image` builds once and every downstream `generate_video` call attaches (see `pipeline/PIPELINE.md` §4). A character does not get generated until this row exists.

### Kosta "Ody" Vassiliou

- **Was:** special-operations commander; then founder of a maritime security company that got respectable.
- **Wants:** to go home.
- **Needs:** to stop needing to be the smartest man in the room — the flaw that earned the curse and killed his crew.
- **The flaw, precisely:** he cannot let a piece of cleverness go uncredited. Book IX is the diagnosis, not an incident.
- **Arc:** from a man who narrates himself to a man who finally says a true thing with nothing to gain by it. The olive-tree scene works because it is the first time he tells someone something that does not help him.
- **Reference sheet:** late 40s, Greek, weathered past his age; a decade of sun and salt; hands wrecked. Nothing heroic in the build. In the tribunal scenes he is clean, in borrowed clothes that do not fit, and it should look worse than the wreckage.

### Penelope Vassiliou

- **Is:** acting CEO of Vassiliou Maritime, seven years into holding a company together on behalf of a man the law is about to declare dead.
- **Wants:** to not be made a widow by a vote.
- **Needs:** to know whether the man coming back is someone she still wants in the house.
- **Her weapon is delay,** and it is the same weapon as the shroud: she has a procedural objection she files, withdraws and re-files — an audit trail she can keep re-opening because the underlying data is genuinely incomplete. It buys quarters, not years, and the board knows exactly what she is doing.
- **She is not waiting.** She is fighting a slower, less filmable, more consequential war than his, and the film crosscuts them as equals. The bed test in Movement IV is hers — she sets it, she runs it, and she does it because seven years taught her that anyone can claim to be anyone.
- **Reference sheet:** early 40s, corporate, immaculate in a way that reads as armour. The only time she is not composed is alone.

### Leo Vassiliou

- **Is:** early 20s, has never met his father as an adult.
- **Wants:** proof.
- **Needs:** to stop auditioning for a dead man's approval.
- **Function:** Leo is the film's **evidence engine**. His search in Movement I turns up the vessel telemetry that cracks the testimony in Movement IV. He is looking for proof his father is alive and finds proof his father lied — and has to decide what that is worth.
- **Reference sheet:** early 20s, unweathered in a world where everyone else is weathered. Wrong shoes for every location he goes to.

### Dr. Athena Kallas

- **Is:** Ody's former intelligence handler; now senior enough to have something to lose.
- **Wants:** the thing she signed up for to still exist.
- **Function:** the only negotiable god. Works both ends — she is the reason Leo gets his first real lead and the reason Kalypso lets Ody go.
- **Rule:** every intervention has a visible institutional cost. She never waves a hand.
- **Reference sheet:** 50s, government-adjacent, deliberately unmemorable. Reads as an administrator.

### Admiral Poseidon Marr

- **Is:** the officer whose station Ody's raid destroyed; since converted into a defence-tech principal with a fleet, a legal department and a long memory.
- **Wants:** the name he was given on an open channel to mean something.
- **The point:** he is not evil and he is not wrong. Ody blinded his asset and then *told him who did it*. Marr's entire campaign is a proportionate response to being named, executed with corporate patience over a decade.
- **Screen time is deliberately low.** He appears three times. The rest of the film he is weather — a filed claim, a denied corridor, a fee that appears on a manifest.
- **Reference sheet:** 60s, immaculate, more boardroom than bridge. Never seen at sea.

### Kalypso Reyes

- **Is:** a reclusive engineer on a self-sufficient island nobody has on a chart.
- **The honest version:** this is **captivity, and the film says so.** Homer's Odysseus weeps on the shore. Seven years is not a romance, and it is not staged as one. She saved his life, she is not cruel, and she will not let him leave — all three at once. The horror is that it is comfortable.
- **Wants:** to not be alone.
- **Reference sheet:** 40s, practical, entirely self-made surroundings. The island should look *good* — that is the trap.

### Dr. Kirke Asteriou

- **Is:** a bio-engineer running an island lab that does contract work nobody signs.
- **Transposition:** the swine are not a metaphor. Her lab does neurological compliance work — men arrive and are made docile and content, and it is reversible only if you know what was done. The bargain Ody strikes is made **at knifepoint and then honoured**, and the year he stays is a year he chooses.
- **Reference sheet:** 40s, lab-clean in a filthy world. The cleanliness is the tell.

### "Pappou" Nestor · the Menelaou-Hellis · Makis

- **Nestor** — retired officer running a veterans' marina bar; talks too much, and one thing he says matters.
- **The Menelaou-Hellis** — a power couple sitting on intel from their own old scandal, still performing a marriage that survived it. They are what Ody and Penelope could become: intact, wealthy, and hollowed.
- **Makis** — the dockmaster who takes Ody in disguised. The film's moral floor. He has nothing, shares it, and is the only character who is kind without calculating.

### The board faction

**Antinoos Reid** and **Eurymachus Okafor**, leading the declared-dead buyout. The transposition of *xenia* inverted: they are not barbarians at the gate, they are **shareholders exercising rights**, eating a man's company from inside his own governance documents while being unfailingly polite to his wife. Reid is the one who enjoys it; Okafor is the one who tells himself it is just business, which is worse.

---

## 4. Structure

Four movements. Runtime target ~2h45.

| | Movement | Books | Register |
|---|---|---|---|
| **I** | **The Search** | I–IV | Procedural. Leo, on land, in offices and bars. |
| **II** | **The Release** | V–VIII | Isolated, then violent, then still. Kalypso → the wreck → the tribunal convenes. |
| **III** | **The Testimony** | IX–XII | The showcase. Deposition, bracketed by the tribunal room. |
| **IV** | **The Return** | XIII–XXIV | Tight, domestic, and finally horrifying. |

**The crosscut is the architecture.** Movement I is not a prologue — it plants the telemetry that cracks Movement III's account in Movement IV. First-time audiences read Leo's search as "is dad alive." Second-time audiences read it as "the evidence is already on screen, and it doesn't match."

**Movement III is the pipeline showcase** and the sequence we generate first, for a reason: it is the most-taught block of the poem (Books 9–12 are standard 9th–10th grade assignment — see `docs/02-adaptation-landscape.md` §3), and it is the block whose frame the 2026 film removed. It is where our differentiation is most visible per credit spent.

---

## 5. Tone and content rules

The README's position is "uncensored, but truthful and tasteful." That is a statement of intent; these are the craft rules that make it operational. They are binding on every scene.

### Violence

- **Consequence, not choreography.** If we show a kill, we stay for the aftermath at least as long as the kill took. No cut away on impact.
- **No clean kills** unless the film is specifically arguing that this one felt clean to him — in which case that is the point of the shot and the aftermath lands later.
- **Nobody is good at it.** Fights are short, ugly, badly lit and mostly decided by who was ready. Competence is in preparation, never in the exchange.
- **The dead stay dead on screen.** Bodies are not cleared between shots.

### The massacre in Movement IV

This is the hardest scene in the film and the one an adaptation is most tempted to make triumphant. In Homer, Odysseus kills 108 people over what is, structurally, a property dispute, and then hangs the household's enslaved women. **The poem knows this is horror.** So does ours.

- It is staged as an **atrocity that we have been rooting for**, and the film does not rescue the audience from having rooted for it.
- The hanging of the maids has a modern equivalent that we do **not** soften and do **not** stage as spectacle: the people with the least power in the house are the ones who pay for having complied with the powerful in order to survive. It is the last thing Ody does and the thing he cannot narrate afterward.
- **Leo participates.** That is the cost of Movement IV, in the method's sense — the son gets his father back and becomes a person who has done this.

### Sex and power

The ancient world's sexual mores were not ours, and the honest thing is to depict the **power differentials the source actually contains**, without staging them as titillation.

- **Kalypso is captivity.** Seven years of a woman who will not let a man leave. Depicted as what it is; the discomfort is the content.
- **Kirke's bargain is struck at knifepoint** and then honoured, and the film does not pretend that makes it uncomplicated.
- **The suitors' predation on the household** is economic and sexual at once, and the film does not separate them.
- **No shot exists whose primary content is a body presented to the audience rather than to the scene.** That is the whole test, and it is easy to apply.
- **Sexual violence is never spectacle and never a motivation device.** Where the source contains it, it is present in its consequences and its aftermath, not staged as an event.

The line, stated once: **the camera's job is to understand, not to enjoy.** A scene that makes the audience complicit is doing the work. A scene that makes the audience comfortable is not.

### Language and register

Modern, plain, unornamented. No "thee," no elevated diction, no one announcing a theme. The one register shift is the testimony itself: Ody talks *better* in the tribunal than anywhere else in the film, because he is performing — and Movement IV's plain speech is the contrast that pays it off.

---

## 6. Visual language

Feeds directly into generation. Each movement has a locked look, built once as reference stills and reused.

| Movement | Palette | Light | Camera |
|---|---|---|---|
| **I — The Search** | Grey-green, fluorescent, institutional | Overhead, flat, unkind | Locked-off, patient, procedural |
| **II — The Release** | Saturated blues and golds — beautiful, and wrong | Natural, gorgeous | Slow, drifting, unhurried — the island is a trap and it looks like a reward |
| **III — The Testimony** | High contrast; the sea desaturated, the tribunal room warm | Screens and floodlights; hard sources | Per §1's grammar — coverage narrows as corroboration disappears |
| **IV — The Return** | Domestic warmth turning to red practicals | Lamps, low, interior | Tight, handheld, closing in |

**Recurring icons** (per `docs/04-adaptation-method.md`, protect these):

- **The single rotating dome.** One lens. Book IX, and the film's poster.
- **The transponder light.** Green for named, dead for nobody. The film's smallest and most important prop.
- **The olive tree** growing through the house — untransposed, because it does not need transposing.
- **The transcript**, scrolling.

**Reference sheets to build before any Movement III generation:** Ody (weathered / tribunal-clean, two states), Penelope, Leo, Athena, Marr, Kalypso, Kirke, Makis, the launch, the Polyphemus rig, the tribunal room, the Vassiliou boardroom.

---

## 7. What the source edition gives us

`docs/01-source-analysis.md` notes that our uploaded edition is a 19th-century Greek critical text, OCR'd badly — disputed readings, editorial reconstructions, a digamma nobody has pronounced in three thousand years, and now a layer of scanning noise on top.

That is not just a data-quality caveat. **It is the film's thesis in physical form.** The "original" was never a fixed thing; it is a reconstruction of a performance of a memory of a war, argued over by editors, degraded by copying, and read by people who need it to mean something. Which is exactly what Ody is doing in the tribunal room, and exactly what the tribunal transcript will become.

We do not put this on screen as a metaphor and no character says it out loud. It is the reason the transcript device exists.

---

## 8. What is settled and what is not

**Settled:** the frame, the four movements, the gods-as-institutions rule, the content rules, the six seam devices, the principal cast mapping.

**Open, and deliberately so:**

- **Which single beat of the testimony is the outright lie.** The Cattle of the Sun is the current candidate — it is the one episode where the method's table shows *no Trick*, which makes it the one he most needs to explain. Needs to survive a full scene draft before it is locked.
- **Whether the tribunal delivers a verdict on screen.** Currently: no. He gets passage before they finish, which is worse for him.
- **Runtime distribution across Movement IV.** The homecoming is where adaptations either rush or sag, and ours is carrying the massacre, the bed test and the crack in the testimony.
- **Whether Marr appears in Movement III at all.** He is more frightening as weather.
