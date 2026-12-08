# Forgevale

[![Validate game](https://github.com/teomurgi/omarchy-forgevale-game/actions/workflows/validate.yml/badge.svg)](https://github.com/teomurgi/omarchy-forgevale-game/actions/workflows/validate.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Issues](https://img.shields.io/github/issues/teomurgi/omarchy-forgevale-game)](https://github.com/teomurgi/omarchy-forgevale-game/issues)

**Turn a riverside outpost into a $75,000 trade city.**

Forgevale is an offline 3D city builder for [Omarchy](https://omarchy.org/)’s **Game Vibes**. Lay roads through a 36×36 valley, house your workers, connect multi-stage production chains, and manage the traffic that carries your goods to market.

![A thriving Forgevale metropolis with arched river bridges, tree-lined boulevards, roundabouts, an elevated highway viaduct, and multi-chain industry nestled between alpine peaks](docs/forgevale.webp)

## Highlights

- **A complete economy:** five raw resources, five refineries, four cross-chain manufactories, precision optics, and the apex Grand Works.
- **Growing cities:** three difficulty levels, building upgrades, merged districts, worker shifts, market surges, and five city tiers.
- **Living transport networks:** trucks, commuter traffic, bridges, boulevards, roundabouts, and elevated highways with automatic ramps.
- **Room to expand:** charter neighboring 36×36 territories with distinct resources and production bonuses.
- **No runtime dependencies to install:** one HTML game file, embedded models and textures, synthesized audio, automatic saves, and live Omarchy themes.

## Play in your browser

[Play Forgevale on GitHub Pages](https://teomurgi.github.io/omarchy-forgevale-game/). No installation required.

## Play on Omarchy

Install directly from this repository:

```sh
omarchy games vibes install https://github.com/teomurgi/omarchy-forgevale-game.git
```

Open **Forgevale** from **Game Vibes** in the app launcher. Choose **Easy**, **Standard**, or **Hard** when starting a new city. Progress and your best balance save automatically in Game Vibes.

## Your first trade route

1. Build a **Lumber** camp on a forest tile.
2. Connect the camp to the starter **Market** with roads. Add a **House** along the network if you need more workers.
3. Reinvest your timber income in a **Sawmill**, then sell planks or use them in more valuable production chains.
4. Press **E** to inspect every recipe. A good next goal is a **Bakery**, which combines flour from a **Mill** with planks to make provisions.

As your treasury grows, upgrade buildings and markets, merge compatible districts, and use faster roads to prevent congestion. The **Grand Works** combines machinery, grand decor, and provisions into Royal Masterworks. Reach a **$75,000 balance** to win, then select **Keep Building** to continue in Endless mode.

## Controls

| Action | Controls |
| --- | --- |
| Build, upgrade, or lay roads | Click a tile, drag to paint roads, or move the grid cursor with **Arrow keys** and press **Space** / **Enter** |
| Pick a building | **Tab** cycles tabs (**Z** Extract, **X** Refine, **V** Craft, **T** Transit); **1** Road, **2–6** active tab, **7** Market, **8** House, **9** Bulldoze |
| Bulldoze | Right-click (75% refund) |
| Inspect production or buy land | **E** for Economy Chains, **L** to charter adjacent land |
| Move the camera | **WASD**, middle-drag, or **Shift** + drag to pan; scroll or **+ / -** to zoom; **C** to reset; **R** to rotate 90° |
| Change simulation speed | **F** cycles 1×, 2×, and 3× |
| Audio, help, pause, or exit | **M** mute, **O** audio & soundtrack settings, **?** controls, **Esc** / **P** pause, **Q** while paused to return to Game Vibes |

## Project layout

| Path | Purpose |
| --- | --- |
| `index.html` | Complete offline game: UI, simulation, rendering, audio, saves, and embedded meshes |
| `icon.svg` | Game Vibes launcher icon |
| `art/forgevale-buildings.blend` | Editable source for the embedded buildings, roads, cargo, and vehicles |
| `docs/forgevale.webp` | Showcase screenshot used by this README |
| `scripts/validate_game.py` | Dependency-free static checks for JavaScript, model data, and the Game Vibes frame |
| `.github/` | Issue and pull-request templates, code ownership, and CI |

The game uses Three.js 0.180 from `../three.min.js`, supplied by Game Vibes. There is no package manager, compilation step, CDN, server, or network request at runtime.

## Contributing

Bug reports, feature ideas, documentation, gameplay improvements, performance work, and visual polish are welcome. See **[CONTRIBUTING.md](CONTRIBUTING.md)** for setup, testing, branch, and pull-request instructions.

- Use the **bug report** or **feature request** templates when [opening an issue](https://github.com/teomurgi/omarchy-forgevale-game/issues/new/choose).
- Follow the [Code of Conduct](CODE_OF_CONDUCT.md).
- Report vulnerabilities privately using the [Security Policy](SECURITY.md), not a public issue.
- Pull requests target `main` and require code-owner review from [@teomurgi](https://github.com/teomurgi) plus passing validation before merge.

## License

Forgevale is available under the [MIT License](LICENSE). By contributing, you agree that your contributions are licensed under the same terms.
