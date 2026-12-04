---
title: Chaos Sea Rework
status: idea
date: 2026-11-09
tags: [lotmcraft/spec, lotmcraft/world, lotmcraft/sefirot, lotmcraft/chaos-sea]
---
# Chaos Sea Rework

Design doc, 2026-11-09. Status: proposal. Nothing below is implemented unless §2 says it exists today.

This is the Chaos Sea on its own, pulled out of [[sefirot]] (§4–§8, §13–§16) and checked against the code on
`claude/chaos-sea-rework-design` (HEAD `fbe670cee`). Where the two disagree about the code, this doc is right (§12).
Canon source: [[Chaos Sea]], [[Sefirot]], [[Primordial God Almighty]].

Labels: **[C]** canon, **[A]** adaptation of a canon idea, **[O]** original LOTMCraft content.

## 1. The idea

The Chaos Sea is the Sefirah of the God Almighty group: Visionary, Sun, Tyrant, White Tower and Hanged Man
(in the mod: Spectator, Bard, Sailor, Reader, Secrets Supplicant). It owns **possibility**.

| Canon says [C] | Minecraft already has | So in LOTMCraft |
|---|---|---|
| It lies deep underground, almost filling the world's core. | Bedrock, and "what is under it?" | **The Sea is under the bedrock, beneath the whole world.** [A] |
| Those who could not wipe out its pollution sealed and guarded it. | Unbreakable bedrock. | **Bedrock is the seal.** [O] |
| Oil is the Sea corroding the underground. | Deepslate above bedrock. | **Crude** seeps up through the deepslate. [A] |
| The only Sefirah mixing real and illusory, with a real-world entrance. | Dimensions; blocks that drop nothing. | Real **Wounds** in the bedrock; inside, most things are illusory. [A] |
| A sea of every colour and possibility. | Oceans and the void. | A shifting sea with islands that are what the world above could have been. [A] |
| The first Blasphemy Slate was born there, unfinished. | Mobs and items. | The Sea births **Unfinished** things. [A] |

Rules of every Sefirah that the Sea keeps: only one holder at a time; it cannot be destroyed, only torn; knowing it
links you to it and the link corrupts; borrowing always costs corruption; left without a holder, it wakes on its own.

## 2. What exists today

The Sea is a sealed cavern in the **Overworld**, under a far mountain peak, reached through a research facility. It
copies the novel's Chernobyl scene and there is nothing to do once you have seen it.

- **Where**: `ChaosSea.locate` picks a jagged, frozen or stony peak 55k–195k blocks from spawn at server start and
  saves it in `SefirahData` ("lotm_sefirot").
- **Finding it**: `/sefirah location|teleport`; the Water-Stained Research Page (`ChaosSeaPaper`, a rare warden
  drop); a rare Listener whisper that leaks four digits.
- **Getting in**: a stairwell, a corridor with iron doors, a dock. Hand-laid per chunk by `ChaosSeaTerrain`
  through two mixins.
- **Inside**: water with crystals under reinforced deepslate; whispers on the way down; corruption in all five
  pathways (sanity for non-Beyonders), eased by Mental Strength; no breaking, placing, explosions, Terraform
  abilities or natural spawns.
- **Spared**: `ChaosSea.SPARED`, a `Hook` that Secrets Supplicant registers for a Hanged Man doing the rite at the
  sea middle.
- **Visuals**: oil sheen and fake sky shaders (`ChaosSeaSheen`, `ChaosSky`, `chaos_sea.fsh`, `chaos_sky.fsh`),
  water colour and fog mixins, five whisper sounds.

| Piece | Fate |
|---|---|
| Corruption tick (`ChaosSea.livingTick`), `SPARED` hook, `godAlmightyPathways()` | **Keep**, re-keyed from "inside the zone" to "inside the dimension", scaled by depth |
| Block-protection gate, Terraform gate, spawn veto | **Keep the pattern**, re-keyed to the dimension and narrowed by the Law (§7) |
| Oil sheen shader, whisper sounds | **Keep**, re-keyed to the dimension. The sheen shows only on currents and block edges, and already has a whirlpool, for the Maelstrom |
| Sky shader (`ChaosSky`), water colour and fog mixins | **Retire.** The roof is real bedrock and deepslate, and crude brings its own colour and fog |
| `SefirahData`, `/sefirah` | **Keep and extend** (Wound positions, Will, holder) |
| Research Page, Listener whisper | **Keep**, pointing at the nearest Wound |
| `ChaosSeaTerrain`, `ChaosSeaGenerationMixin`, `ChaosSeaLightStepMixin` | **Retire.** A chunk generator replaces them |
| `ChaosSeaZoneS2C`, `ClientChaosSeaData` | **Retire.** The client knows its dimension |
| `locate` and the peak facility | **Retire.** Old worlds keep what already generated as a ruin, with no corruption or protection |

