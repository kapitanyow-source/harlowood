# HARLOWOOD — Appendix C: The Genetics System

*Companion to the Design Bible §§2, 5.5, 8, 9 and Appendix B. Version 0.1 — current direction, expandable. This is the authoring and build contract for everything heritable: faces, stats, health, and the family signatures that make a dynasty legible on sight.*

---

## C0. What genetics is for

Genetics is the dynasty layer made visible. Every other system tells you a family persists; this one *shows* you — the heir walks into frame and the player recognises the jaw before they read the name.

Four design goals, in priority order:

1. **Resemblance you can see.** An heir must read as the child of both parents at a glance, across a child–prime–elder lifetime.
2. **Nature as a dealt hand, not a verdict.** Genetics sets Looks, Health, and risk — the *opening position*. Talent and Reputation are always earned (Bible §2). Privilege is opportunity, never innate superiority.
3. **Emergence over authorship.** Family signatures, skipped-generation throwbacks, and "where did she get that nose?" moments all fall out of the data model. Nothing is scripted.
4. **A story machine.** Every birth is a reveal, every resemblance is press material, every inherited fragility is a plotline the Writing Agent can pick up.

**Register note.** This is *folk genetics* — a legible, dramatic simplification in the spirit of "she has her mother's eyes," not a biology model. No gene names, no scientific claims, no real-world heredity assertions. The game's model is honest about being a game.

---

## C1. The genome

A character's genome is pure data, fixed at conception, carried for life. It has three parts:

```json
{
  "face":  { "jaw": {"e":"jaw.03","c":"jaw.01"}, "eyeShape": {"e":"eyeshape.02","c":"eyeshape.02"},
             "brows": {"e":"brow.04","c":"brow.01"}, "nose": {"e":"nose.01","c":"nose.04"},
             "mouth": {"e":"mouth.02","c":"mouth.02"}, "hairStyleFamily": {"e":"hairfam.wavy","c":"hairfam.straight"},
             "hairColour": {"e":"hairc.02","c":"hairc.06"}, "eyeColour": {"e":"eyec.01","c":"eyec.07"},
             "skin": 0.42 },
  "vitals": { "looksRoll": 71, "healthRoll": 83 },
  "risks":  [ { "id":"risk.heart_fragility", "source":"inherited", "dormant":true } ]
}
```

### The diploid slot — the core mechanic

**This is an upgrade from the mockup's 50/50 blend, and it matters.** Each face slot carries **two part IDs: one expressed (`e`), one carried (`c`)**. Only the expressed ID renders. The carried ID is invisible — until it surfaces in a grandchild.

At conception, the child draws **one allele from each parent, at random from that parent's pair**. Dominance weights (C2) decide which of the child's two becomes expressed.

Why this is worth the extra field: it is the machine that produces *skipped generations*. Grandmother's red hair hides behind two generations of dark-haired Harlowes, then reappears in the fourth — and no writer authored that. A flat 50/50 blend of expressed parts can only ever interpolate between what's on screen; the diploid model gives every family a hidden hand, which is exactly the kind of emergent depth the rest of the game is built on. Implementation cost: one extra ID per slot and a weighted coin.

### What is and isn't heritable

| Heritable (genome) | Earned / chosen (not genome) |
|---|---|
| Face part IDs (jaw, eye shape, brows, nose, mouth, eye colour, hair colour, hair-*texture family*) | Specific hairstyle (styling is a choice; the *texture family* it draws from is inherited) |
| Skin tone (continuous value) | Talent (all lanes), Reputation |
| Looks & Health birth rolls | Wellbeing (starts fresh; *patterns* echo via dynasty events, Bible §5.6) |
| Health risk flags | Wealth, connections, recognisability (estate inheritance, §8 — different machine) |
| Sex, twin roll | Cosmetic surgery results (mask the phenotype; **never** enter the genome — see C6) |

---

## C2. Conception — the roll

One deterministic function, one seed:

`conceive(parentA, parentB, seed) → childGenome`

Runs in the pure engine (Bible §12); the same seed always yields the same child, so undo and replay stay honest.

