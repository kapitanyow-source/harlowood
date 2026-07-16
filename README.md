# Harlowood *(working title)*

An iOS life-sim about becoming the most recognisable celebrity in the world, played across generations of a family. *"BitLife, but pointed entirely at fame — and beautiful."*

## Docs

- [`docs/design-bible.md`](docs/design-bible.md) — the game design bible (v0.2)
- [`docs/appendix-c-genetics.md`](docs/appendix-c-genetics.md) — the genetics system (heritable faces, diploid slots, risk flags)
- [`docs/art-direction-characters.md`](docs/art-direction-characters.md) — character art style contract (**polished cartoon vector**)

## Face asset kit (v0 · child age)

Original SVG part library for the genetic face system:

- `assets/faces/parts.json` — manifest: slots, part rosters, tint palettes, z-order
- `assets/faces/parts/<slot>/<partId>.svg` — one part per file, all authored on a shared 1000×1000 stage (compositing = layer stacking); identity colours (skin/hair/eyes/lips) are CSS-variable tints, never baked in

### Preview

```
python3 -m http.server 8000
# open http://localhost:8000/tools/face-preview.html
```

The preview harness swaps parts, tints skin/hair/eyes, and includes a working **diploid `conceive()` demo** (draw one allele per parent, ~10% mutation, skin = parental midpoint ± variance).

### Compose a static face (no browser)

```
python3 tools/compose-face.py --out samples/face.svg \
  --jaw jaw.03 --eyes eyeshape.02 --hair hair.coily.01 \
  --skin "#9E4A38" --haircolor "#3B2135" --iris "#4A2E1D"
```
