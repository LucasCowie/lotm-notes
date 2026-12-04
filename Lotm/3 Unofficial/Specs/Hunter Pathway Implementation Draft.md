---
title: Hunter Pathway Implementation Draft
status: draft
date: 2026-10-15
branch: claude/hunter-pathway-draft (design targets ability-rework framework)
tags: [lotmcraft/spec, lotm/pathway/hunter]
---
# Hunter Pathway: Implementation Draft

How the Hunter (Red Priest) pathway would go into LOTMCraft on the rework framework. It's a starting point for owner decisions, not a final spec. Canon source: [[Red Priest Pathway]].

Labels: **[C]** canon, **[A]** canon idea adapted to Minecraft, **[O]** original LOTMCraft content.

> [!important] Build the world, not the novel
> The rules stay canon: the pathway grows through **blood, fire, chaos and conflict**, it's strongest **with a team**, it has the **highest damage output from Seq 5 on but no instant kills**, and its power comes from **War** (Weakness, Conquest, Sacrifice). The Einhorn/Sauron families, the Iron and Blood Cross Order and Salinger's Banner are inspiration only. Any player group can be a warband, and any server can grow its own war houses.

## 1. Where the pathway stands today

A shell. Nothing can be cast.

| Piece | State | Where |
|---|---|---|
| Pathway class, names, IDs, stats | Exists. `getColorFormatting` is DARK_RED | `beyonder/HunterClass.java` |
| Ten sequence classes, linked 9→0 | Exist. Acting maps empty, no rituals | `beyonder/pathway/hunter/*Sequence.java` |
| `getItems` | Only `ALLY_MAKER` at Seq 9 | `HunterClass.getItems` |
| `applyAllModifiers`, `add/removeAllEvents`, `sanityEvent` | Empty | `HunterClass` |
| Corruption layer | Exists | `LayerClasses/HunterCorruptionLayer.java` |
| Pathway JSON | Seq 9 Cogitation, Seq 2 Angel's Flight | `assets/lotm/pathways/hunter.json` |
| Characteristics, potions | Models exist | `models/item/characteristics/hunter_*` |
| Sleepless Hunter bloodline | Exists (unrelated, name only) | `sleepless_pathway_data/bloodlines_util/HunterBloodline.java` |
| Ability folder | **None** | |
| Sequence id typo | `conquerer` / `ConquererSequence` | Keep the id (saves depend on it); fix only the display name if needed. |

## 2. Pathway identity

The Hunter is about **War: find the weakness, set the fire, lead the charge.** Other pathways win duels; the Hunter wins *fights between groups*, and is the pathway that gets stronger the more people stand behind it.

Design pillars, by tier:
- **9–8: The hunter.** Tracking, traps, terrain sense, and taunts that pull enemies into those traps.
- **7–6: The arsonist.** A full fire kit that grows from close-range flames to fire travel, plus conspiracy (misdirection, fake trails, incitement).
- **5: The reaper.** Weak points. Every target has them, and hitting them is the pathway's damage.
- **4–3: The commander.** Steel, the Warband (Chain of Command), war songs, Fog of War, Sacrifice.
- **2–0: Calamity.** Weather of war, shared powers across the whole warband, Conquest, Lord of War.

The one-sentence pitch: **every Hunter power either finds a weakness or makes the team stronger.**

### Overlap guard

| Other pathway already has | The Hunter must not copy it. Instead it gets |
|---|---|
| Sailor weather (Hurricane, Tornado, LightningStorm, AcidicRain, Tsunami) | Weather Warlock weather is **battlefield weather**: a zone that buffs your warband and punishes the enemy side (hail on enemies, fog around allies). No water/ocean set pieces. Reuse Sailor's weather *visual* helpers where they exist, not its abilities. |
| Bard Sun fire (holy, purifying) | Hunter fire is **war fire**: no purification bonus, burns spirit bodies, colour tiers by Sequence (§3). Never `PURIFICATION` aspect. |
| Warrior `Gigantification` | The Calamity Giant is a **burning iron skeleton** that spreads fire and stirs weather; it's a transformation state with its own effects, not a size buff. |
| Assassin `Instigation` (Demoness, the neighbouring pathway) | Conspirer **Incitement** redirects *who mobs/players are angry at*; no Instigation-style frenzy. Canon says they're similar, so keep them visibly different in effect. |
| Monster / Warrior danger sense | Hunter danger intuition is **trap and ambush** sense: warns about block traps, hidden entities on your trail and pursuers, not general incoming attacks. |
| Marauder ability theft | Gathering **borrows** from a willing warband member and gives it back. The member loses the power while it's lent [C]. Nothing is stolen from enemies until Seq 1 Conquest, and even then only from conquered soldiers. |

