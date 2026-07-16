# HARLOWOOD — Game Design Bible

*Version 0.2 · Living document — current direction, expandable. Nothing here is sealed; it's a coherent foundation to build and grow from.*

> **v0.2 changelog:** Visual register decided — **polished cartoon vector** (see §11 and `art-direction-characters.md`). All "editorial / magazine / editorial-glamour" register language from v0.1 is retired. The *narrative* tone (aspirational, real stakes, honest about the cost of fame) is unchanged. Name remains to be decided.

---

## 0. What this is

Harlowood *(working title — rename pending)* is an aspirational iOS life-sim about becoming the most recognisable celebrity in the world, played across generations of a family. The one-line pitch: **"BitLife, but pointed entirely at fame — and beautiful."**

**North star.** What makes this its own game (not "BitLife with fame") is tone and the dynasty layer, not the mechanics it shares with the genre. Whenever a decision is in tension, lean harder into the glamour of the fame fantasy and the generational story than into generic life-sim systems. The game should read as a warm, polished cartoon world, feel aspirational, and have a genuine emotional core beneath the gloss.

**Register.** Aspirational fame-fantasy with real stakes, told through a friendly, saturated, premium cartoon lens. Fame feels good, the dream is achievable — but it has a cost, and the game is honest about that cost without ever being grim or preachy.

Built by a solo founder learning via Claude Code. Explain technical choices plainly; prefer buildable, data-driven design.

---

## 1. The core loop

Play unfolds season by season (a season ≈ a few months; four per year: Summer, Autumn, Winter, Spring).

Each season the player can take two kinds of action:

