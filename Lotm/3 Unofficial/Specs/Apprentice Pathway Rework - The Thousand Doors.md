---
title: Apprentice Pathway Rework - The Thousand Doors
status: proposal (not approved, no code changed)
date: 2026-10-22
branch: overhaul
aliases: [Door Pathway Rework, Apprentice Rework and VFX Plan]
tags: [lotmcraft/spec, lotmcraft/pathways, lotm/pathway/door]
related: ["[[Door Pathway]]", "[[Apprentice Pathway (Mod)]]", "[[Spirit World]]", "[[Mirror World]]", "[[Astral World]]", "[[Astrology]]", "[[Mythical Creature Form]]", "[[Abraham Family]]", "[[Sailor Pathway Rework - Walking Calamity]]", "[[Cosmos and Astral World - Plan]]", "[[Spirit Vision Rework]]"]
---
# Apprentice Pathway Rework: The Thousand Doors

> [!note] Superseded in part by [[Apprentice Pathway Overhaul - The Traveler's Atlas]] (2026-10-23)
> v2 keeps this page's §1 (code audit) and §10 (visual plan) as they are and replaces the design sections.

A design pass for the Apprentice (Door) pathway, checked against the `overhaul` branch on 2026-10-22, the canon fact sheet [[Door Pathway]] and the mod wiki page [[Apprentice Pathway (Mod)]]. Unlike Sailor, Apprentice has no earlier VFX plan, so the **full visual plan is §10**. This is design, not an implementation spec. Numbers are left out on purpose.

Labels: **[C]** canon, **[A]** canon idea adapted to Minecraft, **[O]** original LOTMCraft content, **[kept]** an existing LOTMCraft ability that stays as it is.

Contents: [[#1. What exists today]] · [[#2. Pathway identity]] · [[#3. Systems to reuse]] · [[#4. Sequence by sequence]] · [[#5. Acting]] · [[#6. Rituals and apotheosis]] · [[#7. Divine Kingdom]] · [[#8. Mythical Creature Form and Worms of Star]] · [[#9. Interactions and counterplay]] · [[#10. Visual effect plan]] · [[#11. Build order]] · [[#12. Owner questions]] · [[#13. Risks]]

> [!important] Build the world, not the novel
> **The rules we keep from canon:**
> - The Door pathway is **freedom of movement**: hard to trap, always finding a way out. Any build of it should feel slippery first and strong second.
> - Its concepts are **Door, Space, Seals, Alternate Worlds** (and Position, Replication). Every high ability below sits under one of them.
> - It is the **Magician**: tricks, misdirection and performance are part of its nature, not just Sequence 8.
> - It **records** what it sees. Recording leads to Replication; copies are always weaker than the original and never touch a Uniqueness.
> - It belongs to the **stars**: astrology, starlight, Worms of Star, the Cosmos. Its body ends up made of star-worms and doors.
> - Its traps are **seals**: hidden spaces, cages, mazes and starlight that hold even gods.
>
> **Everything else is ours**, as long as it follows those rules.

---

## 1. What exists today

Verified on `overhaul` (Java root `src/main/java/net/swimmingtuna/lotm/`). The pathway lives in `pathway/apprentice/` (46 ability classes, 13 entities, `ApprenticeTraits`, `ApprenticeRules`, `ApprenticeCorruption`, `WormsOfStar`, menus for Scribe and Replicate) with client code in `client/pathway/apprentice/`. **Every ability is already on the cast framework.** Five damage interceptors are still legacy ("until Phase 5"): Blink Afterimage, Door Mirage, Symbolization, Conceptualization and Escape Trick.

| Area | State |
| --- | --- |
| Sequence 9 | Create Door only, plus the right-click door passive. |
| Sequence 8 | Eleven tricks, each its own item. Tumble, Wind, Telekinesis have no visuals; Deafening Bang is a sound only. |
| Sequence 7 | **No abilities.** Passives only (Star Gazing, spirituality, divination). |
| Sequence 6 | Only the Scribe menu. `Record` is registered but commented out in `getItems`. |
| Sequence 5 | Traveler's Door and Waypoint (both by **chat input**), Invisible Hand, Blink, Blink Afterimage. |
| Sequence 4 | Blink State, Exile, Door Mirage, Concealed Bundle, Concealed Space, Separate Worm of Star. Worms are a number on the HUD; "separating" them is typing a number in chat. |
| Sequence 3 | Two abilities (Spatial Cage, Spatial Tearing) plus passives. |
| Sequence 2–0 | Rich (Rapid Blinking clones, Dimensional Sight, Miniaturize, Replicate, Sealing, Space Fragmentation, Starfall, Gravity, Maze, Protective Seal, Layering, Gamma Ray Burst, Conceptualization, Concealment, Secret Keeping, Seal Strengthening). Position works through a chat command. |
| Acting | Sequences 9–5 have full acting (see `ApprenticeActingPlan.txt`). Sequence 4 has none; Sequences 3–0 are empty. |
| Rituals | Sequence 5 (four Iron Doors in the Spirit World, far apart) and Sequence 4 (seal a demigod-level hostile). Sequences 3–0 have none. |
| Divine Kingdom / Mythical Form | None. |
| Visuals | **No Photon effects.** Doors are a GeckoLib model; a few custom particles; ~25 abilities show nothing. `LOTMFX.STARFALL_IMPACT` and `LOTMFX.BLACK_HOLE` point at missing files. |

**Problems found while checking** (fix regardless of this rework):
- `starfall_impact.fx` is called by Starfall but doesn't exist; `black_hole.fx` is defined and unused.
- **Seal Strengthening sets a server-wide seal strength.** One player changes every seal on the server.
- `LowSequenceDoorEntity` is registered and rendered but never spawned.
- `apprentice.json` names don't match the items: "Gust" / Trick: Wind, "Deafening Bang" / `trickloudnoise`, "Protective Seal" / `spatialseal`, "Authority (Rapid Blinking)" / `teleportation`.
- `ItemInit.UNSEAL` is commented out; Unsealing only exists as an entity right-click menu.
- Trick: Telekinesis scans and pushes every tick; Gravity Manipulation grants a trait to everything in a very large radius. Both are performance risks.
- Secret Keeping (a canon Sequence 4 power) sits at Sequence 0.

---

## 2. Pathway identity

Five threads run through every Sequence. Each Sequence should advance at least two.

| Thread | 9–7 | 6–5 | 4–3 | 2–1 | 0 |
| --- | --- | --- | --- | --- | --- |
| **Passage** (doors, thresholds) | Walls and locks open; bring others; peephole | Spirit World doors; Blink | Teleport bans break; dimensions without portals | Doors to anywhere: Underworld, dreams, the deep | Door authority: every door opens or closes |
| **Performance** (the Magician) | Tricks and the Routine | Afterimages | Transfiguration (endless doors); becoming a secret | Rapid Blinking: in many places at once | Omnipresence |
| **Record** (I came, I saw, I recorded) | Read, learn, keep notes | The Grimoire | Record states and Angels | Replication without recording | Replicate authorities |
| **Starlight** (astrology, position, worms) | Star Charts, Crystal Ball | Positioning | Worms of Star; starry eyes | Starlight seals; Position | Beacon of Destiny |
| **Seal** (secrets and cages) | Hide a curtain, a fog | Concealment of held items | Concealed Space, Exile, Secret Keeping | Mazes, concept seals, Pin | Seals authority |

**Overlap guard.** What Apprentice is *not*:
- Not **Seer/Fool**: no grafting, no marionettes, no history. Its divination is *astrology and position*, information about *where* and *what*, not fate.
- Not **Marauder/Error**: Scribe copies what it *sees* and pays for it; it never steals, never takes the power away from its owner.
- Not **Reader/White Tower**: no reverse engineering or analysis. Copy-paste, weaker, limited.
- Not **Sailor**: travel goes *through the Spirit World and space*, never through wind or lightning.
- Knowing where something is (Position, Dimensional Sight) is information. Reaching it through a door is authority. The two stay separate abilities.

---

## 3. Systems to reuse

| Need | Existing system |
| --- | --- |
| Doors of every kind | `ApprenticeDoorEntity` and its modes (`TELEPORT_ONLY, DOOR_MIRAGE, EXILE, CONCEALED_SPACE, MAZE, STARFALL, BLACKHOLE, GAMMARAY, UNDERWORLD`). New door uses are new modes, not new entities. |
| Teleport and its locks | `BeyonderUtil.teleportEntity` / `teleportEntityThroughDimensions`, `TeleportLocks`, `GateContext.teleport`. |
| Spirit World | `SPIRIT_WORLD_LEVEL_KEY`, `SpiritWorldTraversal`, `SpiritWorldLayer`, `SpiritWorldEffects`, `SpiritWorldOverlay`. |
| Pocket spaces | `ConcealedSpaceUtils`, `PocketDimensionBounds`, `CONCEALED_SPACE_LEVEL_KEY`, `DOLL_SPACE_LEVEL_KEY`, `EXILED_DIMENSION_LEVEL_KEY`. |
| Remote targeting | `DoorScry` + `DimensionalSightTileEntity` (Door abilities already act through a sight). |
| Copying | `ScribedUtils`, `BeyonderUtil.copyAbilityTick/copyAbilityTest`, `ReplicatedEntityUtils`, `StolenAbilities` (shape only, not the theft concept). |
| Seals | `SealedUtils`, `ApprenticeTraits` (MAZE_TRAPPED, CONCEPTUALIZED, EXILED), `Gate` checks. |
| Clones | `PlayerMobEntity`, `TeleportationAbilitySelectionMenu`. |
| Worms | `WormsOfStar`, `BeyonderUtil.get/setWormOfStar`, `WormOfStarOverlay`, `WORM_STARVED`. |
| Divination and concealment | `DivinationTaskManager`, `DivinationQueryHandler` (Position syntax), `BehaviourTraits.CONCEALED`, `DoorConcealmentTickLayer`. |
| Witnesses and legends | `FaithUtil.onWitnessed*` (used by the Sequence 2 ritual). |
| Acting / rituals | `ActingClass` factories, `RitualClass.state/action`, `ApotheosisRite`. |

**New shared infrastructure this design needs** (flag to the maintainer; each is reusable):
1. **Mystical links.** A small data type "a link to entity X, made by method Y, at time T" stored on an item (Star Chart page, a held item, blood) or in cast data. Position, Dimensional Sight and Traveler's Door read it instead of chat names. Seer and Monster divination could read it too.
2. **Afterimage renderer.** A client renderer that draws a player or mob silhouette as a fading translucent ghost for a few ticks. Blink, Escape Trick, Rapid Blinking and decoys all want it; Photon can't draw player models.
3. **Caster-only effects.** `PlayFXS2C` to one viewer (Peephole, Positioning, Crystal Ball). Check whether the path already supports a single recipient; if not, add it there.
4. **A local seal level** replacing the server-wide Seal Strengthening value: a per-seal strength carried in the seal's grant data.

---

## 4. Sequence by sequence

Every existing ability stays unless a line says otherwise.

### Seq 9: Apprentice — *there is always a way out*
- **Door Opening** [C] *(Create Door rework)*: knock on any wall that people would still call a wall and a door appears through it. Carried items come along; other people don't (yet). It fails on walls held by powers (claims, barriers, seals). Mundane locks open too: iron doors and iron trapdoors open by hand for an Apprentice. Through `BeyonderUtil` so claims hold.
- **Way Out** [A] *(new passive, the pathway's first feel)*: being stuck is the Apprentice's opposite. Webs, powder snow, cobweb-style slows and being buried in blocks hold them for less time, and suffocating in a wall opens a door out instead of damaging them, on a short cooldown.
- **Self-Opening** [C, flavour]: using Door Opening on your own body is canon self-harm at this level. A sneak-use on yourself opens a small wound that bleeds out a debuff (poison, wither) at the cost of health. A risky early cleanse, true to canon.
- Ritualistic magic [C]: the existing ritual table. Cogitation [kept].

### Seq 8: Trickmaster — *the hand is quicker than the eye*
- **The Trick Deck** [A] *(consolidation)*: the eleven tricks become **one item with modes**, scroll or left-click to pick. Fewer hotbar slots, and the deck matches the Magician card. Old items stay registered for existing players and convert on use (owner question).
- **The Routine** [O] *(new passive, the Performance thread)*: a trickster performs. Chaining **different** tricks within a short window builds a Routine; the third distinct trick in a row is a **Flourish**: it is free and grants one Escape Trick charge. Repeating the **same** trick back to back is "seen through": each repeat is weaker. This turns eleven small spells into a combo kit without raising any numbers.
- Tricks [kept, C] with three adjustments:
  - **Ignition** [C]: canon is a finger snap. Burning keeps its projectile burn and smelting and gets a snap sound and spark.
  - **Object Manipulation** [C]: Telekinesis stops being a per-tick push field. It becomes short pulses: shove, yank an item from the ground, flip a lever or door at range.
  - **Gas Transfer** [C, new mode]: move a gas a short distance. In Minecraft: pull a lingering potion cloud, fog or smoke to a new spot, or clear it.
- **Escape Trick** [kept, C]: becomes the Routine's reward as well as a stored charge. It leaves an **afterimage** (infrastructure 2) that mobs keep attacking for a moment.

### Seq 7: Astrologer — *astrology is not all-powerful*
This is the empty Sequence. Canon gives it astrology, intuition and interference.
- **Crystal Ball** [C] *(new ability with modes; the ball is the item)*:
  - **Recall**: look into your own past. Your footsteps from the last few minutes appear as faint star-prints only you see, and your last death point is marked. A way home, not a map.
  - **Overlay**: look at a being and lay two silhouettes over each other. Disguises, transformations and illusions show their true outline to the Astrologer (read through the disguise traits' gates; higher-Sequence disguises resist, see §9).
  - **Chart**: draw a **Star Chart** page of where you stand. It needs the open sky (or, from Sequence 5, the Spirit World). Charts are items: they can be given, stored and burned. They are the destinations for Traveler's Door from Sequence 5 and the coordinates for the Sequence 5 ritual. This replaces the chat-coordinate input (owner question: keep chat as a fallback).
- **Spiritual Intuition** [C] *(new passive)*: a short warning flicker at the screen edge when a projectile is aimed at you from out of sight, or a stronger Beyonder targets you with an ability. One-off checks on cast, never a scan.
- **Divination Interference** [C] *(new passive)*: divination aimed at the Astrologer gets fuzzier threads (`DivinationTaskManager` thread fuzz), not a hard block.
- **Door Opening upgrades** [C]:
  - **Companions**: anyone holding on (touching, sneaking beside you) comes through.
  - **Peephole**: a palm-sized door in a wall. For a few seconds you see the outlines of beings in a column beyond it (caster only, infrastructure 3).
- Star Gazing, spirituality and divination boosts [kept]. Escape Trick reaches further [C].

### Seq 6: Scribe — *I came, I saw, I recorded*
- **Record** [C] *(re-enable and rework)*: hold Record while watching an active power and the Scribe **writes** it: a short channel with ink strokes flowing from the caster to you. Being hit or losing sight breaks the page. On success the phrase "I came, I saw, I recorded." appears in the Scribe's action bar. Passive powers can't be recorded [C].
- **The Grimoire** [A] *(the Scribe menu as a book)*: recorded powers are **pages**, grouped in canon tiers: Sequence 9–7, Sequence 6–5, Demigod (locked until Sequence 5), Angel (locked until Sequence 4). Each tier has its own slot count, which grows with digestion instead of a flat per-Sequence number. A page is used up when cast (unlimited from Sequence 1 [kept]). A copy casts at the level it was shown at, weaker than the original [kept].
- **Grey Ink** [O]: copies look like the original drawn in grey-white ink with star flecks, so opponents can tell a copy from the real thing.
- **Folklore Pages** [O] *(builds on the existing folklore acting)*: recording a mob type, structure or biome (watching it long enough with Record) writes a lore page. Each lore page gives a small knowledge edge against that thing: you see its outline through walls briefly when it's near, or know its weak point (a minor bonus on it). The Scribe becomes the world's naturalist.
- Copy success rates by Sequence difference [kept].

### Seq 5: Traveler — *never lost*
- **Traveler's Door** [C] *(rework of Traveler's Door and Waypoint into one)*:
  - Destinations: a **Star Chart** page, an ally (a mystical link, infrastructure 1), or a placed Worm of Star (Sequence 4+). Waypoint folds in: a chart *is* a waypoint.
  - The trip goes through the Spirit World: a short **transit** in `SPIRIT_WORLD_LEVEL_KEY` during which the Traveler sees the real world faintly. Longer trips take longer [C].
  - Anyone touching the Traveler comes along [C].
  - A teleport lock or a cut Spirit World link makes the door **bounce**: you're thrown back to the start, costing a little. Being cut off can still be used as invisibility [C]: standing in a Spirit World transit you can choose to linger (hidden, unable to act).
  - "Instant" stays as a costlier mode.
- **Blink** [kept, C] leaves afterimages (infrastructure 2). Repeated Traveler's Doors can imitate Blink at higher cost [C, flavour, no work].
- **Positioning** [C] *(new passive)*: the Traveler always knows where they are. Effects that scramble position or direction (mazes, Rob Position, disorientation, darkness that hides the way) are weaker on them, and a faint star-needle points to their charts.
- **Invisible Hand** [kept, C]. Blink Afterimage [kept].
- **Record step** [C]: the Demigod tier of the Grimoire opens, near Sequence 4 strength.
- Hand Concealment [kept].

### Seq 4: Secrets Sorcerer (Demigod) — *a secret is a space only you can enter*
- **Secret Keeping** [C] *(moves here from Sequence 0, reworked)*:
  - **Veil**: a toggle. Divination, tracking and spiritual intuition aimed at you are distorted.
  - **Become a Secret**: shatter your Crystal Ball. For a short time you can't be targeted by aimed abilities, divined or seen by Spirit Vision. Attacking ends it. The ball is gone and must be remade.
  - The chat-name block stays at Sequence 0 as the Concealment authority (below).
- **Transfiguration** [C] = Door Mirage [kept]: the Sorcerer becomes layers of illusory doors with the true body in another space. Visual rework in §10.
- **Starry Eyes** [C] *(new passive)*: after looking at an illusion for a moment it breaks for you. Intuition warns of Demigod-level illusions.
- **Door Opening step** [C]: a teleport ban appears to the Sorcerer as a **rusty door**, which they can force open at a cost. It is a clash, so higher-Sequence bans hold.
- **Worms of Star** [C] *(rework, see §8)*: worms become real.
- Concealed Space, Concealed Bundle, Exile, Blink State [kept]. Blink State dodges mental attacks briefly [C].
- **Record step** [C]: the Angel tier opens (much weaker), and the Scribe can record a **state** (a buff or transformation they see), not just a cast.

### Seq 3: Wanderer (Saint) — *the Spirit World no longer holds them*
- **Wandering** [C/A] *(new)*: open a starlit door to another dimension without a portal (Overworld, Nether, End, Spirit World), to a charted place there. When the Astral World and Cosmos exist ([[Cosmos and Astral World - Plan]]), Apprentice is *the* pathway that wanders there; this is the hook.
- **Space Tearing** [C] *(rework)*: canon tears by touch. A melee-range tear that collapses into a space-time storm. The `SpaceTearEntity` stays; the cast moves to touch range, and the storm grows from where you touched.
- **Space Integration** [C] *(passive kept, active added)*: **Integrate** adapts the Wanderer to a hostile space for a while: no drowning, no burning in lava, slow fall in the void, no suffocation. Being hard to trap reaches environments.
- **Spatial Cage: One Exit** [C] *(new mode)*: seal an area so everything inside can leave only through **one door** you place. A room becomes an arena; you choose where the way out is.
- **Door Opening step** [C]: breaks almost any barrier except a few special ones (barriers declare whether they are "special" through traits; a gate, never a list).
- **Hears prayers** [C]: a hook into the Honorific Name system for a nearby range.
- Masterful Wandering, Spatial Integration passive [kept].

### Seq 2: Planeswalker (Angel) — *a step, and you are elsewhere*
- **Replication** [C] *(Replicate rework, the Record thread's turn)*: a Grimoire page used enough times is **understood**. Understood powers can be replicated **without recording**: no page is used, a cooldown applies instead, and the copy is weaker than the original. Authorities can be understood in principle [C, "Inconceivable"], very slowly; a Uniqueness never. Entity replication [kept] moves into the same item as a mode.
- **Teleportation authority** [C]:
  - **Rapid Blinking** [kept]: clones.
  - **Doors to Anywhere** [C] *(new)*: open a door to the **Underworld** (the existing `UNDERWORLD` door mode), into a **sleeping player's dream** (hook for the dream system), or into the **deep** (a pocket of empty starfield for a few seconds, a cruel trap and a refuge).
  - **Starlight Procession** [C]: a group walks a starlit road toward a charted destination.
- **Starlight Seals** [C] *(Sealing rework: concepts, not Sequence numbers)*: wrap a target in a glyph ring that seals **one concept**: Teleport, Flight, Hearing (protects an ally from sound-borne madness, canon), Healing, or **all abilities of one Sequence** [kept]. Each is a gate the ring imposes, so every pathway reads it.
- **Miniaturize** [C] *(rework)*: the target or area becomes a **toy in a snow-globe** item. Living toys must be freed within a day; if not, mobs are changed for good (they become figurines), and players are released with heavy sanity loss instead (no permanent player harm). One region at a time [C]. Sequence 3+ can resist [C].
- **Dimensional Sight** [kept, C]: targets by mystical link instead of chat names. Symbolization [kept]. **Unsealing** [kept] becomes a proper item again.
- **Mythical Creature Form, full** (§8).

### Seq 1: Key of Stars — *nothing is lost to the one who holds the key*
- **Position authority** [C] *(rework of the chat command into an ability)*:
  - **Pin** a target through a mystical link (a chart page of them, an item they held, their blood, a successful divination). A link made **before** the target concealed themselves still works until it is cut [C]. Spectator psychological invisibility and Sequence 0–1 concealment still block it [kept].
  - Act on a pin: **Fetch** (bring them), **Go** (go to them), **Seal Position** (they can't teleport or move far from where they stand), **Rob Position** [C] (they're displaced, their compass and maps spin, and their charts, beds and waypoints don't work for a while).
- **Seal Possibility** [C/A] *(new)*: seal one outcome. On yourself or an ally: **the next killing blow** is sealed away (once, long cooldown). On an enemy: **escape** (no teleport, no flight, no dimension change) for a while.
- **Space-Time Maze** [kept, C]: the canon labyrinth (loops, time disorder, the exit pushed away).
- **Starlight Barrier** [C] = Protective Seal [kept]: renamed to match canon; it repairs itself slowly.
- Space Fragmentation and Gravity Manipulation [kept, C]. Gravity gets a smaller area and a slower check (§1). Starfall [kept, O].

### Seq 0: Door — *every door in the world*
- **Door authority** [C] *(new; absorbs Seal Strengthening)*: over a huge area, for a time:
  - **Open**: every door, gate and trapdoor opens; seals weaken; teleport bans and locks break; concealed spaces show their doors. Claims are respected.
  - **Close**: every door locks; nothing teleports in or out; portals go inert; seals strengthen. This replaces the server-wide seal setting with a local, timed one (infrastructure 4).
- **Concealment authority** [kept, C]: Door Concealment, and Secret Keeping's name block ("things about it cannot be spoken of directly").
- **Replication of authority** [C]: understood authorities replicate at full speed; symbolic replicas of yourself = Rapid Blinking clones at full strength [kept].
- **Conceptualization** [kept, C]. Gamma Ray Burst and Door Layering [kept, O].
- **Honorific Name** [O, until canon gives one]: wire one to the existing honorific system.
- **Divine Kingdom** (§7).
- **King of Angels buff** [O]: a Sequence 1 holding the Door Uniqueness gets **Star-Flecked Cane**: Star Charts never fail, and Traveler's Door has no transit time.

---

## 5. Acting

Sequences 9–5 already have acting in code (`ApprenticeActingPlan.txt`) and fit the threads; keep them. The table fills Sequences 4–0, all [O], written from each Sequence's name. Every entry uses an existing `ActingClass` type; no per-tick scans.

| Seq | Digestion | Immersion (the shadow) |
| --- | --- | --- |
| 4 Secrets Sorcerer | Keep a secret: stay concealed (Veil on) while another Beyonder searches for you (`timedState`) · Hide a valuable inside your Concealed Space or Bundle · Seal a hostile with Exile or a cage | Hide from allies and friends (`timedState` Veil near allies) · Become a Secret for nothing (no threat near) · **Overflow:** Transfiguration |
| 3 Wanderer | Visit a new dimension or a charted place far away (`explore`, once each) · Survive a hostile environment with Integrate (`environment`) · Answer a prayer (hook) | Never stay anywhere (`timedState` never resting near your spawn or bed) · Wander off from your own fights (leave combat by door) · **Overflow:** Wandering |
| 2 Planeswalker | Replicate a power you understand (`ability`) · Free a miniaturized toy in time · Take a group somewhere by Starlight Procession | Keep living toys past their day · Replicate the same power over and over (`registerAbilityDigestionOverflow`) · Collect toys of people |
| 1 Key of Stars | Find something concealed through a link (`ability` Pin succeeds on a concealed target) · Seal a dangerous being (Seal Possibility or Maze on a hostile) | Rob the position of the harmless · Seal allies "for their safety" · **Overflow:** Pin |
| 0 Door | Open the doors for others: bring followers through (Traveler's Door with passengers) · Hold a seal against a strong being · Keep your kingdom's doors | Close every door around you and stay inside · Open seals that should stay shut (Door: Open near a Sealed Artifact store) · **Overflow:** Door authority |

---

## 6. Rituals and apotheosis

Each ritual must be doable with the powers of the Sequence below it.

| Into | Canon | LOTMCraft version | State |
| --- | --- | --- | --- |
| 5 | Four coordinates deep in the Spirit World guide you home | **[kept]** Four Iron Doors in the Spirit World, far apart. Rework: they are four **Star Charts drawn in the Spirit World** in four different biome kinds. On advancement the potion flings you into the Spirit World; the charts pull you back. Without them, advancing drops you somewhere random and far. | exists, adjust |
| 4 | Seal a hostile Demigod creature, with little outside help | **[kept]** Seal a demigod-level hostile. New: the finished seal becomes a **Sealed Door** item [O], a Sealed Artifact holding the creature. Its side effect matches what's inside (fire, cold, whispers). Opening it releases the creature once, on whoever stands in front of it. | exists, extend |
| 3 | Find three Astral World projections in the Spirit World, enter their scenarios, record everything | **Star-Fallen Scenes** [A]: Crystal Ball Chart under a night sky finds a projected scene. Entering it opens a short trial in a pocket space (`PocketDimensionBounds`): survive it and keep Record running to the end. Three scenes, three pages. Moves into the real Astral World once it exists. | new |
| 2 | Leave legends about yourself at 9 places off this planet | **Nine Legends** [A]: perform a witnessed feat (`FaithUtil` witnesses) at 9 places far apart and of different kinds (a village, a stronghold, the Nether, the End, the Spirit World...). Off-planet places replace these once the Cosmos exists. | new |
| 1 | Land on a heavy rotating planet that emits signals, build mystical links with it | **The Beacon** [A]: find a meteorite (a new worldgen feature or a Starfall remnant) that "signals" (Crystal Ball senses it), stand on it through a full night and build links (Pin it three times from far away). Cosmos version later. | new |
| 0 | Break free of a True God's seal or banishment | **Break the Seal** [A]: be sealed by a Sequence 0 (or the singleplayer trial: a maze-prison sealed at Sequence 0 strength) and escape by your own power. | new |

**Apotheosis: All Doors Open** [C/A] *(custom `ApotheosisRite`)*: canon's apotheosis briefly opened every door and weakened church seals worldwide.
- **Conditions:** standing in a doorway (a real door block, a Door Opening door or your Concealed Space door).
- **Phenomena:** for a few minutes, in loaded chunks near players, doors swing open by themselves, Sealed Artifacts stir (side effects flare), and every seal is weaker. Every Sequence 0 senses it.
- **On finish:** a door of starlight remains: the seed of the Divine Kingdom.
- **On failure:** the ascendant's body splits into Worms of Star and scatters into the Spirit World (canon loss-of-control imagery).

---

## 7. Divine Kingdom: The House of Doors

Canon: the Door kingdom is **rules-based** (like the Fool's), built on reality, the Spirit World or the Astral World, never fully independent, and gets special rules through Replication.

**The House of Doors** [O] is a pocket dimension (`PocketDimensionBounds`) entered through the owner's starlight door:
- **The Hall**: an endless starlit corridor of doors. Each door leads to a place the owner has charted. Followers given a key (a chart page of the Hall) can use them.
- **Replicated Rules**: the owner picks a few rules from powers they have **understood** (Replication) and the kingdom enforces them for everyone inside except the owner and keyholders. Example: a replicated Teleport seal makes the Hall exit-only-by-door.
- **The Lock**: intruders who enter without a key find every door leads back to the Hall (a Space-Time Maze for free).
- **The owner** is empowered inside and senses everyone who enters.

Limits: Sequence 0 only; can't be stolen, scribed or grazed (`isDivineKingdom`); leaving on foot through the entry door is always possible (no soft-lock). Partial kingdom at Sequence 1: a single **Room** with one rule, for a limited time. Astral World version later.

---

## 8. Mythical Creature Form and Worms of Star

Canon: a giant humanoid of light balls made from Worms of Star and layers of doors; partial at Sequence 4 (worms), full at Sequence 2.

**Worms of Star** [C] *(rework)*:
- The meter stays. **Separate Worm** makes real **Worm of Star entities**, small glowing insects curled like doors, without the chat number.
- A separated worm can be:
  - **Anchored** as a fixed Traveler's Door destination (canon's fixed-destination doors arrive here early as a taste).
  - **A sponge**: sanity damage and mental hits on the Sorcerer spread to nearby worms first [C].
  - **Sacrificed**: killing your own worm leaves a **Star Worm Shard** [C], a high-grade material for charms and Beyonder bullets, at the cost of temporary spirit-body damage (lower max spirituality for a while).
- Lost worms regrow by digesting Door characteristics [C] (the existing regen).
- The cooldown-shortening use stays [kept].

**Mythical Creature Form** (hook only; no form system yet):
- A future `ApprenticeTraits` entry in the TRANSFORMED family: `INCOMPLETE` from Sequence 4 (the body breaks into worms that dodge one blow each), `FULL` from Sequence 2 (the door-and-worm giant). Hits carry `Aspect.MYTHICAL`.
- Pinnacle look (Sequence 0): a figure standing inside nested star-doors like a key in a lock.

**Corruption flavour** (for `ApprenticeCorruption` tiers, inference from canon backlash): involuntary blinks; doors opening around you on their own, sometimes letting Spirit World creatures through; worms crawling out of your skin (losing worms); at the end, the body vanishes into the Spirit World.

---

## 9. Interactions and counterplay

All of these are rules in `ApprenticeRules` keyed by aspects and trait families. None names another pathway.

| Against | Interaction |
| --- | --- |
| Teleport locks, bans | Door Opening sees them as rusty doors from Sequence 4 and clashes them; higher Sequence wins. |
| Illusions, disguises | Crystal Ball Overlay (7) and Starry Eyes (4) see through them; higher-Sequence disguises resist. |
| Divination on the Apprentice | Interference (7), Veil (4), Become a Secret (4), Concealment authority (0). Distortion first, blocks only at the top. |
| Traps, cages, mazes | Way Out (9), Positioning (5), Integrate (3): the pathway is hard to hold. |
| Information-breaking powers | Anything that destroys concealment or information (for example Sailor's planned Dance of Thunder) strips Veil, Become a Secret and Pins. |
| Seals from others | Unsealing (2) and Door: Open (0) weaken them. |
| The Apprentice's weakness | Cut off from the Spirit World (a teleport-lock field), most of the kit stalls: Traveler's Door bounces, Blink fails. Copies are always weaker and the Grimoire runs dry. Low Sequences are fragile; they win by not being there. |

Allies are filtered before every applier, and the shadow world never interacts with anything outside it.

---

## 10. Visual effect plan

### 10.1 Door style
A short style guide, to add as `docs/fx/DOOR_STYLE.md` beside `SAILOR_STYLE.md`.
- **Palette:** starlight white `#F4F1FF`, pale violet `#B9A8FF`, deep indigo `#2A1E5C`, key gold `#E8C35A` (the Apprentice characteristic is a yellow-and-black key). Tricks add prism rainbow (the Trickmaster crystal throws rainbow light) and stage-smoke grey. The Spirit World is the one place for full colour bands.
- **Motifs:** thin pixel **door frames** that swing open with light spilling out; keyhole glints; four-pixel **star crosses** that twinkle; **glyph rings** of star symbols for seals; **ink strokes** for Scribe; **Magician card** flourishes for tricks; black cracks with a **starfield** inside for torn space.
- **Rules:** quiet and precise. Door magic is clever, not loud: few particles, crisp shapes, short timings. The big screen effects are kept for Sequence 1–0.

**Authoring home:** `client/fx/ApprenticeEffects.java` with `FXKit` / `FXStage` / `FXMaterials` / `FXShake`, exported with the prefix `apprentice`. All ids under `assets/lotm/fx/apprentice/`.

### 10.2 Shared kits (build first)

| Kit id | Used by | Layers | Timing |
| --- | --- | --- | --- |
| `apprentice/door_open`, `door_close` | Every `ApprenticeDoorEntity` mode, Door Opening, Peephole, Wandering, Door authority | Gold pixel frame outline traced in, violet glow fill, light spill fan on the ground, a few star crosses drifting out | Open under 10 ticks; close is the reverse with a keyhole glint at the end. One-shot on spawn and despawn; the GeckoLib door stays. |
| `apprentice/star_motes` | Positioning needle, Worms, Charts, Starry Eyes, kingdom | Twinkling four-pixel crosses, slow drift | Small one-shot burst, or sustained at low count |
| `apprentice/glyph_ring` | Starlight Seals, Spatial Cage, Seal Position, Seal Possibility, Maze, Starlight Barrier, Sealed Door | Flat rotating ring of star glyphs, indigo with white glyphs, gold tick on the lock | One-shot "lock" snap on apply; sustained slow rotation while the seal holds; `stopFX` with a glyph scatter on end |
| `apprentice/trick_card` | Every trick, the Routine Flourish, Escape Trick | Pop of grey stage smoke (reuse `fxkit/smoke_puff`), one pixel card flipping once and vanishing; Flourish adds prism sparkle | One-shot, under 12 ticks |
| `apprentice/ink_strokes` | Record, Grimoire casts, Folklore pages, Grey Ink copies | Grey-white glyph strokes drawn along a curve from source to scribe, star flecks in the ink | Sustained while channelling; one-shot "page closes" burst on success |
| `apprentice/space_crack` (+ `starfield` material) | Space Tearing, Space Fragmentation, Door Layering, Doors to the Deep | Jagged black crack mesh, scrolling starfield inside, violet rim | Sustained with the entity |
| `apprentice/afterimage` | Blink, Escape Trick, Rapid Blinking, Blink State | Ghost silhouette (infrastructure 2) plus a vertical violet streak and motes (Photon fallback) | Fades in a few ticks |

### 10.3 Per ability

| Ability | Type | Effect id(s) | Look |
| --- | --- | --- | --- |
| Door Opening / Create Door | event | `door_open`, `door_close` | Knock ripple on the wall, then the frame traces in. |
| Way Out | event | `apprentice/way_out` | Tiny door frame flashes around the body as it slips free. |
| Self-Opening | event | `apprentice/self_open` | A small gold keyhole glint on the chest, dark droplets leave. |
| Trick: Flash | event | `apprentice/flash_burst` | White pixel starburst with a prism ring; the existing entity stays. |
| Trick: Black Curtain | state | `apprentice/black_curtain` | Replace the particle wall with a dark rippling stage-curtain sheet with a gold hem. |
| Trick: Fog | state | `apprentice/stage_fog` | Low rolling grey fog at the feet, beside the existing client fog. |
| Trick: Wind | event | `apprentice/gust_cone` | Pale cone of streaks, card scraps tumbling in it. |
| Trick: Freezing | event | `apprentice/frost_ray` | Thin cyan-white ray, frost crust on the target. |
| Trick: Electric Shock | toggle | `apprentice/shock_hands` | One-shot spark crawl on enable; tiny arc on each hit. |
| Trick: Ignition (Burning) | event | `apprentice/snap_spark` | Finger-snap spark, a puff of flame on the target. |
| Trick: Tumble | event | `apprentice/tumble_slick` | Shiny slick ring on the ground under targets. |
| Trick: Object Manipulation | event | `apprentice/hand_pulse` | Faint violet palm outline pushing or pulling. |
| Trick: Gas Transfer | event | `apprentice/gas_swirl` | Spiral of the moved gas's colour along its path. |
| Trick: Deafening Bang | event | `apprentice/bang_ring` | One sharp white ring and a clap flash, small shake. |
| The Routine / Flourish | event | `trick_card` (flourish variant) | Three cards fan out and vanish in prism sparkle. |
| Escape Trick | event | `trick_card` + `afterimage` | Smoke puff where you were, afterimage left behind. |
| Crystal Ball (all modes) | event | `apprentice/crystal_gaze` | A small star-filled orb glows in the hand; Recall leaves `apprentice/star_prints` (caster only); Overlay draws a second violet outline over the target. |
| Star Chart | event | `apprentice/chart_draw` | Star crosses connect into a small constellation above the hand, then fold into the page. |
| Spiritual Intuition | event | screen edge flicker (FXStage vignette, caster only) | A thin violet flicker at the side the danger comes from. |
| Peephole | state | `apprentice/peephole` | Palm-sized frame on the wall, outlines beyond it (caster only). |
| Record | state + event | `ink_strokes` | As kit; the "I came, I saw, I recorded" moment ends in a page-close burst. |
| Grey Ink copies | modifier | tint on the copied ability's effect | Recast effects are desaturated with star flecks (a material tint, not new effects). |
| Traveler's Door | event + state | `door_open`, `apprentice/spirit_transit` | Caster screen gets Spirit World colour bands and a soft warp (FXStage `warp`, `vignette`) during transit; bounce adds a cracked-glass flash. |
| Blink | event | `afterimage`, `apprentice/blink_pop` | Afterimage at the start, a small star pop at the end. |
| Blink State | state | `afterimage` (every few blinks) | Not every tick: a ghost every few hops. |
| Invisible Hand | state | `apprentice/invisible_hand` | Faint violet fingers around the held block or entity. |
| Positioning | passive | `apprentice/star_needle` | A star-needle flick toward the nearest chart when you open your inventory or after a teleport (caster only). |
| Secret Keeping: Veil | toggle | `apprentice/veil_on` | One-shot: a ring of shut door frames folds around you and vanishes. |
| Become a Secret | event | `apprentice/ball_shatter` | Crystal ball shards and star dust, then nothing. |
| Transfiguration (Door Mirage) | event | `apprentice/door_layers` | Many thin door frames stacked behind each other, swinging shut in sequence as the attacker is thrown. |
| Starry Eyes | event | `apprentice/starry_eyes` | Star crosses in the eyes, the illusion cracks like glass (caster only). |
| Rusty Door (forcing a ban) | event | `apprentice/rusty_door` | A brown-red iron frame that groans open and crumbles. |
| Worm of Star (separate / anchor / sacrifice) | entity + event | `apprentice/worm_glow` (entity FX via `LOTMFX.entityFX()`), `apprentice/worm_burst` | Curled glowing pixel insect with a soft trail; burst into motes and a shard on sacrifice. |
| Concealed Space | event | `door_open` (concealed variant) | Frame drawn in indigo with no light spill: a door only you notice. |
| Exile | event | `door_open` + `apprentice/exile_pull` | Door opens behind the targets, streaks pull them in. |
| Wandering | event | `apprentice/star_door` | A tall door made of starlight with a starfield inside. |
| Space Tearing | entity | `space_crack` | Kit, centred on the touch point, growing. |
| Integrate | state | `apprentice/integrate` | Body edges shimmer like heat haze in the environment's colour. |
| Spatial Cage (+ One Exit) | entity + state | `glyph_ring` (box), `door_open` on the exit | Glyph lines on each face; the one exit door glows gold. |
| Replication | event | `ink_strokes` (gold variant) | Gold strokes instead of grey: understood, not copied. |
| Rapid Blinking | state | `afterimage` on each clone spawn | Clones flicker in with a ghost. |
| Doors to Anywhere | event | `door_open` variants: `underworld` (grey-green, cold mist), `dream` (pastel haze), `deep` (`space_crack` starfield) | One frame, three colourings. |
| Starlight Procession | state | `apprentice/star_road` | A faint starlit path under the group's feet. |
| Starlight Seals | state | `glyph_ring` with a concept icon | Ring carries one icon: wing (Flight), door (Teleport), ear (Hearing), heart (Healing). |
| Miniaturize | event | `apprentice/shrink` | Target folds inward into a glass globe with snow-glitter. |
| Dimensional Sight | state | `apprentice/scry_veil` | Circular veil frame, starry rim (canon "circular veil"). |
| Symbolization | state | existing glyph billboards, recoloured to the palette | Keep the entity, only change colours. |
| Pin | event + state | `apprentice/pin_mark` | One-shot: a star-needle drives into the target; sustained faint star above them (caster only). |
| Fetch / Go | event | `door_open` at both ends | Paired doors. |
| Seal Position | state | `glyph_ring` flat on the ground | Ring at the target's feet. |
| Rob Position | event | `apprentice/rob_position` | Target's outline smears and snaps elsewhere; their compass icon spins (client hint). |
| Seal Possibility | state | `apprentice/sealed_fate` | A small closed gold door hovering behind the protected ally; it opens and breaks when it saves them. |
| Space-Time Maze | event | `door_open` + `glyph_ring` | Ring closes over the target as they drop through. |
| Starlight Barrier | entity | existing renderer + `star_motes` | Motes crawl over the surface while it repairs. |
| Space Fragmentation | entity | `space_crack` (shattered variant) | Several cracks in a star pattern; the coloured boxes stay. |
| Gravity Manipulation | state | `apprentice/gravity_press` | Starlight lines bending down over targets, not a particle every tick. |
| Starfall | event | `apprentice/starfall_impact` | Fills the missing `starfall_impact.fx`: white-gold star burst with crater ring and short shake. |
| Door: Open / Close | event + state | `apprentice/all_doors` | Open: a huge gold ring sweeps outward and every door in range glints. Close: an indigo ring sweeps inward and locks snap. Sustained faint glyph sheen at the area's edge. |
| Conceptualization | state | existing spheres, recoloured | Keep the entity. |
| Door Layering | event | `door_open` ×N, then `black_hole` | Fills the missing `black_hole.fx` (or removes the id): a starfield sphere with a violet accretion ring. |
| Gamma Ray Burst | event | `apprentice/gamma_beam` | White core beams from each door, a gold flash at the focus. |
| Apotheosis: All Doors Open | event | `all_doors` (world scale), `star_door` | Rings of doors opening across the sky, staged with FXStage (anticipation, impact, aftermath). |
| House of Doors | state | `apprentice/kingdom_hall` | Starfield sky, floating door frames; the sky itself is client-side. |

### 10.4 New infrastructure (flag to maintainer)
1. **Afterimage renderer** (§3 item 2): a client renderer for translucent ghosts of players and mobs.
2. **Caster-only FX** (§3 item 3), for Peephole, Recall, Pin, Positioning and Starry Eyes.
3. **Starfield material**: a scrolling star texture in `FXMaterials`, made with `tools/fx/ToolkitTextures.java`. Also used by the Cosmos plan.
4. **Door frame and crack meshes** with `tools/fx/ToolkitMeshes.java`.
5. **Spirit World transit look**: check whether `SpiritWorldEffects` / `SpiritWorldOverlay` already give the colour bands; if so, reuse them and only add the warp.

### 10.5 Priority
1. `door_open` / `door_close` (every door in the pathway at once), and the two missing files (`starfall_impact`, `black_hole`).
2. `trick_card`, `glyph_ring`, `ink_strokes`, `afterimage` (the four threads' signatures).
3. Abilities with **no visual at all**: Tumble, Wind, Telekinesis, Deafening Bang, Invisible Hand, Afterimage, Blink State, Sealing, Replicate, Miniaturize, Concealment, Secret Keeping, Worms.
4. `space_crack` + starfield, Spirit World transit, then the remaining per-ability effects.

---

## 11. Build order

1. **Fixes** (§1 list) and `apprentice.json` names and number-free descriptions. No design risk.
2. **Acting for Sequences 4–0 and rituals 3–0** (§5, §6). Progression past 4 is broken without them.
3. **Shared infrastructure:** mystical links, afterimage renderer, caster-only FX, local seal level.
4. **Low Sequences 9–6:** Way Out, the Trick Deck and Routine, Crystal Ball and Star Charts, Peephole and Companions, Record and the Grimoire. This fills the two empty Sequences and gives the early game its identity.
5. **Sequence 5–4:** Traveler's Door rework (charts, transit, bounce), Positioning, Secret Keeping move, Starry Eyes, rusty doors, Worms of Star as entities, Sealed Door.
6. **Sequence 3–2:** Wandering, touch Space Tearing, Integrate, One Exit cage, Replication, Doors to Anywhere, Starlight Seals, Miniaturize globe.
7. **Sequence 1–0:** Position authority, Seal Possibility, Door authority (replacing Seal Strengthening).
8. **Divine Kingdom** and the apotheosis rite.
9. **Later:** the Mythical Creature Form, Folklore Pages, the Astral World and Cosmos versions of Wandering and the rituals, the King of Angels buff.

VFX (§10.5) runs alongside: step 1 of the VFX priority can land with step 1 here.

---

## 12. Owner questions

1. **Trick Deck:** merge the eleven trick items into one, or keep separate items and only add the Routine?
2. **Star Charts vs chat input:** replace chat coordinates entirely, or keep chat as a fallback for Traveler's Door and Position?
3. **Secret Keeping** moves from Sequence 0 to 4 (canon). Keep the chat-name block at 0 as the Concealment authority, as proposed?
4. **Seal Strengthening:** OK to replace the server-wide value with Door: Close's local, timed version?
5. **Miniaturize:** permanent figurines for mobs only, and sanity loss instead of permanence for players. Acceptable?
6. **Sealed Door artifact** from the Sequence 4 ritual: should it be tradeable, and can it be used as a weapon (release the creature on someone)?
7. Sequence 1 ritual needs a **meteorite worldgen feature**. Add one, or use Starfall remnants as the "signalling planet"?
8. Should the **Worms of Star** sacrifice material (Star Worm Shard) feed existing crafting recipes, or new ones?

---

## 13. Risks

- **Scope.** Steps 1, 2 and 4 deliver most of the felt change; the high Sequences already have plenty and can wait.
- **Mobility abuse.** Way Out, Peephole and Door Opening are claim and base-raid risks. Everything goes through `BeyonderUtil` block checks and claims; walls held by powers stay walls.
- **Copy power creep.** Replication without pages could outshine every other pathway's kit. Keep copies weaker, cooldown-gated and slow to understand, and never for a Uniqueness.
- **Control stacking.** Seal Position, Seal Possibility, Starlight Seals, cages and the Maze all hold a target. A shared hold-immunity window may be needed.
- **Area effects.** Door: Open/Close and the apotheosis touch many blocks. Limit them to loaded chunks near players, spread the work over ticks, and respect claims and spawn protection.
- **Caster-only visuals** need a way to send FX to one viewer; until then those effects stay off rather than showing to everyone.

## Related
[[Door Pathway]] · [[Apprentice Pathway (Mod)]] · [[Spirit World]] · [[Mirror World]] · [[Astral World]] · [[Astrology]] · [[Mythical Creature Form]] · [[Abraham Family]] · [[Sailor Pathway Rework - Walking Calamity]] · [[Cosmos and Astral World - Plan]] · [[Spirit Vision Rework]]