## 3. Existing systems to reuse (do not rebuild)

| Need | Reuse | Note |
|---|---|---|
| Fire damage + lingering burn | `Aspect.FIRE`, `LOTMStates.BURNING`, the default fire→Burning reaction | Every Hunter flame is a FIRE hit. Water/Soaked already counters it. |
| Weakness hits | `LOTMDamage.deal`, an over-time predicate (already being added for Monster) | Cull must never stack with over-time ticks. |
| Taunt / frenzy | `AfflictionStates.FRENZY`, `BATTLE_HYPNOTISM` | Provocation gets its own state (below) but reuses Frenzy for loss of control. |
| Marks | `LOTMStates.MARKED` (generic) | Quarry gets its own state because it carries an owner and tracking data. |
| Allies | `BeyonderUtil.areAllies / getNonAlliesNearby`, `ALLY_MAKER` | The Warband is a **subset of allies** that opted in. |
| Factions | `FactionData`, claims, `FactionCommand` (factions branch) | Optional: a faction can be the warband by default. War rituals read faction wars. See Q2. |
| Teleport/escape blocks | `TeleportLocks`, `Aspect.TELEPORT_LOCK` | Fog of War blocks spirit-world escapes. |
| Divination gate | the existing Divination vs Anti-Divination check | Fog of War raises anti-divination of everyone inside. |
| Toggle / channel casts | `ToggleAbility`, `ActiveCasts` | Fire Armor, Galvanization, War Song are toggles. Compression is a charge. |
| Rituals, acting | `RitualClass` (`KILL/HURT/ACTION/STATE`), `ActingClass` (`KILL/HURT/CUSTOM`) | |
| Angel's Flight, Cogitation | Already in hunter.json | Keep. |

### New shared pieces (prep commit, before any ability)

1. **Flame Tier [O, from canon colours]**: one helper, `HunterFlames.tier(seq)`, that every fire ability reads for colour, heat, explosion size and block-ignite rules. No per-ability scaling copies.

   | Seq | Flame | What changes |
   |---|---|---|
   | 7 | Red | Base. Fire is close-range; ranged fire costs more. |
   | 6 | Crimson-white | Faster charge; conjured weapons can parry. |
   | 4 | Bluish-white | Bigger blasts; flaming weapons hit like small fireballs. |
   | 3 | Azure | Allies standing in your fire don't burn. |
   | 2 | Violet-azure | Battlefield-wide spells. |
   | 0 | Colourless | Burns things that normally don't burn (fire immunity is reduced, not ignored). |

2. **Quarry [A]**: the Hunter's mark. `HunterStates.QUARRY` (owner UUID, stacks of "intel"). You gain intel by tracking (following its trail), being hit by it, or Weakness Investigation. Intel is what everything else spends: Provocation lands better on Quarry, Cull needs intel to hit a true weak point. One Quarry at a time early, more later. **This is the pathway-wide number**, like the Justiciar's VIOLATOR stacks.

3. **Trails [O]**: entities you've seen leave a short-lived server-side trail (positions every 20 ticks, kept a minute, only for your Quarry and nearby non-allies). Rendered client-side as faint footprints only while you focus (Hunter Senses). One ring buffer per tracked target, not per tick for everything.

4. **The Warband [C/A]** (signature system, unlocks at Seq 4): a list on the leader: member UUIDs, leader UUID.
   - **Joining** [C]: the member must be willing. Leader uses *Chain of Command* on an ally; the ally accepts in chat (a clickable line). Unwilling members need a ritual at Seq 3+.
   - **Leadership** [C]: the leader must be the highest-Sequence Hunter in the band. A tie or a challenger is settled by a duel (Q4).
   - Size cap by Sequence (starting values: 4 → 5 members, 3 → 12, 2 → 30, 1 → any).
   - Only server-side; members get a light HUD line (leader name, member count) via ClientUtil.
   - Every warband effect checks the shadow world and dimension (no links across).

