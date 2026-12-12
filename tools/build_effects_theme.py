#!/usr/bin/env python3
"""Regenerate aurora-inspired-effects.json from aurora-inspired.json.

Needs numpy and Pillow. The backdrop is drawn here; no reference artwork is used.
Run from the repository root: python3 tools/build_effects_theme.py
"""
import base64, io, json
from pathlib import Path

import numpy as np
from PIL import Image

root = Path(__file__).resolve().parent.parent


def backdrop(width=720, height=480):
    """Soft aurora light on transparency, so the scheme's own dimming stays underneath."""
    y, x = np.mgrid[0:height, 0:width].astype(np.float64)
    x /= width - 1
    y /= height - 1
    colour = np.zeros((height, width, 3))
    weight = np.zeros((height, width))
    clear = np.ones((height, width))
    for hexcolour, cx, cy, rx, ry, alpha in [
        ("3b82f6", .30, .08, .34, .34, .80),  # blue
        ("a855f7", .66, .22, .30, .40, .82),  # violet
        ("ec4899", .48, .98, .36, .36, .76),  # pink
        ("4f46e5", .06, .72, .30, .44, .78),  # indigo
        ("2dd4bf", .94, .80, .28, .38, .66),  # teal
    ]:
        a = alpha * np.exp(-1.6 * (((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2))
        rgb = np.array([int(hexcolour[i:i + 2], 16) for i in (0, 2, 4)])
        colour += a[..., None] * rgb
        weight += a
        clear *= 1 - a
    rgba = np.dstack([colour / np.maximum(weight, 1e-9)[..., None], 255 * .84 * (1 - clear)])
    png = io.BytesIO()
    Image.fromarray(np.rint(rgba).astype(np.uint8), "RGBA").save(png, "PNG", optimize=True)
    return png.getvalue()


theme = json.loads((root / "aurora-inspired.json").read_text())
theme.update(schema=2, id="aurora-inspired-effects", name="Aurora Inspired Effects")
theme["shared"]["hooks"]["tab-style"] = "underline"
theme["dark"].update({
    "focus": "#a78bfa",
    "shadow-card": "0px 0px 14px #a855f780",
    "shadow-menu": "0px 0px 30px #818cf8c7",
    "shadow-popover": "0px 0px 28px #818cf8c7",
    "shadow-dialog": "0px 0px 48px #a855f7c7",
})
theme["light"].update({
    "focus": "#7c3aed",
    "shadow-card": "0px 0px 12px #7c3aed59",
    "shadow-menu": "0px 0px 28px #6366f199",
    "shadow-popover": "0px 0px 26px #6366f199",
    "shadow-dialog": "0px 0px 48px #7c3aeda6",
})
theme["effects"] = {
    "pulse": "gentle",
    "dark": {"glow": "bright", "tabAccent": ["#3b82f6", "#ec4899"]},
    "light": {"glow": "bright", "tabAccent": ["#2563eb", "#db2777"]},
}
theme["images"] = {"backdrop": "data:image/png;base64," + base64.b64encode(backdrop()).decode()}
(root / "aurora-inspired-effects.json").write_text(json.dumps(theme, indent=2) + "\n")