## 3. The Seat: the dimension `lotm:chaos_sea`

Laid out **1:1** under the Overworld: wherever you stand, the Sea is under your feet at the same (x, z). From top
to bottom:

1. **The Underside**: the bottom of the world seen from below, a rough mix of bedrock and deepslate, with crude
   dripping off it. No crystals, no custom sky. It is the roof, and it cannot be broken.
2. **The Possibilities**: drifting islands of illusory land resting on the sea. Each is shaped from the Overworld
   terrain directly above it, then twisted into another biome or height, or turned upside down.
3. **The Surface**: a shoreless black sea, heaving with slow swells, with colour sliding over it.
4. **The Deep**: you swim down through the black, and corruption rises fast.
5. **The Cradle**: the sea floor, where the Sea makes things and never finishes them.

**The look** is a mix of two things the mod already has:

- From the **Ocean of Shadows** (the Dark Angel's Darkness Authority, `DarknessSeaRenderer`): the sea itself is
  black and moving. Swells run across it, with a faint sheen where they face the light. Under the surface there is
  black fog a few blocks out and no sky.
- From **today's Chaos Sea** (`ChaosSeaSheen`): the oil sheen of shifting colour, but **only where the Sea is
  disturbed**: along the currents, and where the crude meets blocks (island shores, rocks, the falls under a
  Wound). The crystals stay on the sea bed.

So open sea is plain heaving black. Colour marks the currents and the edges of things, which also makes a current
easy to spot from a distance. Above is the underside of the world, not a sky: the old `ChaosSky` shader is retired.

Notes:

- The generator reads the Overworld generator's base height at (x, z). It never loads or copies real chunks.
- No day, no weather, no natural spawns except the Unfinished.
- Shadow-world and Spirit World separation apply as everywhere.

## 4. Gate: the Wounds

Canon has one real entrance. The mod has several **Wounds** [O], so that every part of a large world has one
within reach.

- **Where**: Wounds are scattered through the world. If the world has a world border, they all generate inside it.
- At the bottom of the deepslate is a crater of corroded bedrock around a hole into the Underside.
- The land around it looks wrong: crude-stained deepslate, dead sculk, silent caves.
- You find one by following crude: seeps grow denser toward a Wound, and at high Attunement the whispers come from
  the nearest one. The Research Page and the Listener whisper leak the nearest Wound's coordinates.

**Entering**: falling in drops you into the Sea at the same (x, z), into **a current that carries you toward the
Maelstrom**.

- Every Wound has its own current, running from under the Wound to the Heart.
- The current is the road. You do not have to find the Heart; the Sea takes you there.
- You can swim out of the current to reach the Possibilities, the Deep, or a way home. Left alone, it delivers you
  to the Maelstrom's rim.

**Leaving**: climb back up through any Wound. That means getting out of the current and making your own way back.

Two costly side routes in:

- **Breach rite** [O]: a God Almighty Sequence 4+ ritual at a crude seep opens a temporary hole that heals
  afterwards. The Will rises, and the ritualist takes heavy corruption.
- **The Sea catches its own** [O]: a Beyonder with very high Attunement who falls into the Overworld void lands in
  the Sea instead of dying.

Leaving any other way:

- **Losing control** inside spits you up through the bedrock at your (x, z), and your illusory loot is lost.
- **Dying** inside respawns you as usual, and your illusory loot is lost.

## 5. Heart: the Maelstrom at (0, 0)

At the Sea's (0, 0), under the world's origin, a vast whirlpool turns down through the Deep to the Cradle.

- The **Throne** is at the bottom, in the Cradle: an island of real stone in the middle of everything unfinished.
- The **Rite of Claiming** is performed riding the Maelstrom down. Its pull is the trial.
- **Hanged Man's apotheosis** happens here, at the deepest point of the Sea (today it is the cavern's middle).
- Everyone knows where the Heart is (under spawn), and every current ends at it. Getting there is easy. Surviving
  the ride is not: corruption builds the whole way, and the Maelstrom pulls down whoever arrives.
- Getting home is the hard part. There is no current back.

## 6. Seeps: crude

- **Crude** is a bucketable fluid found in pockets in the deepslate, denser toward a Wound.
- It looks like **black water you cannot see through**: it flows like water, but nothing shows beneath the surface,
  and inside it you see only black a block or two out.
