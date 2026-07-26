#!/usr/bin/env python3
"""
models.py -- verified Higgsfield model registry for the NOSTOS pipeline.

Every constraint below was read off the live Higgsfield catalogue via
`models_explore(action='list', type='video')` and every credit rate was
measured with a real `get_cost: true` preflight (which returns a price
without submitting a job). Verified 2026-07-26.

Re-verify periodically -- catalogues and prices move. To re-check:

    models_explore(action='list', type='video')
    generate_video(params={... , 'get_cost': True})

Cost is strictly linear in duration -- confirmed by preflighting two
independent points per model and checking them against the per-second rate:
seedance_2_0 @1080p 15s = 135cr (15 x 9), cinematic_studio_3_0 @4K+audio
5s = 120cr (5 x 24). Both matched exactly, so `credits_per_second x seconds`
is a sound estimator rather than an approximation.

Nothing here is guessed.
"""
from __future__ import annotations

from dataclasses import dataclass, field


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
    # Media roles the model actually accepts. This is the big one -- identity
    # lock only works through roles the model declares.
    media_roles: tuple[str, ...] = ()
    # Measured credits-per-second at the config named in `rate_basis`.
    credits_per_second: float = 0.0
    rate_basis: str = ""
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

        `image_references` is the real thing -- a persistent identity signal
        applied across the whole clip. `start_image` is the fallback: it only
        pins frame one, so identity can drift as the clip runs. Models that
        offer neither cannot be identity-locked at all.
        """
        if "image_references" in self.media_roles:
            return "image_references"
        if "start_image" in self.media_roles:
            return "start_image"
        return None


# --- The registry -----------------------------------------------------------
# Only models this pipeline actually uses. The full catalogue is much larger;
# these are the ones that survived the selection in docs/05-model-selection.md.

SEEDANCE_MINI = VideoModel(
    model_id="seedance_2_0_mini",
    label="Seedance 2.0 Mini",
    duration_range=(4, 15),
    resolutions=("480p", "720p"),
    aspect_ratios=("auto", "16:9", "9:16", "4:3", "3:4", "1:1", "21:9"),
    media_roles=(
        "start_image",
        "end_image",
        "image_references",
        "video_references",
        "audio_references",
    ),
    credits_per_second=1.0,
    rate_basis="480p, generate_audio=false (measured: 5s=5cr, 10s=10cr)",
    extra_params={"genre": "auto", "bitrate_mode": "standard"},
)

SEEDANCE = VideoModel(
    model_id="seedance_2_0",
    label="Seedance 2.0",
    duration_range=(4, 15),
    resolutions=("480p", "720p", "1080p", "4k"),
    aspect_ratios=("auto", "16:9", "9:16", "4:3", "3:4", "1:1", "21:9"),
    media_roles=(
        "start_image",
        "end_image",
        "image_references",
        "video_references",
        "audio_references",
    ),
    credits_per_second=9.0,
    rate_basis="1080p, mode=std, generate_audio=false (measured: 10s=90cr)",
    extra_params={"mode": "std", "genre": "auto"},
)

CINEMATIC_STUDIO = VideoModel(
    model_id="cinematic_studio_3_0",
    label="Cinema Studio Video 3.0",
    duration_range=(4, 15),
    resolutions=("480p", "720p", "1080p", "4k"),
    aspect_ratios=("auto", "21:9", "16:9", "4:3", "1:1", "3:4", "9:16"),
    # NOTE: no `image_references`. Identity lock here is start_image only.
    media_roles=("image", "start_image", "end_image"),
    credits_per_second=24.0,
    rate_basis="4k, generate_audio=true (measured: 10s=240cr); "
    "1080p silent measured at 10cr/s (10s=100cr)",
    extra_params={"genre": "epic"},
)

KLING3 = VideoModel(
    model_id="kling3_0",
    label="Kling v3.0",
    duration_range=(3, 15),
    resolutions=("std", "pro", "4k"),  # exposed as `mode`, not `resolution`
    # NOTE: no 21:9. Scope framing needs a crop or a `reframe` pass.
    aspect_ratios=("16:9", "9:16", "1:1"),
    media_roles=("start_image", "end_image"),
    credits_per_second=6.0,
    rate_basis="mode=4k, sound=on (measured: 10s=60cr)",
    extra_params={"mode": "4k", "sound": "on"},
)


# --- Tiers ------------------------------------------------------------------

@dataclass(frozen=True)
class Tier:
    name: str
    model: VideoModel
    resolution: str
    audio: bool
    purpose: str
    # Multiplier applied to the model's base rate for this tier's config.
    rate_multiplier: float = 1.0

    @property
    def credits_per_second(self) -> float:
        return self.model.credits_per_second * self.rate_multiplier


TIERS: dict[str, Tier] = {
    "draft": Tier(
        name="draft",
        model=SEEDANCE_MINI,
        resolution="480p",
        audio=False,
        purpose="Validate blocking, pacing and composition. Fail fast, fail cheap.",
    ),
    "refine": Tier(
        name="refine",
        model=SEEDANCE,
        resolution="1080p",
        audio=False,
        purpose="Lock composition and character identity once blocking is approved.",
    ),
    "final": Tier(
        name="final",
        model=CINEMATIC_STUDIO,
        resolution="4k",
        audio=True,
        purpose="Ships. Only for shots that survived refine review.",
    ),
    # Cost-saving alternate for the final tier. Measured at 6 cr/s against
    # cinematic_studio_3_0's 24 cr/s -- 4x cheaper at 4K with audio -- but it
    # cannot do 21:9 and cannot take image_references, so identity has to come
    # in through a locked start frame and scope framing needs a reframe pass.
    "final_budget": Tier(
        name="final_budget",
        model=KLING3,
        resolution="4k",
        audio=True,
        purpose="4K final at 1/4 the credits. 16:9 only; needs a locked start frame.",
    ),
}

# Project-wide framing. Cinemascope, because this is a film.
PROJECT_ASPECT = "21:9"


def plan_segments(duration_s: int, tier: Tier) -> list[int]:
    """
    Split a requested shot duration into segments the model can actually render.

    Every model we use caps at 15s, so a 20s beat is a stitching problem, not a
    prompt problem: generate segment A, take its last frame, feed it back as the
    `start_image` of segment B, and cut on action between them.

    Segments are balanced rather than greedy -- a 20s beat becomes 10+10, not
    15+5, because two even halves cut together far better than a long take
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
    """Estimated credit cost. Always confirm with get_cost before submitting."""
    return sum(seg * tier.credits_per_second for seg in plan_segments(duration_s, tier))


def tier_for(name: str) -> Tier:
    key = name.strip().lower()
    if key not in TIERS:
        raise KeyError(f"Unknown tier {name!r}. Known tiers: {', '.join(TIERS)}")
    return TIERS[key]