- **Staked moves** — two slots per season. The big, failable, public bets: an audition, a public romance debut, a business launch, cosmetic surgery, a career pivot. You get two per season, chosen across the tabs, and you always have more than two worthwhile options — so every season you leave something on the table. That scarcity is the strategy.
- **Instant actions** — unlimited, but with diminishing returns. Small self-improvement/upkeep: gym, a social post, a minor purchase. These resolve immediately for tap-feedback, but repeating one within a season stops paying off (you can't cram a year of gym into a weekend). Diminishing returns is the limiter — no energy bar, no timers.

The player then presses **➕ Live the Season**: staked moves resolve, random events fire (at least one becomes an interactive choice), everything ripples through the stats and fame, and time advances one season. Choices are blind — the options never preview their mechanical effects; you commit, then see what happens.

**Time controls (the three buttons):**

- **➕ Live the Season** — the core engine tick (the primary action, centre, largest).
- **↺ Undo — $0.99** — rewinds to the start of the last season so you can choose differently. One purchase unlocks free re-exploration of that season; it never previews the outcome you're abandoning (no oracle). Committed, not a save-scum.
- **▶▶ Skip — 1 year** — fast-forwards 4 seasons (one full year) on autopilot, resolving your current trajectory. Skip while hot = waste your momentum; skip while building = compound it. Committed like a played season.

**Resolution rule of thumb:** does the action have a meaningful chance of failure or a public consequence? If yes → staked (resolves on ➕). If no → instant. (Gym can't "fail," nobody's watching → instant. An audition can be lost, a romance can blow up → staked.)

---

## 2. Stats & fame

### The four stats (0–100, colour-coded)

Displayed as bars, coloured by value: red (low, <34), ochre/amber (mid, 34–66), green (high, 67+).

- **Looks** — appearance. Gates modelling/red-carpet/dating; target of cosmetic surgery; heritable.
- **Talent** — craft ability. Lane-specific (acting talent ≠ singing talent). Earned; rebuilds on a career pivot.
- **Reputation** — current public standing (beloved ↔ notorious). Dynamic; scandals hit here.
- **Health** — the body. Aging, disease, hereditary risk.

**Inherited vs earned (key rule):** Looks and Health are inherited at birth (blended from both parents + variance, wired to the genetic face). Talent and Reputation start near-zero and are earned every generation. Privilege is modelled as opportunity, not innate superiority — a nepo baby is born with advantages that help them *build* Talent, not with more Talent.

### Wellbeing

A visible companion meter to Health — the person underneath the star. Health is the body; Wellbeing is the mind. (See §5.6.)

### The fame readouts

- **Fame Index** — the headline composite number. Roughly: Recognisability, shaped by Reputation, amplified by Momentum.
- **Tier** — Unknown → Rising → A-List → Global Icon → Legend. Reflects absolute fame size.
- **World Rank** — №12 → №1. Reflects standing against the living NPC field (§7). Moves independently of tier — you can be a stable A-lister whose rank drops because new stars arrived. №1 is the win condition.
- **Recognisability** — % of the world that knows you. Fills across 5–6 world regions (home region first, then breaking internationally one territory at a time). Different moves crack different regions.

### Momentum & decay

- **Momentum** — a fast-decaying "hot right now" multiplier. Spikes on a hit, decays over a few seasons. While high, everything amplifies — the skill is reading your heat and stacking big moves in the window.
- **Decay** — gentle. A season or two of rest is fine; only long silence visibly fades your Recognisability. Keeps "stay relevant" as real pressure and lets a retired parent's fame ebb so heirs must build their own. (Legends may later decay slower as a perk.)

### Reach vs Fans

- **Reach** ≈ Recognisability: who knows you (broad, shallow).
- **Fans**: the subset who care (narrow, deep, valuable). Reach converts to Fans at a rate set by Reputation — beloved stars turn watchers into devotees; the notorious get watched but not loved. (Full fan system: §5.1.)

---

## 3. The life arc

Birth → Childhood → Threshold/Break-in → The Climb → Career flexibility → The Fall → Rivals → Succession, above which sits the Dynasty meta-layer.

### Birth

A life starts either as generation 1 (origin from the lottery or paid picker, §9) or an heir (origin computed from parents — nepo-baby bundle + genetic mix). At birth: sex, country (US-anchored, display-only), family circumstances (from origin), and starting face (player-picked in gen 1; auto-mixed from parents for heirs). Looks and Health roll from genetics; Talent and Reputation start near-zero.

### Childhood (compressed)

Four formative beats, not 18 played years:

1. **The Nature Reveal** — your genetic hand surfaces (a strikingly pretty baby; a healthy, sturdy kid).
2. **The Spark** — a first hint of where Talent might grow, if nurtured.
3. **The Formative Event** — one origin-flavoured moment that sets Reputation's starting direction and shapes the family.
4. **The Threshold** — a schooling/opportunity choice that spends the family's resources and sets up your road into fame.

Control shifts: guardian chooses in early childhood (for an heir, you as the retired parent) → the teen gets a say (a negotiation: comply or rebel — a pushed kid may resent the spotlight, a hungry kid may chase it harder) → full control passes to the character at the threshold (~16). Child fame is possible but framed as something done *to* the child by a guardian, with real costs, never glamorised.

### Threshold / break-in

The game switches on and you're a nobody (or a nobody with a famous surname). The break-in is the hardest, slowest phase — the climb is the fantasy. Early small wins come fast (dopamine before frustration), then a hard wall to genuine fame, where the first real failure states live. Each origin hands you a different door (§9).

Career lane is a soft drift, not a menu pick: you drift into a lane based on how you broke in (a viral song → musician; a monologue → actor), nudged by your genetic hand. Once famous, you can pivot (§5.2).

### The climb, the fall, rivals, succession

See §2 (climb: regions/momentum/decay), §6 (fall), §7 (rivals), §8 (succession/dynasty).

---

## 4. Systems

### 5.1 Fan-base

Two layers: **Reach** (who knows you) and **Fans** (who care). Three dimensions:

- **Size** — the raw count (economic base; raw defence force).
- **Loyalty** — devotion. The goodwill cushion: high loyalty absorbs scandal hits, rallies the comeback, buys everything; low loyalty scatters at trouble.
- **Volatility** — reactivity. Set by how you built the base: hype/virality → big, volatile, low-loyalty (brittle); slow craft → smaller, stable, loyal (durable).

Five fan flavours (a dominant + a secondary, emerging from how you got famous). Each wants something and punishes a different betrayal:

- **Serious** (artist/craft) — wants bold, respected work; recoils at sellouts/lowbrow. Slow to win, very loyal.
- **Thirst** (looks/allure) — wants you gorgeous and visible; fickle, high-volatility, fades with age or if you stop serving it.
- **Wholesome** (family/relatable) — wants the clean image; huge and loyal, but cannot survive an image-breaking scandal.
- **Chaotic** (mess/icon) — wants drama and boldness; forgives scandals, but going quiet is the betrayal.
- **Underdog** (striver/authenticity) — wants the realness and come-up; loyal, but turns if you seem to "forget where you came from."

Because each flavour punishes a different betrayal, there's rarely a universally safe move — a deal that thrills the Thirst crowd enrages the Serious crowd. Success diversifies your base, which makes it harder to satisfy — fame becomes its own trap.

Fans are visible — a live follower count and fan reactions in the season feed matching your flavour (celebrating wins, worrying during scandals, defending you). Prime writing-agent content.

Fans can turn — overexposure or betrayal curdles adoration into backlash; a scorned loyal base is more dangerous than strangers.

**Dynasty tie — afterglow, not transfer:** fans don't inherit, but predisposition does. A beloved parent → the public starts warm toward the heir (better Reach→Fan conversion, the nepo head-start); a scorned base → a public predisposed to distrust the kid.

### 5.2 Career lanes

Six lanes, deliberately unequal across four axes (ease-in / money / prestige / longevity), each with a natural fan flavour:

| Lane | Ease-in | Money | Prestige | Longevity | Fans |
|---|---|---|---|---|---|
| Actor | Hard | Lumpy-big | Highest | Long | Serious |
| Musician | Medium (needs a hit) | Best (passive royalties) | High | Medium-long | Chaotic/Thirst |
| Athlete | Talent-gated | Great | Real (titles) | Brutally short | Wholesome/Underdog |
| Influencer | Easiest | Good (fan-scaled) | Near-zero | Short | Thirst/Chaotic |
| Model | Looks-gated | Medium | Iconic-niche | Shortest | Thirst |
| TV/Reality | Cast (personality) | Medium | Lowest | Short-med | Chaotic/Wholesome |

The intended arc: easy lanes are on-ramps, hard lanes are destinations. Break in via an easy lane (fast fame), then convert that fame into a prestige lane before the easy one expires — the influencer who becomes a respected actor. This is a strong current, not a rail (making Influencer a forever-home is possible, just hard = a flex).

**Fame is portable, Talent is not.** On a pivot, Recognisability/Reputation/Fans carry (with fan-flavour friction — your acting fans may not follow you into music), but you start each new craft's Talent from scratch. Diversifying = a bigger, more resilient star, but spread thin.

**Hard expiry timers on Athlete and Model** — a career window that closes with age/injury, forcing a pivot-or-fade crisis (a genuine mid-life stakes beat). The timer should feel like urgency, clearly telegraphed — not a surprise punishment.

### 5.3 Money economy

Income behaves in three shapes (not just differing amounts):

- **Lumpy** (Actor, Athlete) — big paydays, dry spells; must bank it.
- **Passive** (Musician) — royalties keep paying; the security lane.
- **Fan-scaled** (Influencer, Model, Reality) — earnings = Fans × Reputation; steady while hot, gone when fans leave.

Three income sources: **craft** (the lane work), **endorsements** (fans → cash, the bridge), **ventures** (businesses/investments that make wealth beget wealth — the key to lasting money).

Spending drains continuously: **lifestyle burn** (ongoing, and it ratchets up with fame and doesn't come back down), **status buys** (property up to Empyrean Hills, luxury, surgery), **image management** (PR as scandal armour), **ventures** (investing toward passive income).

The **bankruptcy trap** emerges from the lifestyle ratchet: inflated burn + volatile income means when fame fades, the burn keeps going → the mansion gets sold. The celebrity-bankruptcy cautionary tale, emergent.

Presentation: background Wealth number + an optional finances screen (income streams, burn, net worth, empire). Glamour for the casual, strategy for the engaged.

Going broke = a spiral with exits, not game-over: sell assets, take humbling lower-status gigs (the has-been doing embarrassing ads), claw back. Clawing out of broke is its own comeback.

**Inheritance:** unburned wealth + income-generating ventures are the core dynasty inheritance. The peak-fame choice — live large now vs build a fortune for the dynasty — is a real values decision. Discipline compounds the family's wealth across generations.

### 5.4 Awards & accolades

Prestige is a second success axis, separate from Fame, and can diverge — producing four archetypes (famous-and-respected / famous-not-respected / respected-not-famous / neither). Money and fans cannot buy prestige; only Talent + acclaimed work earns it (the one summit the villain/influencer shortcut can't reach).

**Commercial vs prestige** is a real fork in the Career tab: blockbuster = fame + money; small demanding work = acclaim + Talent, often less money and reach. Usually can't have both in one project.

Per-lane prestige ladders (film awards, music awards/chart records, championships, iconic campaigns). Influencer/Reality have almost none — the engine driving those players to pivot toward respect.

Winning is mostly-earned but **rival-contested** — zero-sum against the field, so snubs happen (losing to your nemesis, then finally winning = a great arc). **Awards season** is an annual tentpole set-piece (nominations → campaign → ceremony → win/lose Moment): a natural magnet for rival tension, fan reactions, a fashion Moment, and scandal risk.

Trophies are permanent legacy (define an obituary, pass to the dynasty as substance). Disgrace freezes future prestige access (no noms, industry distance) until redemption — but never strips what you won.

### 5.5 Health, disease & aging

**Aging = a slow, telegraphed decline.** Health curves down with age, pressuring Looks and body-dependent lanes; you see it coming, and meet it gracefully (pivot to a lane that ages well) or fight it (surgery vs the curve, with the overdone-it backfire). Gives a decades-long life its shape.

**Disease & heredity (a core system):**

- **Inherited** — birth flags blended from both parents (may or may not activate).
- **Acquired** — lifestyle-driven; can pass new risk to your kids.
- Healthy living manages the odds (lowers activation/worsening) — it does not magic-cure. Honest, non-misinformation.
- The same inheritance roll carries look and fragility together (the "Harlowe jaw" and the "Harlowe heart"). Twins/triplets are a rare roll.
- Real conditions handled seriously and accurately, kept rare — never flippant, never a punchline, never separated from care.
- **Agency + events:** proactive management meaningfully shifts odds; events still roll (the health-nut can still draw a bad hand — tragic and true).

Death comes from aging, disease, or the occasional absurd/silly accident (kept away from graphic horror). Triggers succession → moves the character into World Memory.

### 5.6 Wellbeing — the human cost

A visible meter paired with Health — the person under the star. This system is the game's soul, and its greatest responsibility.

**What erodes it:** overwork (grinding both slots season after season), relentless scrutiny, isolation/loneliness of fame, lost privacy, rival comparison, the fan-expectation trap, scandal stress, family strain.

**The coping fork (the heart of it):**

- **Healthy coping** — rest, therapy, boundaries, real relationships, stepping out of the spotlight — genuinely restores Wellbeing but costs fame momentum (the trade-off is sharp: your wellbeing vs your career).
- **Unhealthy coping / vices** — parties, substances, overwork-as-avoidance — offer fast, cheap relief that escalates (health risk, scandal risk, a deeper hole). Vices are a trap that feels like a solution — never an optimal strategy, always abstracted, never instructional.

**Breakdown** is the mental-health analog of the career-killer — a dramatic low (hiatus, public unravelling, withdrawal) — but a turning point, not an end. The recovery arc returns you healthier and often more beloved. Getting help is framed as strength.

Lean into the meaning: the game notices who you became. Reaching Legend hollowed-out is a different ending than staying whole — different obituary, different pattern inherited. Tone stays aspirational, not preachy: wellbeing beats are moments (the quiet room after the triumph, the friend who notices), never lectures. Recovery is always shown as possible and worth it.

**Dynasty note (hopeful):** pressures pass down, but the cycle can be broken — a parent who learned to protect themselves shields their heir; one who didn't passes the pattern on.

**Hard lines (see also §11/§13):** no self-harm/suicide (ever, in any form, including as a cause of death); no disordered-eating mechanics (Looks pressure never becomes "starve for stats"); vices abstracted, never optimal, never detailed; recovery always possible.

---

## 6. The fall

A scandal is a Reputation attack with a continuous magnitude — sometimes something you did, sometimes done to you (a rival leak, a partner's past, a paparazzi catch), sometimes bad luck. The labels **Blip / Scandal / Career Killer** are zones on the scale, not rigid buckets:

- **Blip** — stings, self-heals.
- **Scandal** — needs active management (PR spend, apology, laying low); lingers if ignored.
- **Career Killer** — can cap your Reputation ceiling or freeze your career.

Almost everything is recoverable via the **comeback arc**: lay low → stage a vulnerable return → rebuild slowly; a successful comeback can leave you more beloved than before.

A rare, separate **"unforgivable" flag** sits on a tiny set of scandals that genuinely end a character for good (independent of magnitude — it's about the nature of the offence). This triggers succession.

**Notoriety / villain path:** a scandal can spike Recognisability while tanking Reputation ("famous for the wrong reasons"). Courting infamy is a viable playstyle — but brittle: it locks you out of beloved rewards (redemption bump, wholesome deals) and leaves no goodwill cushion, so you're always one bad season from the void. Love is durable; infamy is brittle.

Content stays fame-appropriate drama (hypocrisy, feuds, betrayals, messy relationships, professional disasters) — never trivialising genuinely serious real-world harms.

---

## 7. Rivals

A light-simulation field of NPC celebrities holds the leaderboard — each a simple data record with stats and a trajectory the engine ticks each season, so they book roles, drop hits, have scandals, age, and climb on their own. The board shifts whether or not you act.

They interfere four ways:

1. **Competition** — head-to-head for a role/award/campaign (zero-sum; makes your staked slots sting).
2. **Feuds** — a rival takes a shot; you choose to ignore (dignified, slow), clap back (viral, risky), or escalate (public war — both more famous, more exposed).
3. **Scandal vectors** — a rival leaks on you or drags you into their mess (feeds §6).
4. **Alliances** — collaborate for mutual lift; betrayal is premium drama.

**Emergent personal nemesis:** the game promotes whichever rival you clash with most into a named nemesis with extra story weight — different every playthrough.

**Cross-generational:** rivals persist in World Memory exactly like heirs, so rival dynasties feud with yours across generations (the nemesis who stole your breakout role has a grandchild competing with your kid).

---

## 8. Dynasty & inheritance

**Nepo-baby inheritance:** heirs inherit wealth, connections, and a chunk of the family's recognisability, but earn their own fame. The surname itself is a recognisability asset — an heir starts partly known because the world remembers the parent (doors open faster; expectations are higher).

**Dynasty meta-layer** (accessed via the header crown): a House score that only grows across generations, legacy goals no single lifetime can reach (three generations of Global Icons; the most famous family in history). This is the endgame and the reason to continue as an heir. Accolades and wealth pass down as substance.

The **retired parent is a live NPC** — they shaped your first fifteen years (guardian phase), and after retirement they can help or meddle in the heir's life. Fame, wealth, and wellbeing patterns all echo forward.

**World Memory** — a persistent store of retired/dead characters and rivals: a living family tree and rival network the next run interacts with, and the source of the "late founder name-dropped in fictional news" feature.

**Succession** triggers on retirement (including retiring from a career-ending scandal — reframed as bowing out, never "giving up on life") or the rare true ending (unforgivable scandal / certain deaths). At the succession screen you distribute the estate across your children:

- **Concentrate** on your favourite heir → they start dangerously strong, but snubbed siblings resent it and can resurface as rivals.
- **Spread** it across several children → no single heir is as powerful, but you seed a dynasty network (multiple semi-famous relatives → higher House score).

An heir's face is a genetic mix of both parents (see §9), so family resemblance is visible.

---

## 9. Origins & character creation

Origins are **fixed scenarios you pick, never stat sliders** — the deliberate opposite of BitLife's God Mode. The premium unlock lets you choose which starting situation you're dealt; you never touch a raw number. Every origin's advantage is a stronger opening position you still play out (old-money can roll the lowest Looks, but its wealth buys surgery, coaches, the best rooms). You buy levers, not stats. Each origin has its own break-in storyline.

**Free tier (lottery):**

- **Low income** — barely any wealth/connections; carries an underdog modifier (the public roots for a rags-to-riches climb). The most narratively rewarding free start.
- **Middle income** — modest wealth, enough for a little early training; comfortable, unremarkable.

**Premium tier** — a single $9.99 unlock opens the whole roster (see §10):

- **High income** — real starting wealth, polish, soft connections; friction: silver-spoon skepticism.
- **Nepo baby (C-list)** — child of an influencer / former model: modest wealth, real connections, residual recognisability; friction: "nepo baby" resentment events.
- **Old-money dynasty** — large wealth, elite social connections, zero fame; friction: family looks down on show business.
- **Former child star** — residual recognisability + connections, washed-up reputation to climb out of; the built-in comeback arc.
- **Pageant kid** — high Looks + stage-hardened poise; pushy stage-parent events.
- **Immigrant striver** — nothing handed over, but the strongest beloved-underdog modifier; the discovery/Cinderella break-in.

Origins and inheritance share one machine: `createStartingCharacter(bundle)`. Gen-1 bundles come from the lottery/picker; heir bundles are computed from the parent's final state. The paid "C-list nepo baby" origin is literally a canned version of what the game produces organically.

**Character-creation flow:** sex → origin → country (US-anchored; display-only for now: a flag + birthplace line) → face.

**Face = genetic feature presets, stored as part-IDs** (never a baked image), so an heir's face = a weighted mix of both parents' IDs:

- Hair (15), eye colour (10), eye shape (5), nose shape (5), mouth shape (5), eyebrow shape (5), jaw/chin shape (5), skin tone. Presets differ by sex.
- The same genetic roll ties to Looks/Health and carries hereditary features (the family-signature chin becomes a recognisability asset). Gen-1 players pick their face; heirs' faces are auto-mixed (the dynasty resemblance made visible).

**Sourcing note (updated v0.2):** face art must be built as separable, anchor-aligned layers, each a numbered ID (a data-driven paradigm) or the genetics can't composite. The target register is the **polished cartoon vector** style defined in `art-direction-characters.md` — modular avatar-kit construction (neutral base head + swappable feature sheets) is exactly the production model, and off-the-shelf modular 2D kits in this register are stylistically on-target as references. Production assets are still bespoke (or licensed with care): check licences on any purchased kit (commercial use; no redistribution of raw assets; whether "restyle/derive" is permitted), and every part must meet the layer/anchor/ID contract regardless of source.

---

## 10. Monetisation

- Single **$9.99 unlock** opens the entire premium origin roster forever. One decision, no nickel-and-diming.
- **$0.99 season undo** — one purchase per season-rewind, free re-exploration within it, never previews outcomes (no oracle). Reframes every season as a committed decision.
- **Ongoing content updates** as the revenue engine: new origin packs, a "Legacy Pass" of seasonal content, cosmetic packs.

**Non-predatory principles (non-negotiable):**

- The game is fully winnable and enjoyable without paying.
- No engagement-nag / energy-timer / "come back in 3 hours" mechanics (they'd cheapen the premium feel).
- The undo never shows the outcome you're avoiding; repeat undos of the same season may be capped/cooled to prevent spirals.
- No ads.
- Apple uses fixed regional price tiers — set the tier once; it auto-localises (USD → set AUD, etc.).

---

## 11. Visual identity

**Name:** to be decided *(founder is moving off "Harlowood"; treat it as a working title everywhere it appears)*.

**Register (decided, v0.2): polished cartoon vector.** Warm, friendly, saturated, glossy — rounded shape language, big expressive eyes, soft airbrushed-gradient shading, lineless vector construction. The full character style contract (proportions, palette, shading rules, part anatomy) lives in **`art-direction-characters.md`**; UI and world art should harmonise with it. Explicitly **not** an editorial/magazine/fashion-photography aesthetic — the fame fantasy is told through charm and colour, not gloss-mag minimalism. Aspiration comes from the *content* (mansions, premieres, crowds, trophies) rendered in this warm cartoon register.

**Home screen structure (locked):**
Header (logo · Dynasty crown · settings hamburger) → identity + fame strip (name, Wealth, Fame Index, tier, world rank, Recognisability) → large season-log feed (season heading + plain event lines, no cards; the big open "stage") → compact 4-stat strip → time controls (↺ · ➕ (big) · ▶▶) → bottom tabs (Career · Love · Assets · Lifestyle). (Wellbeing meter to be sited alongside Health; the four stat tabs are the rooms you visit between ticks.)

Events are a plain grouped log (heading + lines, gold dot = win, terracotta dot = drama), and interactive choices surface as a bottom-sheet modal with no effect preview.

---

## 12. Tech & architecture

- **Frontend:** React Native / Expo (reuses React familiarity; ships iOS + Android; Claude-Code-friendly).
- **Storage:** local-first (on-device save + a World Memory store of past dynasties and rivals). Backend deferred until cloud saves / global leaderboards are wanted (then Supabase/Firebase).
- **Systems-first core:** a pure, deterministic Fame Engine — `applyTurn(state, action) → { newState, outcomes }` — no UI, no I/O, seeded RNG (testable, replayable). It owns the tick, the fame formula, stat growth/decay, event resolution.
- **Content as data:** careers, events, actions, scandals, origins, fan flavours — all declarative JSON validated against a schema (the same data-driven pattern as an overrides file). The engine reads content; content never reaches into the engine. Adding a career/scandal = a data edit.
- **Scenario-writing agent** authors content against that schema (see the separate Writing Agent Instructions).
- **Face pipeline:** part-IDs composited at runtime; genetics = mixing parent ID sets.
- **Build strategy:** systems-first, with an early ugly debug/play harness to step the engine season-by-season before UI exists.

*Still to specify (technical appendix, next): the exact fame formula (how Recognisability + Reputation + Momentum produce the Fame Index and tiers) and the JSON schemas for a staked action, an instant action, an event, a scandal, and a rival.*

---

## 13. Legal & safety (non-negotiable)

**Fictional world:**

- No real celebrity names or likenesses. Datable/interactive characters are fictional expies. (Even BitLife switches to fictional soundalikes the moment a celebrity becomes datable — the legal line is interactivity/endorsement.)
- No "Hollywood" as brand — use the fictional geography (Empyrean Hills, Sunrise Boulevard, the Havenwood Gala, Empire Weekly, fictional luxury houses, fictional awards).
- Real platform names (TikTok, YouTube, etc.) may be referenced by name (nominative use) but never with their logos/branding (trademark + App Store review risk).

**Child safety:**

- No content that sexualises, exploits, or endangers minors, in any form.
- Child fame is framed as something done *to* the child by a guardian, with real costs (lost childhood, family strain), never glamorised.

**Wellbeing & sensitive content:**

- No self-harm or suicide — not as content, mechanic, or cause of death. Struggle is shown via burnout/breakdown/isolation/recovery only.
- No disordered-eating mechanics — body/Looks pressure never becomes "starve for stats"; body/health stays non-specific and non-triggering.
- Vices abstracted, never instructional, never optimal, always with escalating cost; recovery always possible.
- Real diseases handled seriously, accurately, rarely; never flippant; kept clearly separate from the silly-accident death lane.
- Scandals stay fame-appropriate drama; never trivialise genuinely serious real-world harms.

**Jurisdiction / trademark:**

- Founder based in Perth, Australia. Trademark clearance for the final name (IP Australia; relevant classes) is required before brand spend — this applies to whatever name replaces "Harlowood" too. Flag AU-specific and App-Store-specific considerations when relevant. (In AU there's no statutory personality right, but passing off + Australian Consumer Law protect against false endorsement — another reason the world stays fully fictional.)

---

## 14. Open questions / to refine

- **Name** — "Harlowood" is being retired; shortlist + AU trademark screen needed. The name ideally still doubles as the fictional geography brand *and* a plausible dynasty surname (the "family-signature jaw" naming trick).
- **Fame formula** — exact composition of the Fame Index; tier thresholds; region-unlock rules.
- **Schemas** — the JSON contracts for actions/events/scandals/rivals/origins (the writing agent's target).
- **Tuning** — staked-slot count (currently 2), momentum triggers/decay rates, break-in wall length, diminishing-returns curves, decay rate.
- **Fame-scaling perks** — extra slot / slower decay for top tiers (as unlocks, ceiling'd to avoid snowball).
- **Comeback arc** — the specific step sequence.
- **Content rosters** — full origin storylines, scandal library, event pool, lane-specific content (the writing agent's ongoing job).

*Everything here is a foundation to expand, not a cage. Keep this document living.*
