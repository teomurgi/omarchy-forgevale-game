## Summary

<!-- Describe what changed and why. Link an issue with "Fixes #123" when applicable. -->

## Validation

<!-- List commands, manual tests, and results. Include console-error status for game changes. -->

- [ ] `python3 scripts/validate_game.py` passes
- [ ] Tested the changed behavior with `index.html#seed=1`
- [ ] Checked a light theme (`catppuccin-latte`) for visual or UI changes
- [ ] Zero browser console errors during testing

## Screenshots

<!-- Required for visual changes; before/after comparisons are preferred. Delete this section for docs-only changes. -->

## Checklist

- [ ] Keeps the offline, single-file runtime intact (`index.html` + `../three.min.js`, no CDN/runtime fetches)
- [ ] Preserves the Game Vibes frame, `PALETTE` theming, and `Esc` / `P` / `Q` behavior
- [ ] Uses seeded `random()` for gameplay and avoids real saves when `FIXED_SEED` is active
- [ ] Keeps `.blend` sources and embedded model JSON synchronized
- [ ] Updates documentation for changed controls, gameplay, setup, or project structure
- [ ] Contains only changes related to this pull request
