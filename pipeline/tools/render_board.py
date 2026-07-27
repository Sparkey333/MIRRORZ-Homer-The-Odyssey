#!/usr/bin/env python3
"""
render_board.py -- render break_script.py's JSON output as a shot board.

Takes the `clip_prompts.json` written by break_script.py and produces a
single self-contained HTML page: per-shot cards with prompt, camera,
config and constraint warnings, plus the cost-by-tier table and the
scene's cost against the available credit balance.

The board is a reading surface, not a second source of truth -- every
number on it comes from the JSON, and every per-second rate comes from
models.TIERS. Nothing is restated here that could drift.

Usage:
    python3 pipeline/tools/render_board.py pipeline/example_output/clip_prompts.json \
        --out pipeline/example_output/board.html \
        --balance 70.6
"""
from __future__ import annotations

import argparse
import html
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from models import TIERS  # noqa: E402

# The credit balance is the one figure in this project that moves on its own,
# so it is an argument rather than a constant. Default is the balance last
# checked against the live API; re-check rather than trusting it from here.
DEFAULT_BALANCE = 70.6
BALANCE_CHECKED = "2026-07-27"

# Cheap reads cool, expensive reads hot. Assigned by rank on the measured
# per-second rate rather than by tier name, so adding or repricing a tier in
# models.py re-colours the board instead of silently mismatching it.
HEAT_RAMP = ("cool", "teal", "warm", "hot")


def tier_rates() -> dict[str, float]:
    return {name: tier.credits_per_second for name, tier in TIERS.items()}


def tier_heat() -> dict[str, str]:
    ranked = sorted(tier_rates().items(), key=lambda kv: kv[1])
    return {
        name: HEAT_RAMP[min(i, len(HEAT_RAMP) - 1)] for i, (name, _) in enumerate(ranked)
    }


def esc(value: object) -> str:
    return html.escape(str(value), quote=True)


