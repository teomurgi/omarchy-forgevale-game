# Contributing to Forgevale

Thanks for your interest in contributing to **Forgevale**! Bug fixes, performance improvements, visual polish, and gameplay refinements are welcome.

## Contribution & Merge Workflow

1. **Fork** [`teomurgi/omarchy-forgevale-game`](https://github.com/teomurgi/omarchy-forgevale-game) and create a topic branch from `main`.
2. Make your changes and verify them locally (see **Testing** below).
3. Open a **Pull Request** targeting `main` with a clear summary of what changed and screenshots for any visual or UI updates.
4. **Review & Merging:** `main` is protected by code-owner review rules. All pull requests are reviewed and merged exclusively by the maintainer ([@teomurgi](https://github.com/teomurgi)).

## Architecture & Game Vibes Conventions

Forgevale is built for Omarchy’s **Game Vibes** launcher and follows the `omarchy-make-game` conventions:

- **Single-file runtime (`index.html`):** All game logic, shaders, procedural textures, synthesized Web Audio, UI, and embedded 3D meshes live in `index.html`, loading Three.js (`0.180`) from `../three.min.js`. Do not add build steps, external JS modules, CDN links, or runtime `fetch()` calls so the game always runs offline from `file://`.
- **Keep the Game Vibes frame intact:**
  - Never repurpose `Esc`, `P`, or `Q`. `Esc` pauses mid-round (or exits from title/game-over), and `Q` on the pause screen always returns to Game Vibes.
  - Derive all colors from `PALETTE` so the game adapts live to any dark or light Omarchy desktop theme.
  - Use the frame's seeded `random()` helper (never `Math.random()`) and skip `saved` persistence when `FIXED_SEED` is active so `#seed=1` replays deterministically.
- **3D Models (`art/forgevale-buildings.blend`):** Authored building, bridge, pier, cargo, and vehicle meshes live in `art/forgevale-buildings.blend` and are embedded as base64-packed quantized `Int16` / `Uint16` buffers inside `<script type="application/json" id="forgevale-models">` in `index.html`. If you modify meshes in Blender, commit the updated `.blend` file (never `.blend1` backups) alongside the updated embedded JSON.

## Testing Locally

Run headless GPU verification on `#seed=1` (dark and light themes) and ensure there are **zero** console errors before opening a PR:

```sh
omarchy agent look page index.html#seed=1 --keys "Space" --after 3000
omarchy agent look page index.html#seed=1 --keys "Space" --theme catppuccin-latte --after 3000
```
