---
title: Cosmos and Astral World - Plan
status: idea
date: 2026-10-14
branch: factions
tags: [lotmcraft/suggestion, lotmcraft/dimensions, lotmcraft/astral-world, lotmcraft/cosmos]
---
# Cosmos and Astral World: Plan

A plan for adding the **Astral World** and the **Cosmos** to LOTMCraft, on top of the Spirit World that already exists. This is a design note, not a spec. Nothing here is implemented yet. Numbers are deliberately left out; they get set during implementation and stay out of player-facing text.

Labels: **[C]** canon, **[A]** canon idea adapted to Minecraft, **[O]** original LOTMCraft content.

Canon sources: [[Astral World]], [[Astral Barrier]], [[Cosmos]], [[Spirit World]], [[Outer Deities]], [[Divine Kingdoms]], [[High-Dimensional Overseer]], [[Supernova Dominator]], [[Celestial Research Association]], [[Beacon of the Cosmos]], [[Endless Cosmos]].

> [!important] Design principle: build the world, don't recreate the novel
> The novel tells us *how* these realms work: the Astral World is concepts, not space; the Cosmos corrupts whoever learns about it; the Barrier is one-way and failing; Outer Deities wait outside. It does **not** fix *what* is on a server. Players build their own Divine Kingdoms, found their own star cults, chart their own planets and decide whether the Barrier holds. Canon locations (the Gold Planet, the crude painted Sun, Lorbath) are landmarks and inspiration, never a script to replay.

---

## 1. What exists today

| System | Where | Notes |
|---|---|---|
| Spirit World dimension | `data/lotm/dimension/spirit_world.json`, `DimensionInit.SPIRIT_WORLD_LEVEL_KEY` | Mirror of the Overworld (`lotm:mirror_world` generator, `SpiritWorldChunkGenerator`), custom sky (`SpiritWorldRendererMixin`, `SpiritWorldOverlay`) |
| Spirit World travel | `SpiritWorldTraversalLayer`, `SpiritWorldTraversalC2S`, `TeleportLocks` | Keybind traversal with a cooldown tag |
| Spirit World contamination | `SpiritWorldContaminationData`, `SpiritWorldChunkMapper` | World-level saved state; spawns Spirit World creatures (`SpiritEater`) |
| Pocket dimensions | `exiled_dimension`, `concealed_space`, `doll_space`, `PocketDimensionBounds` | Proof we can register more generators and bounded spaces |
| Cross-dimension teleport | `BeyonderUtil.teleportEntityThroughDimensions` | Reuse for every new transition |
| World-scale events | `ApotheosisEventData`, `Sequence0Data`, `CrimsonMoonData`, `NewSunData` | Precedent for server-wide state; check these before inventing Barrier storage |
| Afflictions | `BeyonderUtil.addCorruption`, `SanityUtil.decreaseSanity` | All cosmic corruption and sanity loss must go through these (Sin-Bearing chokepoints) |

So the stack today is **Physical World → Spirit World**. This plan adds two layers above it.

---

## 2. The four layers

| Layer | What it is in canon | What it becomes in LOTMCraft |
|---|---|---|
| Physical World | Reality | Overworld (and vanilla dims) |
| Spirit World | Information, spirits, divination; overlaps reality everywhere [C] | Existing mirror dimension |
| **Astral World** | Abstract symbols and authorities; "space" is only the *concept* of space; reality reflects it [C] | **New dimension**: a black void of conceptual landmarks, Divine Kingdoms and Barrier cracks |
| **Cosmos** | The real universe beyond the planet; Outer Deities, alien civilisations, corruption [C] | **New dimension**: physical space with planetoids, reached only past the Barrier |

The **Astral Barrier** sits between Earth and the Cosmos. It is not a place; it is **server-wide state** that the other two layers react to.

---

## 3. The Astral World

### 3.1 What it looks like [A]
- A dark, endless "cosmos" that is not physical. No terrain, no hunger, no day cycle.
- **Painted celestial bodies**: from afar, a "sun" gives real light and heat. Up close it is a flat, childlike drawing on a black curtain, ringed with floating symbols. Built as a large billboard model + a halo of glyph particles, not as blocks. [C]
- **Uneven light**: light pools in a few bright, prism-like spots; everything else is dim. Matches canon and gives natural "hubs". [C]
- **Concept islands** [O]: small floating structures, each the higher version of one idea (a Door made of frames that open nowhere, a Scale, a Throne, a Tide, a Seed). Each is tied to a pathway symbol. They are the Astral World's "biomes".

