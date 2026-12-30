# Teddy's Haven

First target. Installed build and effective Unreal renderer are not yet verified. Do not assume other games' config directories, launch flags or engine versions apply.

## Baseline routes

After loading a reproducible manual checkpoint or equivalent state:
- T1: fixed indoor viewpoint, slow camera sweeps, then a repeatable walk through shop/interior.
- T2: fixed outdoor path with vegetation, distant objects and lighting transitions; repeat the same circuit.
- T3: normal interactions and UI changes; record brief hitches and autosaves separately.

Adapt to available in-game locations and record precisely enough to repeat. Use T1 and T2 for E001. Neither location availability nor performance has been verified. Don't manipulate gameplay progression just to benchmark.

## Queue

Prioritize [E002: directional-light cache diagnosis](../../experiments/E002-directional-light-cache.md) immediately after the stock baseline; repeat in outdoor stationary and moving-camera scenes.

1. Stock baseline then [E001](../../experiments/E001-frame-limiter.md).
2. Determine renderer and supported launch selection from the installed game before any DX11/DX12 comparison (separate experiment, same visuals if possible).
3. Diagnose render-scale sensitivity and CPU-side stalls separately.
4. Investigate streaming, shadows and lighting only if evidence implicates them; no universal INI packs.

[Optional unvalidated config fragment](experiments/E001-30fps.ini) for the game-specific cap fallback only.
