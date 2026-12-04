---
title: Sailor Pathway Rework - Walking Calamity
status: proposal (not approved, no code changed)
date: 2026-10-22
branch: overhaul
aliases: [Tyrant Pathway Rework, Sailor Rework v2]
tags: [lotmcraft/spec, lotmcraft/pathways, lotm/pathway/tyrant]
related: ["[[Tyrant Pathway]]", "[[Sailor Pathway Rework and VFX Plan]]", "[[Sailor Pathway (Mod)]]", "[[Lord of Storms]]", "[[Divine Kingdoms]]", "[[Mythical Creature Form]]", "[[Monster Pathway Rework - Fate Ledger]]", "[[Authority Dominion and Aspect Stripping]]", "[[Cosmos and Astral World - Plan]]"]
---
# Sailor Pathway Rework: The Walking Calamity

A design pass for the Sailor (Tyrant) pathway, checked against the `overhaul` branch on 2026-10-22 and against canon. It builds on [[Sailor Pathway Rework and VFX Plan]] (the first plan, left unchanged). That plan's **VFX section (§6) still applies** and is not repeated here; this note only adds effect ids for new abilities. This is design, not an implementation spec. Numbers are left out on purpose.

Labels: **[C]** canon, **[A]** canon idea adapted to Minecraft, **[O]** original LOTMCraft content, **[kept]** an existing LOTMCraft ability that stays as it is.

Canon sources: [[Tyrant Pathway]], [[Lord of Storms]], [[Divine Kingdoms]], [[Mythical Creature Form]], [[Uniquenesses]], [[Sea God Scepter]]. The wiki's per-Sequence ability lists come largely from Cuttlefish's 2025 posts ("Tyrant Pathway Abilities" / "Potion Formulas"), which is author canon but not in-novel text. Items the wiki marks unconfirmed are tagged *(unconfirmed)*.