- The Sea itself is the same stuff. A bucket of the Sea is a bucket of crude.
- It is long-burning furnace fuel and a ritual ingredient for the five pathways.
- Bucketing or burning it raises Attunement a little, so players who fuel their bases with it slowly become Touched.
- A crude seep is where you borrow the Sea's Boon (§9), swear on the Sea, and where the Will acts (§10).

## 7. Law: real and illusory

- **Most blocks in the Sea are illusory**: you can stand on them and break them, but they drop nothing.
- **Loot found in the Sea is illusory.** At a Wound, on your way out, you choose: pay corruption to make it real, or watch it
  dissolve into crude.
- **Real things**: the Wounds, the Throne island, crude, and whatever the Cradle makes.
- **Blocks players place are real**, but the Sea slowly corrodes them into crude.
- Terraform abilities stay forbidden, and the Underside, the Wounds and the Throne island cannot be changed.

## 8. What there is to do

- **The Possibilities**: wander the what-ifs of the land above. This is where illusory loot is.
- **The Five Tides**: five depth bands in the Deep, one for each God Almighty pathway. Enduring your own tide gives
  a large acting gain and a large dose of corruption.
- **The Unfinished**, born in the Cradle:
  - **Mobs** caught halfway: a faceless creeper, a villager still forming, a golem with no core.
  - **Unfinished Formulas**: potion formulas for the five pathways with ingredients missing.
- **The Sun's apotheosis**: stand in a Wound and **burn the Sea back** [A: canon's Sun god walked out of it].
  Success lowers the Will and narrows that Wound. It replaces today's lava-in-the-Nether stand-in.
- **The ride**: a Wound's current to the Maelstrom, to claim or contest the Sea (§11), and the trip back out.

## 9. How a player relates to the Sea

One ladder. Numbers belong in settings.

1. **Unknowing.**
2. **Touched** [C → O]: a per-player **Attunement** to the Sea.
   - Raised by crude, by being in the Sea, by handling its things, by reading about it and by borrowing.
   - It unlocks the next rungs and eases claiming.
   - It lets the Sea reach you: dreams, whispers that point at the nearest Wound, bargains.
   - Others of the group can divine you through it, under the usual Sequence and Concealment rules.
   - It leaks corruption while the Will is Awake.
   - It is shed by time and by purification.
3. **Borrower** [C/A]: borrow the Boon **Possibility** at a crude seep, paid in corruption.
   - Possibility: for a time, one bad outcome is decided again in your favour (a failed dodge, a failed ritual
     step).
   - Any pathway may borrow. The five group pathways pay less and get more.
4. **Steward** [C → A]: a Sequence 2 or 1 of the group with high Attunement binds a crude seep as their shrine.
   - They borrow cheaply there and can let others borrow.
   - They feel whoever uses it.
   - They steer Will events toward other people's seeps.
   - Once the Sea has a holder, Stewards bind only with the holder's consent.
5. **Holder**: the one player who has claimed the Heart (§11).

**Oaths** [C → A]: anyone can swear on the Sea at a crude seep. Breaking the oath is punished at the strength of
the Will, or by the holder if there is one.

**Price** [C]: everything above is paid in corruption from the five pathways, eased by Mental Strength.
Non-Beyonders pay in sanity.

## 10. The Will

A holderless Sefirah slowly wakes [C].

- **Dormant**: crude stays small.
- **Stirring**: crude rises into ordinary caves, Attuned players dream of the Sea, and the Wounds widen.
- **Awake** — **The Sea Rises**: one region's caves flood with crude, and the Unfinished climb out.

Raised by time, by borrowing, by the Breach rite, and by deaths among the five pathways. Lowered by having a
holder, by sealing rituals at seeps, by purification, and by the Sun's apotheosis.

## 11. Holding the Chaos Sea

### 11.1 Claiming

- **Who**: any Beyonder of the five pathways, at any Sequence. It is harder the lower your Sequence.
- **How**: ride the Maelstrom down and complete the Rite of Claiming: a clock, the Sea pushing back, and a real
  chance to lose control.
- **Contesting**: a claimant who completes the rite while a holder exists contests it. The holder feels it begin,
  wherever they are. If they do not come and stop it, the claimant takes the Sea. A holder with high Control makes
  the rite much longer.
- **Accommodation**: a Sequence 0 holder completes the Rite of Accommodation at the Throne and becomes the Sea's
  Great Old One. This cannot be contested, only torn.

### 11.2 Control