def build(shots: list[dict], balance: float) -> str:
    rates, heats = tier_rates(), tier_heat()

    total = sum(s["est_credits"] for s in shots)
    runtime = sum(s["duration_s"] for s in shots)
    calls = sum(s.get("segment_count") or 1 for s in shots)
    warned = [s for s in shots if s.get("warnings")]
    n_warn = sum(len(s.get("warnings") or []) for s in shots)
    peak = max((s["est_credits"] for s in shots), default=0) or 1
    scene = shots[0]["scene_slug"] if shots else ""
    pct = total / balance * 100 if balance else 0

    # Past 100% a percentage stops being readable -- "1133% of the balance" is
    # a number you have to convert in your head, and the meter is pinned flat
    # either way. Over budget, say it as a multiple and as what it would take.
    over = pct > 100 and balance
    bal_txt = f"{balance:.1f}" if balance < 100 else f"{balance:.0f}"
    share = f"{total / balance:.1f}× the balance" if over else f"{pct:.0f}%"
    cap_right = (
        f"{total / balance:.1f}× the {bal_txt} cr balance"
        if over
        else f"{pct:.0f}% of {bal_txt} cr"
    )
    draft_only = runtime  # all-draft cost, at the measured 1 cr/s
    if over:
        note = (
            f"This scene costs {share} — it cannot be generated as written. "
            f"The same {len(shots)} shots entirely at draft cost {draft_only} credits, "
            + (
                f"which still does not fit."
                if draft_only > balance
                else f"which does fit, with {balance - draft_only:.0f} left over."
            )
            + " The ladder starts cheap and promotes only survivors; at this balance"
            " the affordable unit is a handful of shots, not a scene."
        )
    else:
        note = (
            f"One scene consumes {share} of everything available. Generating the same "
            f"{len(shots)} shots entirely at draft costs {draft_only} credits — which is "
            "why the ladder starts cheap and promotes only survivors."
        )

    by_tier: dict[str, dict] = {}
    for s in shots:
        agg = by_tier.setdefault(s["tier"], {"shots": 0, "seconds": 0, "credits": 0.0})
        agg["shots"] += 1
        agg["seconds"] += s["duration_s"]
        agg["credits"] += s["est_credits"]

    tier_rows = "\n".join(
        f'<tr><th scope="row"><span class="dot {heats.get(name, "cool")}"></span>'
        f"<code>{esc(name)}</code></th>"
        f'<td class="num">{d["shots"]}</td>'
        f'<td class="num">{d["seconds"]}s</td>'
        f'<td class="num">{rates.get(name, 0):.0f}</td>'
        f'<td class="num strong">{d["credits"]:.0f}</td></tr>'
        for name, d in sorted(by_tier.items(), key=lambda kv: rates.get(kv[0], 0))
    )

    cards = []
    for s in shots:
        heat = heats.get(s["tier"], "cool")
        refs = "".join(
            f'<span class="ref">{esc(r)}</span>' for r in (s.get("character_refs") or [])
        )
        warns = "".join(f"<li>{esc(w)}</li>" for w in (s.get("warnings") or []))
        warn_block = f'<ul class="warns">{warns}</ul>' if warns else ""

        seg = ""
        if (s.get("segment_count") or 1) > 1:
            chips = "".join(
                f'<span class="seg">{esc(g["clip_id"])} · {g["duration_s"]}s'
                + (' <span class="chain">chained</span>' if g.get("chain_from") else "")
                + "</span>"
                for g in s["segments"]
            )
            seg = f'<div class="segs"><span class="lbl">Split</span>{chips}</div>'

        spec = " · ".join(
            [
                esc(s["model"]),
                esc(s["resolution"]),
                esc(s["aspect_ratio"]),
                "audio" if s.get("audio") else "silent",
                esc(s.get("identity_role") or "no identity role"),
            ]
        )

        cards.append(f"""<article class="shot{' flagged' if warns else ''}">
  <div class="stripe {heat}" style="--w:{s['est_credits'] / peak * 100:.1f}%"></div>
  <header class="shot-head">
    <code class="clip">{esc(s['clip_id'])}</code>
    <span class="type">{esc(s['shot_type'])}</span>
    <span class="grow"></span>
    <span class="tier {heat}">{esc(s['tier'])}</span>
    <span class="dur">{s['duration_s']}s</span>
    <span class="cred">{s['est_credits']:.0f}<span class="unit">cr</span></span>
  </header>
  <p class="action">{esc(s['action'])}</p>
  <div class="meta">
    <span class="lbl">Camera</span><span class="val">{esc(s['camera'])}</span>
    {f'<span class="lbl">Refs</span><span class="val">{refs}</span>' if refs else ''}
  </div>
  {seg}
  <div class="spec"><span class="lbl">Config</span><code>{spec}</code></div>
  {warn_block}
  <details>
    <summary>Generation prompt</summary>
    <pre>{esc(s['prompt'])}</pre>
  </details>
</article>""")

    shot_cards = "\n".join(cards)

    return f"""<title>NOSTOS — Polyphemus shot board</title>
<style>
:root {{
  color-scheme: light dark;
  --ground:#E9E7E1; --surface:#FDFCFA; --surface-2:#DFDDD5;
  --ink:#12191D; --ink-2:#46545B; --ink-3:#7A878E; --rule:#CDCBC3;
  --accent:#A84A18; --cool:#5E7178; --teal:#3E7A78; --warm:#9A6B10; --hot:#A8341C;
  --mono:ui-monospace,SFMono-Regular,"SF Mono",Menlo,Consolas,monospace;
  --serif:Georgia,"Iowan Old Style","Times New Roman",serif;
  --sans:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;
}}
@media (prefers-color-scheme:dark) {{
  :root {{
    --ground:#0E161A; --surface:#16232A; --surface-2:#1E2E36;
    --ink:#DFE6E8; --ink-2:#9DAAB1; --ink-3:#6E7E86; --rule:#26383F;
    --accent:#D2703A; --cool:#7C9099; --teal:#5FA6A3; --warm:#D0A03C; --hot:#D4553A;
  }}
}}
:root[data-theme="dark"] {{
  --ground:#0E161A; --surface:#16232A; --surface-2:#1E2E36;
  --ink:#DFE6E8; --ink-2:#9DAAB1; --ink-3:#6E7E86; --rule:#26383F;
  --accent:#D2703A; --cool:#7C9099; --teal:#5FA6A3; --warm:#D0A03C; --hot:#D4553A;
}}
:root[data-theme="light"] {{
  --ground:#E9E7E1; --surface:#FDFCFA; --surface-2:#DFDDD5;
  --ink:#12191D; --ink-2:#46545B; --ink-3:#7A878E; --rule:#CDCBC3;
  --accent:#A84A18; --cool:#5E7178; --teal:#3E7A78; --warm:#9A6B10; --hot:#A8341C;
}}
* {{ box-sizing:border-box; }}
body {{
  margin:0; background:var(--ground); color:var(--ink);
  font-family:var(--sans); line-height:1.5;
  padding:clamp(1rem,4vw,3rem);
}}
.wrap {{ max-width:60rem; margin:0 auto; display:flex; flex-direction:column; gap:1.75rem; }}
.lbl {{
  font-family:var(--mono); font-size:.68rem; letter-spacing:.09em;
  text-transform:uppercase; color:var(--ink-3);
}}
header.top {{ display:flex; flex-direction:column; gap:.4rem;
  border-bottom:2px solid var(--ink); padding-bottom:1rem; }}
.eyebrow {{ font-family:var(--mono); font-size:.7rem; letter-spacing:.16em;
  text-transform:uppercase; color:var(--accent); }}
h1 {{ font-family:var(--serif); font-size:clamp(1.5rem,3.6vw,2.1rem);
  margin:0; font-weight:400; text-wrap:balance; letter-spacing:-.01em; }}
.sub {{ color:var(--ink-2); font-size:.92rem; }}
.sub code {{ font-family:var(--mono); font-size:.85em; }}

.stats {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(7.5rem,1fr)); gap:1px;
  background:var(--rule); border:1px solid var(--rule); }}
.stat {{ background:var(--surface); padding:.85rem 1rem; display:flex;
  flex-direction:column; gap:.15rem; }}
.stat .v {{ font-family:var(--mono); font-size:1.5rem; font-variant-numeric:tabular-nums;
  letter-spacing:-.02em; }}
.stat.alert .v {{ color:var(--hot); }}

.budget {{ background:var(--surface); border:1px solid var(--rule); padding:1.1rem 1.25rem;
  display:flex; flex-direction:column; gap:.6rem; }}
.meter {{ height:.7rem; background:var(--surface-2); position:relative; overflow:hidden; }}
.meter .fill {{ position:absolute; inset:0 auto 0 0; width:{min(pct, 100):.1f}%;
  background:var(--hot); }}
.budget .cap {{ display:flex; justify-content:space-between; gap:1rem;
  font-family:var(--mono); font-size:.75rem; color:var(--ink-2);
  font-variant-numeric:tabular-nums; }}
.budget p {{ margin:0; font-size:.88rem; color:var(--ink-2); max-width:58ch; }}

.panel {{ background:var(--surface); border:1px solid var(--rule); }}
.panel > h2 {{ font-family:var(--mono); font-size:.7rem; letter-spacing:.11em;
  text-transform:uppercase; color:var(--ink-3); margin:0;
  padding:.7rem 1.1rem; border-bottom:1px solid var(--rule); font-weight:500; }}
.scroll {{ overflow-x:auto; }}
table {{ border-collapse:collapse; width:100%; font-size:.88rem; }}
th,td {{ padding:.5rem 1.1rem; text-align:left; border-bottom:1px solid var(--rule); }}
tbody tr:last-child td, tbody tr:last-child th {{ border-bottom:0; }}
thead th {{ font-family:var(--mono); font-size:.66rem; letter-spacing:.08em;
  text-transform:uppercase; color:var(--ink-3); font-weight:500; }}
.num {{ text-align:right; font-family:var(--mono); font-variant-numeric:tabular-nums; }}
.strong {{ font-weight:600; }}
tbody th {{ font-weight:400; }}
tbody th code {{ font-family:var(--mono); font-size:.85em; }}
.dot {{ display:inline-block; width:.55rem; height:.55rem; margin-right:.5rem;
  vertical-align:baseline; }}
.dot.cool{{background:var(--cool)}} .dot.teal{{background:var(--teal)}}
.dot.warm{{background:var(--warm)}} .dot.hot{{background:var(--hot)}}

.shots {{ display:flex; flex-direction:column; gap:.85rem; }}
.shot {{ background:var(--surface); border:1px solid var(--rule); position:relative;
  padding:1rem 1.15rem 1.05rem; display:flex; flex-direction:column; gap:.6rem; }}
.shot.flagged {{ border-left:3px solid var(--warm); }}
.stripe {{ position:absolute; top:0; left:0; height:2px; width:var(--w); }}
.stripe.cool{{background:var(--cool)}} .stripe.teal{{background:var(--teal)}}
.stripe.warm{{background:var(--warm)}} .stripe.hot{{background:var(--hot)}}
.shot-head {{ display:flex; align-items:baseline; gap:.6rem; flex-wrap:wrap; }}
.grow {{ flex:1 1 auto; }}
.clip {{ font-family:var(--mono); font-size:.82rem; font-weight:600; }}
.type {{ font-family:var(--mono); font-size:.68rem; letter-spacing:.07em;
  text-transform:uppercase; color:var(--ink-3); }}
.tier {{ font-family:var(--mono); font-size:.67rem; letter-spacing:.06em;
  text-transform:uppercase; padding:.15rem .45rem; color:#fff; }}
.tier.cool{{background:var(--cool)}} .tier.teal{{background:var(--teal)}}
.tier.warm{{background:var(--warm)}} .tier.hot{{background:var(--hot)}}
.dur,.cred {{ font-family:var(--mono); font-size:.85rem;
  font-variant-numeric:tabular-nums; }}
.cred {{ font-weight:600; min-width:3.4rem; text-align:right; }}
.unit {{ font-size:.7em; color:var(--ink-3); margin-left:.12rem; }}
.action {{ font-family:var(--serif); font-size:1rem; margin:0; max-width:64ch;
  color:var(--ink); }}
.meta {{ display:flex; gap:.5rem 1rem; flex-wrap:wrap; align-items:baseline;
  font-size:.85rem; }}
.meta .val {{ color:var(--ink-2); }}
.ref {{ font-family:var(--mono); font-size:.72rem; background:var(--surface-2);
  padding:.1rem .35rem; margin-right:.25rem; }}
.segs {{ display:flex; gap:.45rem; flex-wrap:wrap; align-items:baseline; }}
.seg {{ font-family:var(--mono); font-size:.72rem; background:var(--surface-2);
  padding:.15rem .4rem; color:var(--ink-2); }}
.chain {{ color:var(--accent); }}
.spec code {{ font-family:var(--mono); font-size:.73rem; color:var(--ink-2);
  word-break:break-word; }}
.spec {{ display:flex; gap:.6rem; flex-wrap:wrap; align-items:baseline; }}
.warns {{ margin:0; padding:.55rem .8rem .55rem 2rem; background:var(--surface-2);
  border-left:2px solid var(--warm); font-size:.83rem; color:var(--ink-2);
  display:flex; flex-direction:column; gap:.3rem; }}
details {{ font-size:.85rem; }}
summary {{ font-family:var(--mono); font-size:.68rem; letter-spacing:.08em;
  text-transform:uppercase; color:var(--ink-3); cursor:pointer; }}
summary:focus-visible {{ outline:2px solid var(--accent); outline-offset:2px; }}
pre {{ font-family:var(--mono); font-size:.78rem; white-space:pre-wrap;
  background:var(--surface-2); padding:.7rem .85rem; margin:.5rem 0 0;
  overflow-x:auto; color:var(--ink-2); line-height:1.55; }}
footer {{ font-size:.8rem; color:var(--ink-3); border-top:1px solid var(--rule);
  padding-top:.9rem; }}
footer code {{ font-family:var(--mono); font-size:.9em; }}
</style>

<div class="wrap">
  <header class="top">
    <span class="eyebrow">NOSTOS · Sequence 01</span>
    <h1>{esc(scene)}</h1>
    <p class="sub">Live output of <code>break_script.py</code> over
      <code>script/01-sample-scene-polyphemus.md</code>. Costs are the tool's estimates from
      measured per-second rates — confirm with <code>get_cost</code> before submitting.
      Nothing here has been generated; no credits spent.</p>
  </header>

  <section class="stats">
    <div class="stat"><span class="lbl">Shots</span><span class="v">{len(shots)}</span></div>
    <div class="stat"><span class="lbl">Calls</span><span class="v">{calls}</span></div>
    <div class="stat"><span class="lbl">Runtime</span><span class="v">{runtime}<span class="unit">s</span></span></div>
    <div class="stat"><span class="lbl">Credits</span><span class="v">{total:.0f}</span></div>
    <div class="stat{' alert' if n_warn else ''}"><span class="lbl">Warnings</span><span class="v">{n_warn}</span></div>
  </section>

  <section class="budget">
    <span class="lbl">Scene cost against available balance</span>
    <div class="meter"><div class="fill"></div></div>
    <div class="cap"><span>{total:.0f} cr — this scene, tiered as written</span><span>{cap_right}</span></div>
    <p>{note}</p>
  </section>

  <section class="panel">
    <h2>Cost by tier</h2>
    <div class="scroll">
      <table>
        <thead><tr><th scope="col">Tier</th><th scope="col" class="num">Shots</th>
          <th scope="col" class="num">Seconds</th><th scope="col" class="num">Cr/s</th>
          <th scope="col" class="num">Credits</th></tr></thead>
        <tbody>{tier_rows}</tbody>
      </table>
    </div>
  </section>

  <section class="shots">{shot_cards}</section>

  <footer>Generated from <code>clip_prompts.json</code>. Stripe length is each shot's cost
    relative to the most expensive shot; tier colour follows the measured per-second rate.
    {n_warn} constraint warning{'' if n_warn == 1 else 's'} across {len(warned)} shot{'' if len(warned) == 1 else 's'}.
    Balance last checked {BALANCE_CHECKED} — it moves; re-check before quoting.</footer>
</div>
"""


def main() -> None:
    ap = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    ap.add_argument("clips", type=Path, help="clip_prompts.json from break_script.py")
    ap.add_argument("--out", type=Path, default=None, help="Write HTML here.")
    ap.add_argument(
        "--balance",
        type=float,
        default=DEFAULT_BALANCE,
        help=f"Available credits (default {DEFAULT_BALANCE:.0f}, "
        f"checked {BALANCE_CHECKED}). Re-check with the live API.",
    )
    args = ap.parse_args()

    shots = json.loads(args.clips.read_text(encoding="utf-8"))
    if not shots:
        print(f"No shots in {args.clips} -- run break_script.py first.", file=sys.stderr)
        sys.exit(1)

    page = build(shots, args.balance)

    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(page, encoding="utf-8")
        print(f"Wrote {len(shots)} shots -> {args.out}")
    else:
        print(page)


if __name__ == "__main__":
    main()
