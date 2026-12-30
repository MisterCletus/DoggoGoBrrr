# DoggoGoBrrr 🐕💨

Steam Deck Unreal Engine performance research for Teddy's Haven and Satisfactory. The goal is smooth native motion and consistent frame delivery without sacrificing the art direction or using frame generation.

**Status:** pre-benchmark research scaffold. No game-specific patches or performance gains have been validated on a Steam Deck.

## Getting started

1. Read [methodology](docs/methodology.md) and [benchmark procedure](docs/benchmark-template.md).
2. Begin with [Teddy's Haven](games/teddys-haven/README.md) and capture a stock baseline.
3. Test [E001: frame limiter](experiments/E001-frame-limiter.md), using only one active limiter and the same rendering settings.
4. Investigate [E002: directional-light shadow redraws](experiments/E002-directional-light-cache.md) on stock settings before proposing lighting changes.
5. Use [Satisfactory](games/satisfactory/README.md) once the protocol is established.
6. Share only sanitized run summaries, using [results](results/README.md).

## Principles

* Native frame delivery, no synthetic frames, no game-speed changes.
* Frame-time consistency over headline averages. Native resolution and visual fidelity first; upscaling is an explicitly labeled later experiment.
* Diagnose GPU, CPU, memory, shader/traversal and simulation limitations separately.
* One variable per experiment, documented hypotheses, paired repeat runs, visual checks and rollback.
* Local configuration and supported settings only initially. Mod sources may be considered later following license and compatibility review. No game assets, binaries, saves, proprietary code or private telemetry in the public repository.
* No claims without data. Treat changes to game builds, SteamOS, Proton or the test route as new baselines.

## Tools

Optional read-only Python 3 helper: `python3 scripts/summarize_frames.py path/to/frames.csv --target-fps 30` (see methodology). It reads a normalized, genuine per-frame CSV, not an arbitrary overlay log.

Run tests: `python3 -m unittest discover -s tests`

No dependency installs, root permissions, Steam launch wrappers or automatic changes to games are required. No license has been chosen yet.