5. `ability/state/pathway/HunterStates.java`: `QUARRY`, `PROVOKED`, `FIRE_ARMOR`, `GALVANIZED`, `FOG_OF_WAR`, `WAR_SONG`, `SACRIFICE_BANNER`, `CONQUERED`, `CALAMITY_GIANT`. `ability/rules/pathway/HunterReactions.java`: Galvanization vs FIRE (immune) and vs "melts steel" hits; Courage vs MENTAL/fear; Fog of War vs divination.

6. A `// Hunter` header in `AbilityTags`, `WorldTags`, `WITHER_ABILITY_TAGS_EXEMPT`, `removeTags`; creative tab; `getItems` map; lang; item models (`hunter_*`).

7. Entities: `FireRavenEntity`, `BlazingSpearEntity`, `FireballEntity` (Compression/Giant Fireball), `FlameBombEntity` (delayed) all `extends LOTMProjectile`; `FireWallSerpentEntity`, `FlameDecoyEntity`, `ConqueredSoldierEntity` `extends LOTMob`; `HunterTrapEntity` (block-attached, invisible to non-owners unless revealed).

## 4. Abilities by Sequence

Numbers are starting points for `value()` formulas. Tooltips and the pathway JSON stay number-free.

### Seq 9: Hunter
- **Hunter's Body** [C], passive: strength, speed, healing and a little reach (attribute modifiers in `applyAllModifiers`). Less fall damage (cat agility).
- **Hunter Senses** [C], toggle: while sneaking and focused, see Trails, hear footsteps as direction pings, and see a target's rough weight/size class. Off by default (canon: only when focusing). Shows nothing through the shadow world.
- **Mark Quarry** [A]: look at an entity to make it your Quarry. Its trail is always visible to you while Senses are on.
- **Trapcraft** [C/A]: a small craftable kit, no recipe book needed for Hunters: **Snare** (roots), **Tripwire Charge** (small explosion, `Aspect.FIRE` + `BURST`), **Pitfall** (breaks the floor). Traps are `HunterTrapEntity`, hidden from non-owners, revealed by Spirit Vision/danger sense from other pathways. You get bonus damage against anything caught in your trap.
- **Terrain Sense** [C], passive: unstable blocks near you (gravel/sand over air, lava under thin floors, powder snow) get a faint outline when Senses are on. You remember blocks you changed: a list of your last placed traps and broken blocks.
- **Wild Knowledge** [C], passive: hunters know what's edible; raw meat and poisonous food don't give hunger/poison; better mob drops from hunting.
- **Cogitation**: exists.
- Acting [C/A]: *"everyone is both prey and hunter"*. KILL acting when you kill a mob **stronger than you** (more health), extra if it died in your trap; CUSTOM for killing your Quarry after tracking it.

### Seq 8: Provoker
- **Provocation** [C], active: taunt a target.
  - Mobs: forced to target you (clears their other target).
  - Players: `PROVOKED` state. Any ability they cast that **doesn't target you** costs more and is weaker; damage they deal to you is slightly higher too (rashness). Repeat taunts or low sanity tip them into `FRENZY` briefly [C: loss of control].
  - Works better the more Quarry intel you have [C: knows what will set *them* off].
- **Hostility Aura** [C], toggle: nearby Beyonders who lost control and wild beasts focus on you. Lure tool for traps.
- **Read the Trigger** [C], passive: looking at your Quarry shows one line of "what sets them off" (their pathway or last ability used), client-only via ClientUtil.
- **Spirit Vision** [C] with a gesture: reuse the shared Spirit Vision.
- Acting [C]: provocation is a tool. CUSTOM when a target you Provoked walks into your trap or dies within a short window; extra when the Provoked target was a higher Sequence [C: "provoke the stronger"].

### Seq 7: Pyromaniac
One fire kit, built on Flame Tier. Fire is strongest close to your body [C].
- **Compression** [C]: charge a fireball; longer charge = bigger. Release to throw.
- **Fire Armor** [C], toggle: burns attackers, fire resistance. Spirituality drain.
- **Flame Weapon** [C]: conjure a fire sword/whip/spear for a while. Can't block at Seq 7 [C], can at Seq 6.
- **Flame Enchant** [C], toggle: your melee and arrows set fire and add a FIRE hit.
- **Delayed Flame Bomb** [C]: place or throw a bomb that blows up after a delay or when you trigger it. Pairs with traps.
- **Ignite Within** [C]: a melee hit plants fire inside the target; recast to detonate.
- **Four Fire Spells** [C], one item with modes (left-click cycles, like other multi-mode abilities): **Fire Ravens** (homing, several targets), **Wall of Fire** (serpents that hold a burning line), **Blazing Spear** (pins and burns), **Giant Fireball**.
- **Burns spirits** [C]: Hunter fire hits `SPIRIT` / `INCORPOREAL` targets for full damage.
- Passive: strong fire resistance, explosions still hurt [C]; ranged danger intuition improves.
- Fire grief guard: block ignition respects claims/mob griefing (config).
- Acting [C/A]: *a Pyromaniac sets minds alight, not just matter*. HURT with fire; CUSTOM when you **burn yourself** on purpose (cast while standing in your own fire) or when fire is used as a threat (an enemy flees out of your Wall of Fire). Pure arson (burning blocks) gives nothing.

