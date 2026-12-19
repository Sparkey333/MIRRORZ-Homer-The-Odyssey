#!/usr/bin/env python3
"""
models.py -- verified Higgsfield model registry for the NOSTOS pipeline.

Constraints are read off the live catalogue via `models_explore(action='list',
type='video')`; credit rates are measured with `estimate_video_cost` /
`estimate_image_cost`, which price a request without submitting it.

    VERIFIED 2026-12-18. Supersedes the 2026-07-26 registry entirely.

The July registry is not in here any more, because none of it exists:
`seedance_2_0_mini`, `seedance_2_0` and `kling3_0` were all removed from the
catalogue between July and December. Anything citing those model ids or their
rates (1 / 9 / 24 / 6 cr/s) is reading a dead document.

Two long-standing pipeline defects were closed by the platform, not by us:

  * CHAINING. July's note that "identity drift across a cut is unsolved, and
    feeding job A's id in as job B's `start_image` resolves to an .mp4" is
    obsolete. `seedance_2_5` has a first-class `video_extension` mode, so a
    shot longer than the cap is a mode, not a frame-extraction hack.

  * `image_references`. July recorded it being "silently coerced" to `image`
    and flagged a possible quality downgrade. It was never a downgrade: the
    catalogue now documents `image_references` as the real role and states
    that role `image` *maps there*. It was a synonym the whole time.

Rates are strictly linear in duration; the three seedance_2_5 points below
were each measured at 10s and divided out. Re-measure before any large spend.

Nothing here is guessed. Anything unmeasured is marked UNVERIFIED.
"""
from __future__ import annotations

from dataclasses import dataclass, field

VERIFIED_ON = "2026-12-18"


@dataclass(frozen=True)
class VideoModel:
    """A generation model plus the constraints that actually bind us."""

    model_id: str
    label: str
    # Duration support. Either a continuous (min, max) range or a discrete set.
    duration_range: tuple[int, int] | None = None
    duration_options: tuple[int, ...] | None = None
    resolutions: tuple[str, ...] = ()
    aspect_ratios: tuple[str, ...] = ()
    # Media roles the model actually accepts. Identity lock only works through
    # roles the model declares.
    media_roles: tuple[str, ...] = ()
    # Measured credits-per-second at the config named in `rate_basis`.
    credits_per_second: float = 0.0
    rate_basis: str = ""
    # True when a cheap draft can be promoted to a finish resolution against
    # the SAME content, rather than re-rolled as a fresh generation.
    promotable: bool = False
    # True when the model can extend an existing clip natively.
    extendable: bool = False
    verified: bool = True
    extra_params: dict = field(default_factory=dict)

    @property
    def max_duration(self) -> int:
        if self.duration_options:
            return max(self.duration_options)
        if self.duration_range:
            return self.duration_range[1]
        return 0

    @property
    def min_duration(self) -> int:
        if self.duration_options:
            return min(self.duration_options)
        if self.duration_range:
            return self.duration_range[0]
        return 0

    def supports_duration(self, seconds: int) -> bool:
        if self.duration_options:
            return seconds in self.duration_options
        if self.duration_range:
            return self.duration_range[0] <= seconds <= self.duration_range[1]
        return False

    def nearest_duration(self, seconds: int) -> int:
        """Snap a requested duration onto something the model can actually do."""
        if self.duration_options:
            return min(self.duration_options, key=lambda d: (abs(d - seconds), d))
        if self.duration_range:
            lo, hi = self.duration_range
            return max(lo, min(hi, seconds))
        return seconds

    def supports_aspect(self, aspect: str) -> bool:
        return aspect in self.aspect_ratios

    @property
    def identity_role(self) -> str | None:
        """
        The role to attach a locked character/location reference through.

        `image_references` is the persistent identity signal, applied across the
        whole clip (max 30 on seedance_2_5). `start_image` pins frame one only,
        so it is the right choice for animating an approved keyframe and the
        wrong one for holding a face steady through a long take.
        """
        if "image_references" in self.media_roles:
            return "image_references"
        if "start_image" in self.media_roles:
            return "start_image"
        return None


# --- The registry -----------------------------------------------------------

SEEDANCE_25 = VideoModel(
    model_id="seedance_2_5",
    label="Seedance 2.5",
    duration_range=(4, 30),
    resolutions=("480p", "720p", "1080p", "4k"),
    aspect_ratios=("auto", "21:9", "16:9", "4:3", "1:1", "3:4", "9:16"),
    media_roles=(
        "start_image",
        "end_image",
        "image_references",
        "video_references",
        "audio_references",
    ),
    # 480p draft with audio. Measured 2026-12-18: 10s = 30cr.
    credits_per_second=3.0,
    rate_basis="480p draft, generate_audio=true (measured 10s=30cr)",
    promotable=True,
    extendable=True,
    extra_params={"mode": "omni_reference", "bitrate_mode": "standard"},
)

# Still in the catalogue, but NOT re-priced in December. The 24 cr/s figure
# below is the July measurement and should be treated as stale until
# re-measured. seedance_2_5 covers every job we currently give this model,
# at a known price, with a longer cap -- so there has been no reason to.
CINEMATIC_STUDIO = VideoModel(
    model_id="cinematic_studio_3_0",
    label="Cinema Studio Video 3.0",
    duration_range=(4, 15),
    resolutions=("480p", "720p", "1080p", "4k"),
    aspect_ratios=("auto", "21:9", "16:9", "4:3", "1:1", "3:4", "9:16"),
    media_roles=("image", "start_image", "end_image"),
    credits_per_second=24.0,
    rate_basis="UNVERIFIED -- July 2026 measurement, not re-checked in December",
    promotable=False,
    verified=False,
    extra_params={"genre": "epic"},
)