### 3.2 Concepts outrank reality [C → A]
The core rule players learn: *what happens up here echoes down there.*
- Every concept island has a weak **reflection** in the Overworld (a symbol-themed structure or biome feature). Damaging or empowering the island affects its reflection, never the other way round.
- **Original idea [O]: Concept Echoes.** Destroying an Overworld reflection does nothing lasting, because the Astral original survives and it slowly "remembers itself" back. Rebuilding is only permanent if the Astral original is also changed. This makes high-Sequence groups the real architects of a server's landmarks.

### 3.3 Becoming conceptual [C → A]
Canon: a human taken there must become a conceptual existence.
- On entry the player takes **Conceptual Form**: physical attacks and armor matter less, spiritual and authority-based effects matter more. Hunger, breath and fall damage don't apply.
- Low-Sequence Beyonders and non-Beyonders lose sanity steadily while there (`SanityUtil.decreaseSanity`) and get pushed out at a threshold. Angels and above are stable.
- Items: inventory stays, but purely physical tools (pickaxes, food) are inert. Mystical items, Sealed Artifacts and characteristics keep working. Simple rule, easy to read.

### 3.4 Movement: by concept, not by distance [A]
- Walking/flying inside works normally near you, but long travel is **by concept**: pick a destination you *know* (a concept island you've visited, a Divine Kingdom whose name you've learned, a Barrier crack you've divined) and you arrive. Unknown places can't be targeted.
- Ties into divination: divining a concept unlocks it as a destination. Reuses the Spirit World "you need information" theme.

### 3.5 Who can enter [C → A]
| Route | Pathway (mod name → canon) | Why |
|---|---|---|
| Native access | Spectator → **Visionary** | Canon "mini-lord of the Astral World" |
| Native access | Reader → **White Tower** | "Astral World Mentor" / "Astral World Ladder" authorities |
| Wandering | Apprentice → **Door** | Astral World and Cosmos relate to wandering |
| Borrowed access | Bard → Sun, Sailor → Tyrant, Secrets Suppliant → Hanged Man | Pathways held by God Almighty; partial affinity (entry via ritual, shorter stay) |
| Ladder [O] | Anyone | A Reader can create a temporary **Astral Ladder** that lets allies follow them in |
| Ritual | Anyone at high Sequence | Ritual table rite, risky, short stay |

Gate entry by Sequence (mid-Sequence for natives, high for everyone else). Exact cut-offs: maintainer decision.

### 3.6 Divine Kingdoms [C → A, player-built]
Canon: orthodox gods moved their Divine Kingdoms into the Astral World to plug Barrier cracks.
- A **church faction** (see [[Faction Overhaul - Faction Types]]) whose patron is a high-Sequence player, or that has collected enough Faith, can **anchor a Divine Kingdom** in the Astral World: a bounded plot (reuse `PocketDimensionBounds` logic) the church builds and owns.
- Inside, the owner has home-field authority (stronger abilities, control over who enters). Followers who pray can be pulled in briefly.
- **Kingdoms plug cracks.** Anchoring a kingdom on top of a Barrier crack seals it and raises Barrier integrity. This gives churches a real job for the whole server, and a reason to fight over crack sites.
- A kingdom whose owner dies or whose church collapses decays and lets its crack reopen.
- No canon god's kingdom is pre-placed. Players can *name* their church after a canon god; the kingdom is still theirs.

### 3.7 Things that live there [O, lore-shaped]
- **Wandering Concepts**: drifting symbol-creatures, neutral until you carry an opposing concept (a Storm-themed being hostile to a Sea-holder, etc.). Drop "concept fragments" used in high-Sequence rituals and Sealed Artifact crafting.
- **Crack Seepers**: things squeezing through Barrier cracks; carry an Outer Deity's flavor (see §5). The main hostile threat.
- No Seven Lights or canon Spirit World angels here; those belong to the Spirit World.

---

## 4. The Astral Barrier (server state)

### 4.1 Integrity [A]
One saved value per server (new `AstralBarrierData`, modelled on the existing world-data classes). Players never see a number; they see signs.

**Lowers it:**
- Worship of Outer Deities (cult factions praying, Outer Deity rituals)
- Bringing Cosmos-born items or creatures back to Earth
- Opening Cosmos routes
- Certain Sequence 0 / apotheosis events (check `ApotheosisEventData`)

**Raises it:**
- Divine Kingdoms anchored on cracks
- Fool / Seer high-Sequence "grey fog over the cracks" ability [C, Lord of Mysteries trick adapted]
- Server-wide rituals by churches

### 4.2 Stages [A]
| Stage | What players notice |
|---|---|
| Whole | Nothing. Stars look normal. |
| Cracked | Cracks appear in the Astral World. Night sky shows faint colored planets. Whispers for players who study astronomy. |
| Failing | Crack Seepers reach the Overworld at night near crack reflections. Cosmos corruption spreads to items in rare cases. Outer Deity cults get stronger. |
| Breached | Server event, **config-gated and off by default**. Outer Deity influence walks in. An end-game scenario for servers that want an Apocalypse. |

### 4.3 One-way rule [C]
The Barrier blocks *incoming* off-world beings, powers and objects; Earth-born beings can leave. In game: players from Earth can always come home, but **anything they bring back** from the Cosmos is contaminated and lowers integrity. Cosmos mobs can't follow you through unless the Barrier is Failing.

---

## 5. The Cosmos

### 5.1 Access [C]
- **Door Beyonders of Sequence 3 and above** roam the Cosmos (canon). That is the main route.
- Others: only by being brought along by a Door Beyonder, or through a crack while the Barrier is Failing (dangerous, one-way until a Door user brings you home).
- No rockets, no portals any player can build. Space is a Beyonder-tier place.

### 5.2 What it looks like [A]
- Real space: void, stars, low gravity, cold. Distances matter here, unlike the Astral World.
- **Planetoids**: procedurally generated small worlds (rock, ice, crystal, dead cities, living flesh-planets). Each one is generated once per server and named by whoever first reaches it [O].
- **Distant Deity Planets** [C]: the Moon, Brown Star, Orange Star, Scarlet Planet, Gold Planet and Blue Planet are visible as huge distant bodies, never landable. Getting closer raises their "gaze" on you (§5.4).
- **Civilisation worlds** [A]: rare planetoids with a native civilisation, inspired by Lorbath (friendly, star-worshipping traders). Generated, not canon copies. Trade alien ingredients and ritual materials.

### 5.3 The Abraham Rules [C → gameplay]
The Abraham family's three rules for roaming the Cosmos become the Cosmos' core mechanics:
1. **Don't answer any call.** Players get chat-like whispers calling them by name, offering help or knowledge. Responding (typing a reply, walking toward the call marker) draws an Outer Deity's gaze and corruption. Ignoring them is always safe. A trap that teaches itself.
2. **Don't approach unknown buildings or creatures.** Unmarked structures and creatures are tempting loot sources and real risk. Divining them first (Spirit World info) tells you whether they're safe.
3. **Endure the loneliness.** A **Loneliness** pressure builds while you're alone and far from Earth, slowly costing sanity. Being near an ally, carrying a token from home, or Door "anchors" slows it. Encourages group expeditions without forcing them.

### 5.4 Gaze and knowledge [C]
Canon: knowing about the Cosmos draws Outer Deities' attention; only Angels and above resist.
- Each player has a hidden **Cosmic Gaze** value per Outer Deity it has caught the eye of. It rises from: answering calls, approaching Deity Planets, using cosmos-born items, reading cosmos lore books.
- High gaze → corruption via `BeyonderUtil.addCorruption`, mutations, whispers, and eventually an invitation to that deity's cult.
- Angel-level Beyonders take far less gaze. Mythical Creature Form cuts it off while active [C].
- **Knowledge is dangerous** [O]: lore books about the Cosmos give real benefits (recipes, planet coordinates) and also gaze. Players choose what to learn.

### 5.5 Loot and contamination
- Alien ingredients, star metals, meteoric characteristics for rituals and Sealed Artifacts.
- **Everything from the Cosmos is contaminated** [C]: holding it slowly corrupts the holder unless sealed (ties to the Sealed Artifact system). Using it is powerful and costly. The trade-off *is* the content.

---

## 6. Outer Deities: presences, not bosses

Outer Deities are never spawnable mobs and never killable. They are pressure on the world.
- **Cults**: Secret organization factions (see [[Faction Overhaul - Faction Types]]) can pledge to an Outer Deity. They get powers and recipes, raise their own members' gaze and lower Barrier integrity. Canon cults (Beacon of the Cosmos, Celestial Research Association) are presets players can name themselves after, nothing more.
- **Projections**: when gaze peaks, or at a Breach, a deity can push a fragment of power through, like the [[Endless Cosmos]] painting: broad rule-based effects (e.g. "every attack on the ritual site fails"), not targeted attacks. [C]
- **Flavor per deity**, used for whispers, Crack Seepers and cult rewards:

| Deity | Feel in game |
|---|---|
| Supernova Dominator | Light, heat, burning stars; Sun/Tyrant targets |
| High-Dimensional Overseer | Flattening into paintings, seeing through illusions, dimension slips; Door/Error targets |
| Monarch of Decay | Aging, rot, Beyonder powers regressing (Celestial Research Association's telescope) |
| Inextinguishable Ravings | Voices, madness, knowledge that hurts; Hermit/Hanged Man targets |
| Mother Goddess of Depravity | Fertility, flesh, the crimson Moon (link to `CrimsonMoonData`) |
| Others (Mother Tree of Desire, Uncertain Mist, Primordial Hunger, Circle of Inevitability, Goddess of Fate) | Add later; same pattern |

---

## 7. Pathway hooks

Mod pathway names first, canon name in brackets. These are hooks to design abilities around later, not abilities to build now.

| Pathway | Astral World | Cosmos |
|---|---|---|
| Spectator (Visionary) | Native; strongest home-field; can reshape concept islands at high Sequence | — |
| Reader (White Tower) | Native; Astral Ladder to bring others; learns concepts faster | Less gaze from cosmic knowledge |
| Apprentice (Door) | Wanders in freely at mid-high Sequence | **The** Cosmos pathway (Seq 3+); travel anchors, bringing others |
| Seer (Fool) | Grey fog seals Barrier cracks | Spirit World divination of planets and calls |
| Mystery Pryer (Hermit) | — | Star knowledge, planet coordinates, highest gaze risk |
| Bard (Sun) | Affinity with the painted Sun | Supernova Dominator's favorite target |
| Apothecary (Moon) | — | The Moon; at Seq 0, Summoning across the Barrier (canon) |
| Sailor (Tyrant), Secrets Suppliant (Hanged Man) | Partial affinity (God Almighty pathways) | — |
| Marauder (Error) | Steals concepts from islands | Targeted by Overseer and Fate |

---

## 8. Phases

| Phase | Scope | Depends on |
|---|---|---|
| 1. Astral World shell | Dimension + void generator, sky, painted Sun, Conceptual Form, entry for Spectator/Reader/Door, concept-based travel to known islands | `DimensionInit`, `teleportEntityThroughDimensions`, Spirit World renderer approach |
| 2. Barrier state | `AstralBarrierData`, stages, cracks in the Astral World, night-sky signs, Fool sealing | Phase 1 |
| 3. Divine Kingdoms | Church-anchored kingdom plots, crack plugging | Phase 2 + faction types |
| 4. Cosmos | Dimension, planetoid generation, Deity Planets, Door Seq 3+ access, contamination, loot | Phase 2 |
| 5. Abraham Rules + Gaze | Calls, loneliness, gaze per deity, lore books | Phase 4 |
| 6. Outer Deity cults | Secret-organization pledges, cult powers, projections | Phase 5 + faction types |
| 7. Breach (optional) | Config-gated server Apocalypse event | All above |

Phases 1–2 are a playable slice on their own. The Cosmos can wait.

---

## 9. Technical notes

- **Reuse first.** New dims register like the existing four (`DimensionInit`, `ChunkGeneratorInit`, JSON in `data/lotm/dimension*`). Teleports through `BeyonderUtil.teleportEntityThroughDimensions` + `TeleportLocks`.
- **Astral generator**: a near-empty generator (like `concealed_space`) plus placed concept-island structures. No mirror of the Overworld; the Spirit World already does that.
- **Cosmos generator**: void with sparse planetoid features; generate planetoids lazily per region, not up front (avoid a `SpiritWorldAutoPreGen`-style cost).
- **Rendering**: painted bodies and Deity Planets as client-side sky rendering (follow `SpiritWorldRendererMixin` / `SpiritWorldOverlay`; client code in `ClientUtil`). Photon for crack and Seeper effects, sustained visuals for cracks, one-shots for entry.
- **Ticking**: Loneliness, gaze and Conceptual Form sanity drain run on a slow interval, not every tick. Barrier integrity changes on events, not on a timer.
- **Afflictions**: corruption via `BeyonderUtil.addCorruption`, sanity via `SanityUtil.decreaseSanity`. Never write tags directly.
- **Shadow world**: no interaction between shadow-world entities and Astral/Cosmos entities; any area lookup uses `BeyonderUtil.getEntitiesNearby` etc.
- **Tags** for Conceptual Form, Loneliness and gaze go through `getAbilityTags` / `getWorldTags` per the guidelines and get cleared in `BeyonderUtil.removeTags`.
- **Multiplayer**: Barrier state is server-authoritative, synced to clients only as the stage (for sky visuals).

---

## 10. Open questions for the maintainer

1. Sequence cut-offs for Astral entry (natives vs. ritual) and whether non-Beyonders can ever enter.
2. Should Breach exist at all, and if so, should it be reversible?
3. Divine Kingdoms: church-only, or can a lone high-Sequence player anchor one?
4. Cosmos planetoids: one shared persistent Cosmos per server, or instanced expeditions?
5. How much should Outer Deity cults reward players, given they hurt everyone else via the Barrier?
6. Does the Door Seq 3 requirement stay strict, or can a Door user ferry low-Sequence players?
