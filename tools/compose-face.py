#!/usr/bin/env python3
"""Compose a static face SVG from the part library (no browser needed).

Usage:
  python3 tools/compose-face.py --out samples/face1.svg \
      --jaw jaw.01 --eyes eyeshape.01 --brows brow.01 --nose nose.01 \
      --mouth mouth.01 --hair hair.wavy.01 \
      --skin "#F5B598" --haircolor "#6E3A56" --iris "#7A5CC4" --tee "#5B79B8"

Parts share one 1000x1000 stage, so composition = concatenation in z-order.
Tint variables are emitted as a <style> block on the root svg.
"""
import argparse, colorsys, json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent / "assets" / "faces"

def hex_to_hls(h):
    h = h.lstrip("#")
    r, g, b = (int(h[i:i+2], 16) / 255 for i in (0, 2, 4))
    return colorsys.rgb_to_hls(r, g, b)

def hls_to_hex(h, l, s):
    r, g, b = colorsys.hls_to_rgb(h, max(0, min(1, l)), max(0, min(1, s)))
    return "#%02X%02X%02X" % (round(r*255), round(g*255), round(b*255))

def shade(hexc, dl, ds=0.0):
    h, l, s = hex_to_hls(hexc)
    return hls_to_hex(h, l + dl, s + ds)

def mix(a, b, t):
    a, b = a.lstrip("#"), b.lstrip("#")
    return "#" + "".join("%02X" % round(int(a[i:i+2],16)*(1-t) + int(b[i:i+2],16)*t) for i in (0,2,4))

def tint_css(skin, hair, iris, tee):
    lip = mix(skin, "#C2402F", 0.55)
    v = {
        "skin": skin, "skin-light": shade(skin, .10, -.04), "skin-dark": shade(skin, -.13, .04),
        "skin-deep": shade(skin, -.24, .06), "blush": mix(shade(skin, -.08, .10), "#E5543F", 0.45),
        "hair": hair, "hair-light": shade(hair, .15, -.02), "hair-dark": shade(hair, -.13, .02),
        "brow": shade(hair, -.12, .02),
        "iris": iris, "iris-light": shade(iris, .16), "iris-dark": shade(iris, -.20, .04),
        "lip": lip, "lip-dark": shade(lip, -.14, .04), "lip-light": shade(lip, .12, -.02),
        "tee": tee, "tee-dark": shade(tee, -.14, .02),
    }
    return "svg{" + "".join(f"--{k}:{c};" for k, c in v.items()) + "}"

def inner(slot, part):
    text = (ROOT / "parts" / slot / f"{part}.svg").read_text()
    text = re.sub(r"^[\s\S]*?<svg[^>]*>", "", text)
    return re.sub(r"</svg>\s*$", "", text)

def main():
    manifest = json.loads((ROOT / "parts.json").read_text())
    p = argparse.ArgumentParser()
    p.add_argument("--out", required=True)
    for slot in manifest["zOrder"]:
        if slot in manifest["slots"]:
            p.add_argument(f"--{slot}", default=manifest["slots"][slot]["parts"][0])
    p.add_argument("--skin", default="#F5B598"); p.add_argument("--haircolor", default="#6E3A56")
    p.add_argument("--iris", default="#7A5CC4"); p.add_argument("--tee", default="#5B79B8")
    p.add_argument("--bg", default="#E9E9F2")
    a = p.parse_args()

    def slot_inner(s):
        if s == "hairBack":
            back = manifest["slots"]["hair"].get("back", {}).get(a.hair)
            return f'<g data-slot="hairBack">{inner("hair", back)}</g>' if back else ""
        return f'<g data-slot="{s}">{inner(s, getattr(a, s))}</g>'
    body = "".join(slot_inner(s) for s in manifest["zOrder"])
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
           f'viewBox="0 0 1000 1000"><style>{tint_css(a.skin, a.haircolor, a.iris, a.tee)}</style>'
           f'<rect width="1000" height="1000" fill="{a.bg}"/>{body}</svg>')
    out = pathlib.Path(a.out); out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(svg)
    print(f"wrote {out}")

if __name__ == "__main__":
    main()