Contents: [[#1. What exists today]] · [[#2. Pathway identity]] · [[#3. Systems to reuse]] · [[#4. Sequence by sequence]] · [[#5. Acting]] · [[#6. Rituals and apotheosis]] · [[#7. Divine Kingdom]] · [[#8. Mythical Creature Form hooks]] · [[#9. Interactions and counterplay]] · [[#10. New effects]] · [[#11. Build order]] · [[#12. Owner questions]] · [[#13. Risks]]

> [!important] Build the world, not the novel
> **The rules we keep from canon:**
> - A Sailor is "at sea, a mobile calamity". **Home turf** (water, rain, storm) is where the pathway is strongest, and from Sequence 4 it can *make* home turf.
> - The essence is **tyranny and savagery** (暴君), not top damage. Red Priest hits harder; the Tyrant **rules through fear**, and **resists fear and oppression**.
> - **Temper is part of the power and its price.** Rage is built, used, and at the top (Source of Wrath) costs reason.
> - **Lightning is judgement:** it paralyses, purifies, cannot be dodged, and at Thunder God level strikes beings who have left matter behind.
> - The Sequence 0 authorities are **Tyrant, Thunder (electricity and magnetism), Water, Wind, Calamity and Matter**. Every high ability below sits under one of them.
>
> **Everything else is ours**, as long as it follows those rules.

---

## 1. What exists today

Verified on `overhaul` (Java root `src/main/java/net/swimmingtuna/lotm/`). 42 ability classes in `pathway/sailor/abilities/`, traits in `SailorTraits`, rules in `SailorRules`, zones in `SailorZones`, corruption tiers in `SailorCorruption`. Passives run in `SailorTickLayer`.

| Area | State |
| --- | --- |
| Sequence 9 | No abilities, only passives: **Natural Environment** (vanilla Dolphin's Grace/Speed/Haste/Regen/Resistance/Strength while SOAKED, refreshed every tick) and Cogitation. No Illusory Scales, no fear resistance. |
| Anger | Not a resource. A rule multiplies every hit by missing health; a speed bonus grows with missing health; Raging Blows needs health under a threshold. |
| Acting | All ten `*Sequence.java` have empty acting maps. Sailors can't digest by acting. |
| Rituals | None. `ritual = null` on every Sequence; Sequence 0 falls back to the universal apotheosis rite. |
| Divine Kingdom / Mythical Form | None. The mod wiki lists both as "None". |
| Visuals | No Photon effects. `LOTMFX.LIGHTNING_PILLAR` points at a missing file. |
| Fear thread | Tyranny is a radius `applyStun`. Thunderclap stuns. Nothing in the pathway uses Awe as fear. Sequence 0 "Unshakable" strips awe/paralysis/stun every tick. |
| Corruption | 50–60% forced auto-attack, 70–80% lightning that hits allies, 80% acidic rain, 90% loss of control. This already fits "temper" well. |
| Canon gaps | Illusory Scales, Balance, Navigation, Downpour, Chain Lightning, Wrath of the Sea, Sea Master, Sound of Horror, Magnetic Pole Pull, Electromagnetic Disruption, Heavenly Punishment's real role, Dance of Thunder, Storm Hell, Source of Wrath on others, the Tyrant authority as rule. |

**Bugs found while checking** (fix regardless of this rework; they are not design questions):
- Rain Eyes reveal never fires for a Sailor caster: `SailorClass.rainEyesReveal` opens with a check that rejects Sailors (`SailorClass.java:395`). The working copy is a second implementation in `SailorTickLayer`, only at Sequence 2 and above.
- Hurricane starts as rain only; lightning and tornadoes need a left-click first. The json describes it the other way round, and with the wrong duration.
- Hurricane changes the **whole level's** weather every 40 ticks. On a server that is one player setting everyone's weather.
- Tyranny's comment says strong targets are not held, but its formula never reaches zero at Sequence 0.
- Wrath is self-only; the json says "yourself or someone else".
- Lightning branches at Sequence 3 and above in code, Sequence 4 in the json.
- Natural Environment refreshes six potion effects every tick (performance rule, and icon noise).
- `BeyonderUtil.isDivineKingdom` misses Thorn Paradise (relevant once Sailor gets a kingdom).

---

## 2. Pathway identity

Four threads run through every Sequence. Each Sequence should advance at least two.

| Thread | 9–7 | 6–5 | 4–3 | 2–1 | 0 |
| --- | --- | --- | --- | --- | --- |
| **Home Sea** (water/rain/storm is territory) | Swim, balance, scales; never lost | Underwater dominance; corrosive rain | Downpour *makes* home turf; the sea obeys (Sea King) | Calamities as weather | Water authority reaches concept-waters; the Divine Kingdom is a permanent storm |
| **Temper** (rage is power and price) | Anger meter; "Seeing Red" | Gale temper; Wrath breath | Rage feeds disasters | Source of Wrath, also imposed on others | Wrath of a god |
| **Judgement** (lightning) | Sparks only | Paralysing, purifying, undodgeable strike | Chain lightning; Lightning Storm | Magnetism, EM disruption; Heavenly Punishment, Dance of Thunder | Thunder authority |
| **Dominion** (fear in, fear out) | Fear resistance | Thunder-song awe; senses rank | Thunderclap awe; sea creatures submit | Sound of Horror | Sole Obedience; fear-faith; the kingdom |

**Overlap guard.** What Sailor is *not*:
- Not **Red Priest**: no conquest buffs, no fire, no war logistics. Sailor fire (Volcanic Eruption) stays a calamity, not a pathway theme.
- Not **Sun**: Light Transformation stays a lightning body *with mass* (canon: the Tyrant reaches near light speed with mass; the Sun is massless light).
- Not **Visionary**: Siren Song works on the spirit body through sound, not on thoughts. It never reads or rewrites minds.
- Not **Door**: travel is wind and lightning *through* the world, never through the Spirit World or space.
- Information abilities (Rain Eyes, Mirror of the Sea, Wind Sense) are *perception within home turf*, not divination.

---

## 3. Systems to reuse

Do not rebuild these.

| Need | Existing system |
| --- | --- |
| "In water or rain" | `BehaviourTraits.SOAKED` (kept by `Aspects.tickSoaked`). Home Sea reads it. |
| Areas: rains, storms, fields, kingdoms | Zones (`ability/zone/ZoneTypes`, `Zones.place`, bound or placed, `.imposes(Gate...)`, `.interactable`). Sailor already owns seven. |
| Fear, freeze, kneel | `applyAwe`, `applyFrenzy`, `applyStun`, `applyParalysis`, `forceStopMoving`, `forceAutoAttack`. |
| Teleport lock | `BehaviourTraits.TELEPORT_LOCKED` or a zone `.imposes(Gate.TELEPORT)`. |
| End possession / reveal | Clear `CoreTraits.POSSESSED`; strip `BehaviourTraits.CONCEALED` / invisibility. |
| Divination distortion | `DivinationTaskManager` thread fuzz and decoy threads, `DefenseGate` outcomes. |
| Transform scaffolding | `BehaviourTraits.TRANSFORMED` with `Form(Stage, model)`, `BehaviourTraits.upkeep`, `Aspect.MYTHICAL`. `util/Morph` for small creature forms. |
| Acting | `ActingClass` factories (`kill`, `hurt`, `explore`, `environment`, `ability`, `use`, `timedState`), `triggerDigestionOverflow` for "healthy vs compulsive" pairs. See `ActingGuide.txt`. |
| Rituals | `RitualClass.state/action/kill`, the `Gate.ADVANCE` check, `ApotheosisRite` subclass for Sequence 0. |
| Followers | `FaithUtil` (likeness, devotion, `onWitnessed*`), `Faith.SAILOR`, `FactionData` members/ranks, `OwnershipUtils`. |
| King of Angels | `BeyonderClass.kingOfAngelsBuff()` (only Bard uses it today). |
| Kingdom pieces | `sendKingdomBorder`, `refuseAreaNearSpawn`, `isDivineKingdom`, `ClientLevelMixin` sky/cloud hooks, `DivineKingdomBlockEntity` pattern. |
| Liquor | `ItemInit.HARD_LIQUOR`. Canon Sailor potions all use liquor, and Folk of Rage fights better drunk. |

**New shared infrastructure this design needs** (flag to the maintainer; each is reusable beyond Sailor):
1. **A flight gate.** Today flight limits are hard-coded multipliers in `FlyingLayer`. Tyranny, the kingdom and Wind Binding all want "cannot fly". A `Gate.FLY` (or a GROUNDED behaviour trait) read by `FlyingLayer` would serve every pathway.
2. **Local storm weather.** A zone-driven, per-viewer rain/storm look and sky dimming, through a generic branch in `ClientLevelMixin` rather than a third pathway-specific one. It replaces level-wide `setWeatherParameters` calls.
3. **Zone-aware divination distortion.** Let a zone feed the thread-fuzz term or force decoys when a thread crosses it, so "distort, don't block" is possible.
4. **An Anger value** stored as trait grant data or an attachment (no new persistent tags).

---

## 4. Sequence by sequence

Every existing ability stays unless a line says otherwise.

### Seq 9: Sailor — *the sea accepts you*
- **Home Sea** [A] *(replaces the Natural Environment potion buffs)*: while SOAKED the Sailor moves, swims and fights better. It is a steady attribute buff with no potion icons, and it grows at Sequences 7, 5, 4 and 3, where it changes in kind (see those Sequences). Swimming freely and staying underwater a long time come from the existing water breathing.
- **Illusory Scales** [C] *(new passive)*: hidden scales soften every blow a little, more in water. They also make the Sailor **slippery**: pulls, drags, leashes and grabs hold them for less time. The scales grow with every Sequence and change in kind at 5 and 4.
- **Balance** [C] *(new passive)*: the Sailor keeps their footing on boats and in storms, and takes less knockback while soaked.
- **Fear Resistance** [C, unconfirmed]: Awe and Frenzy last less on a Sailor. This is read through the central appliers so Sin-Bearing still works.
- Cogitation [kept].

### Seq 8: Folk of Rage — *facing one is like facing a storm*
- **Anger** [C] *(rework)*: a real meter. It fills from hits **landed and taken**, faster while drunk on liquor, and drains out of combat. Anger raises strength and speed. Missing health stops being the source; the existing missing-health damage rule goes away.
- **Raging Blows** [C]: spends Anger instead of needing low health (canon: it must be charged with built-up hits). Its mechanics stay.
- **Seeing Red** [O] *(the temper's price)*: at full Anger the Sailor can't use precise tools such as Projectile Control until they vent it, either with a Raging Blow or by letting it drain.
- **Projectile Control** moves to Sequence 7 [C] (Seafarers judge distance well enough to throw blind). Owner question: existing players.

### Seq 7: Seafarer — *never lost at sea*
- **Navigation** [C] *(new, a cast plus a passive)*: an intuitive sense of magnetic fields, currents and clouds.
  - Cast: shows a heading toward the Sailor's spawn or bed and toward the nearest ocean structure.
  - Passive: a short warning before a thunderstorm arrives.
  - These are one-off checks, never per-tick scans.
- **Projectile Control** arrives here [C]: thrown and fired projectiles curve toward the target. Same ability, new Sequence.
- **Water Manipulation**: Push, Pull and Drown [kept] already match canon: the azure wave, and the water film that suffocates. Add **Tidewash** [C] as a fourth mode, a weak healing water that cleans: it washes off poison and burning and puts out fire.
- Enable Lightning [kept, O]: sparks on water bolts. Canon lightning starts at Sequence 5; this is an accepted early taste.
- **Home Sea step:** at sea the Sailor's calculation sharpens; projectile accuracy and judging distance improve while soaked.

### Seq 6: Wind-blessed — *be like the wind, irritable from time to time*
This is the thin Sequence today. Canon gives it a full wind kit and the first mid-pathway temper beat.
- **Gale Temper** [A] *(new passive, the temper's middle beat)*: Anger feeds the wind. While angry, wind abilities recover faster and gliding is faster. Wind-blessed acting is literally "irritable".
- **Wind Manipulation** gains two canon modes:
  - **Gale** [C]: a pressure wave from the body that throws back everything nearby.
  - **Seize** [C]: pulls a loose item or a light entity into the hand. It doesn't disarm.
- **Spiral Wind Fists** [C]: the existing unarmed melee bonus rule gets its canon name and description (wind spiralling on the hands for penetration).
- **Wind Sense** [kept] adds **Eavesdrop** [C]: revealed beings' footsteps and voices give away their position, like a sculk pulse. It never relays chat text.
- Glide [kept, C: works even when a Judge has Prohibited flight → it should ignore Judge flight bans]. Wind Blade, Flight dash and Wind Cushion [kept].

### Seq 5: Ocean Songster — *the storm's heart*
- **Lightning Strike** [C] *(rework of Lightning Target)*: silver-white lightning that **paralyses** (even shadow creatures) and **purifies** (extra harm to undead and evil spirits). It **cannot be dodged**: dodge passives don't apply, so it can only be avoided in advance. On a miss it spreads through water and metal as electric snakes. Paralysis replaces the explosive burst.
- **Lightning Arrows** [C] *(Enable Lightning upgrade)*: arrows and tridents the Sailor fires carry a sky-bolt.
- **Siren Song** maps to canon's four song branches:
  - Strengthen [kept, C: song that boosts one's own burst].
  - Stun → **Daze** [C]: dazes the spirit body.
  - Harm → **Song of Fury** [C]: Frenzy instead of plain mental damage. "Kill the singer and destroy everything."
  - Weaken → **Thunder Song** [C]: imitated thunder that inflicts Awe.

  All songs are a spirit-level exchange, so blocking sound or deafness doesn't stop them [C].
- **Wind Binding** [C] *(new Wind mode)*: spiralling wind briefly restrains a target, who can't move or fly.
- Water Sphere [kept, C: water curtain/sphere]. **Acidic Rain** [kept, C: corrosive rain].
- **Slick Water** [C, optional]: a frictionless fluid that makes enemies slide. Low priority.
- **Home Sea step, underwater dominance** [C]: underwater, the Sailor suffers no mining or attack penalty and takes much less from beings below Demigod.
- **Illusory Scales step** [C]: once in a while the scales surface and shatter to stop a killing blow, as with Siatas.

### Seq 4: Cataclysmic Interrer (Demigod) — *disasters answer*
- **Downpour** [C] *(new, the heart of the rework)*: a torrential rainstorm zone centred on the Sailor.
  - Everyone inside counts as soaked, so it is Home Sea for the Sailor and allies.
  - It weakens fire abilities.
  - It **distorts** perception and divination into the area. This is "blocks perception" in canon, adapted as distortion: fuzzier threads and decoys, not a hard wall.
  - It is local weather (new infrastructure 2), never the level's weather.
- **Hurricane** [C]:
  - Left-click switches **Guided** (steered) and **Wild** (it roams on its own) instead of toggling the weather.
  - It cuts sight-based mystical connections inside it: marks and lock-ons made by sight drop.
  - It no longer changes the weather. The rain comes from Downpour.
- **Earthquake** [C]: the ground splits along fissure lines from the Sailor, blocks shake in place, and lava wells up in the cracks at high digestion. No stones launch upward. Fissures and lava are temporary and restore.
- **Chain Lightning** [C]: lightning jumps from target to target, not in random branches. This aligns code and json on Sequence 4.
- **Melody of Death** [C] *(Siren upgrade)*: nearby Sealed Artifacts are suppressed while the song lasts. Alger used it on two Grade-1 artifacts.
- **Roar** [kept, C: a wave able to capsize a ship]: it also throws targets out of boats and off mounts.
- Tsunami and Tsunami Seal [kept; seal is O], Tornado [kept], Windblade Legion and true flight [kept, C].
- **Senses Rank** [C] *(passive)*: Wind Sense shows whether a revealed being is stronger, equal or weaker. This is information only.
- **Illusory Scales step: Scale Armor** [C]: a visibly stronger defence.
- **Mythical Creature Form, incomplete** [C]: a hook only (§8).

### Seq 3: Sea King (Saint) — *the sea is a kingdom*
- **Home Sea step, sea dominion** [C]: in their waters (a large body of water or their own Downpour), a Sea King overwhelms same-Sequence Demigods. Within home turf they win equal-strength clashes. They walk the seabed freely.
- **Wrath of the Sea** [C] *(new, Sea authority)*: mark a target and the sea rejects them.
  - In or near water: currents drag them, they cannot swim up, sea creatures attack them, and waves rise against them.
  - In Downpour: the rain itself strikes them.
  - It is authority, not damage: it makes the environment the enemy.
- **Sea Master** [C] *(new item; split out of Rain Eyes)*:
  - Command sea creatures: the existing on-hit fish ramming becomes an active command.
  - Briefly **turn into a sea creature** for fast swimming and a bite, through `util/Morph`. This is *not* the Mythical Creature Form.
  - **Mirror of the Sea** [C, later]: calm water shows recent past scenes of the area, such as who passed and what fought there. Information gathering, not authority.
- **Rain Eyes** [C] keeps only detection: inside Downpour or natural rain every raindrop is an eye and reveals Beyonders (fix the bug). Outsiders who pry into the rain get a blurred view.
- **Thunderclap** [C] *(Sonic Boom shift mode)*: inflicts **Awe** on minds and spirit bodies instead of a stun. This brings the fear thread into the pathway's mid-high Sequences.
- **Lightning Storm** [kept, C: a hurricane breaking into a lightning storm]. Destructive Water Drops [kept, C unconfirmed]. Raging Blows needs less Anger [kept].
- Tsunami grows into a sea rise that floods the coast, temporarily [C].

### Seq 2: Calamity (Angel) — *a natural disaster with a will*
- **Sound of Horror** [C] *(new)*: a roar over a huge area.
  - Weaker beings are filled with horror: they suffer Awe and flee, and much weaker ones briefly cannot attack the Sailor.
  - Sealed Artifacts in range shudder and are suppressed.
  - Equal or stronger beings only hear it, and everyone in range learns a Calamity is present.
- **Source of Wrath** [C] *(Wrath rework)*: on self **or imposed on a target**, wrath lifts power to about the next Sequence for a while.
  - The price is reason: forced attacks, Frenzy-like control loss.
  - On an ally it is a dangerous buff; on an enemy it makes them rage uncontrollably.
  - It doesn't raise status or Sequence for gates.
- **Magnetic Pole Pull** [C] *(new; takes the pull from Matter Acceleration Entities)*: push, pull or spin a target, or build a **lightning cage** that pins them.
- **Electromagnetic Disruption** [C] *(new)*: jams information over a region.
  - Long-range communication abilities fail.
  - Divination into or out of the region is heavily distorted.
  - Redstone signals inside flicker.
- **Siren step: Song of Grief** [C]: songs force grief-filled memories and push the target toward losing control (sanity loss through `SanityUtil`).
- Calamity Incarnation Storm and Tornado [kept, C: Storm Incarnation]. Extreme Coldness [kept, C: Descent of Calamity freeze]. Volcanic Eruption [kept, O]. Lightning Ball [kept, O].
- **Mythical Creature Form, complete** [C]: a hook only (§8).

### Seq 1: Thunder God — *the punishment cannot be refused*
- **Heavenly Punishment** [C] *(Lightning Pillar rework)*: a sky-bolt of disintegration, purification and destruction.
  - Against everyone: it **cannot be refused**. Barrier fields, redirection and dodges don't apply, though Sin-Bearing still does.
  - Against Darkness, Death, Corruption and Filth: much stronger.
  - Against beings in Conceptualization, Symbolization or light and information forms: it hits them and briefly locks them out of other domains (teleport lock, no escape into another form).
- **Dance of Thunder** [C] *(new)*: invisible thunder that destroys information. It dispels concealment, illusions and misdirection, cuts divination threads and marks, and unravels information-made constructs in an area. It is the counter to information pathways.
- **Storm Hell** [C] *(new; the partial kingdom)*: a long-lasting storm over a region (Calamity plus Wind) that keeps going without the Thunder God's attention. Canon Angels make *partial* kingdoms, so this is the Sequence 1 step toward §7.
- **Incarnation of Light** [C] = Light Transformation [kept]: canon matches already.
- **Roar of the Thunder God** [C] *(Roar upgrade)*: travels at lightning speed, inflicts horror and Awe, and is strongest against Darkness, Death and Filth.
- **Ocean of Lightning** [C] moves here from Sequence 0 (canon puts it at Thunder God). Owner question.
- Divine-Wrath (named in chat, call lightning) [kept, O]. It echoes the canon Forsaken Land detail that saying "Leodero" calls lightning. Star of Lightning, Lightning Ball Absorb and Matter Control [kept, O]. Lightning immunity rule [kept].

### Seq 0: Tyrant — *King of Kings*
- **Tyranny = Sole Obedience** [C] *(rework: rule, not radius)*. Who is affected decides what happens, not the distance:

  | Who | Effect |
  | --- | --- |
  | Weaker beings (Sequence 3 and below) | **Kneel**: they can't move, fly or teleport, and can't attack the Tyrant |
  | Angels (Sequences 2–1) | A thunderclap **freezes** them for a moment, then they can't fly for a while |
  | Possessors and the invisible, any Sequence below 0 | Possession ends; invisibility and concealment are stripped |
  | Another Sequence 0 | Pressure only: they know the Tyrant is there |

  No damage. This needs the flight gate (infrastructure 1).
- **Unshakable** [kept]: the capstone of fear resistance.
- **Matter** [C]:
  - Matter Acceleration Blocks and Self become **one item with modes**, plus the Tyrant Field barrier [kept].
  - The Self dash keeps its mass; it is never light.
  - New mode **Matter Wave** [C]: accelerated particles in a line, seen as points of light carrying a storm. It is distinct from Magnetic Pole Pull (Sequence 2), not a bigger version of it.
- **Water authority** [C]: reaches any water concept. Hooks for later:
  - Wading into Monster's River of Fate zone.
  - Visionary's Sea of Collective Subconscious.
  - The Chaos Sea.

  Each becomes an interaction rule in `SailorRules` keyed by aspects, never a reference to the other pathway.
- **Thunder authority** [C]: Dance of Thunder and Electromagnetic Disruption reach their full size.
- **Calamity authority** [C]: Storm Seal [kept] is canon. The Lord of Storms banished Bethel Abraham into an endless storm.
- **Wind authority** [kept].
- **Honorific Name** [C]: "king of the skies, emperor of the seas, lord of calamity, god of storms". Wire it to the existing honorific system, so praying with it reaches the Tyrant.
- **Divine Kingdom: Chasm of Storms** (§7).
- **King of Angels buff** [O]: a Sequence 1 holding the Tyrant Uniqueness gets **Storm Crown**: rain anywhere counts as Home Sea, and their storms last longer. It plugs into `kingOfAngelsBuff()`.

---

## 5. Acting

Canon gives acting only for Sequences 7 and 6. The rest are [O], written from each Sequence's name.
- **Digestion** is acting the part.
- **Immersion** is the same act's **shadow**: the archetype leaned on too hard.
- **Overflow** marks a "healthy in moderation, compulsive in excess" pair on one id.

Every entry uses an existing `ActingClass` type. There are no per-tick scans.

| Seq | Digestion | Immersion (the shadow) |
| --- | --- | --- |
| 9 Sailor | Swim or sail far across ocean biomes (`explore` ocean chunks, once each) · Weather a thunderstorm at sea (`environment`: at sea, storm, survived) · Catch fish or loot from the sea (`use` fishing rod catches) | Stay underwater until near drowning, again and again (`timedState` low air) · Refuse to leave the water (`timedState` long submerged) · **Overflow:** sailing into storms recklessly (same id as the storm entry) |
| 8 Folk of Rage | Win a fight after taking heavy damage (`kill` while low) · Land many hits in a row (`hurt` streak) · Drink liquor before a brawl (`use` HARD_LIQUOR, then a fight) | Pick fights with the weaker (`hurt` far-weaker targets) · Hit an ally in rage (`hurt` ally) · **Overflow:** drinking (same id as the liquor entry) |
| 7 Seafarer [C] | Discover a new ocean biome or structure (`explore`, once each) · Travel far from your spawn by sea (`explore` distance) · Read a storm before it hits (Navigation warning, then survive the storm) | Never return home (`timedState` long time without visiting your bed) · Get lost in the Spirit World or Nether looking for routes (`explore` non-ocean dimensions) · **Overflow:** using Navigation (`registerAbilityDigestionOverflow`) |
| 6 Wind-blessed [C] | Cover long distances gliding or flying (`timedState` airborne) · Strike back right after being hit (`hurt` within a short window after being hurt) · Ride a storm's wind (`environment`: airborne in rain or a storm) | Lash out at the harmless (`hurt` passive mobs or villagers) · Never stand still (`timedState` constant movement) · **Overflow:** Gale Temper triggers |
| 5 Ocean Songster | Sing to sea creatures (Siren Song near water mobs) · Win a fight with a song active (`kill` while singing) · Strike an undead or evil spirit with lightning (`kill` undead with lightning) | Sing Fury on the harmless (`ability` song on villagers) · Sing until hoarse (`registerAbilityDigestionOverflow` on Siren Song) · Fight only underwater, fleeing land (`timedState`) |
| 4 Cataclysmic Interrer | Fight inside your own Downpour or Hurricane (`kill` in your zone) · Cause a disaster at sea (Tsunami or Earthquake used over ocean) · Endure a storm to its end (`timedState` in rain) | Bring a disaster down on a village (`ability` used near villagers) · Unleash a Wild Hurricane and lose track of it (Wild mode use) · **Overflow:** calling calamities (`registerAbilityDigestionOverflow` on calamity abilities) |
| 3 Sea King | Subdue Guardians and Elder Guardians (`kill`) · Command sea creatures in battle (Sea Master used, then a kill) · Answer prayers or protect a sea region (Faith hook, later) | Kill sea creatures for nothing (`kill` passive water mobs) · Command creatures to their deaths (commanded creature dies) · **Overflow:** Wrath of the Sea |
| 2 Calamity | Make many beings flee in fear (Sound of Horror affects many) · Strike during a thunderstorm (`kill` in a storm) · End a disaster you started before anyone dies (cancel a calamity, no villager deaths) | Spread fear among the innocent for its own sake (Sound of Horror near villagers) · Impose Source of Wrath on allies (`ability` on an ally) · **Overflow:** Source of Wrath on yourself |
| 1 Thunder God | Strike beings in concept or symbol forms (Heavenly Punishment hits a concept-form target) · Smite the Corrupt, Dark or Undead (`kill` with Heavenly Punishment) · Break an enemy's information (Dance of Thunder strips concealment or a thread) | Smite those who only spoke your name (Divine-Wrath on non-hostiles) · Strike the weak with Heavenly Punishment (`kill` far-weaker targets) · **Overflow:** Storm Hell kept running |
| 0 Tyrant | Command followers who obey out of fear (fear-faith NPCs follow an order) · Make enemies kneel (Tyranny holds hostile beings) · Hold the kingdom against an intruder (§7) | Rule your own allies by fear (Tyranny or Sound of Horror on allies) · Demand kneeling from the harmless (Tyranny on villagers) · **Overflow:** Tyranny |

Sequence 0 should never fully digest (canon), so its entries pay out slowly by design.

---

## 6. Rituals and apotheosis

Advancing into Sequences 5 to 0 needs the ritual (`Gate.ADVANCE`). Each ritual must be doable with the powers of the Sequence *below* it.

| Into | Canon | LOTMCraft version | Type |
| --- | --- | --- | --- |
| 5 | Drink inside an Obninsk's belly, muffling the sea's voices | **Drink inside an Ocean Monument, fully submerged**, after slaying its Elder Guardians: the belly of the sea's great beast. | STATE (inside the monument, submerged) |
| 4 | Cause an earthquake and tsunami, drink inside them, endure until they end | **Make a sea calamity with your own Sequence 5 powers** (Acidic Rain and Lightning over open ocean, during a thunderstorm), drink inside it, and stay in it until it ends. | ACTION, limited time |
| 3 | Raise a stone tower from seabed to surface by your own power, subdue every strong creature within 300 nautical miles | **Build a stone pillar from the ocean floor to the surface by hand**, then slay every Elder Guardian within a wide radius of it. The pillar is remembered as your **Sea Seat** (used by §7). | ACTION (tracker shows progress) |
| 2 | Cause a disaster striking a million people; appear at their peak fear and stop it alone | **Hold a calamity over a populated village** (many villagers or Faith NPCs witness it, through `FaithUtil` witnesses) until their fear peaks, then end it yourself before most die. Drink while the fear is still fresh. | ACTION, limited time |
| 1 | Use lightning to wreck three Sequence 2 → 1 rituals; a Sequence 0 rite counts as all three | **Interrupt three advancements with lightning**: another Beyonder's advancing window or apotheosis (`ApotheosisRite.interrupted` already exists; one apotheosis counts as all three). Singleplayer fallback: slay three Angel-level beings with lightning as the killing blow. | ACTION |
| 0 | 100k+ followers who obey out of fear; challenge a True God and survive; drink before the followers | **Gather fear-faith followers** (Faith.SAILOR NPCs converted by witnessing your calamities, plus faction members under you), **survive a fight with a Sequence 0**, then drink with followers present. It ties into factions; design it with them. | STATE plus a tracker |

**Storm Apotheosis** [A] *(custom `ApotheosisRite`, replacing the universal fallback)*:
- **Conditions:** the rite happens at sea under a storm, the Sailor's own Downpour or a natural thunderstorm, with fear-faith followers in range. `conditionsHold` checks the storm and the sea.
- **Phenomena:** the sea rises, a gathering storm darkens the sky (infrastructure 2), and lightning circles the ascendant. Every Sequence 0 senses the storm.
- **On finish:** the storm becomes the seed of the Chasm of Storms at the ascendant's Sea Seat.
- **On failure:** the storm turns on the ascendant.

---

## 7. Divine Kingdom: Chasm of Storms → Dreadful Heaven

Canon: the Tyrant kingdom fuses the Tyrant, Thunder and Calamity authorities.
- On the ground it was the **Chasm of Storms** on Pasu Island (Thunder and Calamity).
- Raised into the Astral World it became the **Paradise of Dread**, "**Sole Obedience to the Storm**", where the Tyrant authority dominates.

Canon gives it two states, so the mod does too.

### 7.1 Chasm of Storms (Sequence 0, now)
A Sequence 0 toggle that raises the kingdom at their **Sea Seat** (the Sequence 3 ritual pillar) or where they stand at sea. It is a placed zone that grows to full size, in the Thorn Paradise style but built on the newer zone system.

| Layer | Effect |
| --- | --- |
| **The storm** | A permanent local storm: rain, a dark sky and cloud ceiling (infrastructure 2). Everything inside is Home Sea for the owner and their followers. |
| **Thunder answers** | The owner's lightning is cheaper and faster inside. Intruders who attack the owner draw a bolt of judgement. |
| **Calamities roam** | Hurricanes and waterspouts wander the kingdom's edge by themselves, hitting intruders, never followers. |
| **Sole Obedience** *(the rule)* | Beings weaker than the owner may **kneel** (crouch and don't attack) and are spared. Those who defy the storm (attack, fly or cast against the owner) are struck, and the wind refuses them flight. Kneeling repeatedly turns an NPC's likeness into fear-faith, so **the kingdom makes its own followers** and followers feed the kingdom's reach. |
| **Information** | Divination into the kingdom is distorted. Electromagnetic Disruption is always on at the edge. |
| **The owner** | Empowered inside (`empowers` / `inDomainOf` style hooks), ignores the kingdom's own calamities, and senses everything that enters. |

Limits:
- Sequence 0 only.
- Spawn protection (`refuseAreaNearSpawn`).
- Terrain changes restore.
- Shadow-world separation holds.
- Costly work runs on a slow zone period.
- The sky effect is per viewer, inside the border only.
- It is added to `isDivineKingdom` so it can't be stolen, scribed or grazed.

Counterplay: another Sequence 0's kingdom contests overlapping ground, and Sun light can break the cloud ceiling for a time. Leaving is always possible on foot or by boat (no soft-lock).

### 7.2 Storm Hell (Sequence 1, the partial kingdom)
Canon Angels raise partial kingdoms. Storm Hell (§4, Seq 1) is the Thunder God's: the storm and the roaming calamities without Sole Obedience, for a limited time.

### 7.3 Dreadful Heaven (future hook)
When the Astral World exists ([[Cosmos and Astral World - Plan]] §3.6), the Chasm can be **raised** into it as a pocket kingdom (`PocketDimensionBounds`). There the Tyrant authority leads:
- Weaker beings who enter are filled with Awe on arrival.
- Followers can pray from anywhere.
- The owner hears them through the Honorific Name.

Canon flavour: the Orthodox gods raised their kingdoms to mend the cracked barrier, which fits that plan's barrier-mending idea. **Design hook only; nothing is built until the Astral World is.**

---

## 8. Mythical Creature Form hooks

The mod has no Mythical Creature Form system yet, so this section only reserves the hooks.

Canon: **a gigantic octopus with thick, terrifying tentacles, wrapped in silver-white lightning**. It is incomplete at Sequence 4 (only if the user ignores the consequences) and complete at Sequence 2.

Reserved now:
- **The trait.** A future `SailorTraits` entry in the TRANSFORMED family with `Form(Stage, model)` data: `INCOMPLETE` from Sequence 4 and `FULL` from Sequence 2, paid with `BehaviourTraits.upkeep`. Its hits carry `Aspect.MYTHICAL`. Nothing in the abilities above depends on it.
- **The cost.** Sequence 4 use is opt-in and raises corruption through `addCorruption`, matching canon "ignores the consequences".
- **Canon form rules to implement later** ([[Mythical Creature Form]]):
  - Viewers below Sequence 4 are corrupted and take on pathway traits.
  - Same-pathway, same-Sequence users are suppressed.
  - A True God can slowly change their form.
- **Keep apart:**
  - Sea Master's sea-creature transformation (Sequence 3) is a utility morph, not the Mythical Creature Form.
  - Corruption's loss-of-control result *could* later spawn an octopus-like aberration. That is an inference, not canon, so it is only an idea.
- **Sequence 0 Aquatic Life** [C] makes creatures more octopus-like. It is flavour for Sea Master at Sequence 0 once forms exist.

---

## 9. Interactions and counterplay

All of these are rules in `SailorRules` keyed by aspects and trait families. None of them names another pathway.

| Against | Interaction |
| --- | --- |
| Fire (Red Priest, Sun fire, Volcanic) | Downpour and the kingdom weaken fire abilities. |
| Undead, evil spirits, Darkness, Death, Filth | Purifying lightning from Sequence 5; Heavenly Punishment and the Thunder God's roar are strongest here. |
| Conceptualization, Symbolization, light forms | Ocean of Lightning strips them [kept]; Heavenly Punishment hits them and locks them out of escape. |
| Concealment, illusions, divination threads | Dance of Thunder destroys them; Downpour and Electromagnetic Disruption distort incoming divination. |
| Possession, invisibility | Tyranny ends and strips them [C]. |
| Sealed Artifacts | Melody of Death (Sequence 4) and Sound of Horror (Sequence 2) suppress them. |
| Sound blocking, deafness | Doesn't stop Siren Song (spirit-level). |
| Fear and awe on the Sailor | Shorter from Sequence 9, gone at Sequence 0 (Unshakable). |
| The Sailor's own weakness | Away from water and rain, Home Sea is gone, and a Sailor in a desert at noon is a much smaller storm. Seeing Red and Source of Wrath cost control. Lightning still hurts allies at a reduced rate [kept]. |

Allies are filtered before every applier, and the shadow world never interacts with anything outside it.

---

## 10. New effects

The shared kits and per-ability effects from [[Sailor Pathway Rework and VFX Plan]] §6 still apply. Effects for abilities that are new in this note:

| Ability | Type | Effect id | Look |
| --- | --- | --- | --- |
| Illusory Scales shatter | event | `sailor/scales_shatter` | Blue pixel scales surface and burst off the body. |
| Tidewash | event | `sailor/tidewash` | Soft azure light washing over the target. |
| Gale / Seize | event | reuses `sailor/sound_rings` (wind tint) | A pale pressure ring; a thin pull streak. |
| Wind Binding | state | `sailor/wind_bind` | Spiralling white wind bands around the target. |
| Navigation | event | `sailor/compass_glint` | A brief blue needle of light pointing the way (caster only). |
| Downpour | state | `sailor/downpour` (already planned) | Heavy rain sheet, low cloud ceiling. |
| Wrath of the Sea | state | `sailor/sea_reject` (already planned) | Dark currents around the marked target. |
| Sound of Horror | event | `sailor/horror_wave` | One huge dark-blue ring with a deep shake. |
| Magnetic Pole Pull / lightning cage | state | `sailor/magnet_field`, `sailor/lightning_cage` | Field lines bending; a cage of arcs. |
| Electromagnetic Disruption | state | `sailor/em_static` | Faint crawling static at the region's edge. |
| Dance of Thunder | event | `sailor/thunder_dance` | Nearly invisible: only a ripple and the pop of broken effects. |
| Heavenly Punishment | event | `sailor/lightning_pillar` (id exists) | As planned, plus a white disintegration flash. |
| Tyranny (kneel) | state | `sailor/kneel_pressure` (already planned) | Downward pressure lines over each kneeling target. |
| Chasm of Storms | state | `sailor/kingdom_storm`, `sailor/kingdom_wall` | A cloud wall at the border; the sky effect is client-side. |

---

## 11. Build order

1. **Bug fixes** (§1 list) and `sailor.json` descriptions without numbers. No design risk.
2. **Acting and rituals** (§5, §6). Progression is broken without them.
3. **Shared infrastructure:** the flight gate, local storm weather and sky, zone-aware divination distortion, and Anger storage.
4. **Low Sequences 9–6:** Home Sea, Illusory Scales, Balance, Fear Resistance, Anger, Navigation, the new wind modes. These are cheap and make the early game feel like the pathway.
5. **Sequence 5–4 core:** Lightning Strike rework, Siren mapping, Downpour, Hurricane modes, Earthquake rework, Chain Lightning.
6. **Sequence 3–2:** Sea Master split, Wrath of the Sea, Thunderclap awe, Sound of Horror, Source of Wrath, Magnetic Pole Pull, Electromagnetic Disruption.
7. **Sequence 1–0:** Heavenly Punishment, Dance of Thunder, Storm Hell, Tyranny rework, Matter consolidation.
8. **Divine Kingdom** (§7.1) and Storm Apotheosis.
9. **Later:** Mirror of the Sea, Melody of Death, the Mythical Creature Form (§8), Dreadful Heaven (§7.3), the Water authority's concept-water rules, and the King of Angels Storm Crown.

The overhaul plan schedules none of this. It fits after Phase 10, when each pathway's owner takes over its abilities, apart from steps 1 and 3, which can land earlier.

---

## 12. Owner questions

1. Move **Projectile Control** from Sequence 8 to 7, and **Ocean of Lightning** from 0 to 1, to match canon? Both change what existing characters have.
2. Should the **Anger** meter replace the missing-health damage rule completely, or keep a small low-health bonus?
3. Siren Song: rename Harm/Stun/Weaken to **Fury/Daze/Thunder Song**, or keep the names and only change the effects?
4. Should the Sequence 4 ritual allow "a calamity of your own Sequence 5 powers" as written, or require a natural thunderstorm only?
5. Sequence 1 and 0 rituals need other players or Sequence 0 opponents. Are the singleplayer fallbacks acceptable, and does the mod have Sequence 0 NPCs to fight?
6. Is the **flight gate** acceptable as shared infrastructure, and which other pathways would use it?
7. Should the **Chasm of Storms** need the Sea Seat (the Sequence 3 pillar), or may it rise anywhere at sea?
8. Should fear-faith be its own kind of Faith, or the existing `Faith.SAILOR` gained through witnessing calamities?

---

## 13. Risks

- **Scope.** This is close to a full pathway rebuild. Steps 1–2 and 4 deliver most of the felt change; the rest can wait.
- **Area effects on servers.** Downpour, Sound of Horror, Electromagnetic Disruption and the kingdom are large-area effects. They need slow zone periods, membership tracked by the zone, and per-viewer visuals, never level-wide weather or per-tick scans.
- **Griefing.** Earthquake lava, Tsunami floods and kingdom terrain must restore, and respect claims and spawn protection.
- **Fear stacking.** Sound of Horror, Thunderclap, Thunder Song and Tyranny all apply control. Diminishing returns or a shared fear immunity window may be needed so a Calamity can't lock a player forever.
- **Faith loop abuse.** Kneeling to gain followers could be farmed with villagers. It needs a cap or diminishing returns per NPC.
- **Canon certainty.** Several abilities come from author posts rather than the novel, and Fear Resistance and Destructive Droplet are unconfirmed on the wiki. They are labelled, so they can be cut without breaking the structure.

## Related
[[Tyrant Pathway]] · [[Sailor Pathway Rework and VFX Plan]] · [[Sailor Pathway (Mod)]] · [[Lord of Storms]] · [[Divine Kingdoms]] · [[Mythical Creature Form]] · [[Uniquenesses]] · [[Sea God Scepter]] · [[Monster Pathway Rework - Fate Ledger]] · [[Authority Dominion and Aspect Stripping]] · [[Cosmos and Astral World - Plan]]
