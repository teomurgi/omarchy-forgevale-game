# Contributing to Forgevale

Thanks for helping improve **Forgevale**! Bug fixes, documentation, accessibility, performance improvements, visual polish, and focused gameplay refinements are all welcome.

Please follow the [Code of Conduct](CODE_OF_CONDUCT.md). If you are planning a large mechanic or architectural change, open a feature request first so the approach can be discussed before you invest time in it.

## Ways to contribute

- Reproduce a bug and add the missing details to its issue.
- Pick an issue labeled [`good first issue`](https://github.com/teomurgi/omarchy-forgevale-game/labels/good%20first%20issue) or [`help wanted`](https://github.com/teomurgi/omarchy-forgevale-game/labels/help%20wanted).
- Improve balance, traffic, usability, accessibility, or rendering without losing the game’s single-file offline design.
- Improve documentation or add a reproducible validation case.

Do not open a public issue for a possible vulnerability; use the [private reporting process](SECURITY.md).

## Development setup

Forgevale needs **Omarchy with Game Vibes** for normal play and visual testing. Static validation also works on any machine with **Python 3** and **Node.js 20+**; there are no npm or Python dependencies to install.

Clone the repository into your Game Vibes directory so `index.html` can find Three.js one level above it:

```sh
mkdir -p ~/Games/vibes
git clone https://github.com/teomurgi/omarchy-forgevale-game.git ~/Games/vibes/forgevale
cd ~/Games/vibes/forgevale
```

Game Vibes normally provides `~/Games/vibes/three.min.js`. If it is not present, copy the pinned local Omarchy asset:

```sh
cp /usr/share/omarchy/default/games/vibes/three.min.js ~/Games/vibes/three.min.js
```

Open the game from **Game Vibes**, or install another checkout directly with:

```sh
omarchy games vibes install /path/to/omarchy-forgevale-game
```

Do not commit `three.min.js` into this repository. The repository name becomes `forgevale` when installed, which is why the clone directory above matters.

## Make a change

### Contributors using a fork

1. Fork [`teomurgi/omarchy-forgevale-game`](https://github.com/teomurgi/omarchy-forgevale-game).
2. Add your fork as a remote and create a focused branch from the latest `main`:

   ```sh
   git remote add upstream https://github.com/teomurgi/omarchy-forgevale-game.git
   git fetch upstream
   git switch -c fix/short-description upstream/main
   ```

3. Make the change, run the checks below, and commit only related files.
4. Push your branch and open a pull request targeting **`teomurgi:main`**:

   ```sh
   git push -u origin fix/short-description
   gh pr create --repo teomurgi/omarchy-forgevale-game --base main
   ```

5. Address review comments by pushing new commits to the same branch. Keep your branch current and resolve all review conversations.

### Maintainer working directly on `main`

For small repository maintenance or solo changes that do not need a pull request, the repository maintainer can commit and push the configured default branch:

```sh
git switch main
git pull --ff-only origin main
# Edit files, run validation, review `git diff`, then commit.
git push origin main
```

Feature work from contributors should still use a pull request. Never force-push or delete `main`. The repository ruleset requires one code-owner approval, passing checks, and resolved review threads for pull requests; repository administrators may handle direct maintenance pushes. Squash, merge, and rebase merges are enabled.

## Architecture and Game Vibes conventions

Forgevale follows Omarchy’s `omarchy-make-game` conventions:

- **Single-file runtime:** game logic, shaders, procedural textures, synthesized Web Audio, UI, and embedded 3D meshes live in `index.html`. Three.js 0.180 loads from `../three.min.js`.
- **Offline by design:** do not add build steps, JavaScript imports, CDN links, runtime `fetch()` calls, external fonts, or asset downloads.
- **Keep the frame intact:** preserve the sections marked `THE FRAME`, including pause, restart, saved scores, fixed-step updates, and theme handling.
- **Keep an exit available:** never repurpose `Esc`, `P`, or `Q`. `Esc` pauses during play and exits from title/end screens; `Q` on the pause screen returns to Game Vibes.
- **Respect every theme:** derive runtime colors from `PALETTE`, its colors mixed together, or colors lightened/darkened toward white or black. Check dark and light themes.
- **Deterministic gameplay:** use the frame’s `random()` for city generation and gameplay, never `Math.random()`. Cosmetic Web Audio noise may use `Math.random()` only when it cannot affect gameplay or saved state.
- **Safe test runs:** `#seed=1` enables `FIXED_SEED`; it must not read or overwrite real city saves.
- **Preserve saves:** save city state at checkpoints and restore it after reloads. Clear it when a city ends, and provide a fresh-city action.
- **Reuse rendering resources:** create shared geometries/materials outside hot loops, pool frequently created objects, and avoid blocking a frame with heavy generation or searches.
- **Edit in place:** retain the Game Vibes frame, `NAME`, `PALETTE`, actions, and screen element IDs rather than replacing the page from scratch.

## Embedded Blender assets

Editable building, bridge, pier, cargo, and vehicle meshes are in `art/forgevale-buildings.blend`. The runtime copies are base64-packed quantized `Int16` / `Uint16` buffers in:

```html
<script type="application/json" id="forgevale-models">
```

When changing a mesh, update **both** the `.blend` source and the corresponding embedded model JSON in the same pull request. Explain how the embedded data was regenerated. Do not commit `.blend1` or other Blender backup files.

## Validation

Run the same static check used by CI before every pull request:

```sh
python3 scripts/validate_game.py
```

This checks the inline module’s JavaScript syntax, the embedded model JSON and buffer encoding, required local Three.js loading, and the Game Vibes frame markers. It requires Node.js but no downloaded packages.

For game changes, also perform visual tests on Omarchy. Use a fixed seed and exercise your change, not just the title screen:

```sh
omarchy agent look page index.html#seed=1 --keys "Space" --after 3000
omarchy agent look page index.html#seed=1 --keys "Space" --after 8000
omarchy agent look page index.html#seed=1 --keys "Space" --theme catppuccin-latte --after 3000
```

Verify that:

- there are **zero console errors or uncaught exceptions**;
- the whole play area remains visible and the game works at different window sizes;
- controls, production, saves, pause, restart, and return to Game Vibes still work;
- new visuals remain readable in dark and light themes;
- changed gameplay is actually exercised, with screenshots included in the pull request.

For interactive debugging, `playwright-cli` can keep a local headless session open. Never use an unrestricted browser session for untrusted external content, and remove `.playwright-cli/` and `scratch.html` when finished; both are ignored by Git.

## Pull requests and review

A good pull request is focused and easy to review:

- fill out the summary, testing evidence, and checklist in the template;
- link the relevant issue with `Fixes #123` when applicable;
- include before/after screenshots for visual changes;
- update the README or other docs when controls, gameplay, setup, or project structure changes;
- keep generated mesh data synchronized with its Blender source;
- leave unrelated formatting and refactors out of the change.

CI runs on every pull request and on pushes to `main`. [@teomurgi](https://github.com/teomurgi) owns the repository and performs the final review and merge. By submitting a contribution, you agree to license it under the repository’s [MIT License](LICENSE).
