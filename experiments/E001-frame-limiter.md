# E001 — Frame limiter comparison
Status: proposed; not run.

Hypothesis: if a scene can sustain 30 native FPS with headroom, choosing a consistent limiting layer may improve frame-time distribution without changing image settings. It won't fix an underlying CPU/GPU bottleneck, and caps can affect input latency.

## Procedure

1. Start with a stock run (no extra overrides), record normal limiters and all settings. If the scene cannot sustain 30 FPS with headroom, stop E001 and investigate the bottleneck first.
2. Set the physical display refresh to an available compatible cadence (e.g. 60 Hz, or 90 Hz if supported). Keep resolution, VSync, brightness, render scale, power limits and graphics unchanged.
3. A: use the SteamOS 30 FPS limiter, disable the in-game limiter if supported; no other limiter. B: disable the SteamOS limiter while retaining the same actual display refresh, set the game's own cap to 30 if supported. If the platform cannot maintain the same refresh independently, record that confound and do not claim limiter-only isolation.
4. Prefer official in-game controls. If no in-game cap exists, the game's optional E001-30fps.ini is a candidate only, not a drop-in profile. Test effectiveness before comparison. If no reliable cap is available, skip B. Ensure no interpolation/frame generation.
5. Follow the paired runs in methodology, same route and warmup. Use the benchmark template.
6. Check latency, stuttering, UI motion and visible artifacts. Compare cap misses, p95/p99 and >2x budget hitches when genuine per-frame data exists, not just average FPS.

## Manual optional INI fallback

Only after verifying the installed game's per-user generated Engine.ini and that the setting is accepted. Exit the game. Identify the correct game-specific directory from Steam's installed library/Proton prefix; under the Windows user AppData Local project folder, look for Saved/Config and its actual platform subfolder. Do not guess the project name, install path or AppID; never edit the shared engine/default installation. Back up the whole generated config directory locally outside Steam sync and back up saves separately. Record the original Engine.ini (or absence).

Inspect the file. If a SystemSettings section exists, edit or insert exactly one t.MaxFPS entry there; otherwise add the section from the fragment. Never overwrite the file with the fragment. Preserve original encoding and line endings. If the file cannot be confidently identified, or duplicate sections/keys make behavior ambiguous, abort the INI test. Launch and confirm actual cap behavior; if ignored, revert and mark unsupported.

## Rollback

Exit the game. Restore the original Engine.ini from backup, or remove only the test-created file if none existed and it contains no unrelated changes. If the game wrote other changes while testing, keep a separate copy and restore only the experiment key rather than deleting unrelated settings. Revert SteamOS/game limiter, refresh and any launch option changes to recorded values; relaunch and verify baseline. No changes to saves required.
