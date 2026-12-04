---
title: Devil Pathway Implementation Draft
status: draft
date: 2026-10-19
branch: claude/devil-pathway-draft (design targets ability-rework framework)
aliases:
  - Devil Pathway Draft
  - Criminal Pathway Draft
  - Abyss Pathway Draft
tags:
  - lotmcraft/spec
  - lotm/pathway/devil
  - lotm/pathway/abyss
related:
  - "[[Hunter Pathway Implementation Draft]]"
  - "[[Justiciar Pathway Implementation Draft]]"
  - "[[Aspects v2 Proposal]]"
---
# Devil (Abyss / Criminal) Pathway: Implementation Draft

How the Devil pathway would go into LOTMCraft on the rework framework. It's a starting point for owner decisions, not a final spec. Canon source: [[Abyss Pathway]] (aliases: Criminal Pathway, Pathway of Devils). In the mod it is the **Criminal** pathway (`CriminalClass`, ids `criminal_*`); the draft says "Devil pathway" for the theme and "Criminal" for code.

Labels: **[C]** canon, **[A]** canon idea adapted to Minecraft, **[O]** original LOTMCraft content.

**Contents:** [[#1. Where the pathway stands today]] · [[#2. Pathway identity]] · [[#3. Existing systems to reuse (do not rebuild)]] · [[#4. Abilities by Sequence]] · [[#5. Build order]] · [[#6. Owner questions]] · [[#7. Risks]] · [[#8. Related]]

> [!important] Build the world, not the novel
> The rules stay canon: the pathway grows by **giving in to desire**, is **very individualistic** (devils of different races get different powers), keeps **ritual magic, malice perception, devil transformation, desire control, corruption, blood and filth** as its themes, and its high Sequences are authority over **Desire, Corruption, Filth, Malice, Curses and Deviants**. The Blood Sanctify Sect, the Nois/Beria/Andariel families, Farbauti and the Mother Tree of Desire are inspiration only. Any player group can be a cult, a syndicate or a blood house, and any server can invent its own devils and its own Abyss history.

## 1. Where the pathway stands today

More built than the Hunter or Justiciar shells, but only up to Seq 6. Seq 5 to 0 are empty.

| Piece | State | Where |
|---|---|---|
| Pathway class, names, IDs, stats | Exists. DARK_RED, divination/spirituality/mental lists filled | `beyonder/CriminalClass.java` |
| Attribute tables | Exist (health, speed, attack, armour, night vision, fire resistance, jump, dig) | `attributes/PathwayAttributes/CriminalAttributes.java` |
| Ten sequence classes, linked 9→0 | Exist. Acting maps empty, **no rituals** | `beyonder/pathway/criminal/*Sequence.java` |
| **Demonic Attributes** (Seq 8) | Exist. Random pool of five, count = `min(11 - seq, 5)`: Slowness, Language of Foulness, Poisonous Flames, Feast of Suffering, Toxic Smoke | `CriminalUtils`, `item/BeyonderAbilities/Criminal/DemonicAttribute*` |
| **Devil Knowledge** (Seq 7) | Exists. Menu of devils with Favor points | `DevilKnowledge`, `DevilKnowledgeMenu` |
| **Devils, Favor, Contact** | Exists as a framework: `Devil` (victim preferences, necessary points, life), `DevilInit`, `VictimPreferences`, kills add Favor, contact spends it and summons or summons-with-loophole. Only `TestDevil` exists | `capabilities/criminal_pathway_data/devils_util/*` |
| **Language of Foulness** (Seq 6) | Exists, typed in chat. Words: Slow, Death, Corruption. **Only Slow does anything** | `CriminalClass.languageOfFoulness`, `LanguageOfFoulness` |
| Toxic smoke entity | Exists | `entity/CriminalToxicSmokeEntity.java` |
| Pathway JSON | Seq 9 Cogitation, Seq 2 Angel's Flight only | `assets/lotm/pathways/criminal.json` |
| `sanityEvent`, Seq 5–0 items, Devil Form, rituals, acting | **Missing** | |

> [!bug] Things to fix while we're in there (not new design)
> - `CriminalCorruptionLayer` reads the **Prisoner** pathway's corruption (`BeyonderClassInit.PRISONER`), not Criminal. Looks like a copy-paste from the Chained layer. Thresholds 50–80% are empty and it clears at Seq 2 (carried over from Prisoner).
> - `Devil.rollResistance` is a plain coin flip; it never reads the Sequence gap, so loophole chance does nothing meaningful (§3.4 fixes this).
> - `foulnessSlow` sends the **target** a chat line. That breaks the "no client message to a target" rule; remove it or turn it into a visual-only cue.
> - Foulness words are hard-coded in a `HashMap` plus an `if (message.equals("slow"))`. Needs a word registry (§3.5) before Die/Corruption can exist.

> [!note] Branch state
> The worktree is on the Forge 1.20.1 branch. It has no `ability/` package (no `CastContext`, `LOTMState`, `Aspect`). Everything below is written against the rework framework like the [[Hunter Pathway Implementation Draft]] and [[Justiciar Pathway Implementation Draft]]. Anything built before that framework lands uses the older helpers (`SimpleAbilityItem`, tag timers counting down to 0) and gets converted with the other pathways.

## 2. Pathway identity

The Devil is about **appetite: take what you want, and let the thing you feed grow.** Other pathways control the mind from outside; the Devil finds what a target already wants and makes it too big to resist.

Design pillars, by tier:
- **9–8: The criminal.** Brutal with any weapon, no conscience, a handful of strange personal devil powers (Demonic Attributes).
- **7: The worshipper.** Killing sprees please devils. Favor, contracts, devil projections, and hiding from divination.
- **6: The devil.** First transformation. Malice sense, sulfur spells, Language of Foulness, bloodlust you have to feed.
- **5–4: The tempter.** Read desires, plant Seeds of Depravity, inflame, then erode whole crowds. Soul pledges.
- **3: The voice.** Blatherer. Every word is a weapon.
- **2–1: The sovereign.** Blood, malice, filth, corrosion. Revive inside your enemy.
- **0: The Abyss.** Degeneration made into a kingdom.

> [!tip] Pitch
> ==Every Devil power either feeds on a desire (yours or a victim's) or costs you some conscience.==

### Overlap guard

| Other pathway already has | The Devil must not copy it. Instead it gets |
|---|---|
| Demoness (Assassin) Instigation, Pleasure, charm | Demoness **sets** emotion and charms. The Devil only **reads and inflames what's already there** and pays off later at a key moment. Per the Aspects design, `DESIRE` *amplifies* `CHARM`, so the two stack on purpose; neither replaces the other. |
| Spectator Manipulate Emotion | Same rule: Spectator rewrites a mood now. Devil Desire needs a real trigger (a seen desire) until Seq 4, and it is slow and delayed. |
| Chained (Prisoner) curses, poison claws, aura, traps | Chained curses are **threads, aura and traps**. Devil curses are **spoken** (Voice form, Language of Foulness). Devil poison always comes with `FILTH`, not plain `DISEASE`. |
| Hunter fire (war fire) / Sun fire (holy) | **Sulfur flame**: pale blue, `FIRE` + poison + corrosion. Not holy, not purifying, not war. Tier helper in §3.6. |
| Monster / Warrior danger sense | **Malice perception**: warns only for threats that *can kill you, intend to, and act*. No generic incoming-hit sense. |
| Warrior `Gigantification` | Devil Form is a **transformation with its own kit** (wings, sulfur volley, bind-breaking), around 3 blocks, not a size buff. |
| Death / Corpse Collector souls | Soul **Pledges** are consensual contracts (§4, Seq 4). Nothing steals a soul; the signer lives. |
| Sun / Bard purification | Stays the hard counter by design: `PURIFICATION` vs `FILTH` / `CORRUPTION` / `DESIRE` (Aspects v2). Do not give the Devil a way around it before Seq 1, and then only for the *burning* half of Abyss flames. |

## 3. Existing systems to reuse (do not rebuild)

| Need | Reuse | Note |
|---|---|---|
| Fire hits, burning | `Aspect.FIRE`, `LOTMStates.BURNING` | Sulfur flame is a FIRE hit with extra aspects. |
| Poison / filth | `Aspect.FILTH`, `DISEASE`, `CORRUPTION`, `CURSE`, `DESIRE`, `MADNESS` (Aspects v2 already lists these for the Abyss row) | Use them; add no per-ability poison. |
| Voice form | The `VOICE` form from Aspects v2 | Language of Foulness is `VOICE`; Silence/ward traits (Song Ward) already hook it. |
| Loss of control, fear, frenzy | `AfflictionStates.FRENZY`, `applyAwe`, `applyStun`, `applyBleeding` | Land every affliction through the central appliers so Sin-Bearing can redirect them. |
| Corruption, sanity | `BeyonderUtil.addCorruption`, `SanityUtil.decreaseSanity` | Malice and Filth push corruption through these only. |
| Allies, shadow world | `BeyonderUtil.areAllies / getNonAlliesNearby`, `ALLY_MAKER` | Devil zones skip allies and don't cross the shadow world. |
| Summoned devils | `PlayerMobEntity` (as `TestDevil` already uses), `LOTMob` | Devils are mobs with a pathway, Sequence, owner and a life timer. |
| Prayer | `Faith`, existing prayer hooks | Blatherer's "hear prayers" reads these. |
| Toggle / channel casts | `ToggleAbility`, `ActiveCasts` | Devil Form, Foulness, Poisonous Flames, Feast of Suffering are toggles. |
| Rituals, acting | `RitualClass` (`KILL/HURT/ACTION/STATE`), `ActingClass` (`KILL/HURT/CUSTOM`) | |
| Divination check | Existing Divination vs Anti-Divination check | Serial Killer hindrance and Seq 3+ Foulness modify it. |
| Divine kingdom | `DivineKingdomBlockEntity` pattern | Seq 0 Abyss. |
| Existing Devil code | `Devil`, `DevilInit`, `VictimPreferences`, `CriminalUtils`, `DevilKnowledgeMenu` | Extended, not replaced (§3.4). |
| Angel's Flight, Cogitation | Already in criminal.json | Keep. |

### New shared pieces (prep commit, before any new ability)

1. **Appetite [A/O]**: the pathway-wide number, like Quarry for the Hunter. A meter from 0 to max, stored in `CriminalPathwayData`.
   - **Feeding raises it.** Kills (more for armed or aware targets, almost nothing for helpless mobs), Feast of Suffering, eating an **Offering** (§4, Seq 5), and later sensed desire, souls and malice.
   - **It drains slowly.** Faster after a transformation, a Language of Foulness word, or a big spell.
   - **Fed (high):** small bonus to Devil spell power. **Starving (empty for a long time):** the pathway's loss-of-control risk rises, the body weakens, and from Seq 6 you get the canon "violent bloodlust until fed" (a visible state; mobs and low-Sequence players nearby look like targets to you; you can still choose not to act).
   - **At Seq 9–7 it's mild** (a hint and a small buff). **From Seq 6 it matters** (canon: Devils are prone to losing control). Never instant death; never a hard lock.
   - Every Devil spell lists whether it costs Appetite, spirituality, or both. Cheap rule: *wild* powers cost Appetite, *ritual* powers cost spirituality.

2. **Desire and the Depravity Seed [A/O]** (signature system, from Seq 5).
   - A **Desire** is a short-lived tag on an entity, **read on demand** when a Devil looks at it (no per-tick scan). It has a type and a strength:

     | Desire | How a target shows it (server-readable) |
     |---|---|
     | Greed | Holding or carrying many valuables, just opened a container, near ore/treasure |
     | Wrath | Took damage recently or is chasing a target |
     | Hunger | Low food, near food, just ate |
     | Fear | Low health, fleeing, in the dark or low sanity |
     | Pride | On a kill streak, wearing high-tier gear, outranks everyone nearby |
     | Craving | A Beyonder who recently used a draining ability or is below some spirituality |

     Mobs get a default desire by type (piglins greed, zombies hunger, villagers fear). Canon says "once a target shows a clear desire", so Seq 5 needs one; **Seq 4 no longer needs it** (§4).
   - A **Depravity Seed** is a state: `owner`, `desire`, `stage` (0 to 3). It **grows when the target acts on that desire** (a greedy target picking up loot, a wrathful target landing a hit) and **pays off** at stage 3 or when the Devil calls it in. Payoffs by desire: Greed (drops loot / ability use costs more), Wrath (lashes out at the nearest ally), Hunger (starves), Fear (flees and can't cast), Pride (overreaches: ignores incoming-damage warnings), Craving (spirituality drained). All payoffs are **delayed and telegraphed**, never an instant kill.
   - Reacts with the rest of the world: `PURIFICATION` cleanses Seeds; `DESIRE` amplifies `CHARM`; Sin-Bearing redirects planting onto the bearer (planting goes through the central appliers).
   - Backed by `DepravityStates` (`DEPRAVITY_SEED`, `INFLAMED`, `DELUSION`, `SEED_OF_MALICE`, `FILTHY`, `CORRODING`, `COLDBLOODED`, `DEVIL_FORM`, `STARVING`), a new `ability/state/pathway/DepravityStates.java`, and `DepravityReactions.java`.

3. **Devil Parts and Lineage [A/O]** (canon: every devil's Mythical Creature Form differs by race, personality, desires and will; the form is always huge, black-skinned, ram-horned and wreathed in pale blue sulfur flame; Seq 4 can hold one body part transformed long-term). *Idea from the owner: collect form parts as you advance.*
   - **Four slots: Head, Torso, Arms, Legs.** Each slot holds **one part, locked once obtained**. You can never swap or take a second one (a goat horn in the Head slot stays the Head part for good).
   - **A part is a variant, not a power-up.** Examples: Head: goat horns, ram horns, bull horns, a third eye. Torso: sulfur-flame bat wings, chitin plates, a bleeding ribcage, a molten core. Arms: lava claws, extra arms, bone blades, tentacle-like whips. Legs: hooves, digitigrade legs, a serpent tail, a smouldering hoof-and-ash trail.
   - **How you collect them (the slot unlocks with the Sequence, the part comes from play):**

     | Slot | Unlocks at | Where the part comes from (proposal) |
     |---|---|---|
     | Head | Seq 6 (Devil Form) | The potion's main-ingredient variant (Demon of Magma horn, Red-Eyed Panther tongue...). Decided when you drink. |
     | Arms | Seq 5 | A kill or contract that matches what your Desire leans toward (see below) |
     | Legs | Seq 4 | A Soul Pledge milestone or a devil's **gift** from a contract (a devil gives you one of its own parts) |
     | Torso | Seq 3 | A Blatherer ritual reward, or consuming a high-Sequence devil's characteristic |

     Every part has a **tag** (Magma, Panther, Shadow, Succubus, Skinned...) and the tags add up to your **Lineage**. A mostly-Magma Devil gets the Sword of Lava as a form power; a mostly-Shadow one gets Shadow-Shifting at Seq 5; Succubus-heavy gets Desire Symbiosis; Skinned gets human-skin disguise. Mixed Devils get a blended, weaker version of each. This replaces the old "roll a Lineage" idea and uses the Demonic Attribute pool for which individual powers you can roll.
   - **What shows when.** Some parts are always visible on the player (horns, sometimes a tail). Others only appear in the transformation. The rule: Head always visible from Seq 6, Arms and Legs only in Devil Form, Torso only in the full form (Seq 2).
   - **Mechanical change per part: small and legible, and always one of the pathway's existing powers.** For example horns increase the Mental Shock effect, wings add flight burst, claws bonus corrosion on hit, a tail adds a sweep attack. No part gives a new tier of damage.
   - **Seq 4 partial transformation** (§4) is simply *holding one of your already-unlocked parts on long-term* (horns, claws, wings, legs) for special effects.
   - **Seq 2 Complete Form** assembles all four parts into the congealed-blood body. **Seq 0 lets you rearrange them.** At Seq 0 you may choose any combination from the catalog of parts the server has defined (not only the ones you collected) to compose "the" Devil. Canon says the Abyss shows each viewer what they fear most, so the chosen body is the **base silhouette** and each viewer sees a version distorted toward their own fear (Q10).
   - **Data-driven.** A part is a JSON entry (slot, id, name, model, tags, the power it tunes, how to obtain), like the devils. Servers add parts without code. A part needs one model (or a bone set on a shared base skeleton, see risks).

4. **Devils and Contracts [A/O]**: extend what's there.
   - **Devils become data.** A `Devil` is defined by JSON (id, name, Sequence, victim preferences as a list of named predicates, Favor cost, kit). Servers add devils without code. `TestDevil` becomes an example data file. Preferences use a small predicate vocabulary: `victim_sequence_at_most`, `killed_with_item_tag`, `victim_has_desire`, `in_dimension`, `at_night`, `victim_is_player`. One devil can require several.
   - **Spree [O]**. Favor is only earned during a **spree**: kills matching *that devil's* preferences within a window (default 3 matching kills inside a few in-game days; config). A single stray kill earns a trickle. This is the canon "a distinctive killing spree pleases a devil".
   - **Contact opens a contract.** When you call a devil, the loophole chance is real:
     `loophole = base + (devil Seq stronger than you) * k - careful_contract_bonus - low_Appetite_bonus`
     where *careful contract* is an optional **Written Terms** item (a book, more terms = fewer loopholes, each term has a cost). A rolled loophole means the devil serves "its true self": it won't obey, may attack you, or steals something instead. High-ranking devils always have a small chance (canon: a loophole can always be found).
   - Summons are `LOTMob`s with a life timer, one at a time (Seq 4 may hold two). They obey the shadow world rule.
   - **Soul Pledges** (Seq 4, §4) reuse the contract UI.

5. **Language of Foulness words [C/A]**. Replace the hard-coded map with a registry: `FoulnessWord { id, minSequence, cooldown, effect }`. Words are still typed in chat (keeps the existing feel). Effects use the central appliers.

   | Word | Seq | Effect |
   |---|---|---|
   | Slow | 6 | Nearby lower-Sequence non-allies are slowed. Exists. |
   | Die | 6 | Heavy rust damage; the victim is `CORRODING` and coughs rusted blood (visual); never instant. |
   | Corruption | 6 | Area push toward abyssalisation: black ooze, then a corrupt fog burst. |
   | Confusion, Sloth, Blasphemy | 4 | Mental words: `DELUSION`, slowed action speed, and a mind-blank. |
   | Free speech | 3 | Any registered word can be spoken at will; no per-word cooldown, a shared one instead. Blatherer. |

   Words use the `VOICE` form, so Song Ward and silence traits apply. A target who holds Language of Foulness resists. **No chat message is sent to targets** (the old code did).

6. **Sulfur flame tier [O, from canon]**: one helper, `SulfurFlames.tier(seq)`, read by every Devil fire ability.

   | Seq | Flame | What changes |
   |---|---|---|
   | 6 | Pale blue | Sulfur fireball explodes and poisons. Devil Form volley. |
   | 4 | Hellfire | Bigger blasts; leaves a burning poisoned patch. |
   | 1 | Abyssal | Burning + corrosion + toxin + corruption. Fire defences only stop the burning part. |

   Poison here always means `FILTH` + `DISEASE`, so Apothecary-type antidotes weaken it but do not nullify it.

7. **Filth and Corrosion [A]**
   - `FILTHY`: defiled. Healing received is reduced, `PURIFICATION` removes it, unholy targets ignore it. Same-Sequence Angels are contaminated just by being near a Filthy Monarch (Seq 1) unless they carry purifying authority.
   - `CORRODING`: armour and shield durability tick down; barriers from other pathways thin over time (canon: "steady corrosion eventually breaks any barrier"). Blocks hit by Abyss effects turn into **Abyssal Ooze** (temporary, restores after a while; respects claims and the mob-griefing rule).

8. **Malice perception [C/A]** (Seq 6, grows). A threat triggers a warning only when all three are true: it **can** kill you (damage vs your health), it **intends** to (a mob targeting you, a player aiming a lethal ability or an arrow knocked), and it **acts** (a cast starts or a mob begins to attack). Cheap: evaluated on target-set and cast-start events, not by scanning every tick. A faint directional ping through ClientUtil. Range grows by Sequence. It ignores traps and environmental hazards on purpose.

9. A `// Devil` header in `AbilityTags`, `WorldTags`, `WITHER_ABILITY_TAGS_EXEMPT`, `removeTags`; creative tab; `getItems` map; lang; item models (`criminal_*`).

10. Entities: `SulfurFireballEntity`, `LavaSwordEntity`, `AcidSwampEntity` (zone), `CorrosiveFogEntity`, `BloodSpearEntity`, `BloodDropEntity` (the surviving drop) all `extends LOTMProjectile` or `LOTMEntity`; `CriminalToxicSmokeEntity` exists; devils are `PlayerMobEntity`.

## 4. Abilities by Sequence

Numbers are starting points for `value()` formulas. Tooltips and the pathway JSON stay number-free.

### Seq 9: Criminal
- **Criminal's Body** [C], passive: strength, speed, hardiness (existing attribute tables).
- **Lethal Know-how** [C], passive: any held item hits like a weapon of its tier (a spoon, a book, a stick); bonus damage with non-weapon items and with improvised throws.
- **Predator's Instinct** [C/A], toggle: wounded, fleeing or weaker nearby targets get a faint outline (ClientUtil). Does not show anything through the shadow world.
- **Trophies** [O]: a kill of an armed or aware target can drop a **Trophy** (named after the victim). Trophies feed Appetite and are the Seq 9 potion's "trophy taken in a crime".
- **Cogitation**: exists.
- Acting [C/A]: *some conscience remains*. KILL acting for killing an **armed or hostile** target; helpless targets give far less acting and Appetite.

### Seq 8: Unwinged Angel (Coldblooded)
- **Coldblood** [C], passive: fear, Awe and sanity damage barely register; battles feel calm (screen shake and panic effects reduced). The price is `COLDBLOODED`: blessings and other "good" buffs from others work weaker on you.
- **Demonic Attributes** [C], exists: two to three personal devil powers rolled at Seq 8, from the pool (Slowness, Language of Foulness, Poisonous Flames, Feast of Suffering, Toxic Smoke). Proposed additions to the pool: **Corrosive Spit** (acid projectile), **Brand of Sin** (a touch mark that smoulders), **Night Skin** (chameleon camouflage). Count keeps `min(11 - seq, 5)`.
- **Slowness**: palms pressed down make targets sink and slow. Exists.
- Acting [C/A]: *calm at the kill*. CUSTOM when you kill while Coldblooded and unhurt for a window; HURT for hitting a target who is "good" (a villager's defender, a hero-flagged player).

### Seq 7: Serial Killer
- **Devil Knowledge** [C], exists: devil menu with Favor. Now also shows spree progress and open contracts.
- **Killing Spree** [C/A] (§3.4): kills matching a devil's preferences earn Favor.
- **Summon Devil Projection** [C]: spend Favor to contact a devil (contract roll, §3.4). The projection obeys, or a high-ranking one finds a loophole.
- **Hindrance** [C], toggle: your divination resistance rises, and divination or spirit channeling aimed at you gives false or partial answers (distorts, doesn't just block).
- **Stronger demonic attributes** [C]: Toxic Smoke gains chameleon camouflage; Night Skin synergises.
- Tough body, sharper mind: attribute step.
- Acting [C/A]: *a distinctive killing spree*. CUSTOM when you complete a spree for any devil; extra when the victims share a trait (same Sequence, same biome, same night).

### Seq 6: Devil
- **Devil Form** [C], toggle: nearly 3 blocks tall, goat horns, bat wings of sulfur flame, black armoured skin. Breaks bindings (removes `BINDING`, held states). Fires a **volley of sulfur fireballs** (wide outside of form: three). Drains spirituality and Appetite. Fear has a reason to fear you: nearby low-Sequence mobs panic.
- **Devil's Body** [C], passive: big stat jump, armour-like skin, damage-absorbing flesh, resists most poisons, some curses and fire, fearless, afterimages when fast.
- **Malice Perception** [C], passive (§3.8).
- **Spells of Flame, Poison and Filth** [C], one item with modes (left-click cycles): **Sulfur Fireball**, **Sword of Lava** (huge burning scimitar; beats Sun pillars against non-undead, non-corrupt targets), **Flame Cage** (can catch projectiles), **Poison-Flame Control** (reshape your own flames), **Volcanic Eruption**, **Toxic Vapour**.
- **Language of Foulness** [C], exists: Slow, Die, Corruption (§3.5).
- **Devil Form parts** [C/A, owner idea]: the Head slot unlocks here (§3.3). The Head part shows on you at all times and tunes your form.
- **Lineage powers** [C/A] (§3.3): from the tags of your collected parts.
- **Bloodlust** [C] (§3.1 live): Starving state becomes real; satisfied by kills and Offerings.
- Acting [A]: *master the hunger*. CUSTOM when you feed after being Starving **without losing control**; KILL acting for finishing a target with Devil Form or a sulfur spell.

### Seq 5: Desire Apostle
- **Desire Read** [C], passive: look at a target to see its current Desire (§3.2).
- **Seed of Depravity** [C]: plant a Seed in a target that is showing a Desire. Growth and payoffs per §3.2.
- **Inflame** [C]: boost a Desire you can see. Short and obvious: the target visibly burns with it, lowers its resistance to the matching payoff.
- **Mental Shock** [C]: burn your horns (a cooldown measured in minutes, not seconds) to force one emotion on a target they cannot refuse by will alone (they can still resist by Sequence). Horns visibly regrow.
- **Desire Incarnation** [C], toggle: dissolve into a black liquid; dodges harm, hides movement, passes small gaps, and inflames desires around you. Spirituality and Appetite drain.
- **Individual powers** [C/A]: Shadow-Shifting (turn into shadows to reposition, leave the body behind) or Desire Symbiosis (you can't be fully killed while a linked desire in your target survives; cleansed by `PURIFICATION`), by the tags of your parts. The Arms slot unlocks here.
- Ritual [C/A]: *serial killing spree against the fallen*. Adaptation: **13 to 49** victims who are **Fallen** (Beyonders or mobs with high corruption, bandit-type mobs, or players the server flags as Fallen; players only if the server opts in, Q4). Kills at least three **in-game days** apart (sooner risks losing control), no more than nine days apart (or it resets), and you must **eat an Offering** from each victim before the next kill (item dropped by the victim, eaten like food; the Starving state is the pressure). `RitualType.ACTION`.
- Acting [C/A]: *give in, carefully*. CUSTOM when a Seed you planted pays off, extra when the target was a higher Sequence.

### Seq 4: Demon (Demigod)
- **Eroding Presence** [C], passive aura: nearby non-allies get careless. They don't notice small threats, and `DELUSION` builds slowly. Does not stack with Awe-type auras (stronger wins). Skips allies and the shadow world.
- **Acid Swamp**, **Hellfire**, **Corrosive Fog** [C]: area spells. Acid Swamp slows and corrodes; Hellfire is the Seq 4 sulfur tier; Corrosive Fog eats armour.
- **Filthy Illusion** [C]: shows targets a twisted version of their own desire; they flail at it. Uses the existing illusion tools, `MADNESS` aspect.
- **Projection (free)** [C]: summon a devil projection **without Favor**, from your own spirituality. Weaker than a contract summon, but obedient (no loophole).
- **Fuller Foulness** [C]: Confusion, Sloth, Blasphemy (§3.5).
- **Desire Control, no trigger** [C]: voice, eye contact or gestures swell a target's or an area's emotions into delusion. Reads desire at range. Causes mental collapse, madness or loss of control.
- **Malice Ledger** [A]: the warning from Malice Perception reaches much further, and lists up to a handful of beings currently holding lethal intent toward you in range, in order of danger. (The canon "1–2 days ahead" is flavour only; the mod has no clock for it.)
- **Partial Demon Transformation** [C/A]: hold one of your unlocked parts transformed on long-term (horns, claws, wings, legs) for special effects. Incomplete Mythical Creature Form. The Legs slot unlocks here.
- Ritual [C/A]: *10,000 souls willingly sold*. Adaptation: **Soul Pledges.** A willing player or villager signs a **Soul Contract** (a clickable accept line; no forced signing). Each Pledge is weighted by the signer's rank (an ordinary villager counts 1, a Sequence 9 Beyonder 5, each Sequence above that adds more), and the ritual needs total weight over a config number (default 30). Signers keep living; a Pledge is a hook the Devil can later call (Seq 3 whispers, Seq 1 domain). Breaking a Pledge costs the signer corruption. `RitualType.ACTION`.
- Acting [A]: *cunning, not brute force*. CUSTOM when a Delusion ends with the target killed by their own allies or hazards.

### Seq 3: Blatherer (Voice authority)
- **Every Word** [C]: speak any registered word; Beyonders lose control, take heavy damage, become confused or are cursed. Words ignore line of sight but not the shadow world.
- **Whisper** [C/A]: with a **connection** (a Seed, a Pledge, a Contract, a Brand of Sin), whisper into a distant target's ear. Delivers a delayed word that kills them somewhere "safe" (their respawn point, their sleeping spot). Defeated by anti-divination of higher Sequence; never an instant kill; costs a lot of Appetite and spirituality.
- **Strike Back** [C]: when a threat you sense starts casting at you, your Foulness answers automatically once per window.
- **Hear Prayers** [C]: listen to prayers within a range (reads `Faith`).
- Partial Corruption authority: mind and spirit; sanity hits go through `SanityUtil` only.
- Ritual [C/A]: *shared life and death with a demigod of a purifying or life pathway.* Adaptation: a **Bond of Shared Fate** contract between you and a consenting Seq 4 or higher player of Sun, Twilight Giant or Mother (the only pathways named by canon; server may widen it). While the Bond is in force you drink. If either dies, the other takes massive damage (not death). Duration set by config. `RitualType.STATE`.
- Acting [A]: CUSTOM when a word you spoke lands on a higher Sequence.

### Seq 2: Bloody Archduke (Angel)
- **Seed of Malice** [C]: plant a Malice Seed in a target's mind. **If you die while one is planted** (within range, with a link), you revive inside the target, burning their desires and blood; the target is heavily damaged and `FILTHY`. Linked selves (clones, mirror bodies, substitutes) are eroded too. Once per long cooldown. You can also make a target briefly **cold-blooded**: their malicious acts then push them toward the Abyss.
- **Malice Incarnation** [C]: your malice overpowers mental control (a Demoness charm turns into possessiveness instead of paralysis) and causes mind-blanking fear in lower Sequences.
- **Blood Sovereign** [C]: command your own and others' blood and fluids. Blood spear, blood whip, bleeding on contact. **Regenerate from a single drop**: if any `BloodDropEntity` of yours survives a kill, you reform there over time (a vulnerable window; `PURIFICATION` or fire on the drop stops it). Your blood corrodes and pollutes; victims bleed and their desire ignites.
- **Complete Mythical Creature Form** [C]: a body of congealed blood that liquefies and reforms, built from all four of your parts (§3.3). Big spirituality drain. The Torso slot is full by now.
- Ritual [C/A]: *sacrifice thirteen settlements to the Abyss.* Adaptation: **Blood Altars** in 13 distinct villages (not player claims, unless the owner consents), each with at least a set number of villagers (default 10), within a set span (default 3 in-game months, config). You kill the inhabitants and repaint the altar with their blood. Player-built bases never count. A server that dislikes this can swap it for a milder condition in config. `RitualType.ACTION`.

### Seq 1: Filthy Monarch
- **King of Filth** [C]: rule the dirty and the sinful. Summon filthy things (**Abominations**), and directly affect targets that hold sinful traits (corruption above a threshold, `EVIL` flagged). Same-Sequence Angels are contaminated by seeing or nearing you unless they carry purifying authority.
- **The Corroder** [C]: your flames, fog and ground all corrode. Barriers thin and break over time; no barrier is permanent against you.
- **Flames of the Abyss** [C]: burning + corrosion + toxin + corruption. Fire immunity only blocks the burn part.
- Ritual [C/A]: *corrupt a nation.* Adaptation: pick a **region** (a faction territory or a configured radius). Hold **three strata** at once: a ruling circle (≥N Pledged players), a fallen middle (≥N under Seeds), and a despairing mass (a corruption level across the region). All three must hold for a set time. `RitualType.STATE`.

### Seq 0: Abyss
- **Degeneration** [C]: a zone where degeneration happens. Acts that break the actor's own principles (killing the helpless, betraying a Pledge, breaking an oath) cost less corruption and feed the zone.
- **Desire / Corruption / Filth / Curses / Malice** [C]: induce and ignite desire, spread corruption and filth, curse spirit and mind, malice as a black liquid that travels through living beings.
- **Deviants** [C]: mutate a target (random individual change from the Demonic Attribute pool; lasting).
- **Flame and Corrosion** [C]: everything can be corroded; flames of degeneration.
- **Abyss Divine Kingdom** [C]: reuse `DivineKingdomBlockEntity`; traits shift with your leanings. Everyone has an Abyss in their heart: entering weakens a person's resistance in proportion to their own corruption.
- **No fixed form** [C]: each viewer sees the Abyss as what they fear or crave. **You compose the Devil's base silhouette from any parts in the catalog** (§3.3); the client then applies a viewer-seeded distortion (a few shader/bone tweaks, not a new model).
- Ritual [C/A]: *turn a continent into an abyss.* Adaptation: convert N chunks (config, default a few thousand) to **Abyssal Waste**, with every settlement inside corrupted or ruined.

## 5. Build order

1. **Prep commit**: fix the Prisoner/Criminal corruption layer, `DepravityStates`, `DepravityReactions`, Appetite meter, `SulfurFlames.tier`, `FoulnessWord` registry, headers, creative tab. Gametest: a sulfur fire hit applies Burning + poison, `PURIFICATION` removes `FILTHY`, an ally isn't hit.
2. **Seq 9–7 polish**: Lethal Know-how, Predator's Instinct, Trophies, Hindrance, convert Devils to data, Spree and contract roll.
3. **Seq 6**: Devil Form, Malice Perception, the spell item, full Foulness (Die + Corruption), Lineage.
4. **Seq 5**: Desire, Seed, Inflame, Desire Incarnation, Mental Shock. Review with `lotm-reviewer` (no instant kills, delayed payoffs, Sin-Bearing).
5. **Seq 4–3**: Soul Pledges, Eroding Presence, area spells, Every Word, Whisper. Cross-cutting (Pledge ledger, Whisper connections, Bond): review + multiplayer test.
6. **Seq 2–0**: Seed of Malice, Blood Sovereign, Abominations, Abyss. Depends on the Aspects and region/faction work for the rituals.
7. Acting and rituals per Sequence as each batch lands; pathway JSON lines; FX pass: pale-blue flame, devil wings, black liquid, congealed blood.
8. **Devil Parts** can ship in parallel with step 3: slot data (`CriminalPathwayData`), part JSON loader, a shared base skeleton, then 3 Head parts first. Arms/Legs/Torso follow their Sequence batches.

## 6. Owner questions

> [!question] Open decisions
> Tick a box once the owner has answered; write the answer under the question.
>
> - [ ] **Q1. Pathway name in the UI.** Canon: Abyss; the mod: Criminal; the theme: Devil. Keep `Criminal` as the code and display name, add "Devil" as the alias in the pathway info, or rename?
> - [ ] **Q2. Lineage: choose or roll?** Superseded by the Parts system (§3.3): lineage comes from the tags of the parts you collect. Keep only if you want a roll as a fallback.
> - [ ] **Q3. Appetite on non-lethal servers.** Some servers disable PvP. Proposal: Appetite can be fed by mobs and Offerings so the pathway still works; PvP just feeds it faster.
> - [ ] **Q4. Who counts as "Fallen" (Seq 5 ritual)?** Proposal: mobs and Beyonders above a corruption threshold, plus players a server flags. Players only if the server opts in. Or drop players entirely and use mob/NPC Fallen only.
> - [ ] **Q5. Blood Altar ritual (Seq 2).** Canon is mass murder of villages. Proposal: villages only, never player bases, with a config. Is that OK or should it be swapped for something less destructive for everyone?
> - [ ] **Q6. Soul Pledge weight and cost.** Defaults (30 weight, corruption on break) are placeholders. Needs playtest.
> - [ ] **Q7. Bond of Shared Fate.** A real consent contract between two players. Do we have a contract UI (Justiciar Contracts?) to reuse, or is this a new one?
> - [ ] **Q8. In-game days vs real days.** Spree and ritual timers in this draft use in-game days. Real days are safer for long rituals but slower. Which?
> - [ ] **Q10. Seq 0 form.** Canon: no fixed form; each viewer sees what they fear. Idea: you choose the parts. Proposal: you choose the base silhouette, viewers see a fear-distorted version of it. Alternative: they all see your exact choice.
> - [ ] **Q11. Part sources.** Slot unlock Sequences and where each part comes from (table in §3.3) are placeholders. Which sources do you want (potion, desire-matching kills, devil gifts, rituals)?
> - [ ] **Q12. How many parts per slot at launch?** Modeling is the cost. Proposal: 3 per slot (12 parts), with a shared base skeleton so servers can add more later.
> - [ ] **Q9. Skin items** (Seq 6 human-skin disguise lineage). Cosmetic disguise only, or full identity (nameplate, divination answers)? Overlaps the Hanged Man / Disguise work.

## 7. Risks

> [!warning]- Risk list (click to fold)
> Each item needs an answer before its Sequence batch ships.
>
> - **Appetite can feel like punishment.** Starving must be a state you can manage, never a death spiral. Cap penalties; always allow feeding from mobs.
> - **Desire reads must stay cheap.** Read on look, not per tick; cache a short result. Mob defaults avoid scans.
> - **Seeds and Pledges are ledgers.** They need cleanup on logout, death, dimension change and `removeTags`; if a Seed's owner loses the pathway, the Seed dissolves.
> - **Whisper and Seed of Malice are the pathway's remote-kill tools.** Both are delayed, require a connection, and can be defeated by anti-divination or purification. Cap them so they can't be spammed from out of sight.
> - **Modeling cost of parts.** 4 slots x several variants multiplies fast. Mitigate with one shared Devil base skeleton, bone-swappable part models, and a small launch set; do not model every combination.
> - **Corrosion and Ooze griefing.** Restore blocks after a delay, respect claims and the mob-griefing rule.
> - **Sin-Bearing.** Every planting, curse, corrosion and malice effect lands through the central appliers (`applyMobEffect`, `addCorruption`, `SanityUtil.decreaseSanity`), and the code acts on the entity `States.apply` returns.
> - **Shadow world.** Seeds, Pledges, Foulness, zones, Eroding Presence and Abyss kingdoms don't cross it.
> - **Language of Foulness is chat-typed.** It conflicts with chat moderation and spam filters on some servers. Keep a keybound fallback (word wheel) in mind; do not rely on chat only.
> - **Overlap with Demoness and Chained.** The aspects table already gives the Devil `DESIRE`, `FILTH`, `CORRUPTION`, `CURSE`, `MADNESS`, `VOICE`; keep Devil curses on `VOICE` and Chained curses on `THREAD` / `TRAP`, or the two pathways blur.

## 8. Related

- Canon: [[Abyss Pathway]] · [[Abyss]] · [[Mother Tree of Desire]] · [[Farbauti]] · [[Chained Pathway]] · [[Blood Sanctify Sect]] · [[Language of Foulness]]
- Design: [[Aspects v2 Proposal]] · [[Dual+ Beyonders Design]] · [[Authority Dominion and Aspect Stripping]]
- Sibling drafts: [[Hunter Pathway Implementation Draft]] · [[Justiciar Pathway Implementation Draft]] · [[Seer Pathway Implementation Draft]] · [[Moon Pathway Implementation Draft]]
- Hub: [[Unofficial Hub]]

%% Canon note: the wiki's "Language of Foulness" page is a Hanged Man charm; the mod's ability of the same name is the Abyss Seq 6 spell set. %%
