# Manual Android game playtest checklist

Record the build, model alias, Android version, graphics preset, and input method. Pick at least a lower-end and a mid-range target when available. Start with no saved progress where noted, using a test account or disposable save. Add a brief reproduction and expected-versus-observed behavior for a failure. Never copy production player data into your test log.

| ID | Procedure | Expected behavior |
|---|---|---|
| START-01 | Launch after a clean install, then return to the launcher and launch again. | Both starts reach the intended menu; onboarding is readable and does not reappear unnecessarily. |
| START-02 | Start in airplane mode, then revisit with connectivity. | Advertised offline features work; online-only features explain the limitation and can recover when connected. |
| INPUT-01 | Hold movement and trigger another action simultaneously. Release both, then repeat at screen edges. | Inputs remain independent, controls do not stick, and system gestures are not accidentally triggered in ordinary play. |
| INPUT-02 | Play while left-handed or with another supported controller preset. | The advertised preset applies and stays active after switching screens. |
| DISPLAY-01 | Inspect title, HUD and dialogs on different aspect ratios. | Text, controls and focus indicators stay inside safe areas without covering essential gameplay. |
| UX-01 | Follow the first tutorial without hints from the developer, then skip it in a fresh run. | Each step is understandable and supported skip behavior does not strand the player. |
| ACCESS-01 | Check prompts with game audio muted and with any reduced-motion setting that the game offers. | Critical prompts do not rely only on sound or a rapid animation. |
| ACCESS-02 | Check important indicators on a grayscale display or with a color-vision simulator. | Key statuses have a shape, text or other cue in addition to color. |
| LIFE-01 | Pause, switch apps for 30 seconds, lock and unlock, then return mid-session. | Audio and input suspend appropriately; returning restores or clearly explains the session state. |
| SAVE-01 | Reach a save point, close, reopen, and load that slot. | Documented progress and settings are kept; starting a different slot does not overwrite it. |
| SAVE-02 | On a disposable profile, update an older build to the new build. | Save either migrates as supported or gives a clear explanation without silently discarding progress. |
| PERF-01 | Play the same demanding section at fixed settings for 10 minutes. | Compare observed frame pacing, loading times and device warmth to your own target; record major hitches or crashes. |
| AUDIO-01 | Switch between a speaker and available headphones; mute music and effects separately. | Sound follows the selected output and category controls without unexpected volume jumps. |
| ERROR-01 | Where a mode uses a server, interrupt the connection during it, then reconnect. | The game reports the interruption and returns to a recoverable state without silently duplicating results. |

Use `pass` for the expected outcome, `fail` for an observed defect, `blocked` for a missing prerequisite that prevented the check, and `skipped` when the check was not run or not applicable. Add the reason for a blocker or intentional skip. Review blockers as a separate category; do not count them as passes.