### Seq 6: Conspirer
- **Flame Transformation** [C]: merge into a thrown fireball/fire weapon and appear where it lands. Can carry one ally (they take the fire). `Aspect.TELEPORT`, so Justiciar Prohibitions and `TeleportLocks` stop it. Range grows with digestion.
- **Incitement** [C/A]: talk a mob or player into new anger: redirect a mob's target to another entity, or give a player `PROVOKED` toward someone *else* (not you). Turns enemy groups on each other.
- **Conspiracy** [C/A]: misdirection tools.
  - **False Trail**: leave a fake Trail and a short-lived decoy footstep sound; enemy trackers (including other Hunters) follow it.
  - **Feint**: your next hit after a dodge or misdirect lands on the back of the target (bonus damage).
- **Insight** [C], passive: see a Provoked or Quarry target's current target and their cooldowns.
- Flames go crimson-white; Compression charges faster [C].
- Acting [C]: *hide your real motives*. CUSTOM when an enemy is killed by someone you Incited, or follows a False Trail into a trap.

### Seq 5: Reaper — *Weak points*
- **Weakness Investigation** [C], active/toggle: look at a target to reveal **weak points** as small markers on its body (head, joints, a random "true weak point"), Quarry intel speeds this up. Also works on:
  - blocks/structures (the one block that collapses a wall: break it and the unsupported blocks fall),
  - barriers and shields from other pathways (marks where a hit ignores them),
  - spirits and incorporeal bodies.
- **Cull** [C]: a strike aimed at a weak point. Normal weak point = big bonus; true weak point = huge, and **three culls in a row on the same target** add a lasting wound (max health cut until healed). **Never an instant kill** [C]. Expensive.
- **Precision** [C], passive: fire spells home properly; Giant Fireball can split into many small aimed shots. Fire Ravens with Precision stay cheap [C].
- **Flame Decoys** [C]: moving copies made of fire.
- Flame Transformation range grows a lot [C].
- Ritual [C/A]: *capture a stronger foe and drink before them*. Adaptation: a Beyonder of a higher Sequence (player or Beyonder mob) must be held helpless (Snare, Stun, Paralysis, or a Prisoner/Justiciar lock) within a few blocks while you drink. More captives or higher Sequence = better (lower loss-of-control chance). `RitualType.STATE`.
- Acting [C]: *culling means taking a harvest*. KILL acting on targets finished by Cull, with extra when you took loot or a characteristic from them.

### Seq 4: Iron-blooded Knight — *The Warband begins* (Demigod)
- **Chain of Command** [C] (opens the Warband, §3.4):
  - **Communication**: members get a ping (direction + name) when one of them is hit by a big attack or marks a Quarry; the Quarry's trail is shared.
  - **Strength Concentration**: leader active. Drains spirituality from members into the leader and gives a damage boost for a short time.
  - **Alleviation**: toggle. Damage (and MENTAL/sanity hits) the leader takes is split across nearby members. Goes through the normal hurt path so Sin-Bearing still sees it.
- **Weaponizing** [C]: right-click any item (a stick, a book) to make it a real weapon for a while; throwing it is a heavy hit. Can carry a fireball for long-range **bombardment** at a fixed spot (slow, telegraphed).
- **Galvanization** [C], toggle: body and flames turn to steel. Immune to FIRE, big resistance, slow. Doesn't protect against "melts steel" hits (big fire/heat from Seq 4+ fire users, Sun pathway).
- **Courage** [C], passive: resistant to fear, Awe and MENTAL hits (`HunterReactions`).
- **Flame Body** [C]: split into flames to dodge one hit (cooldown); heal by standing in natural fire/lava.
- Bluish-white flames [C]. Cull works at Demigod level.
- **Partial Calamity Giant** [C]: visual only for now (FX pass).
- **Gender change** [C]: see Q5.
- Ritual [C/A]: *form a team of thirty and make each of them strong*. Adaptation: you lead a group (allies or faction) of N players, and in the last real-time week each of them advanced at least one Sequence or reached a set Sequence while grouped with you. Scale N by server size via config (default 5). `RitualType.ACTION`.

