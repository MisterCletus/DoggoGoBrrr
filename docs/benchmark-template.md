# Benchmark run template

Copy this to a new local file; publish only sanitized summaries.

## Setup
- Date / experiment ID / profile A or B:
- Game / build / route / save descriptor (not save file):
- Steam Deck LCD/OLED / SteamOS / Proton:
- API / resolution / render scale / upscaler / graphics settings:
- Actual refresh / VSync / limiting layer / target FPS:
- Frame generation: OFF
- Power/clock options / AC or battery / storage:
- Mods / thermal conditions / warm or cold / cache state:
- Capture tool/version / log interval / metric type (per-frame or sampled):

## Runs

| Run | Profile | Duration (s) | Avg FPS | 1% low* | P95 ms* | P99 ms* | >2x budget* | GPU load / clocks | CPU bottleneck clues | Power W (scope) | Notes |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- | --- | --- |
| 1 | A | | | | | | | | | | |
| 2 | B | | | | | | | | | | |
| 3 | B | | | | | | | | | | |
| 4 | A | | | | | | | | | | |
| 5 | A | | | | | | | | | | |
| 6 | B | | | | | | | | | | |

*Genuine per-frame metrics only. For periodic samples, record separately; don't fill these columns as if exact.*

## Visual and playability review

- Camera pan / fine edges / distant objects / foliage / shadows / lighting:
- UI / interaction / input latency / animation and simulation speed:
- Stalls, autosaves, loading, audio or crashes:
- Before/after settings and rollback verified:
- Verdict: pending / pass / fail / inconclusive
- Reason and next experiment:
