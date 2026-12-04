---
title: Moon Pathway Implementation Draft
status: draft
date: 2026-10-15
branch: claude/moon-pathway-implementation-840f83 (design targets the ability-rework framework)
tags: [lotmcraft/spec, lotm/pathway/moon]
---
# Moon Pathway: Implementation Draft

How the Moon (Apothecary) pathway would go into LOTMCraft on the rework framework. It's a starting point for owner decisions, not a final spec. Canon source: [[Moon Pathway]]. Format follows [[Hunter Pathway Implementation Draft]].

Labels: **[C]** canon, **[A]** canon idea adapted to Minecraft, **[O]** original LOTMCraft content.

> [!important] Build the world, not the novel
> The rules stay canon: the pathway grows from **medicine → taming → the vampire body → moonlight → summoning → life → beauty**. From Seq 7 the Beyonder is **a different species** with a fatal heart, a weakness to sunlight and purification, and a hunger for spirit-rich blood. Its power is drawn from **the Moon**, so it is stronger at night, under a full moon and above all under a crimson moon. Sanguine houses, the Rose School and the Church of the Earth Mother are inspiration only. Any player can found a Sanguine house, sire their own bloodline and build their own moon cult.

## 1. Where the pathway stands today

A shell. Nothing can be cast.

| Piece | State | Where |
|---|---|---|
| Pathway class, names, IDs, stats | Exists. `getColorFormatting` is DARK_GREEN (see Q1) | `beyonder/ApothecaryClass.java` |
| Ten sequence classes, linked 9→0 | Exist. Acting maps empty, no rituals | `beyonder/pathway/apothecary/*Sequence.java` |
| `getItems` | Only `ALLY_MAKER` at Seq 9 | `ApothecaryClass.getItems` |
| `applyAllModifiers`, `add/removeAllEvents`, `sanityEvent` | Empty | `ApothecaryClass` |
| Corruption layer | Exists | `LayerClasses/ApothecaryCorruptionLayer.java` |
| Pathway JSON | Seq 9 Cogitation, Seq 2 Angel's Flight | `assets/lotm/pathways/apothecary.json` |
| Characteristics, potions | Models exist | `models/item/characteristics/apothecary_*` |
| **Crimson moon world event** | Exists: rolls 1 in 20 at dusk, lasts one night, synced to all clients, red moon texture | `world/worlddata/CrimsonMoonData`, `BeyonderUtil.isCrimsonMoon`, `CrimsonMoonCommand`, `textures/environment/crimson_moon_phases.png` |
| Ability folder, states, reactions | **None** | |
| Pathway id | `apothecary` everywhere | Keep the id (saves depend on it). Display name can become "Moon" (Q1). |

The crimson moon already in the world is the single best hook this pathway has. Most of the design below reads it.

## 2. Pathway identity

The Moon is about **life under the moon: you heal it, tame it, drink it, summon it and finally create it.** Other pathways kill; the Moon pathway *keeps things* — servants, beasts, summons, a bloodline — and is at its peak at night.

Design pillars, by tier:
- **9–8: The healer and the tamer.** Herbal remedies, plant growth, reading and taming animals. The most "support" start in the mod.
- **7–6: The vampire alchemist.** A new body (Blood, regeneration, weaknesses), darkness spells, Blood Servants, and brewing one-shot Mystical potions.
- **5–4: The moon mage.** Moonlight becomes a resource and a battlefield: Full Moon field, moonlight travel, substitutes, the Gaze of Darkness.
- **3: The summoner.** The Door of Summoning and contracts with things from the spirit world.
- **2–0: Life, Beauty, Moon.** Healing and lifespan as authority, beauty that breaks minds, and changing the colour of the moon itself.

The one-sentence pitch: **the Moon pathway is weak at noon and terrifying at midnight, and it never fights alone.**

### Overlap guard

| Other pathway already has | The Moon must not copy it. Instead it gets |
|---|---|
| Sleepless / Secrets Supplicant darkness (`Darkness`, `DarknessDomain`, Night Domain) | Moon darkness is **spells, not a domain**: chains, claws, wings, black flame, bats. It never makes "night" and never smothers casting. It *reads* night; Sleepless *makes* it. |
| Seer Paper Substitute (see [[Seer Pathway Implementation Draft]]) | The Moon Paper Figurine only works **under moonlight** (real or field), also blocks soul attacks [C], and is made from moonlight on the spot rather than carried paper. One charge, long cooldown. |
| Corpse Collector undead (`SummonUnderworldHelpers`, `SoulControl`) | Shaman King's corpses rise **only inside a flooded-spirituality zone and only for its duration**; no permanent undead army. Permanent followers are Blood Servants and contracts, which are living or spirit-world beings. |
| Spectator mind control (`Hypnosis`, `BattleHypnotism`) | Moon control is **of living bodies through blood and taming**, not of minds. Players are never fully controlled before Seq 1, and then only lower Sequences answering a summons [C]. |
| Monster / Warrior / Hunter healing passives | Moon regeneration **costs Blood** and stops in sunlight. It's the strongest regen in the mod, with the clearest off switch. |
| Planter (Mother neighbour) plant growth | Seq 9 plant care is small (crop growth, herb yield). Big plant power belongs to the Mother pathway; Life-Giver's "bring life to land" is about mobs and mutation, not forests. |

## 3. Existing systems to reuse (do not rebuild)

| Need | Reuse | Note |
|---|---|---|
| Crimson moon | `CrimsonMoonData`, `BeyonderUtil.isCrimsonMoon` | Becomes one of four **Moon Colours** at Seq 1–0 (§3 new piece 5). |
| Moon phase | vanilla `level.getMoonPhase()` / `getMoonBrightness()` | Phase 0 = full moon. No custom moon tracking needed. |
| Damage | `LOTMDamage.deal`, aspects `DARKNESS`, `CORRUPTION`, `CURSE`, `SUMMON`, `SUBSTITUTION`, `SPIRIT`, `FLESH`, `NATURE`, `REVIVAL` | Every Moon hit is one of these. |
| Weaknesses | aspects `PURIFICATION`, `LIGHT`, `FIRE` | A rule in `MoonReactions` (below). Bard and Justiciar become natural vampire hunters for free. |
| Afflictions | `AfflictionStates.AWE`, `STUN`, `FRENZY`, `BLEEDING`, `NO_REGENERATION`, `SEALED` | Bloodlust uses Frenzy; Abyss Shackles use `SEALED`; Beauty uses Awe. |
| Followers | `FleshServantMob` pattern, `ALLY_MAKER`, `BeyonderUtil.areAllies` | Blood Servants and tamed beasts are allies of their owner. |
| Spirit World | `SpiritWorldLayer`, `SpiritWorldTraversalLayer` | Door of Summoning pulls from it; the Seq 3 ritual happens in it. |
| Potion crafting | `CondensationChamber` recipes + JEI category | Apothecary remedies and Potions Professor brews get their own station (below) but copy its recipe/JEI plumbing. |
| Toggle / channel casts | `ToggleAbility`, `ActiveCasts` | Full Moon, Wings of Darkness, Moonlight Transformation, Illusory Bats are toggles. |
| Rituals, acting | `RitualClass`, `ActingClass` | |
| Age | the `lotmAge` world tag | Life-Giver lifespan powers read and write it. |
| Cogitation, Angel's Flight | Already in apothecary.json | Keep. |

### New shared pieces (prep commit, before any ability)

1. **Moonlight [O, from canon]**: one helper, `MoonLight.strength(entity)` → 0.0–2.0, that every Moon ability reads. No per-ability night checks.

   | Condition | Strength |
   |---|---|
   | Day, or no sky above (roofed/underground) | 0 (spells still work at their base, moon-only powers don't) |
   | Night, sky visible | 0.5 → 1.0 by moon phase (new moon low, full moon high) |
   | Inside your own Full Moon field | at least 1.0, anywhere, any time |
   | Crimson moon | ×1.5 on top (crimson boosts darkness and bizarre spells [C]) |
   | Silver moon (Seq 1+ power, §4) | **0 for every Moon Beyonder** in range: cut off from the Crimson Moon [C] |

   Abilities marked 🌙 below need strength > 0 to cast at all; the rest just scale with it.

2. **Blood [A]**: the vampire's second resource from Seq 7, a bar beside spirituality (synced only to the owner, ClientUtil HUD). Stored as a world tag per player.
   - **Fill**: bite a living target (melee with nothing in hand while sneaking), Blood Vials taken from servants, cooked **Blood Dishes** [C: "it can be cooked into dishes"], drinking from a Blood Servant on demand. Beyonder blood fills more, by Sequence.
   - **Spend**: regeneration, Wings, Illusory Bats, Moonlight Transformation, reforming after death-like hits.
   - **Empty**: *Bloodlust*: hunger can't be filled by food, sanity drains, and at zero sanity the vampire gets `FRENZY` and attacks the nearest living thing, allies included (loss of control [C]).
   - Normal food still feeds a vampire, but badly (half saturation) [O].

3. **Sanguine Body [C/A]**: the species change at Seq 7, as a set of passives in `applyAllModifiers` + one state `MoonStates.SANGUINE`.
   - Sunlight: in direct sunlight with no helmet, regeneration stops and a slow burn starts; the Anti-Smell/sun-veil brews and a hood block it.
   - Heart [C]: the only way to finish a vampire in their high-tier forms. In code, a **Heartstrike** is any `PURIFICATION`/`LIGHT` hit, a crit from the front, or a wooden **Stake** item [O]. Bats, Moonlight Transformation and Blood reforming all end on a Heartstrike.
   - Red eyes and dark hair as a cosmetic render layer (ClientUtil), toggleable in the pathway menu [O].

4. **Bonds [A]**: one per-owner list of followers (UUID, kind, since). Kinds: `TAMED_BEAST` (Seq 8), `BLOOD_SERVANT` (Seq 7), `CONTRACT` (Seq 3, timed). Caps by Sequence (starting values: 8 → 3 beasts, 7 → 5 total, 5 → 8, 3 → 12, 1 → any lower-Sequence living thing on summons).
   - Followers are allies of the owner (`areAllies`), follow, guard, and accept simple orders from a radial: follow / stay / attack target / come here.
   - Server-side only; dies with the follower or on the owner's command. Never links across the shadow world or dimensions.

5. **Moon Colours [C/A]** (Seq 1 and 0): extend `CrimsonMoonData` into a `MoonColourData` enum: `PALE` (normal), `CRIMSON` (exists), `SILVER`, `BLOOD`. Same save, sync and sky-texture path the crimson moon already uses, plus one new texture per colour.

6. **Remedy Bench [O]**: one block for Seq 9 remedies and Seq 6 brews, built on the Condensation Chamber's recipe/menu/JEI code. Output items carry a **spoil time** (canon: no characteristic, so they expire [C]) and a **mix count**: drinking two different brews within a short window has a chance to backfire (random bad effect) [C].

7. `ability/state/pathway/MoonStates.java`: `SANGUINE`, `BLOODLUST`, `FULL_MOON_FIELD`, `MOONLIGHT_FORM`, `BAT_SWARM`, `SHACKLED`, `GAZE_LINKED`, `PAPER_FIGURINE`, `CONTRACT_BOUND`, `BEAUTY_STRUCK`, `LIFE_BURST`, `SILVERED`. `ability/rules/pathway/MoonReactions.java`: PURIFICATION/LIGHT vs SANGUINE (bonus damage + `NO_REGENERATION` + counts as Heartstrike), FIRE vs SANGUINE (small bonus), Full Moon vs SPIRIT hits (stronger for allies inside), Silver Moon vs every Moon state (strips them).

8. A `// Moon` header in `AbilityTags`, `WorldTags`, `WITHER_ABILITY_TAGS_EXEMPT`, `removeTags`; creative tab; `getItems` map; lang; item models (`apothecary_*`).

9. Entities: `BloodMoonArrowEntity`, `AbyssChainEntity`, `IllusoryBatEntity` all `extends LOTMProjectile`; `BloodServant` handling on existing mobs (a state, not a new entity); `MoonFigurineEntity` (the substitute body), `SummoningDoorEntity`, `SpiritWorldSummonMob` family `extends LOTMob`.

## 4. Abilities by Sequence

Numbers are starting points for `value()` formulas. Tooltips and the pathway JSON stay number-free.

### Seq 9: Apothecary
- **Apothecary's Body** [C], passive: a small physical boost; poison and wither are shorter, food poisoning is ignored.
- **Health Sight** [C], passive on Spirit Vision: entities show a health colour (green → red) and a small icon if they're poisoned, bleeding or cursed.
- **Remedies** [C/A]: Apothecaries get recipes at the Remedy Bench without a recipe book. Starter list from canon: **Wound Salve** (stops Bleeding, small heal), **Vigor Draught** (short strength + speed), **Antidote** (cures poison/wither), **Fever Tonic** (cures nausea/weakness/hunger), **Calming Tea** (small sanity restore, slow). Ingredients are vanilla herbs, flowers, spider eyes and mob parts, so a new player can actually brew on day one.
- **Green Thumb** [C], passive: crops you plant grow faster and herbs drop extra; right-click a sapling or crop to nudge it one stage (spirituality).
- **Treat** [A]: use a remedy on another player or mob to give it the full effect plus a bonus. Terminal things (Wither, curses) are only slowed, never cured, at Seq 9 [C].
- **Cogitation**: exists.
- Acting [O, canon gives none]: *"a healer is measured by who walks away"*. CUSTOM when a player or tamed animal you treated recovers from below a third of its health; extra for treating a Beyonder. Brewing alone gives nothing.

### Seq 8: Beast Tamer
- **Beast Tamer's Body** [C], passive: a big physical boost; animals see you as a predator: passive mobs flee if you sprint at them, wolves won't attack you.
- **Read Beast** [C]: look at an animal to see its mood, health and what it wants (food / fear / owner), one ClientUtil line.
- **Tame** [C/A], channel: tame almost any animal, including mobs vanilla can't tame (bears, foxes, horses instantly, then hoglins, spiders, ravagers at higher Sequences). The higher the mob, the longer the channel and the more it costs; hostile mobs must be below half health. Tamed creatures become `TAMED_BEAST` bonds.
- **Borrow Senses** [C]: ride a tamed beast's view (spectator camera via ClientUtil) for a short time. Your body stays where it is and is defenceless.
- **Cowing Glance** [C]: a look that makes animals and low mobs flee or freeze briefly. Non-ally only.
- **Beast Potion** [C/A]: feed a tamed beast a spare Beyonder potion (or characteristic) of low Sequence and it becomes a Beyonder creature: more health, an aura particle, one small passive. Rare, and the "helps an animal survive a potion" fantasy is the whole point.
- Acting [C]: *tame beasts; the higher the life form, the harder the challenge.* KILL acting is zero here; CUSTOM on each tame, weighted by mob max health, with a big bonus for a Beyonder creature or a hostile mob.

### Seq 7: Vampire
The species change. Blood (§3.2) and the Sanguine Body (§3.3) come on now.
- **Vampire Regeneration** [C], passive: small wounds heal at once, big ones over seconds, spending Blood. Stops in sunlight and under `NO_REGENERATION`.
- **Wings of Darkness** [C], toggle: bat wings for speed and limited flight (glide + short flaps, not creative flight). Modes on left-click: **Bat Scatter** (dash as a burst of illusory bats), **Black Gas** (bat-shaped smoke that blinds), **Black Flame** (a slow creeping `DARKNESS`+`FIRE` ground flame).
- **Corrosive Claw** [C]: an empty-hand melee mode; strong `CORRUPTION` hits that shred armor durability and hit scaled mobs (dragons, guardians, striders, phantoms) harder.
- **Abyss Shackles** [C]: darkness chains that grab a target and hold them (`SEALED` movement for a short time). Upgrades at Seq 4.
- **Blood Servant** [C], channel: turn any living mob into a `BLOOD_SERVANT` bond (no spare characteristic needed). The servant is stronger, immune to disease effects, and can be drunk from. On a player, it needs their consent (clickable chat line) and gives them a mild buff and a mark showing whose they are.
- **The Embrace** [C], ritual-like ability: give a willing player a spare Moon characteristic of Seq 7 and they become a Vampire directly (an alternate entry point to the pathway) [A]. You become their **Sire** (§5 Bloodlines).
- **Bite** [A], empty hand + sneak: drink from the target, filling Blood. Draining a target to death gives a large fill and a sanity hit.
- Acting [O]: *a vampire hides what they are*. CUSTOM when you feed without the target dying; penalty for being seen burning in sunlight by another player [O]. Killing by bite gives nothing.

### Seq 6: Potions Professor (Sanguine Baron)
- **Professor's Senses** [C], passive: hear lies — when a nearby player sends a chat message right after taking damage or while low on health, the Professor sees a faint heartbeat marker (racing) [A]. Smell corpses, wraiths and recent death spots (a short particle trail on Spirit Vision). Strong smells (`Anti-Smell`, smoke) blind it [C].
- **Material Insight** [C], passive: hovering any spiritual material, ingredient or characteristic in your inventory shows what it's for and what Sequence it belongs to.
- **Brewing** [C/A]: the Remedy Bench unlocks Mystical brews. Canon set, adapted:
  - **Solar Water**: a throwable flask; a `PURIFICATION`+`LIGHT` splash that hurts undead and vampires (yes, including you).
  - **Dragon's Breath**: drink for a few fire-breath casts.
  - **Invisibility Draught**: true invisibility, gear included, broken by attacking.
  - **Anti-Smell**: hides you from smell senses and Blood senses; at Seq 5 also from spirituality sensing [C].
  - **Anti-Dream**: immune to Dream invasion and Sleepless dream powers for a while.
  - **Shadow Draught**: walk through shadows: short-range shadow dashes.
  - **Animal-Friendly Perfume**: animals and tamed beasts of others won't target you.
- **Your Own Formula** [C/O]: the signature system. At the Remedy Bench you can combine any three known effects into a brew with a name you choose. It's weaker than a canon brew and spoils faster, but it's yours. This is also the potion's "one potion of one's own invention" [C], so Seq 6 ritual material is something the player made.
- **Brew Prep** [C/A], passive: up to four brews in a belt (a hotbar-free quick slot); "a well-prepared Potions Professor is very hard to fight" [C].
- Acting [O]: *a professor is judged by their students*. CUSTOM when another player drinks a brew you made and it saves them (heals them from low health, cures an affliction), extra for a brew of your own formula.

### Seq 5: Scarlet Scholar (Sanguine Viscount)
- **Moonlit Body** [C], passive: very fast with afterimage particles; regeneration much stronger.
- **Full Moon** [C] 🌙-optional, toggle: a large field that sets Moonlight ≥ 1.0 inside it. Two modes chosen on cast [C]:
  - **Rise**: a full moon over the field: `SPIRIT` and `DEATH` hits are stronger inside, everyone's spiritual perception sharpens (Spirit Vision free), and you're immune to its downside. Good against warriors.
  - **Eclipse**: remove moonlight: spirit-specialist pathways (Seer, Spectator, Sleepless, Apprentice) pay more spirituality inside. Moon spells needing moonlight stop for *everyone* (including you). Good against mages.
- **Moonlight Transformation** [C] 🌙: become pale-red moonlight: you can't attack, you move fast through the air and through blocks within moonlit space, and only a Heartstrike can hurt you. If shattered, you reform on the spot or at another moonlit spot in range (spends Blood).
- **Flash** [C] 🌙: teleport to any moonlit spot you can see within a radius. Respects `TELEPORT_LOCK`.
- **Darkness spells** [C], upgrade: Wings, Claw and Shackles are stronger.
- **Nightmare resistance** [C], passive: Dream and Nightmare effects are shorter.
- Acting [C]: *devotion to the moon: worship it and study it.* CUSTOM for each night you spend at least part of under an open sky looking at the moon (look angle + time); extra on full moon and crimson moon; extra for praying at a **Moon Altar** [O] (a decorative block made with moon-phase gems).

### Seq 4: Shaman King (Sanguine Earl, Demigod)
- **Nature Interaction** [C], passive: your rituals need no materials while under moonlight (they still need the setup and the place), and you sense nearby beings by spirituality (a ring of ping markers).
- **Spirituality Flood** [C], channel: flood an area with spirituality: corpses rise as undead for the flood's duration only, and a possession attempt on you is shown and blocked once.
- **Blood Moon Brow** [C]: a full Blood Moon appears on your forehead, powering one summon or one big spell for free at a large sanity cost and a corruption tick [C: costs rationality].
- **Moon Paper Figurine** [C] 🌙: make a substitute from moonlight. The next fatal blow, including a soul/mental kill, hits the figurine instead. One active, long cooldown.
- **Gaze of Darkness** [C]: lock eyes with a target in view (`GAZE_LINKED`). You get the **Plucked Eye** item for a while: right-click to wrap the target in darkness (blind + `SEALED`), break it for a big `DARKNESS`+`CURSE` hit. Your own vision blurs on one side until the eye grows back [C].
- **Illusory Bats** [C], toggle: become a half-real bat swarm. You reform unless every bat dies; with Moonlight Transformation you dodge and take less curse damage.
- **Howl** [C]: weaker vampires around you lose senses and get slowed; normal mobs fear.
- **Blood Moon Arrow** [C]: a fast crimson projectile, `DARKNESS`+`CURSE`, hits `LOTMProjectile`s too.
- **Abyss Shackles** [C], upgrade: several chains, longer hold, and they pull.
- **Incomplete Mythical Form** [C]: a forced, short transformation (bat wings, phantom moon, red eyes); big buffs, big sanity cost.
- Acting [O]: *a Shaman King is recognized by the Moon*. CUSTOM for completing rituals with no materials under moonlight, and for each night that ends with your Moon Altar still standing and lit [O].

### Seq 3: High Summoner (Sanguine Marquis)
- **Door of Summoning** [C], the signature: an ethereal rune door opens and something comes out of the spirit world.
  - **The roll**: a weighted pool by your Sequence and the Moonlight: LOTM spirit-world mobs, vanilla mobs as spirit beings, and rare "cosmos" things (§Q6). Usually equal to you or slightly stronger [C].
  - **The contract** [C/A]: a summoned being serves for a short term (about five minutes). Before it expires you can **renegotiate** with an offering (blood, materials, spirituality): success extends the term; failure means it leaves. A being much stronger than you may break the contract and turn on you [C].
  - **Channel** [C]: instead of letting it out, borrow the summoned being's power through the door for one strong hit in its style.
  - **Name** [C]: summoning a specific player-faction deity or a named entity needs its full honorific (typed in chat, three lines). Without it, you get something random and worse.
  - **Mutation** [C]: a small chance the summon mutates and pulls in something from the dark cosmos: deadly, or a reward (a strange item, a rare material, an outer-cosmos power for a short time).
- **Bat Wing Isolation** [C]: giant wings close around an area: it's cut off (`TELEPORT_LOCK`, no outside line of sight, no messages in or out) for a short time.
- **Crimson Full Moon** [C], upgrade to Full Moon: a third mode that heals allies and makes their nature/growth abilities stronger.
- **Blood Scent** [C], passive: smell blood from far away: players below half health show as a faint direction ping.
- **Answer Prayers** [C]: players who pray to you by honorific within range ping you.
- Acting [O]: *a summoner keeps their word*. CUSTOM for each contract that runs to its full term without breaking; penalty for one that breaks.

### Seq 2: Life-Giver (Sanguine Duke, Angel)
- **Life authority** [C]:
  - **Mend Life**: heal any living thing fully, cure most afflictions, and **cleanse corruption** (lower the target's corruption value via `BeyonderUtil.addCorruption` with a negative amount).
  - **Body from a Drop** [C], passive: your own body reforms from a drop of blood (a once-per-long-cooldown "undying" that respawns you at a blood mark you left) unless the killing hit was a Heartstrike.
  - **Flourish** [C], aura: crops grow, animals breed, nearby allies regenerate.
  - **Lifespan** [C]: add or take years from a target via `lotmAge`. Taking life is a slow, strong, cursed effect; strong-willed targets resist and take damage instead [C].
  - **Life Burst** [C]: mass Blood Servant Conversion without the slavery: all allies (and willing mobs) in range get a big short buff (`LIFE_BURST`), then fatigue.
  - **Mutation** [C]: plants and insects (bees, silverfish, spiders) around you mutate into stronger, bigger versions. Fun, risky, can backfire on you.
- **Spirituality authority** [C]: speed up, drain or destabilise every target's spirituality in an area; your presence slowly refills allies' spirituality.
- **Upgrades** [C]: Moonlight Transformation no longer needs moonlight; several Doors at once under moonlight; sky-darkening wings; call crimson moonlight down onto yourself to speak through it (a server message from the moon) [C].
- **Full Mythical Form** [C].
- Acting [O]: *life multiplies*. CUSTOM for each life you bring into the world (animals bred near you, mobs created or mutated) and each player you pull back from near death.

### Seq 1: Beauty Goddess (Sanguine Queen)
- **Beauty** [C], passive aura: lower-Sequence beings who look at you lose sanity and get `AWE` (`BEAUTY_STRUCK`); higher Sequences are only slowed in their attacks for a moment. It's sacred and untouchable, not seductive [C]: it never charms, it overwhelms. Can be veiled (toggle).
- **Command of the Living** [C]: animals, plants, mobs and Beyonder creatures of a lower Sequence must answer your summons: they come to you and obey one order. Players of a lower Sequence get the summons as a pull and a sanity hit; they can't refuse, but they keep control of their actions after arriving [A].
- **Moon Colour** [C]: change the colour of the moon over a large area (`MoonColourData`, regional for Seq 1, world at Seq 0):
  - **Crimson**: the existing crimson moon, on demand.
  - **Silver**: cuts every Moon Beyonder in range off from the Crimson Moon [C] — their moon powers stop. Your own stay, since you cast it. The pathway's answer to a mirror match.
  - **Blood**: spirituality surges (everyone regenerates spirituality fast) and fertility effects: mobs breed and spawn more.
- **Dissolve into Crimson** [C]: a better Moonlight Transformation that also works by day.
- Acting [O]: *beauty must be seen*. CUSTOM for being seen by many players at once (more players in view = more acting), extra on a crimson moon.

### Seq 0: Moon (True Ancestor)
- **Moon Symbolism** [C], world-wide versions of Moon Colour plus two more:
  - **Blood Moon rises every night**: the spirit world and reality overlap: spirit-world monsters and evil spirits spawn at night everywhere [C]. A server event.
  - **Full Moon**: life flourishes, spirituality stirs, emotions calm (sanity regen for everyone).
  - **Waning Moon**: darkness deepens and bizarre spells strengthen; Moon and Darkness spells cost less for everyone.
- **Summoning authority** [C]: the Door of Summoning can call terrible things, even across seals and dimensions (end of the line: §Q6).
- **Life (partial)** [C]: create a new kind of creature from a mob (rename, buff, add a passive, breedable), cleanse anything, grant or take life. The **Thousand-Year Peach** [C]: a rare grown item that adds a large amount to `lotmAge`.
- **Spirituality** [C]: stop a group's spirituality from recovering, or make it erupt (they take damage as it spirals).
- **Taming of all life** [C], with blood as the medium.

## 5. Signature systems (beyond abilities)

### Bloodlines [O, from canon Sanguines]
The Embrace (Seq 7) makes the Embracer a **Sire**. Every vampire made from a Sire's line inherits a **bloodline name** and shows it on the Sanguine render (eye colour tint chosen by the line's founder). A bloodline:
- has a founder, a Sire tree, and a rank list that follows canon Sanguine ranks (Baron 6 … Queen 1, True Ancestor 0) [C];
- lets members feel their Sire's direction and, at Seq 5+, call them;
- gives the founder a small acting bonus when someone in their line advances.
It's the Moon pathway's version of a faction: player-made, any name, any number of houses per server. If factions exist on the server, a bloodline can also be a faction (Q4).

### The Night Economy [O]
Blood, Blood Dishes, brews and remedies are tradeable items. The pathway is designed to *sell* to others: Remedies to anyone, Solar Water to vampire hunters, Anti-Smell to everyone hiding from someone. A Moon player should be the first person a server calls when someone is dying.

### Day and Night [A]
The pathway's power curve follows the day: from Seq 7, it pays to plan around sunlight. Hoods, Anti-Smell and the Shadow Draught make daytime survivable; nights (especially crimson) are when a Moon player takes risks. The crimson moon becomes a server-wide "Moon night" that everyone notices.

## 6. Rituals (Seq 5 and below)

| Seq | Ritual | In game |
|---|---|---|
| 5 | Moon-phase offerings under a full moon [C] | Place eight gems/metals/blood items standing for the moon's phases on the Ritual Table (e.g. obsidian new moon, amethyst crescents, gold half moon, quartz/diamond full moon, plus Beyonder creature blood) and drink under a real full moon (phase 0) with sky visible. |
| 4 | Earn the Moon's recognition [C] | Three valid ways, because canon says some "Moons" are dangerous, some only at times, and some are in your heart: **(a)** survive a full night under a crimson moon at a Moon Altar while spirit-world creatures come for you; **(b)** have a higher-Sequence Moon Beyonder (a "Moon" to you) accept you in chat; **(c)** reach full acting and drink under any full moon. |
| 3 | Find your True Name in the spirit world [C] | Enter the Spirit World and find a **Name Fragment** (a floating rune) tied to the moon. You're shown three; one is right (it matches symbols you've gathered from your past acting events). Pick wrong and you advance but gain `Slave of the Moon`: the moon can call you, and at crimson moon you lose control briefly [C]. |
| 2 | Divide yourself into five [C/A] | Use five **Moon Paper Figurines** of yourself, place them in five places far apart and seal each (any sealing ability, or a Sealed Box), then drop to near-death and drink while sealed (inside a coffin block, below a set health). Fake splits (all five in one spot) fail [C: defeats the purpose]. |
| 1 | The long stand-in [C/A] | A Moon Paper stand-in (an NPC that looks like you) acts in your place for a long in-game time and must be "remembered" by enough other players (they interact with it). Meanwhile your real body lies in a coffin buried deep. Then you drink. Q5 picks how long. |
| 0 | Take the Moon's concept [C] | Ties into [[Cosmos and Astral World - Plan]]: enter the Astral World and take over or engrave your name in the Moon concept. Canon says it's held by two powers and was never completed, so it should be an apotheosis event (`ApotheosisRite`) the server has to *fight*, not a solo ritual. |

