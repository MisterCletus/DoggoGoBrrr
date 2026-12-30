# Satisfactory

Second target. Benchmark both modest and large factories: a result in an empty field need not hold in a mature factory. Test a local single-player copy of a save; do not alter the production save or install mods before the baseline.

## Baseline routes

- S1: fixed outdoor scene, steady camera rotation and short traversal with modest factory complexity.
- S2: established busy factory, same save, viewpoint, belt/machine activity and camera route.
- S3: compare stationary factory viewpoint versus moving around the same factory; mark autosave and loading incidents.

Keep machine load, world state, autosave cadence and time of day comparable. Record the save descriptor, approximate build scale and active mods; never commit the save.

## Queue

Prioritize [E002: directional-light cache diagnosis](../../experiments/E002-directional-light-cache.md) immediately after the stock baseline; repeat in outdoor stationary and moving-camera scenes.

1. Stock baseline, then [E001](../../experiments/E001-frame-limiter.md) if target is sustainable.
2. Separate rendering and simulation saturation. Compare main-thread clues, GPU usage and a reversible render-scale diagnostic.
3. Only then investigate compatible open-source mods against the installed game/SML version, licensing, source changes and save compatibility.
4. No speculative tick-rate, conveyor logic, physics or save format changes.

[Optional unvalidated config fragment](experiments/E001-30fps.ini).
