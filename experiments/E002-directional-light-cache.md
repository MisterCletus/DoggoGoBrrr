# E002 — Sun / directional-light shadow redraw investigation

Status: proposed, untested on either game. No change is applied by this experiment.

## Hypothesis

A continuously rotating sun can invalidate virtual shadow map (VSM) pages for that light on successive frames. New pages may also be needed during camera motion; moving geometry, animated foliage and other lights are competing explanations. The sky disc, atmospheric scattering, direct lighting, shadow depths, and shadow projection are separate rendering work; multiple render passes or clipmaps are not inherently a bug. We will determine whether either game uses VSMs (or conventional cascades), then look for redundant directional shadow work correlated with frame-time spikes. Epic documents cache invalidation on light rotation; no particular game or current UE version is known to exhibit a defect until measured.

## Stock measurements before any patch

Use both games' outdoor route and a repeatable stationary outdoor view facing a recognizable shadow edge. Record game/build, effective renderer/shadow method if known, SteamOS/Proton, settings, refresh/cap, weather/time of day, game clock behavior, camera position, and moving shadow casters. Keep graphics, power, weather and factory activity as close as possible. Use the standard warmup and paired runs for timing comparisons. Do not change global time dilation or pause simulation to isolate lighting.

1. After warmup, hold the camera still for 120 seconds in daylight, then do the same with a repeatable camera sweep at a similar sun angle. Log baseline frame times with supported tooling.
2. Compare a similar fixed view at dawn/dusk and midday if available; night/indoors are contextual controls only (different lighting and visual loads). Document confounds.
3. If a supported game setting or authorized mod explicitly allows freezing only the directional light at its current orientation, compare identical views with moving and fixed sunlight in a separate paired diagnostic. Do not freeze gameplay, modify saves, or disable all shadows. No such control is verified in either title.
4. For each condition, collect at least three representative GPU captures or supported profiler windows after warmup, plus a continuous counter trace if available. Do not include instrumented/capture frames in the normal performance timing runs.

## What counts as a redraw?

- Sun transform updates per rendered frame and per second, **only** if directly exposed by engine/mod instrumentation; avoid counting UI clock ticks as sun updates.
- GPU capture: number of directional-light shadow-depth passes/subpasses per rendered frame, distinguish Nanite batching, non-Nanite draws and clipmap/cascade levels. Count by light only where event labels or resource attribution make it possible. Record whether a pass actually wrote shadow data; a scheduled pass is not necessarily a redraw.
- VSM page counts: total allocated, rendered/new, invalidated, cached and cache pressure if exposed, using the tool's exact definitions and units. Whole-scene counters are not automatically sun-specific. Log per-frame or sampled cadence as appropriate; do not infer sun update frequency from total pages/draw counts.
- GPU cost (ms): shadow depths, shadow projection, sky atmosphere, and relevant indirect lighting categories separately if visible. Record exact profiler event names, whether timings overlap asynchronously, and frame timestamps; correlate against independent native frame pacing. Repeated captures are needed because single frames may not represent stutter.
- If only a standard FPS overlay is available, we can observe symptoms but cannot count sun redraws. Mark direct metrics unavailable, not zero.

## Optional instrumentation (only if supported and exposed by the actual build)

Epic documents these tools for compatible Unreal versions: `stat gpu`, `ProfileGPU`, `r.Shadow.Virtual.Stats 1`, `CsvCategory VSM enabled`, and Unreal Insights with `trace.enable counters,vsm`. Availability and counter names vary by version, build and shadow renderer. Query the current state first; do not write persistent config changes. GPU times can overlap due to async compute and be unreliable when CPU-bound. Keep stock async settings and never ship a profiling-only override.

If supported in a development/non-shipping build and VSM visualization is available, use the cache debug display, selecting the directional light when identifiable. Red/green cache visualization can help locate invalidation, but is not a numeric redraw count or a benchmark mode. Restore the previous display/stat/trace states or restart with untouched config before normal timing. If unsupported, skip; never force debug consoles, inject hooks, bypass protections or distribute game data. A compatible, authorized GPU capture or externally supported profiler is a later option, subject to verified runtime compatibility and overhead.

## Per-condition record

| Game / build | Route / sun state | Frame IDs or sample interval | Sun updates/frame | Attributed shadow-depth writes/frame | VSM rendered / cached / invalidated pages (scope) | Shadow depths / projection (ms) | Sky / indirect lighting (ms) | P95 / P99 frame time (ms) | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| | | | N/A | N/A | N/A | N/A | N/A | N/A | |

## Decision and next steps

A promising finding would be repeated sun-attributed cache invalidation or resource writes with a fixed camera, with a matched fixed-light control reducing those events and related GPU cost/hitches. A time-of-day comparison alone is not proof. If only aggregate counters are available, report correlation, not causality. If conventional cascades are used, investigate cascade depth reuse instead of VSM pages. If dynamic geometry dominates, follow that evidence instead.

Possible later experiment, not an implemented patch: quantize sun-direction updates or reuse shadow depth longer only through an authorized game-specific mod/API if supported. Assess visible shadow stepping, sunrise/sunset lighting, shadows on moving objects, reflections, Lumen response, weather, game clock and eventual GPU cost. Preserve continuous perceived motion and gameplay; do not change sun cadence globally or adopt unknown CVars. Restore the original behavior if visual fidelity or playability regresses.

## References

- Epic — Virtual Shadow Maps, caching / visualization / GPU profiling: https://dev.epicgames.com/documentation/unreal-engine/virtual-shadow-maps-in-unreal-engine
- Epic — Debugging Shadows: https://dev.epicgames.com/documentation/unreal-engine/debugging-shadows-in-unreal-engine
- Epic — Movable Lights and conventional shadow caching: https://dev.epicgames.com/documentation/unreal-engine/movable-light-mobility-in-unreal-engine
