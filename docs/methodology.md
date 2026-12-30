# Methodology

## Frame pacing goals

| Target | Frame budget |
| --- | ---: |
| 30 FPS | 33.33 ms |
| 40 FPS | 25.00 ms |
| 45 FPS | 22.22 ms |
| 60 FPS | 16.67 ms |

Start with 30 FPS as a diagnostic pacing target, not a promised or final cap. Test 40/45/60 only when the baseline indicates sufficient headroom and the refresh mode supports an even cadence. LCD and OLED Decks differ; record the actual refresh rate. Avoid combining game, SteamOS and overlay limiters unless specifically testing that combination.

## Control variables

Record Deck model, SteamOS and Proton versions, game build, renderer/API, resolution, render scale, graphics preset plus overrides, display refresh, VSync, frame limit, power limit/clock settings, battery/AC state, temperature, storage location, mods and save/scene. Leave GPU clocks and power limits at the user's normal settings for baseline. Disable frame generation throughout. Don't clear shader caches; document whether each run is first or warmed traversal.

Choose reproducible routes below; do not change graphics while comparing pacing. Warm up for two minutes on the same scene and let temperatures stabilize. Capture at least 120 seconds per run; alternate A/B order (A-B-B-A then A-B) for three paired runs each. Restart the game for settings requiring restart; keep restart and warmup consistent. Track autosaves and loading separately rather than silently deleting spikes.

## Measurements

Use Steam Deck's performance overlay for first-pass observations. If using MangoHud logging, record its exact version, sample interval and configuration. Logs may be periodic samples rather than every presentation; do not compute true frame-level 1% lows or hitch counts from periodic sampling. Local logging only; do not enable upload. If per-frame capture is unavailable, report approximate sampled frametimes as such and leave per-frame metrics blank. Capture screenshots only for private comparisons; do not commit proprietary game screenshots or unsanitized logs.

For actual frame-level traces, normalize the data to a CSV with header `frame_ms`, one positive finite duration in milliseconds per presented frame, from a single contiguous capture interval with no missing frames. Keep normalization steps documented locally, retain all frames including hitches, and never fabricate missing data. Run:

    python3 scripts/summarize_frames.py local-frames.csv --target-fps 30

The helper reports total frames, elapsed time (sum of durations), average FPS, median/p95/p99 frame time (nearest rank for percentiles), 1% low FPS (1000 divided by mean of slowest ceil(1% of frames)), count > 2x target frame budget, and percent over budget. It does not collect or upload telemetry.

Report GPU load and clocks, each CPU core if available, temperatures, RAM/VRAM if available (shared memory; don't just add the readings), and power draw (specify APU vs total system). Treat high GPU load or CPU thread saturation as clues not proof; compare lower render scale as a later diagnostic and restore it. Low average utilization does not rule out single-thread stalls, synchronization or shader/streaming costs.

## Decision rule

Provisional acceptance: repeated lower p95/p99 frametimes or fewer >2x budget hitches in like-for-like capped runs, no meaningful visual regressions, unstable behavior, save issues or input-latency regression. If comparing different caps, evaluate misses against each target separately; don't interpret reduced average FPS due to a cap as an optimization. Repeat ambiguous results; mark inconclusive rather than declaring a winner. If any regression appears, restore immediately. Keep original settings and saves backed up.

## References

* Unreal Engine console variable reference (t.MaxFPS, engine-level behavior; game support is unverified): https://dev.epicgames.com/documentation/en-us/unreal-engine/unreal-engine-console-variables-reference
* Unreal Engine configuration hierarchy: https://dev.epicgames.com/documentation/en-us/unreal-engine/configuration-files-in-unreal-engine
* MangoHud usage and logging: https://github.com/flightlessmango/MangoHud