Control grows with the holder's Sequence, and inside a band, with time held and Attunement. Each tier keeps
everything below it.

| Tier | Sequence | General holder powers | What the Sea adds |
|---|---|---|---|
| **Foothold** | 9–7 | **Sanctuary**: the Sea's corruption and Law spare you. **The Vault**: a store at the Throne where items slowly take on the Sea's aura and can become Sealed Artifacts. **Shroud**: divination of you comes back blurred. **Watch**: you feel anyone who enters the Sea. | Your loot is never illusory, and the Sea never corrodes what you place. Divination of you returns a *possible* answer, not the true one. |
| **Hold** | 6–5 | **Return**: enter the Sea with a short ritual from anywhere, and leave to where you entered. **Listen**: prayers at crude seeps reach you. **Mark**: give a token; when its bearer prays, you hear and can pull them in. **Seep rights**: Stewards need your consent. **Boons from afar** to Marked people. | **Through the crude**: enter and leave through any crude seep. **What-if sight**: look at the Possibility island under any place you have stood, and see roughly what is built above it. |
| **Dominion** | 4–3 | **Enter by thought.** **Projection**: carry the Law into the world as a temporary zone around you. **Servants.** **Exchange** items with Marked people by ritual. Inside the Sea you fight a Sequence above your own. | **Made real**: draw an illusory island structure or item copy up into the world for a short time; it fades back to crude. **The Unfinished serve you.** **Five-pathway insight**: Unfinished Formulas you find have one more ingredient filled in. |
| **Throne** | 2–1 | **Barrier**: at the Throne, nothing below Sequence 0 can harm you. **Reshape** the Sea freely. **Borrow** the five pathways' abilities below your Sequence. **Open the Gate**: a temporary Wound anywhere. **Call the Will**: start The Sea Rises where you choose. | **Reroll**: once in a while, force an outcome in front of you to be decided again (an enemy's dodge, a ritual's failure, a loss-of-control check). **Raise the Sea**: flood a region's caves with crude; everything inside is harder to see, find and divine. |
| **Great Old One** | 0, accommodated | **The Sea is you**: its Will is your will. **All authority** of the five pathways. **Oath-keeper.** Cannot be contested. | **Possibility is yours**: rerolls become routine. **The Sea shields** [C: Adam shielding the Protected Zones]: raise the Sea under a region so nothing from outside can strike into it for a time. It births what you want. |

### 11.3 The price of holding

- **The Heart calls.** Stay away from the Maelstrom too long and Control slips one step at a time. It comes back
  when you return.
- **Reverse corruption.** A holder below Great Old One slowly takes corruption from the Sea, more at higher tiers.
  Time at the Throne lowers it.
- **Tearing** [C]: a holder killed by a Sequence 0 of the group is torn. The killer takes half and both halves
  regrow. Two half-holders at reduced Control exist until one claims the other's half at the Heart.

## 12. How it maps onto the code

Corrections to [[sefirot]] §15, from reading the code:

- Corruption goes through `Corruption.add(entity, pathway, amount)` in `beyonder/`. There is no
  `Afflictions.addCorruption`.
- `util/Contract` is only the item-based `NotaryContract`. There is no general contract system, so oaths on the Sea
  are new work, not reuse.
- "Attunement" is already the Honorific system's word (`AttunementStateS2C`). The Sea's value needs its own code
  name, such as `sefirah_attunement`.
- A `Zone` must end (ticks or an owner). The Maelstrom is permanent, so it is not a Zone.
- There is no acting "push" API. The Five Tides use `ActingClass`'s `environment` gain.
- The mod has no Java worldgen `Feature` or structure type, only structure JSON.