**Per face slot:**
1. Draw one allele from each parent (uniform from that parent's `{e,c}` pair).
2. **Mutation check (~10%):** replace one drawn allele with a random valid part for that slot. This is the "nobody knows where she got that nose" event, and the pressure valve that stops long dynasties converging on one face.
3. **Expression:** the allele with the higher dominance weight becomes `e`; ties break random. Weights are *tendencies, not laws* — a soft roll, so no outcome is ever impossible, only unlikely.

**Dominance weights (tuning defaults):**

| Slot | Tendency |
|---|---|
| Eye colour | dark > hazel/green > light (brown expresses over blue ~70/30) |
| Hair colour | dark > mid-brown > blonde > red (red is the classic carrier story — low weight, high drama when it lands) |
| Hair texture family | coily > curly > wavy > straight (soft weights) |
| Structural slots (jaw, nose, brows, eye shape, mouth) | near-flat weights — parent features trade freely |

**Skin tone is continuous, never an allele.** Child tone = midpoint of parents ± small variance. Two reasons: blended tones are how real families look and how the art system already works (tone is a tint parameter, so any part composes with any tone); and a flip-flop allele model here would be both ugly and wrong. **Hard rule: no tone is ever mechanically advantaged. The Looks stat is never derived from, correlated with, or modified by skin tone.**

**Sex:** 50/50 roll. **Twins:** ~2.5% (identical twins share one genome — a rare, delicious rivals-in-the-family setup); triplets vanishingly rare.

---

## C3. Vitals — Looks and Health at birth

Both roll from the parents with **wide variance and a pull toward the middle**:

`childStat = clamp( mean(parentA, parentB) × 0.75 + populationMean × 0.25 + N(0, 12) )`

The regression term and fat variance are deliberate, and they're a design guardrail as much as a tuning choice:

- **Every generation is a fresh hand.** Two 95-Looks parents *probably* have a striking child — but not certainly. Two plain parents can produce the most beautiful heir the House has seen (a gift of a storyline).
- **Anti-eugenics by construction.** Partner choice gives soft influence, never control. There is no reliable "breed the perfect heir" strategy, no UI that scores partners by genetic value, and romance systems never surface stat-optimisation framing. You court people, not gene pools. The math makes designer-baby play unrewarding; the presentation refuses to acknowledge it as a concept.
- **The nepo thesis holds** (Bible §2): what famous parents reliably pass on is *opportunity* — wealth, doors, the surname. The genome stays humble.

Looks and Health rolls are then nudged by risk flags (below) and wired to the same conception seed as the face — the Bible's rule that the family look and the family fragility travel together (§5.5).

---

## C4. Health heredity — risk flags

A risk flag is a *possibility*, never a sentence:

```json
{ "id": "risk.heart_fragility", "source": "inherited", "dormant": true }
```

- **Inheritance:** each parent flag passes to the child with ~40% probability. A passed flag is usually **dormant** — a carrier state. Dormant flags can pass silently down generations before ever activating (the engine may only reveal a carried flag through a late-life event or never at all).
- **Activation:** the engine rolls activation odds each life stage, modified by lifestyle. **Healthy living manages the odds; it never cures** (§5.5). Proactive management is real agency; bad luck still exists.
- **Acquired risk:** lifestyle-driven flags (`source:"acquired"`) accrue during play — and here's the design tooth: **conception snapshots the parent as they are at that moment.** The heir you have at your healthiest and the heir you have deep in the vice spiral inherit from different versions of you. The choice of *when* in your arc to have children quietly becomes one of the game's weightiest decisions, and nobody has to say so out loud.
- **Content split:** a small set of *real conditions* handled seriously, accurately, and rarely (§5.5, §13 rules apply in full), plus fictional-flavoured *fragilities* ("the Harlowe heart") for lighter recurring texture. Real conditions are never hereditary punchlines and never carry moral framing — no "bad blood" language, ever.

---

## C5. Expression over a lifetime

One genome, three render ages (already in the creator): **child** (rounded, features compressed, texture softened), **prime** (full expression), **elder** (silvered hair via tint, wrinkle layer, features settled). Aging changes *rendering parameters*, never the genome.

This is where resemblance pays off across the dynasty screen: the retired founder's elder render beside the heir's child render, same jaw ID doing the work in both. The Nature Reveal childhood beat (Bible §3) is simply the UI moment where the genome's dealt hand is dramatised — the strikingly pretty baby, the sturdy kid, the first glimpse of the family signature.

---

## C6. House signatures — genetics meets fame

When the **same expressed part ID persists for 3 consecutive generations**, it becomes a **House signature**:

```json
{ "houseId": "house.harlowe", "slot": "jaw", "part": "jaw.03", "generations": 4, "signature": true }
```

Effects are small but real: a modest recognisability head-start for heirs who carry it (the world *sees* the lineage), press lines for the Writing Agent ("that unmistakable Harlowe jaw"), and a dynasty-screen flourish. Losing the signature — the first heir in four generations without the jaw — is itself a story beat, not a penalty.

**Cosmetic surgery interacts here honestly:** surgery changes the rendered face (a phenotype mask over the genome) but **never** the genome. The star who reshapes the family nose still passes the original on. The tabloids finding out that the heir was born with the nose the parent famously erased? Premium drama, fully emergent.

---

## C7. Kinship guard

World Memory persists families and rival dynasties across generations, so the partner pool must carry a **kinship exclusion**: no romance options within 2 degrees of shared lineage (shared parent or grandparent). Rival dynasties intermarrying with yours after a generation of feuding is encouraged — it's a Montague–Capulet machine. The guard just keeps it clean. Every character therefore carries `lineage: { parentIds, houseIds, generation }` (the rival schema in B5 already does).

---

## C8. Schemas & contracts (build targets)

**`conceive(parentA, parentB, seed)`** — pure, deterministic, engine-owned. Consumes two genomes + conception-time state snapshots (for acquired-risk transfer); returns a child genome. The mockup's `heirFrom` is its v0; porting = adding the carried allele, dominance weights, and risk transfer.

**Genome** — as C1. Slot count and part rosters live in content data (Bible §9 targets: 5 per structural slot, expanding), so adding parts is a data edit, never an engine edit.

**Risk flag** — as C4, plus engine-owned activation tables (a tuning artifact, like the step→points table in B7).

**Signature tracker** — House-level, recomputed at each succession; feeds the fame engine (recognisability modifier) and the Writing Agent (press lines).

**Renderer contract** — unchanged from the creator: `renderFace(genomeView, {age})` consumes *expressed* IDs only. The carried layer never renders; it only ever matters at conception.

---

## C9. Tuning defaults (one table, retune freely)

| Knob | Default | Note |
|---|---|---|
| Mutation rate | 10% per slot | The anti-convergence valve |
| Brown-over-light eye expression | ~70/30 | Soft dominance |
| Red hair expression weight | lowest tier | The carrier storyline |
| Skin variance | ±6% of range | Around parental midpoint |
| Stat regression blend | 75% parents / 25% population mean | Anti-eugenics guardrail |
| Stat variance | σ ≈ 12 (0–100 scale) | Fat tails on purpose |
| Risk flag pass-down | ~40% | Usually dormant on arrival |
| Twin roll | ~2.5% | Identical twins share a genome |
| Signature threshold | 3 consecutive generations | Loss is a beat, not a penalty |

---

## C10. Safety & ethics lines (absolute, inherits §13)

- **No eugenics framing.** No partner scoring by heredity, no "improve the bloodline" language anywhere in UI or content, no reliable optimisation strategy in the math.
- **Skin tone neutrality is a hard invariant.** Never stat-linked, never valued, never commented on by fans, press, or events as better or worse.
- **Conditions carry no moral weight.** Inherited fragility is circumstance, never fault or "bad blood." Real conditions: rare, serious, accurate, managed with agency (§5.5).
- **Folk-genetics disclaimer stands.** No real gene names or scientific heredity claims; the model is openly a dramatic simplification.
- **Kinship guard always on** (C7).
- Child characters remain governed by every §13 child-safety rule; the genome system contains nothing about children beyond face rendering and vitals.

---

## C11. Open questions

- **Hair texture families vs. styles** — final taxonomy (families are heritable, styles are wardrobe); needs the production part roster.
- **Signature stacking** — can a House hold two signatures at once (jaw *and* eye colour)? Leaning yes, capped at two.
- **Grandparent draw** — pull alleles from grandparents directly on mutation instead of random parts? (Cheaper throwbacks, less novelty; currently no.)
- **Risk activation tables** — per-flag odds by life stage; lands with the Health system spec.
- **Same-sex couple heirs** — adoption and surrogacy paths and how the genome draws (e.g., one parent + donor pool); design with care, v1.1 target.

*A foundation to expand, not a cage.*
