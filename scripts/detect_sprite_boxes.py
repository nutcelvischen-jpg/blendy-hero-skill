"""Detect tight [x, y, width, height] sprite boxes in a 2x2 transparent PNG sheet.

Designed for 2048x2048 Nano Banana 3 transparent RGBA cut-out sheets laid out
in a 2x2 grid:
  - Top-Left (Item 0): hero bottle / main product
  - Top-Right (Item 1): ingredient / piece 1
  - Bottom-Left (Item 2): ingredient / piece 2
  - Bottom-Right (Item 3): ingredient / piece 3

Usage:
    python scripts/detect_sprite_boxes.py sheet.png [--thresh 16]
"""

import argparse
import json
import os
import sys
from PIL import Image


def tight_alpha_box(im_rgba, qx0, qy0, qx1, qy1, thresh=16):
    crop = im_rgba.crop((qx0, qy0, qx1, qy1))
    alpha = crop.getchannel("A")
    # Zero out faint noise below thresh so bounding box is razor-clean
    mask = alpha.point(lambda a: 255 if a >= thresh else 0)
    bb = mask.getbbox()
    if bb is None:
        return None
    return [qx0 + bb[0], qy0 + bb[1], bb[2] - bb[0], bb[3] - bb[1]]


def inspect_sheet(path, thresh=16):
    im = Image.open(path)
    if "A" not in im.mode:
        raise ValueError(f"{path} has no Alpha channel (mode={im.mode}). Ensure native RGBA PNG.")
    rgba = im.convert("RGBA")
    w, h = rgba.size
    mx, my = w // 2, h // 2
    quads = [
        ("Item 0 (Top-Left / Bottle)", 0, 0, mx, my),
        ("Item 1 (Top-Right)", mx, 0, w, my),
        ("Item 2 (Bottom-Left)", 0, my, mx, h),
        ("Item 3 (Bottom-Right)", mx, my, w, h),
    ]
    items = []
    for name, qx0, qy0, qx1, qy1 in quads:
        box = tight_alpha_box(rgba, qx0, qy0, qx1, qy1, thresh=thresh)
        items.append({"name": name, "box": box})
    return {"file": os.path.basename(path), "size": [w, h], "items": items}


def main():
    parser = argparse.ArgumentParser(description="Measure [x, y, w, h] boxes inside a 2x2 transparent sprite sheet.")
    parser.add_argument("sheets", nargs="+", help="Path(s) to transparent 2x2 RGBA PNG sheet(s)")
    parser.add_argument("--thresh", type=int, default=16, help="Alpha threshold 1..255 (default: 16)")
    args = parser.parse_args()

    out = []
    for p in args.sheets:
        if not os.path.isfile(p):
            print(f"ERROR: Not found: {p}", file=sys.stderr)
            sys.exit(1)
        res = inspect_sheet(p, thresh=args.thresh)
        res["js_items_array"] = [it["box"] for it in res["items"]]
        out.append(res)

    print(json.dumps(out, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
