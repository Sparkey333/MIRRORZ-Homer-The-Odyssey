#!/usr/bin/env python3
"""
break_script.py -- turn a screenplay-markdown file into a shot list, a cost
estimate, and ready-to-submit Higgsfield generation payloads.

Per pipeline/PIPELINE.md. Input syntax:

    ## SCENE <id> — <SLUGLINE>

    [SHOT <n> | <TYPE> | <duration>s | <tier: draft|finish_1080|finish_4k> | <camera>]
    Action / prompt-seed text. Can span multiple lines.
    Mention CHARACTER_REF: NAME where a locked reference image should attach.

Usage:
    python3 pipeline/tools/break_script.py script/01-sample-scene-polyphemus.md \
        --out-csv  pipeline/example_output/shot_list.csv \
        --out-json pipeline/example_output/clip_prompts.json
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from dataclasses import asdict, dataclass, field
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from models import (  # noqa: E402
    PROJECT_ASPECT,
    Tier,
    estimate_credits,
    plan_segments,
    tier_for,
)

# Scene headings. Accepts em dash, en dash, double hyphen or single hyphen as
# the separator -- the previous `[--]` character class was a class matching one
# literal hyphen, so it silently failed on the em dash that every real scene
# heading in this project uses, dropping every clip into scene "0".
SCENE_RE = re.compile(
    r"^##\s*SCENE\s+(?P<id>\S+)\s*(?:—|–|--|-)\s*(?P<slug>.+)$",
    re.I,
)

SHOT_RE = re.compile(
    r"^\[SHOT\s+(?P<num>\S+)\s*\|\s*(?P<type>[^|]+)\|\s*(?P<duration>\d+)s\s*\|\s*"
    r"(?P<tier>finish_1080|finish_4k|final_budget|draft|refine|final)"
    r"\s*(?:\|\s*(?P<camera>[^\]]+))?\]\s*$",
    re.I,
)

# Tier names changed when the registry was rebuilt for the December catalogue
# (see models.py). Scripts written against the July names still parse: they are
# mapped here and a warning is recorded on the shot, so nothing silently
# re-tiers without saying so.
LEGACY_TIER_ALIASES = {
    "refine": "finish_1080",
    "final": "finish_4k",
    "final_budget": "finish_4k",
}


# `CHARACTER_REF: ODY` -- marks where a locked reference still gets attached.
CHARACTER_REF_RE = re.compile(r"CHARACTER_REF:\s*(?P<name>[A-Z][A-Z0-9_]*)")

# Lines that end an action block: a horizontal rule or any new heading. Without
# this the parser ran to EOF and swallowed the file's closing prose into the
# last shot's prompt.
ACTION_TERMINATOR_RE = re.compile(r"^\s*(?:-{3,}|\*{3,}|#{1,6}\s)")


@dataclass
class Segment:
    """One actual generation call. A shot over the model cap makes several."""

    clip_id: str
    index: int
    duration_s: int
    chain_from: str | None  # previous segment, extended via `video_extension`
    est_credits: float


@dataclass
class Shot:
    scene_id: str
    scene_slug: str
    shot_id: str
    shot_type: str
    duration_s: int
    tier: str
    camera: str
    action: str
    character_refs: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)

    @property
    def resolved_tier(self) -> str:
        """The current tier name, mapping a July-era name onto its successor."""
        return LEGACY_TIER_ALIASES.get(self.tier.strip().lower(), self.tier)

    def tier_config(self) -> Tier:
        return tier_for(self.resolved_tier)

    @property
    def base_clip_id(self) -> str:
        return f"S{self.scene_id}_SH{self.shot_id}"

    def segments(self) -> list[Segment]:
        cfg = self.tier_config()
        plan = plan_segments(self.duration_s, cfg)
        rate = cfg.credits_per_second

        out: list[Segment] = []
        multi = len(plan) > 1
        for i, seconds in enumerate(plan):
            clip_id = (
                f"{self.base_clip_id}{chr(ord('A') + i)}_v1"
                if multi
                else f"{self.base_clip_id}_v1"
            )
            out.append(
                Segment(
                    clip_id=clip_id,
                    index=i,
                    duration_s=seconds,
                    chain_from=out[i - 1].clip_id if i else None,
                    est_credits=seconds * rate,
                )
            )
        return out

    def prompt(self) -> str:
        """
        The text actually sent to the model.

        The CHARACTER_REF marker is stripped here -- the reference travels as a
        media attachment, not as prose. Leaving the literal string
        "CHARACTER_REF: ODY's launch idles below it" in the prompt (as the
        previous version did) just feeds the model a token it cannot act on.
        """
        clean = CHARACTER_REF_RE.sub(lambda m: m.group("name").title(), self.action)
        clean = " ".join(clean.split())
        camera = self.camera or "static"
        return f"{clean} Camera: {self.shot_type.strip()}, {camera}."

    def generation_payload(self) -> dict:
        """The exact params dict to hand to Higgsfield `generate_video`."""
        cfg = self.tier_config()
        model = cfg.model

        params: dict = {
            "model": model.model_id,
            "prompt": self.prompt(),
            "aspect_ratio": PROJECT_ASPECT
            if model.supports_aspect(PROJECT_ASPECT)
            else "16:9",
        }

        # Every model in the December registry takes resolution/generate_audio.
        # The old kling3_0 `mode`/`sound` special case went with the model.
        params["resolution"] = cfg.resolution
        params["generate_audio"] = cfg.audio

        params.update(model.extra_params)

        if self.character_refs:
            params["_identity"] = {
                "role": model.identity_role,
                "refs": self.character_refs,
                "note": "Resolve each name to a locked media_id from the reference "
                "sheet, then pass as medias[{role, value}].",
            }
        return params


def _collect_warnings(shot: Shot) -> list[str]:
    cfg = shot.tier_config()
    model = cfg.model
    warnings: list[str] = []

    written = shot.tier.strip().lower()
    if written in LEGACY_TIER_ALIASES:
        warnings.append(
            f"tier {written!r} is a July-2026 name and no longer exists; "
            f"read as {shot.resolved_tier!r}. The old tier ran a different model, "
            "so the cost in this row is NOT what the script was budgeted at. "
            "Re-tier the script."
        )

    if not model.supports_duration(shot.duration_s):
        segs = plan_segments(shot.duration_s, cfg)
        if len(segs) > 1:
            warnings.append(
                f"{shot.duration_s}s exceeds {model.label}'s {model.max_duration}s cap "
                f"-- split into {len(segs)} chained segments "
                f"({'+'.join(map(str, segs))}s)."
            )
        else:
            warnings.append(
                f"{shot.duration_s}s unsupported by {model.label}; snapped to "
                f"{model.nearest_duration(shot.duration_s)}s."
            )

    if not model.supports_aspect(PROJECT_ASPECT):
        warnings.append(
            f"{model.label} cannot render {PROJECT_ASPECT}; falling back to 16:9 "
            "-- needs a crop or `reframe` pass to match project scope."
        )

    if shot.character_refs:
        role = model.identity_role
        if role == "start_image":
            warnings.append(
                f"{model.label} has no image_references role; identity for "
                f"{', '.join(shot.character_refs)} pins only the first frame via "
                "start_image and can drift across the clip."
            )
        elif role is None:
            warnings.append(
                f"{model.label} accepts no reference media -- identity for "
                f"{', '.join(shot.character_refs)} cannot be locked on this tier."
            )

    return warnings


def parse_script(text: str) -> list[Shot]:
    shots: list[Shot] = []
    scene_id, scene_slug = "0", "UNSPECIFIED"
    current: Shot | None = None
    action_lines: list[str] = []

    def flush() -> None:
        nonlocal current
        if current is not None:
            current.action = "\n".join(action_lines).strip()
            current.character_refs = list(
                dict.fromkeys(CHARACTER_REF_RE.findall(current.action))
            )
            current.warnings = _collect_warnings(current)
            shots.append(current)
        current = None

    for raw_line in text.splitlines() + [""]:
        line = raw_line.rstrip()

        if scene_m := SCENE_RE.match(line):
            flush()
            action_lines = []
            scene_id = scene_m.group("id")
            scene_slug = scene_m.group("slug").strip()
            continue

        if shot_m := SHOT_RE.match(line):
            flush()
            action_lines = []
            current = Shot(
                scene_id=scene_id,
                scene_slug=scene_slug,
                shot_id=shot_m.group("num"),
                shot_type=shot_m.group("type").strip(),
                duration_s=int(shot_m.group("duration")),
                tier=shot_m.group("tier").lower(),
                camera=(shot_m.group("camera") or "").strip(),
                action="",
            )
            continue

        if current is not None:
            if ACTION_TERMINATOR_RE.match(line):
                flush()
                action_lines = []
                continue
            if not line.strip() and (not action_lines or not action_lines[-1]):
                continue
            action_lines.append(line)

    flush()
    return shots


def build_rows(shots: list[Shot]) -> list[dict]:
    rows = []
    for s in shots:
        cfg = s.tier_config()
        segments = s.segments()
        rows.append(
            {
                **asdict(s),
                "clip_id": s.base_clip_id,
                "model": cfg.model.model_id,
                "resolution": cfg.resolution,
                "audio": cfg.audio,
                "aspect_ratio": PROJECT_ASPECT
                if cfg.model.supports_aspect(PROJECT_ASPECT)
                else "16:9",
                "identity_role": cfg.model.identity_role,
                "segment_count": len(segments),
                "segments": [asdict(seg) for seg in segments],
                "est_credits": round(estimate_credits(s.duration_s, cfg), 2),
                "prompt": s.prompt(),
                "generation_payload": s.generation_payload(),
            }
        )
    return rows


def summarise(rows: list[dict]) -> str:
    by_tier: dict[str, dict] = {}
    for r in rows:
        t = by_tier.setdefault(r["tier"], {"shots": 0, "seconds": 0, "credits": 0.0})
        t["shots"] += 1
        t["seconds"] += r["duration_s"]
        t["credits"] += r["est_credits"]

    lines = ["", "Cost estimate (confirm with get_cost before submitting):", ""]
    lines.append(f"  {'tier':<14}{'shots':>6}{'seconds':>9}{'credits':>10}")
    lines.append(f"  {'-' * 39}")
    for tier, agg in sorted(by_tier.items()):
        lines.append(
            f"  {tier:<14}{agg['shots']:>6}{agg['seconds']:>9}{agg['credits']:>10.0f}"
        )
    total = sum(a["credits"] for a in by_tier.values())
    calls = sum(r["segment_count"] for r in rows)
    lines.append(f"  {'-' * 39}")
    lines.append(f"  {'TOTAL':<14}{len(rows):>6}{'':>9}{total:>10.0f}")
    lines.append(f"\n  {calls} generation call(s) across {len(rows)} shot(s).")

    warned = [r for r in rows if r["warnings"]]
    if warned:
        lines.append("\nWarnings:")
        for r in warned:
            for w in r["warnings"]:
                lines.append(f"  [{r['clip_id']}] {w}")
    return "\n".join(lines)


def main() -> None:
    ap = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    ap.add_argument("script", type=Path)
    ap.add_argument("--out-csv", type=Path, default=None)
    ap.add_argument("--out-json", type=Path, default=None)
    ap.add_argument(
        "--quiet", action="store_true", help="Suppress the cost/warning summary."
    )
    args = ap.parse_args()

    shots = parse_script(args.script.read_text(encoding="utf-8"))
    if not shots:
        print(
            "No shots found -- check the [SHOT n | TYPE | Ns | tier] syntax.",
            file=sys.stderr,
        )
        sys.exit(1)

    rows = build_rows(shots)

    # CSV stays flat and human-scannable; nested structures live in the JSON.
    if args.out_csv:
        flat_skip = {"segments", "generation_payload"}
        fieldnames = [k for k in rows[0] if k not in flat_skip]
        args.out_csv.parent.mkdir(parents=True, exist_ok=True)
        with args.out_csv.open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore")
            writer.writeheader()
            for r in rows:
                writer.writerow(
                    {
                        k: ("; ".join(v) if isinstance(v, list) else v)
                        for k, v in r.items()
                        if k in fieldnames
                    }
                )
        print(f"Wrote {len(rows)} shots -> {args.out_csv}")

    if args.out_json:
        args.out_json.parent.mkdir(parents=True, exist_ok=True)
        args.out_json.write_text(json.dumps(rows, indent=2), encoding="utf-8")
        print(f"Wrote {len(rows)} shots -> {args.out_json}")

    if not args.out_csv and not args.out_json:
        print(json.dumps(rows, indent=2))

    if not args.quiet:
        print(summarise(rows), file=sys.stderr)


if __name__ == "__main__":
    main()