### Seq 3: War Bishop
- **War Song** [C], toggle: Warband members near you get damage and resistance; enemies near you get weaker mind (MENTAL resistance down, sanity drain).
- **War Cry** [C]: one-shot: allies get a short burst, nearby enemies are Stunned briefly (`applyStun`) if lower Sequence.
- **Fog of War** [C]: a fog zone. Everyone inside except you has dulled senses (no nameplates, short view range); teleports and spirit-world escapes out are locked (`TeleportLocks`); divination and curses aimed inside fail. The Bishop sees clearly.
- **Crowd Control** [C]: rust-red links between members: they take less damage from **outside** the group (not from each other).
- **Gathering** [C/A]: move strength around the band.
  - Take: borrow one ability from a member within range; they lose it while you hold it [C].
  - Give: lend one of your abilities to a member who accepts.
  - Fusion only with **Demoness pathway** teammates [C]: their ability + yours makes a combined cast (Q6: start with none and add pairs later).
- **Sacrifice** [C/A]: once per **war** (see below), offer to the Essence of War. A crimson banner mark (`SACRIFICE_BANNER`): Chain of Command reaches further, and you **temporarily get one Weather Warlock power** [C]. Doesn't work in sealed spaces (Concealed Spaces, closed dimensions).
- **What a "war" is [O]**: a `WarState` on the leader that starts when the warband fights another group (3+ hostile players or a faction war, or a raid/boss event) and ends after a quiet period. Rituals, Sacrifice and acting all read it.
- Pure azure flames: allies don't burn in your fire.
- Ritual [C/A]: *lead your team to defeat a strong enemy force in a war*. Adaptation: win a `WarState` where the enemy side held more total Sequence power than your band, while you were the leader. A raid or Beyonder boss counts for single-player servers.
- Acting [A]: CUSTOM when your band wins a WarState; HURT when a member hits a target you marked.