| Feature | Home |
|---|---|
| Dimension and type | `DimensionInit` (key, type, stem) and `data/lotm/dimension/`, like `doll_space` |
| Generator | a `ChaosSeaChunkGenerator` with a `CODEC`, registered in `ChunkGeneratorInit`; it asks the Overworld generator for base height |
| Entering and leaving | `Movement.teleportEntityThroughDimensions` (through `TeleportLocks`, respects `Gate.TELEPORT`) |
| The Wounds | positions picked once per world (inside the world border when one is set) and saved as a list in `SefirahData`; the crater is laid when its chunk generates |
| Crude pockets | placed features in worldgen JSON |
| Crude | a fluid copied from `DarknessFluid` in `FluidInit` (already black), opaque, with its bucket and block; black fog inside it as `DarknessSeaRenderer` does under the Ocean of Shadows |
| The Sea's look | the `DarknessSeaRenderer` surface (black sheet, swells, faint sheen, black fog underneath), keyed to the dimension; the `ChaosSeaSheen` colour masked to the currents and to where crude touches blocks; `ChaosSky` and its shader deleted |
| The currents | each is the straight line from under a Wound to (0, 0); anyone in the Sea near a line is pushed along it, the way the Ocean of Shadows' swell carries movement. Worked out from the saved Wound list, on both sides |
| Corruption by depth, the Tides, the Maelstrom's pull | the existing `ChaosSea.livingTick` from `TickEvents`, checking dimension, y and distance to (0, 0). No scans |
| Illusory blocks | drops are cancelled in the dimension unless the position is in the chunk's saved "real" set, which player placement fills and corrosion empties |
| Illusory loot | a data component on the stack; cleared at a Wound for corruption, otherwise the stack turns to crude on leaving |
| Protection | the `ChaosSea.isProtected` + `LevelMixin.refusesChange` pattern, narrowed to the Underside, Wound and Throne island; the Terraform gate as today |
| The Unfinished | mobs extending `LOTMob`, spawned by the Cradle on a slow timer and by The Sea Rises |
| Unfinished Formulas | a variant of `UnlockRecipeItem` |
| Attunement | a typed `Setting` in `data/CoreSettings` |
| Will, holder, Control, Stewards, Wound | `SefirahData`, extended, keyed by Sefirah so the River can join later |
| Boon, the holder's grip | traits (`Traits.grant`) |
| Rites (claiming, accommodation, Breach, Sun, Hanged Man) | `ApotheosisRite`; `HangedManApotheosis.mayBegin`/`heldBySea` move to the Cradle, `SunApotheosis` moves to a Wound |
| Holder powers | abilities on the cast framework, granted while held and removed when the Sea is lost |
| Projection, Raise the Sea, the Sea shields | timed `Zone`s, types registered from a bootstrap |
| Listen, Mark | `HonorificPrayers` |
| Who is spared | the `SPARED` hook, with the holder added |

Rules that still apply: core stays pathway-free (the five pathways join from their `<P>Rules.bootstrap`); no
per-tick scans; cleanup on death and logout.

## 13. Build order

Each step leaves the Sea playable.

1. **The Seat.** Dimension, generator (Underside, Surface, Deep, Cradle floor), sheen and sky re-keyed, corruption
   by depth, protection, `SPARED`. Retire the peak facility, its mixins and its packet. `/sefirah teleport` goes to
   the dimension.
2. **The Wounds and crude.** The fluid, pockets in the deepslate, the Wounds with entry and exit, the currents to
   the Maelstrom, loss-of-control ejection. The Research Page and Listener whisper point at the nearest Wound.
3. **The Law.** Illusory blocks, illusory loot and the choice at a Wound, corrosion of placed blocks.
4. **Content.** The Possibilities, the Five Tides, the Unfinished mobs and Formulas.
5. **Attunement and the Boon.** The ladder up to Borrower, whispers toward the nearest Wound.
6. **The Heart.** The Maelstrom, the Throne island, the Rite of Claiming and contesting, Foothold and Hold, the
   price of holding.
7. **The Will and the rites.** Dormant, Stirring, The Sea Rises; the Sun's and Hanged Man's apotheosis; the Breach
   rite; "the Sea catches its own".
8. **The rest of holding.** Stewards, oaths, Dominion, Throne, Accommodation, tearing.

## 14. Left for later

These need another Sefirah and are in [[sefirot]] §13:

- Deaths in the Sea writing a Death Imprint in the River.
- Convergence between holders.
- The City of Calamity's Dragon and its chaos head.
- The shared nine-way `SefirahSeat` framework. The Sea is built as itself, with its data keyed by Sefirah.

## 15. Open questions

- How many Wounds, and how far apart? With no world border, is it a fixed number within some distance of spawn, or
  one per region forever?
- How fast is the current? A Wound 10,000 blocks out needs a ride measured in minutes, not hours.
- If a world border is added or shrunk later, do Wounds outside it close?
- In old worlds, should one Wound open under the existing peak facility, so the ruin still leads somewhere?
- Should claiming be open to every Sequence, or start at Sequence 7 or 5?
- How long may a holder stay away before the Heart's call costs Control?
- Should crude be a strong fuel, or mostly a ritual ingredient?
- Should illusory blocks be breakable at all, or only walkable?
- What do oaths on the Sea use, given there is no general contract system: extend `NotaryContract`, or wait for the
  River's Styx oaths and build it once?
- The player-facing word for the Sea's Attunement, since Honorific already uses it.
