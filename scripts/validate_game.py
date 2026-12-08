#!/usr/bin/env python3
"""Fast, dependency-free static validation for the Forgevale game."""

import base64
import binascii
import json
import math
import subprocess
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GAME = ROOT / "index.html"


class ScriptParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.current = None
        self.scripts = []

    def handle_starttag(self, tag, attrs):
        if tag == "script":
            self.current = (dict(attrs), [])

    def handle_data(self, data):
        if self.current is not None:
            self.current[1].append(data)

    def handle_endtag(self, tag):
        if tag == "script" and self.current is not None:
            attrs, chunks = self.current
            self.scripts.append((attrs, "".join(chunks)))
            self.current = None


def require(condition, message):
    if not condition:
        raise ValueError(message)


def validate_buffer(label, encoded, unit_bytes):
    try:
        decoded = base64.b64decode(encoded, validate=True)
    except (binascii.Error, ValueError) as exc:
        raise ValueError(f"{label} is not valid base64: {exc}") from exc
    require(decoded, f"{label} is empty")
    require(
        len(decoded) % unit_bytes == 0,
        f"{label} has an incomplete {unit_bytes}-byte element",
    )
    return len(decoded) // unit_bytes


def validate_models(source):
    models = json.loads(source)
    require(isinstance(models, dict) and models, "No embedded models found")
    for model_name, model in models.items():
        require(isinstance(model, dict) and model, f"{model_name}: no mesh parts")
        for part_name, part in model.items():
            label = f"{model_name}.{part_name}"
            require(isinstance(part, dict), f"{label} is not an object")
            for field in ("positions", "indices", "materials", "pivot"):
                require(field in part, f"{label} is missing {field}")
            positions = validate_buffer(label + ".positions", part["positions"], 6)
            indices = validate_buffer(label + ".indices", part["indices"], 6)
            require(indices > 0, f"{label} has no triangles")
            require(
                isinstance(part["pivot"], list)
                and len(part["pivot"]) == 3
                and all(
                    isinstance(value, (int, float))
                    and not isinstance(value, bool)
                    and math.isfinite(value)
                    for value in part["pivot"]
                ),
                f"{label} has an invalid pivot",
            )
            require(
                isinstance(part["materials"], list) and part["materials"],
                f"{label} has no materials",
            )
            for material in part["materials"]:
                require(
                    isinstance(material, list)
                    and len(material) == 2
                    and isinstance(material[0], str)
                    and material[0]
                    and isinstance(material[1], int)
                    and not isinstance(material[1], bool)
                    and material[1] >= 0,
                    f"{label} has an invalid material range",
                )
            require(positions > 0, f"{label} has no vertices")
    return len(models)


def main():
    source = GAME.read_text(encoding="utf-8")
    parser = ScriptParser()
    parser.feed(source)
    parser.close()

    module_sources = [
        body for attrs, body in parser.scripts if attrs.get("type") == "module"
    ]
    require(len(module_sources) == 1, "Expected exactly one inline module script")
    require(
        any(attrs.get("src") == "../three.min.js" for attrs, _ in parser.scripts),
        "Three.js must load from ../three.min.js",
    )
    model_sources = [
        body for attrs, body in parser.scripts if attrs.get("id") == "forgevale-models"
    ]
    require(len(model_sources) == 1, "Expected one forgevale-models JSON script")
    model_count = validate_models(model_sources[0])

    for marker in (
        "const NAME = 'forgevale';",
        "const PALETTE = themed(",
        "pause: ['Escape', 'p']",
        "leave: ['q']",
        "const FIXED_SEED = launchParam('seed') !== null;",
        "Press <span class=\"key\">Q</span> to go back to Game Vibes",
        'id="title"',
        'id="paused"',
        'id="over"',
    ):
        require(marker in source, f"Missing Game Vibes frame marker: {marker}")

    result = subprocess.run(
        ["node", "--input-type=module", "--check"],
        input=module_sources[0],
        text=True,
        capture_output=True,
        cwd=ROOT,
    )
    if result.returncode:
        print(result.stderr, file=sys.stderr, end="")
        raise ValueError("Inline JavaScript failed Node.js syntax validation")

    for asset in ("icon.svg", "art/forgevale-buildings.blend"):
        require((ROOT / asset).is_file(), f"Missing required asset: {asset}")

    print(
        f"OK: validated inline JavaScript, {model_count} embedded models, "
        "required assets, and the Game Vibes frame."
    )


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"Validation failed: {exc}", file=sys.stderr)
        sys.exit(1)
