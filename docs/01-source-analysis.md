# Source Analysis — The Two Uploaded Odyssey Editions

## What these files actually are

Both uploads are the **same underlying 19th-century academic edition** of Homer's *Odyssey*, in two different container formats:

1. `Full_text_of_"Homers_Odyssey...".html` — an **archive.org "full text" page scrape**: site chrome (CSS/JS, ~83k lines) wrapping a single OCR'd `<pre>` text block (~1.96M characters).
2. `homersodysseyedi01home.epub` — the same scan repackaged as a **594-page EPUB** (built with Ebooklib), one XHTML file per page. Many pages self-report their OCR confidence directly in the markup — e.g. *"The text on this page is estimated to be only 27.59% accurate"* — confirming this is a raw OCR of a scanned book, not clean digital text.

This is a **Greek-text critical/school edition** — running Homeric Greek verse with under-text English philological notes — in the Clarendon Press classical-series tradition ("*Homer's Odyssey: edited with English notes, appendices, etc.*"), the kind of book used to teach Ancient Greek, not a narrative English translation. The notes discuss manuscript variants, readings attributed to Aristarchus and Didymus, and digamma orthography — grammar and textual-criticism apparatus for students, not story prose.

## Confirmed structure

- Greek running-head book markers (ΟΔΥΣΣΕΙΑΣ + Greek letter-numeral) were found at approximately: **Δ (Book 4)** ≈p.206, **Η (Book 7)** ≈p.316, **Μ (Book 12)** ≈p.522 — confirming coverage of at least **Books I–XII**: the Telemachy (1–4) through Odysseus's own first-person account to the Phaeacians (9–12) — Cyclops, Aeolus, the Laestrygonians, Circe, the Underworld, the Sirens, Scylla & Charybdis, the Cattle of the Sun. This matches the well-known two-volume split of this edition; our upload is the first volume (Books I–XII).
- Back matter from ≈p.593 onward is **Clarendon Press advertising** ("Standard Greek Works," "Standard Theological Works") plus a physical **library due-date slip** — not Odyssey content or critical appendices.
- OCR reliability is low and uneven: title pages/plates are worst (sub-30% self-reported accuracy); running verse pages are more legible but still error-prone.

## How this project is using the source

Per the brief — *"consider these materials for original language and then mostly the English version"* — we're treating this edition as an **authenticity anchor**, not a narrative source:

- **Greek names, epithets, and the confirmed Book I–XII episode order** ground the retelling's structure and give us correct proper nouns (Odysseus, Penelope, Telemachus, Athene, Poseidon, Kalypso, Kirke/Circe, the Phaiakians, Polyphemus, etc.).
- Because the "English" content here is 19th-century grammatical/textual commentary rather than story prose — and OCR quality makes even that unreliable to quote — the **narrative backbone** ("mostly the English version") instead draws on the Odyssey's long-public-domain plot and scene structure across all 24 books, as broadly known classical-reception material, rather than any single modern copyrighted translation.
- We do not quote or reproduce this source's running text or notes verbatim. It's public domain, but it's scholarly apparatus — not prose we'd want in a screenplay regardless.
- One thing this edition hands us for free, thematically: it's a monument to how mediated "the original" already is — reconstructed readings, disputed lines, a digamma nobody pronounces anymore, and now a second layer of OCR noise on top of that. That's a useful mirror for a retelling about memory, testimony, and how much of what Odysseus "reports" happened versus what he tells his hosts to survive the telling. See `docs/03-story-bible.md` for where that thread gets used.

## What's still open

- The exact upper bound of book coverage in the uploaded volume beyond Book XII was not pinned down precisely (OCR quality makes further automated verification unreliable past this point) — not load-bearing for this project since our narrative reference for Books XIII–XXIV comes from general classical-reception knowledge anyway, not this file.
- `docs/02-adaptation-landscape.md` and `docs/03-story-bible.md` have since landed. The thread flagged above — this edition as a monument to how mediated "the original" already is — is picked up in `docs/03-story-bible.md` §7, where it turns out to be the reason the on-screen tribunal transcript exists.
