# Character Art Direction — Harlowood *(working title)*

*Version 0.1 · The style contract for all character/face assets. Companion to Design Bible §9/§11 and Appendix C. Derived from the founder's reference set (13 sheets: modular "face construction" kits + assembled busts, child age, multiple ancestries).*

---

## 1. Register (decided)

**Polished cartoon vector.** Warm, friendly, saturated, glossy — a premium avatar-kit look. Explicitly **not** editorial/magazine/fashion-photography. The fame fantasy is carried by *content* (premieres, mansions, crowds) rendered in this charming register.

One-line style test: *would this face look at home as the hero of a top-grossing casual life-sim, and would a 9-year-old and a 39-year-old both call it "nice"?*

---

## 2. Style rules (from the reference set)

**Construction**
- **Lineless vector.** Shapes separate by value shift, not outlines. Thin line accents allowed only as hair texture squiggles (curl wisps, braid part-lines).
- **Soft airbrush-gradient shading**, 2–3 value steps per part; strong top-down light; blush on cheeks/nose/ears; shadow under jaw onto neck; subtle chin shade.
- **Framing:** head-and-shoulders bust, straight-on, centred; simple crew-neck top in a flat muted colour; soft lavender-grey background (`#E9E9F2`-ish) or transparent.

**Proportions (child age — the reference age)**
- Oversized cranium; features sit in the lower half of the face.
- Eyes are huge (~¼ face width each), glossy: big iris with radial gradient (bright core → dark rim), one large specular top-left + one small secondary low-right, lavender-shaded sclera top, thick dark lash line, soft lid-crease band.
- Small button/soft noses with a tip highlight and tiny white dot; expressive full brows; mouth small relative to eyes; large round ears; narrow neck.

**Diversity is structural, not painted on (hard rule)**
- The reference set shows clearly distinct feature geometry across ancestries — nose width/bridge, lip fullness, eye shape (incl. monolid), brow weight, hairlines, hair textures (straight/wavy/curly/coily/locs/cornrows).
- These are **independent part variants in the roster, available to every skin tone** — never bundled into "ethnic presets," never gated by tone. The genetics engine (C2) recombines them freely; mixed-heritage faces are first-class outcomes, not edge cases.
- Skin tone is a **continuous tint parameter** (C2), never an allele, never stat-linked (C10). The reference kits confirm the pipeline: identical geometry recoloured wholesale reads perfectly.

**Palette**
- Skin: warm ramp, peach → deep mahogany (the refs stylise deep skin toward rich red-mahogany — keep that warmth; never grey/ashy).
- Hair: rich jewel-toned naturals — espresso, plum-black, burgundy, auburn, copper, gold-blonde (+ dye colours as wardrobe, e.g. blue).
- Eyes: brown/dark tiers most common, hazel/green mid, blue/violet light (matches C2 dominance tiers).
- Clothing: muted denim blue, purple, green, red — always quieter than the face.

**Age rendering (C5)**
- **Child** (reference age): as above.
- **Prime**: same part IDs, longer face, eyes proportionally smaller (still oversized vs. realism), defined jaw, fuller hair silhouettes. Same gloss, same warmth — *not* a style shift toward realism.
- **Elder**: prime geometry + silver/ash hair tint + a wrinkle/settle overlay layer + slightly lowered feature anchors. Never a different art style.

---

## 3. Production contract (the part pipeline)

- **One shared coordinate space:** every part is authored in place on a **1000×1000 "face stage"** — compositing is pure layer stacking, no per-part offsets. Anchor alignment is guaranteed by the shared canvas.
- **Z-order:** `torso → head/jaw → eyes → brows → nose → mouth → hair (front) → headdress/wardrobe`.
- **Format:** SVG, lineless vector, gradients allowed. **All gradient/clip IDs must be namespaced per part file** (e.g. `jaw01-shade`) so parts can be inlined together.
- **Tint channels via CSS variables** — geometry never bakes in identity colour:
  - `--skin`, `--skin-light`, `--skin-dark`, `--skin-deep`, `--blush` (derived from one base tone)
  - `--hair`, `--hair-light`, `--hair-dark` (brows use `--hair-dark`)
  - `--iris`, `--iris-light`, `--iris-dark`
  - `--lip*` (derived from skin), `--tee` (wardrobe)
  - This makes colour genetics free: geometry count × colour palette with zero extra assets.
- **Naming:** `assets/faces/parts/<slot>/<partId>.svg`; manifest at `assets/faces/parts.json` (slot → parts, tint channel, genome-slot mapping). Adding a part = drop file + manifest entry (data edit, never engine edit — C8).
- **Genome mapping (C1):** `jaw.*` = head/jaw shapes · `eyeshape.*` · `brow.*` · `nose.*` · `mouth.*` · `hairfam.*` (heritable texture family; styles inside a family are wardrobe) · `hairc.*`/`eyec.*`/skin = tint indices/value.
- Roster target (Bible §9): 5+ per structural slot per sex per age; hair 15+ styles across 6 texture families.

## 4. Licensing / originality

The reference sheets are third-party stock kits: **style inspiration only.** All production assets are original vector work — no tracing, no derived paths, no redistribution of the references. (They stay out of the repo.)
