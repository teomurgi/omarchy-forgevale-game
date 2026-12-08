## Summary

<!-- Briefly describe what changed and why. -->

## Checklist

- [ ] Keeps the single-file Game Vibes runtime intact (`index.html` + `../three.min.js`, no CDN/external runtime fetches)
- [ ] Preserves Omarchy theme `PALETTE` colors (works in both dark and light themes)
- [ ] Preserves `Esc` / `P` pause and `Q` to return to Game Vibes
- [ ] Uses seeded `random()` (never `Math.random()`) so `#seed=1` remains deterministic
- [ ] Checked for zero console errors (`omarchy agent look page index.html#seed=1`)