# Replaced kling3_0, which no longer exists. Catalogue constraints read
# 2026-12-18; rate NOT measured.
KLING_45 = VideoModel(
    model_id="kling_4_5_preview",
    label="Kling 4.5 Preview",
    duration_range=(3, 45),
    resolutions=("480p", "1080p"),
    aspect_ratios=("21:9", "16:9", "4:3", "1:1", "3:4", "9:16", "auto"),
    media_roles=("start_image", "end_image", "image_references"),
    credits_per_second=0.0,
    rate_basis="UNVERIFIED -- not measured. Price before use.",
    promotable=True,
    verified=False,
)


# --- Tiers ------------------------------------------------------------------
# The July ladder ran each tier on a DIFFERENT model, so every step up re-rolled
# the shot and you lost the take you had approved. The December ladder runs one
# model and promotes the draft, so the thing you approve is the thing that
# ships. `promote_from` marks a tier that finishes existing content rather than
# generating new content.

@dataclass(frozen=True)
class Tier:
    name: str
    model: VideoModel
    resolution: str
    audio: bool
    purpose: str
    credits_per_second_override: float | None = None
    # When set, this tier is reached by finalizing a draft job id, not by a
    # fresh generation. Promotion renders the draft's full duration and is
    # billed for it; the requested `duration` is ignored.
    promote_from: str | None = None

    @property
    def credits_per_second(self) -> float:
        if self.credits_per_second_override is not None:
            return self.credits_per_second_override
        return self.model.credits_per_second


TIERS: dict[str, Tier] = {
    "draft": Tier(
        name="draft",
        model=SEEDANCE_25,
        resolution="480p",
        audio=True,
        purpose=(
            "Validate blocking, pacing, performance and dialogue. Promotable for "
            "seven days, so an approved draft is never re-rolled."
        ),
        credits_per_second_override=3.0,
    ),
    "finish_1080": Tier(
        name="finish_1080",
        model=SEEDANCE_25,
        resolution="1080p",
        audio=True,
        purpose="Delivery for social and web. Promote an approved draft.",
        credits_per_second_override=16.0,
        promote_from="draft",
    ),
    "finish_4k": Tier(
        name="finish_4k",
        model=SEEDANCE_25,
        resolution="4k",
        audio=True,
        purpose="Delivery for the film itself. Only for locked shots.",
        credits_per_second_override=28.0,
        promote_from="draft",
    ),
}

# Measured image rates, 2026-12-18. The server routes by `use_case`:
# film_story -> seedream_5_5, illustration -> nano_banana_3. That routing is
# what enforces the dual-render split in docs/06-dual-render-mechanic.md, so
# do not pin the model by hand and lose it.
IMAGE_CREDITS = {"2k": 1.5, "4k": 2.5}

# Project-wide framing. Cinemascope, because this is a film. Vertical cutdowns
# for distribution are generated at 9:16 as their own shots, not cropped.
PROJECT_ASPECT = "21:9"
SOCIAL_ASPECT = "9:16"

DEFAULT_TIER = "draft"


def plan_segments(duration_s: int, tier: Tier) -> list[int]:
    """
    Split a requested shot duration into segments the model can render.

    With a 30s cap this almost never splits; most shots are one segment. When a
    beat does exceed the cap, the join is `video_extension` mode -- pass the
    previous clip as `video_references` with `extension_mode='forward'` -- not
    the frame-extraction hack the July pipeline attempted and never got working.

    Segments are balanced rather than greedy: a 40s beat becomes 20+20, not
    30+10, because two even halves cut together far better than a long take
    followed by a stub.
    """
    cap = tier.model.max_duration
    floor = tier.model.min_duration

    if duration_s <= cap:
        return [tier.model.nearest_duration(duration_s)]

    n = -(-duration_s // cap)  # ceil division
    base, remainder = divmod(duration_s, n)

    segments = [base + (1 if i < remainder else 0) for i in range(n)]
    segments = [tier.model.nearest_duration(max(s, floor)) for s in segments]
    return segments


def estimate_credits(duration_s: int, tier: Tier) -> float:
    """
    Estimated credit cost. Always confirm with estimate_video_cost before
    submitting -- this is an estimator, not a quote.
    """
    if not tier.model.verified:
        raise ValueError(
            f"Tier {tier.name!r} runs on {tier.model.model_id!r}, whose rate is "
            f"{tier.model.rate_basis}. Measure it with estimate_video_cost first."
        )
    return sum(seg * tier.credits_per_second for seg in plan_segments(duration_s, tier))


def estimate_shot_lifecycle(duration_s: int, finish: str = "finish_1080") -> dict:
    """
    What one shot costs from first draft to delivery.

    Promotion is billed over the draft's full duration, so the honest number for
    a shot is draft + finish, not finish alone. This is the figure to budget
    with: drafting is only cheap if you accept that most drafts stay drafts.
    """
    draft = TIERS["draft"]
    finish_tier = tier_for(finish)
    if finish_tier.promote_from is None:
        raise ValueError(f"Tier {finish!r} is not a promotion tier.")

    draft_cost = estimate_credits(duration_s, draft)
    finish_cost = estimate_credits(duration_s, finish_tier)
    return {
        "seconds": duration_s,
        "draft_credits": draft_cost,
        "finish_credits": finish_cost,
        "total_if_promoted": draft_cost + finish_cost,
        "finish_tier": finish_tier.name,
        "promotion_window_days": 7,
    }


def tier_for(name: str) -> Tier:
    key = name.strip().lower()
    if key not in TIERS:
        raise KeyError(f"Unknown tier {name!r}. Known tiers: {', '.join(TIERS)}")
    return TIERS[key]