## 7. Corruption, sanity and loss of control
- Corruption rises with Blood Moon Brow, draining targets to death, and Mythical Form.
- `sanityEvent`: at low sanity, Blood bar drains faster and Bloodlust triggers sooner; at Seq 2+, the urge to reproduce/spread [C] appears as Flourish turning itself on and Mutation triggering on its own.
- Seq 1 and 0 force a female form in canon. In game this is cosmetic only, if at all (Q3).

## 8. Build order
1. Prep commit (§3 new pieces 1–3, 7, 8): MoonLight, Blood, Sanguine body, states/reactions holders, tags.
2. Seq 9–8 + Remedy Bench + Bonds. Playable support start, no vampire yet.
3. Seq 7–6: the vampire and the brewer. Bloodlines can come here or later.
4. Seq 5–4: moonlight kit.
5. Seq 3: Door of Summoning and contracts (the largest single feature).
6. Seq 2–0 + Moon Colours + rituals.
7. FX pass (fx-specialist): bat swarms, moonlight form, the door, the moon colours.

## 9. Open questions for the owner
1. **Name and colour**: keep the id `apothecary` but show "Moon"? And change DARK_GREEN to a crimson (DARK_RED is the Hunter's; maybe RED or LIGHT_PURPLE)?
2. **Sunlight**: how harsh? A slow burn and no regen (proposed), or real burning like vanilla undead?
3. **Gender change at Seq 1–0**: skip it, cosmetic only, or a player choice?
4. **Bloodlines vs factions**: a separate system (proposed), or a faction type?
5. **Seq 1 ritual length**: real time while offline, or in-game days on the server?
6. **Cosmos summons**: should the Door ever pull in things from outside the 22 pathways (and give non-pathway powers or Sealed Artifacts), or keep it to existing mobs?
7. **Command of the Living on players** (Seq 1): pull + sanity hit (proposed), or should lower-Sequence players really obey an order?
8. **Bite on players**: allowed in PvP freely, or only on downed/stunned players?

---
Sources: [[Moon Pathway]] (vault fact sheet), the code on `ability-rework` and this worktree. Canon is inspiration; numbers and systems marked [O] are ours.