### Seq 2: Weather Warlock — *Calamity*
- **War Weather** [C/A], one item with modes; each is a large zone centred on you that hits non-allies and helps the band: **Storm** (lightning on enemies), **Hail**, **Blizzard/Frost** (COLD → Frozen), **Fog** (Fog of War, stronger), **Calm** (ends other weather zones, including Sailor's, if your Sequence is high enough). Changes the world weather while active.
- **Shared Weather** [C]: members can each cast one weather mode you grant them, with your spirituality.
- **Charisma** [C], passive: villagers trade better, tamed animals follow better; players feel "drawn" (cosmetic line at most, never mind control).
- **Meteor Travel** [C]: launch yourself as a flaming spear/meteor to a far point. Impact damage.
- **Violet-azure flames**: Fire Ravens become flocks; Giant Fireball becomes a meteor shower [C].
- Weakness Investigation sees substitutes/avatars as one; Cull can hit them all [C].
- Galvanization becomes symbolic steel [C] (resists melting).
- **Full Calamity Giant** [C]: transformation state: taller, burning skeleton, sets fire around you, weather zones come with you. Big spirituality drain.
- Angel's Flight: exists.
- Ritual [C]: *single-handedly and very quickly force a change in a region's weather*. Adaptation: using the Seq 3 Sacrifice's borrowed weather power, change the dimension's weather alone (no warband help) within a short time window, in a biome/region you don't own. `RitualType.ACTION`.

### Seq 1: Conqueror
- **Conquest** [C/A]: break a target's will.
  - Mobs/villagers: become yours (`CONQUERED`), follow and fight for you, permanent [C].
  - Players: never permanent mind control. Proposal: a long `CONQUERED` state that stops them attacking you and your band and lets you pull them into the warband even if unwilling. Breaks if they are much stronger or get cleansed (Q7).
- **Puppets into Soldiers** [C]: turn items (seeds, dirt, mirror shards, your own flames) into `ConqueredSoldierEntity`. A soldier made with a **Beyonder Characteristic** gets that sequence's abilities [C]. Count limited by spirituality.
- **War Commander** [C]: temporary warband of any size in a big radius; no willingness needed for allies.
- **Spear of Destruction** [C]: advanced Cull; damage to clones/substitutes carries to the real body.
- **Self-Sacrifice** [C]: huge burst at the cost of most of your health/spirituality.
- Ritual [C/A]: *conquer a nation*. Adaptation: hold Conquest over a whole **village** (all villagers and golems) and N players, or a faction that surrenders to you (faction surrender command, Q2).

### Seq 0: Red Priest
- **Lord of War** [C]: everything is shared across the band: rank, abilities, spirituality pool. Swap places with a member [C].
- **War** [C]: start a WarState anywhere by gaze; inside a war zone you control who fights (allies can't be hit by friendly fire, enemies can't leave).
- **Destruction** [C]: colourless flames; what it kills can't be revived without preparation (blocks `REVIVAL`).
- **Conquest (land)** [C/A]: conquer territory; a conquered Sealed Artifact has its drawbacks suspended [C].
- **Sacrifice** [C]: interfere with any sacrificial ritual nearby; borrow Demoness powers via the City of Calamity.
- **Masculinity, Charm** [C]: flavour; see Q5.
- **Divine Kingdom** [C]: reuse the `DivineKingdomBlockEntity` pattern; anyone entering unprotected joins as a soldier.
- Ritual [C/A]: *win a war across a continent*. Adaptation: win N WarStates against different groups in a set real-time span.

## 5. Build order

1. **Prep commit**: `HunterStates`, `HunterReactions`, `HunterFlames.tier`, Quarry + Trails, headers/registration, creative tab. Gametest: a Hunter fire hit applies Burning and hurts an incorporeal spirit; an ally is not hit.
2. **Seq 9–8** (cheap, proves the identity): Body, Senses, Quarry, Trapcraft, Provocation.
3. **Seq 7–6**: the fire kit and Flame Transformation. One fire projectile base so all spells share code.
4. **Seq 5**: Weakness Investigation + Cull. Review with `lotm-reviewer` (damage formulas, no instant kill, over-time interaction).
5. **Seq 4–3**: the Warband, Chain of Command, Gathering, Fog of War, WarState. Cross-cutting (sharing abilities, splitting damage): review + `lotm-debugger` multiplayer test.
6. **Seq 2–0**: War Weather, Calamity Giant, Conquest, Lord of War. Depends on factions landing for war/surrender rituals.
7. Acting and rituals per sequence as each batch lands; pathway JSON lines; FX pass (fx-specialist): flame colour tiers, rust-red links, crimson banner mark, burning skeleton.

## 6. Owner questions

- **Q1. Traps as items or as an ability?** Proposal: one Trapcraft ability that places trap entities (no crafting), so they clean up with the ability and can't be duped.
- **Q2. Warband = faction?** Proposal: separate list, but a faction leader can make the whole faction their warband with one click. War rituals read faction wars when factions exist, raids/bosses otherwise.
- **Q3. Ritual group sizes** (Seq 4 team, Seq 1 conquest) depend on server population. OK as config values?
- **Q4. Leadership duels.** Canon: ties are settled by fighting. Enforce it (a challenge command, loser can't lead for a while) or just "highest Sequence leads"?
- **Q5. Seq 4 gender change / Seq 0 Masculinity.** Canon, but there's no gender in Minecraft. Proposal: a cosmetic note in the advancement message only, no mechanic.
- **Q6. Gathering fusion with Demoness.** Ship without fusion and add specific pairs later?
- **Q7. Conquest on players.** Canon is permanent submission. Proposal: never permanent on players; a long state that can be broken.

## 7. Risks

- **Ability sharing (Gathering, Lord of War) is cross-cutting**: a lent ability must be removed from the lender and returned on logout/death/dimension change, or it gets duplicated. Needs a single ledger and cleanup in `removeTags`.
- **Damage splitting (Alleviation)** must go through the normal hurt path and not loop (member hurt → split again).
- **Fire griefing**: block ignition at high tiers can wreck bases; respect claims and the mob-griefing rule.
- **Weather zones vs Sailor weather**: both change level weather; last-caster-wins plus Calm needs a rule in `HunterReactions`.
- **Trails** are per-target position history: cap targets and age, track only Quarry + nearby non-allies.
- **Shadow world**: Quarry, Trails, Provocation, Warband links and every zone must not cross it.
- **Highest damage, no instant kill** [C]: Cull's lasting wound must cap so three culls can't one-shot through a health cut.
