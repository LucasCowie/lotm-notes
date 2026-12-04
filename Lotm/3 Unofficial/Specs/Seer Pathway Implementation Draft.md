---
title: Seer Pathway Implementation Draft
status: draft
date: 2026-10-14
branch: ability-rework
tags: [lotmcraft/spec, lotm/pathway/fool]
---
# Seer Pathway: Implementation Draft

How the Seer (Fool) pathway would go into LOTMCraft on the rework framework. It is a starting point for owner decisions, not a final spec. Canon source: [[Fool Pathway]].

Labels: **[C]** canon, **[A]** canon idea adapted to Minecraft, **[O]** original LOTMCraft content.

## 1. Where the pathway stands today

The pathway exists in the code as a shell. Nothing in it can be cast.

| Piece | State | Where |
|---|---|---|
| Pathway class, sequence names and IDs, stats (spirituality, mental strength, divination and anti-divination, regen) | Exists | `beyonder/SeerClass.java` |
| Ten sequence classes, linked 9→0 | Exist. The acting maps are empty and none has a ritual | `beyonder/pathway/seer/*Sequence.java` |
| `getItems` | Only `ALLY_MAKER` at Seq 9 | `SeerClass.getItems` |
| `applyAllModifiers`, `add/removeAllEvents`, `sanityEvent` | Empty | `SeerClass` |
| Corruption layer | Exists. It clears corruption at Seq 2 and has empty thresholds from 50 to 80% | `LayerClasses/SeerCorruptionLayer.java` |
| Pathway JSON | Seq 9 lists Spirit Vision and Cogitation; Seq 2 has Angel's Flight | `assets/lotm/pathways/seer.json` |
| Ability folder | **None** (no `item/BeyonderAbilities/Seer/`) | |

Things to fix on the way:
- The Seq 5 class is spelled `MarionettestSequence`. The canon name is **Marionettist**. Check the lang key too.
- Every pathway has the same `divination()` list, so the Seer is not the best diviner yet. See §3.

## 2. Pathway identity (what it should feel like)

The Seer pathway is about **information, misdirection and control from behind the curtain**. In combat it is fragile. It wins by knowing first, not being where the hit lands, and letting others do the fighting.

Design pillars, by tier:
- **9–7: Know and slip away.** Divination and danger sense, an acrobat's body, then the Magician's tricks: substitutes, flame jumps and air bullets.
- **6–5: Become someone else, then pull strings.** Shapeshifting, then Spirit Body Threads and marionettes. Marionettes are the pathway's signature system.
- **4–3: Demigod.** Worms of Spirit (a resource), marionette swaps across a large area, then **History**: borrow your past self, summon projections and hide in the Historical Void.
- **2–0: Authority.** Miracles, then Grafting (connect unrelated things), then Fooling (reality and minds reach the wrong conclusion).

### Overlap guard (keep the Seer distinct)

| Other pathway already has | The Seer must not copy it. Instead it gets |
|---|---|
| Apprentice "Trick*" elemental tricks (Burning, Freezing, Wind, Flash, Fog…) | Only the **canon Magician tricks**: Air Bullet, Flaming Jump, Paper Substitute, Flame Controlling (moves *existing* fire), Damage Transfer, Illusion. No elemental "spawn ice/wind". |
| Apprentice Spatial Maze / Teleportation | Grafting joins *concepts* (the start and end of a path, a target and another target). It is not a Door-style space power. Flaming Jump needs a fire to arrive at. |
| Spectator Prophecy / mind reading | The Seer *reads* fate (divination, premonition) but does not rewrite minds until Seq 0 Fooling. |
| Hanged Man Shadow Substitute, Monster dodge | The Paper Figurine needs **paper as a consumable** and has a fatigue curve. |
| Corpse Collector Disguise (zombie morph) | Faceless copies **people** (players and villagers), not mobs, until Seq 4. |
| Prisoner puppets / Objectification (the *self* becomes a puppet) | Marionettes are *other* entities, controlled from a distance. |

## 3. Existing systems to reuse (do not rebuild)

| Need | Reuse | Note |
|---|---|---|
| Divination | `divination/` (DivinationQueryHandler, search strategies, task manager, anti-divination bubbles, DivinationMenuScreen) | The Seer becomes the best diviner: raise `SeerClass.divination()` above other pathways and lower its cost or time for the Seer. Don't write a new divination ability. |
| Spirit Vision, Cogitation | Existing passives (V key; `util/Cogitation.java`) | Keep them. Thread perception at Seq 5 is added on top of Spirit Vision. |
| Shapeshifting | `util/Morph/MorphUtil` (used by Disguise, DoorMirage, Prisoner) | Faceless needs to morph into *players*. **To verify:** whether MorphUtil supports player skins or names, or only EntityTypes. |
| Marionette commands | `capabilities/manipulated_player_data` command system: `CommandType` FOLLOW / ATTACK_AUTO / ATTACK_CERTAIN / MOVE_TO | The commands are already built. Marionettes plug into them instead of new AI. |
| Taking over a player | `PlayerControlUtil` (Enslavement, Miniaturize) | Possible base for player marionettes (owner question Q1). |
| Player copies | `entity/Mobs/PlayerMobEntity` | Historical Projections of players, decoys, marionette bodies. |
| Spirit World | `SpiritWorldTraversalLayer` + C2S packet, `TeleportLocks` | Seq 2 Spirit Body entry. Flaming Jump must still respect SEALED. |
| Angel's Flight | Existing (already in seer.json at Seq 2) | |
| Rituals | `RitualClass` / `RitualType` (KILL, HURT, ACTION, STATE), ritual table | |
| Acting | `ActingClass` / `ActingType` (KILL, HURT, CUSTOM) in each Sequence's digestion and immersion maps | |
| Framework (frozen API) | `.claude/team/conversion-brief.md`: `hit()/value()/cost()/cooldown()`, `cast(CastContext)`, `ActiveCasts`, `ToggleAbility`, `LOTMDamage.deal/area`, `States.apply` | Sailor is the reference implementation. |

### New shared pieces (prep commit, before any ability)
- Seer traits: `THREAD_BOUND` and `MARIONETTE` (see Seq 5 §8), `FOOLED` (Seq 0), `VOID_HIDDEN` (Seq 3, self). Each one is mapped onto shared behaviour traits (SLOWED, CONTROLLED, HELD…) rather than written as a one-off state.
- `ability/rules/pathway/SeerReactions.java`: Poker Face against Spectator reading, Faceless recognition against CONCEALMENT disguises, and the Paper Figurine damage interceptor.
- A `// Seer (Phase 4)` header in `AbilityTags`, `WorldTags` and `WITHER_ABILITY_TAGS_EXEMPT`, plus a creative tab, a `getItems` map, lang entries and item models.
- `PaperFigurineEntity extends LOTMEntity` (the decoy that takes the hit), `PaperDaggerEntity extends LOTMProjectile`, `AirBulletEntity extends LOTMProjectile` (or a hitscan; see Q4).
- The `seer:marionettes` ledger on the owner, plus a `Relations` provider for marionette ↔ owner (see Seq 5 §3).

## 4. Abilities by Sequence

Numbers are *starting points* for the code (`value()` formulas). Per the guidelines, the tooltips and pathway JSON stay number-free.

### Seq 9: Seer
Canon: no combat boost, only spirituality, intuition and divination.
- **Spirit Vision** [C], passive: exists already.
- **Cogitation** [C], passive: exists already.
- **Divination** [C]: the existing system. The Seer gets the best success and accuracy and the cheapest cost.
- **Danger Intuition** [C], passive: a short warning (sound plus a screen-edge tint, client cue only) when a non-ally *targets* you from out of sight, or an armed LOTM projectile is heading at you. No dodge, only information. Throttle the check (every 5–10 ticks, not every tick).
- **Spirit Candle** [A], small active: light a candle, campfire or paper with spirituality at a short range. It is the hook for Flaming Jump later.
- Acting [C]: help others read revelations. *Adaptation:* digest by divining for **other** players (a divination whose result goes to a different player, or finding something an ally asked for), and by Cogitation sessions. ActingType CUSTOM.

### Seq 8: Clown
- **Clown's Body** [C], passive: agility, less fall damage, jump boost, better balance (less knockback). Through `applyAllModifiers` attributes.
- **Poker Face** [C], passive: Spectator mind-reading and Discern read nothing useful (or false calm) on the Clown. A rule in SeerReactions.
- **Premonition** [C], passive (upgrades Danger Intuition): on a *dodgeable* hit (`LOTMDamageSource.isDodgeable`, never on repeating ticks), you may sidestep and avoid it. Long internal cooldown.
- **Paper Daggers** [C], active: consumes one paper and throws hardened paper. A PHYSICAL pierce hit, `PaperDaggerEntity`.
- Acting [C]: hide pain behind a smile. *Adaptation:* digest by taking heavy damage without retreating, then winning or surviving the fight (HURT/CUSTOM).

### Seq 7: Magician (the nine tricks, no chant)
- **Air Bullet** [C]: a finger-snap shot, PHYSICAL. It becomes Air Cannon at Seq 4 (same item, the value formula grows).
- **Flaming Jump** [C]: teleport to any fire within range (fire block, lit campfire or candle, burning entity). You are fire-immune during the jump. It works where Spirit World travel is restricted, but not while SEALED. Range grows a lot at Seq 4 and Seq 3.
- **Paper Figurine Substitute** [C], a passive with charges: needs paper in the inventory. A lethal or heavy hit is taken by a `PaperFigurineEntity`, and you blink a short distance away. It also strips or weakens one curse-type state. Fatigue: three uses in a row are fine, a fourth drains spirituality heavily (canon). Damage interceptor in SeerReactions; reuse the Hanged Man/Monster dodge pattern.
- **Flame Controlling** [C]: pull *existing* fire within range into flame bolts (FIRE hits, Burning applies automatically). It does nothing without a fire source, which separates it from Sailor and Apprentice.
- **Damage Transfer** [C]: move a recent wound to a limb. Heal part of your recent damage, then take a temporary limb debuff (Slowness or Weakness through applyMobEffect). Each wound transfers only once.
- **Illusion Creation** [C]: a decoy copy of you (`PlayerMobEntity`, mobs re-target it), or a thrown sound. Short duration.
- **Underwater Breathing** [C], passive: water breathing within a small air tube (applyMobEffect while submerged). Throttled check.
- **Bone Softening** [C], passive or active: slip out of restraints, which clears cobweb slow, grabs and holds (Invisible Hand and similar). *Not* Stun, Paralysis or Seal (owner Q6).
- Acting [C]: never perform unprepared; earn applause. *Adaptation:* digest by landing a kill or a fight win *after* setting a trick up (a kill within N seconds of a Flaming Jump, Paper Substitute or Illusion), and more when other players are watching nearby.

### Seq 6: Faceless
- **Shapeshift** [C]: become a player you have seen (skin and name) or a villager, or go featureless. Same size class only (canon). Damage or casting may break it (Q7). Uses MorphUtil.
- **Faceless Recognition** [C], passive: see through disguises, morphs and shapeshifts of same or lower Sequence (a CONCEALMENT reaction rule).
- **Anti-Tracking** [C], passive: an anti-divination bonus while shapeshifted.
- Earlier powers about 30% stronger, through the formulas (`s -> …`), not new items.
- Acting [C]: pass as someone else. *Adaptation:* digest by staying shapeshifted as another player near other players for a time without being exposed (being hit by a recognition ability, or taking damage, resets it).

### Seq 5: Marionettist (**the signature system**)

Canon rules this system keeps:
- Every living thing has **Spirit Body Threads** running from its body into the void.
- The Marionettist sees them, grasps them and, by holding them long enough, makes the target a **marionette**: effectively dead, yet still keeping its soul, its powers and the languages it knew.
- Sharp pain breaks the first phase.
- A marionette's fate looks *still*, and mind powers no longer work on it.
- Only those with divination or prophecy notice the control.

What the design adds is how each of these plays in Minecraft.

#### 1. Seeing the threads
- **Thread Sight** [C] is part of Spirit Vision (see [[Spirit Vision Rework]]): the Seer reaches the **Soul layer** early as a Specialist, and threads draw at that layer. Through the reveal registry they need line of sight, like every layer except Aura.
- A thread's thickness and colour show how strong the Spirit Body is, by Sequence band and mental strength. One glance tells you what you can grasp and what would take too long.
- **Taken threads look different.** A thread someone else holds runs taut toward its controller. Following it leads to the hidden puppeteer, which is the canon thread tracing.
  - Other parasitic control (any CONTROLLED grant with a controller in its data) shows the same way, so the Seer finds puppets and possessions from every pathway without naming them.
- Invisible entities still show threads (canon). Concealment, anti-divination bubbles and the shadow world hide them, since the Spirit Vision `perceive` gate already handles those.

#### 2. Grasping the threads: Spirit Body Thread Control
A channel (hold to cast, an `ActiveCast` on the tick wheel). You can only grasp a target your Spirit Vision currently perceives: if you can't see its threads, you can't take them.

**Phase 1, Binding** (canon: body and thoughts slow)
- The target gets `THREAD_BOUND`. Its slow grows each second.
- Its casts also take longer, through the shared slowed-thoughts behaviour (the one Twilight uses; check the v2 trait name).
- The target sees no threads and gets no message. The growing slowness is the only sign, unless they can perceive the Soul layer themselves.

**Phase 2, Seizing**
- If Binding holds long enough, the target becomes a marionette. Progress is a HUD bar for the caster only.

**What breaks it** (canon: sharp pain)
- **Any single hit on the target** above a share of its max health, from *anyone*. That includes the target's allies, and the target hurting itself (fall damage, a blade, lava).
  - This is the main counterplay, and it is canon: you snap a victim free by hurting them.
  - Repeating ticks don't count (`isRepeating`), so a damage-over-time effect doesn't free them by accident.
- **The caster losing control:** HELD, SEALED or STUNNED, a hit above a share of the caster's max health, or the target leaving the control range or Spirit Vision (going behind concealment, an anti-divination bubble or into the shadow world).
- **A PURIFICATION hit on the target** (a rule keyed on the aspect and `THREAD_BOUND`, so it works for any pathway, not just Sun).

**How fast** (starting points; one shared count/duration curve, not per-ability numbers)

| Target | Rate |
|---|---|
| Ordinary mob or animal | fast: seconds |
| Non-Beyonder player | the base rate |
| Beyonder, lower Sequence | slower, by the Sequence gap and the target's mental strength |
| Beyonder, same Sequence | much slower |
| Beyonder, higher Sequence | refused (the cast fails, nothing is paid) |
| Bosses (Wither, Ender Dragon, Warden), constructs without a Spirit Body (golems, armour stands, LOTM constructs) | no threads to grasp |

Canon numbers, used to shape the curve:

| Sequence | Binding starts | Full conversion | Range |
|---|---|---|---|
| 5 | 5–20 s | a few minutes | 5–10 m |
| 4 | 3 s | 15 s | 150 m |
| 3 | 2 s | 10 s | convert within 500 m |
| 1 | — | 3–4 s | — |

The intent: **at Seq 5 the channel is a mob tool, and a strong slow in PvP. From Seq 4 it becomes the pathway's real threat against players.**

#### 3. Being a marionette
A converted entity **stays the same entity**: same type, health, gear and attacks. Nothing is swapped or copied, so there is nothing to duplicate.

It gets the `MARIONETTE` trait, a member of the `CONTROLLED` family. The grant data holds the controller.

What changes:
- **Allegiance:** a `Relations` provider makes it an ally of its controller and the controller's allies. `Relations.owner` returns the controller, so kill credit, acting and the ally gates work with no special cases.
  - A relational gate check stops it from ever targeting its controller (the same mechanism as "the charmed may not target their charmer").
- **No mind:** an immunity rule blocks mind-control aspects and any other CONTROLLED grant (canon: immune to mind powers). Divination on it returns nothing about its future; only the thread back to its owner is visible.
- **Effectively dead:**
  - no natural regeneration (`NO_HEAL` on REGEN only; healing abilities still work);
  - it never despawns;
  - when destroyed it drops no loot and no XP, so marionettes can't be farmed.
- **It keeps its powers:**
  - a Beyonder mob keeps casting its own abilities through the mob-caster runtime (E13), paying from its own spirituality;
  - a villager keeps its trades;
  - a wolf still bites.
- **Same-level resurrection doesn't free it** (canon). Only a higher-Sequence Marionettist can take its threads over (§5).

**The owner's side:** a ledger on the controller (`seer:marionettes`, synced to the owner only, cleared on pathway wipe). It holds each marionette's UUID, its role and whether it carries a worm (Seq 4). The ledger is the single source for limits, commands and the HUD.

**Limits** come from the shared count curve:
- Seq 5: 1, rising to 3 with digestion (canon);
- Seq 4: many more, up to a server-configurable cap, since canon's 50 is a performance question (Q2).
- Seizing past the limit fails before the channel starts.

#### 4. Directing marionettes: the Puppet Theatre menu
Canon has the Marionettist **write a "setting" for each marionette and direct plays**. LOTMCraft turns that into a menu with a Scratch-style block editor: you script what your marionettes do, and they play it out without you touching them.

**The menu** (opened with the Marionette Command item, sneak + use) has three tabs:
- **Cast list:** every marionette you own, with its type, health, where it is and its current setting. Click one to rename it, look through its eyes (Puppet's Eyes), give it a setting, or let it go slack.
- **Settings:** your library of scripts, the "settings". Each one is built in the block editor below and can be given to any number of marionettes.
- **Marks:** named positions and entities you have marked with the Marionette Command item ("the gate", "home", "that player"). Scripts can refer to them.

**Default settings** are ordinary scripts in the library, written with the same blocks, so you can open and change them:
- **Guard:** follow me, and attack whoever attacks me.
- **Hunter:** attack the nearest non-ally in range.
- **Stand-in:** stay where you were put and go on with your normal life, like a sleeper agent.
- **Courier:** walk to a mark and back.

**Quick orders** still work without the menu, through the Marionette Command item:
- *use on a block*: move there;
- *use on an entity*: attack it, or mark it while sneaking;
- *scroll*: pick a marionette, or all of them.

A quick order interrupts the setting, and the setting resumes after a short time.

##### The block editor
It works like Scratch: drag blocks from a colour-coded palette onto a canvas, snap them into stacks, and fill their slots with numbers, dropdowns and selectors.

| Palette | Shape | Blocks (first set) |
|---|---|---|
| **Cues** (triggers) | hat | when the setting starts · every [N] seconds · when I am hurt · when my owner is hurt · when [selector] comes within [N] blocks · when my owner gives cue [1–4] (a keybind) · when a marionette signals [word] · when my health drops below [N]% · when it becomes night / day |
| **Conditions** | hexagon | my health < [N]% · [selector] exists · distance to [selector] < [N] · my owner can see me · it is night · I am in water · I hold [item] · [N] non-allies near me · and / or / not |
| **Movement** | stack | move to [selector / mark] · follow [selector] · flee from [selector] · stay here · return home · jump · sneak on/off · look at [selector] |
| **Fighting** | stack | attack [selector] · stop attacking · use my ability [slot] on [selector] (Beyonder marionettes only) · use my held item · switch to [hotbar slot] |
| **Life** | stack | wait [N] seconds · pick up items near me · give my items to [selector] · open / close the door at [mark] · trade (villagers) · play emote [wave / bow / sit] · say "[text]" (local, see Q19) |
| **Strings** | stack | signal "[word]" to [all / nearby / named] marionettes · set my home to here / [mark] · remember [selector] as [target A/B] · go slack |
| **Control** | C-block | if … then … else · repeat [N] · repeat until … · forever · wait until … · stop this script |

**Selectors** fill the slots: me, my owner, my owner's target, whoever hurt my owner, nearest non-ally, nearest non-ally player, the weakest non-ally near me, target A/B, [mark], a random non-ally.

Two examples:

```
when my owner is hurt
  remember [whoever hurt my owner] as [target A]
  if <my health < 30%> then
    move to [my owner]
  else
    attack [target A]
```

```
when [nearest non-ally player] comes within [8] blocks      (a Stand-in villager)
  if <not <my owner can see me>> then
    signal "ambush" to [all marionettes]
    wait [2] seconds
    attack [nearest non-ally player]
```

##### Growing with the Sequence (canon: settings get more elaborate as the Marionettist grows)
- **Seq 5:** a small block budget per setting, the basic palettes, and settings run only while the marionette is within control range.
- **Seq 5, digested:** a bigger budget, more marks, and the Strings palette (signals between marionettes).
- **Seq 4:**
  - *a setting keeps running without a hand on the strings*: out of range, a marionette plays its setting instead of going slack;
  - new blocks: *give my worm a trick* (Air Bullet or Flaming Jump through Bestowal), *swap places with [marionette]* (Interchange), and *seize [selector]*, so marionettes can capture new marionettes (canon);
- **Seq 3 and up:** the budget keeps rising, and scripts can react to cues across the whole marionette network.

##### Writing settings on paper
A setting can be written onto a piece of paper (the Seer's material) as a **Setting Page** item. Hand it to another Marionettist and they can copy it into their own library. Players can trade and share good scripts, and nothing about a setting is hidden server-side magic.

##### How it runs (server)
- **Saved data:** settings are a compact block tree with a codec. The library and marks live in the owner's `seer:marionettes` ledger, and each marionette entry stores its setting id.
- **Validated on save (C2S):** the server rebuilds the tree from the packet and checks it before storing anything:
  - the block budget for the owner's Sequence;
  - only blocks the owner has unlocked;
  - numbers clamped (ranges, waits, counts);
  - text length and the profanity filter for *say*.
  - It never trusts the client's tree.
- **The interpreter is event-driven and cheap:**
  - hats fire from hooks that already exist (hurt, death, cue keybind packets, signals);
  - timed blocks and `forever` loops are woken by the tick wheel **every 10 ticks, not every tick**;
  - each wake runs at most a fixed number of blocks, then yields (like Scratch's frame), so an infinite loop can't stall the server;
  - a per-owner budget per server tick caps the total.
- **Blocks only decide; the existing goals do the work.** Movement and attack blocks map onto the `CommandType` goals (MOVE_TO, FOLLOW, ATTACK_CERTAIN, ATTACK_AUTO) plus a few small new ones (FLEE, STAY, PICKUP). *Use my ability* goes through the mob-caster runtime (E13) with `Gates.check`, spirituality and cooldown.
- **A script can't do anything the marionette couldn't already do.** Every action goes through the same gates as normal play: ally and shadow-world checks, `LOTMDamage` for hits, claims and spawn protection. Block placing and breaking are left out of the first set (Q18).

##### Build steps (so the system can ship in parts)
1. The setting model, the server interpreter, the default settings and quick orders, with a **simple row editor** (When … / If … / Do … lines) that saves the same format.
2. The full drag-and-drop canvas (client only; `ClientUtil` and the client package).
3. Setting Pages and the Seq 4 blocks.

##### Range, logout and Puppet's Eyes
**Range** (canon: 100 m, rising to 200 m at full digestion, from the shared range curve):
- Outside it, a marionette doesn't break free. It goes **slack**: it stands still and does nothing, a puppet with no hand on its strings, until the owner comes back in range.
- It never follows across dimensions.

**When the owner logs out:** marionettes go slack and stay where they are. If the owner stays offline for a long time, they collapse and die. Death is how canon marionettes end; no one is freed (Q3).

**Puppet's Eyes** [C, first step toward canon possession]
- Look through one marionette in range using the vanilla camera handoff (`ServerPlayer.setCamera`, a server call with no client renderer).
- Your own body is HELD while you watch, and command clicks issue orders from the marionette's view.
- Full possession, where your input drives the body and you cast its powers, is a later step (Q16).

#### 5. Contests and counters (all as rules or gates, never pathway special cases)
- **Taking someone else's marionette:** grasping a thread someone already holds is a contest. A higher Sequence takes it at the normal rate, and the same Sequence at a much slower one. When it succeeds, the ledger entry moves.
- **Sever:** when the controller dies, their marionettes collapse. They are dead, not freed (canon).
- **PURIFICATION** hits deal extra damage to marionettes (a rule on the aspect and the MARIONETTE family).
- **Players with Soul-layer perception** (Seer, Spectator and other Specialists at their unlock Sequence) see who is being bound and by whom. That is canon's "only divination users notice", and it makes the counterplay readable.

#### 6. Players as marionettes (owner decision Q1; recommendation)
The canon version is lethal, and in this design the long, breakable channel is what makes that fair. Recommended:
1. When the seizure completes, the player **dies normally**: normal drops and normal respawn.
2. Their **body stays behind as a marionette**: a `PlayerMobEntity` with their skin and name, their pathway and Sequence, and a weakened copy of their kit through the mob-caster runtime.
   - Its gear is cosmetic only, never real items, so nothing duplicates.
   - It counts toward the limit and lasts until it is destroyed.
3. Fairness:
   - the target's own Binding slow is the warning;
   - at 75% progress the player gets a single sensory cue (their vision greys at the edges, no text);
   - any ally can free them with one hard hit.

Fallback for servers that don't want lethal control: a gamerule turns the end of a player seizure into a long `HELD` + `SEALED` instead, with no death and no marionette.

#### 7. Ritual, acting and FX
- **Ritual** [A] (canon: drink while mermaids sing; the song balances the potion's corrosion of your own threads): drink the potion while a song plays nearby. Options: (a) a playing jukebox in an ocean biome; (b) an Ocean Songster (Sailor Seq 5 or lower) nearby, which is the canon substitute. Failing raises the loss-of-control risk (Q8).
- **Acting** [C] (hide behind the scenes; remember each marionette's setting; direct plays). Digest when:
  - **a marionette scores a kill or wins a fight while you deal no damage yourself and the victim never had line of sight to you**;
  - marionettes act out their role, like a Stand-in that is never discovered.
- **FX** (fx-specialist):
  - Threads are thin, faintly glowing black lines drawn only for Soul-layer viewers, from the perception packet the Spirit Vision rework already sends once a second. No per-tick server particles.
  - A short shiver plays on the target when Binding starts and when it snaps (one-shot).
  - Marionettes get a slight stiffness in their walk (a model tweak or animation speed).

#### 8. What this builds in code (v2 vocabulary)
- Traits:
  - `THREAD_BOUND` = `Trait.define("thread_bound").is(SLOWED, <slowed thoughts>)`, with power ramping per second;
  - `MARIONETTE` = `Trait.define("marionette").is(CONTROLLED, NO_HEAL(REGEN))`, with the controller in its data.
- Rules: break-on-pain (one hit above a threshold on a THREAD_BOUND target), PURIFICATION versus both traits, mind immunity for MARIONETTE, the contest on taken threads.
- A gate check: a marionette may not target its controller.
- A `Relations` provider: marionette ↔ owner.
- A ledger: `seer:marionettes`.
- Reveal-registry entries: threads at the Soul layer, taut threads toward the controller.
- Items: Spirit Body Thread Control, Marionette Command, Setting Page.
- The Puppet Theatre menu, the setting model with its codec, the save-time validator, and the event-driven interpreter on the tick wheel (§4).

All of this is built from shared pieces, so another pathway's puppet (Prisoner, Corpse Collector's Enslavement, a Sealed Artifact) can reuse `CONTROLLED`, the relation and the ledger pattern.

#### 9. The marionette path above Seq 5
Marionettes are the Seer's through-line. Each Sequence above 5 changes **what a marionette is**, not only how many you can hold. Every step also adds blocks to the Puppet Theatre editor, so new powers become things your settings can do.

Canon gives the bones:
- Seq 4: Worms of Spirit bestowed on marionettes, marionettes seizing new ones, Interchange, surface thoughts.
- Seq 3: faster control and range on the scale of kilometres.
- Seq 2: puppetry on the scale of a city.
- Seq 1: Regenerate, where threads go into things that once lived, and anyone who eats them is caught.
- Seq 0: puppetry of conceptual beings.

The rest is original LOTMCraft content built on those rules.

**At a glance** (canon figures shape the shared curves; the server cap wins, Q2)

| Seq | Binding / full conversion | Control and swap range | What a marionette becomes |
|---|---|---|---|
| 5 | slow / minutes (canon) | 100–200 m | a puppet that follows a setting near you |
| 4 | 3 s / 15 s | 1 km | a **Worm-Bearer**: a piece of you, your eyes, your stand-in |
| 3 | 2 s / 10 s | convert 500 m, control 5 km | a puppet **with a history**: rewound, recorded, recalled |
| 2 | faster | a whole city | a **crowd**: the city plays along |
| 1 | 3–4 s | — | anything that **once lived**, and anyone who eats from your hand |
| 0 | — | — | **concepts**: a spell, a role, a place |

##### Seq 4: the Troupe (Bizarro Sorcerer)
- **Worm-Bearers** [C/O]: bestowing one of your Worms of Spirit on a marionette makes it part of you. A Worm-Bearer:
  - can use one Magician trick you give it (Air Bullet, Flaming Jump; canon: bestowal is needed for this);
  - keeps playing its setting out of range instead of going slack;
  - is a target for **Marionette Interchange** (swap places within the range);
  - is a place you can reform at when you die (the Scattered Self).
- **The Whispering Troupe** [C/O] (canon: read a marionette's surface thoughts, like spirit channelling)
  - Every Worm-Bearer is an ear: when a non-ally player comes into a Worm-Bearer's sight, you get a quiet ping with the name and the marionette that saw them. It is throttled once a second per marionette, and players inside concealment or anti-divination are skipped.
  - Your marionettes become a surveillance network you never have to watch.
- **Chain Seizure** [C]: a Worm-Bearer can run a weaker Binding on its own, and whatever it seizes joins *your* ledger. Your reach spreads out from your marionettes, not from your body.
- **Puppet Costumes** [O] (canon acting: "use marionettes to make enemies play puppet")
  - Put a Faceless shape on a marionette: it wears a chosen player's face and name.
  - Frame a rival, plant a fake "you" in a crowd, or fill the Bizarro Theatre with copies.
  - Faceless Recognition and Soul-layer threads see through it.
- **Worm Burst** [C/O] (canon: dead worms can make charms and bullets at a heavy cost)
  - You can spend a Worm-Bearer's worm on purpose. When it dies, or on a script cue, the worm bursts as a MENTAL hit around it.
  - It costs a worm for good, until you absorb a characteristic.
- **Troupes:** group marionettes under a name ("the gate guards", "the chorus"). Commands and settings can address a whole troupe.
- **New blocks:**
  - *use my trick [Air Bullet / Flaming Jump] on [selector]*
  - *swap with [marionette / troupe member]*
  - *seize [selector]*
  - *report "[text]" to my owner*
  - *wear the face of [selector]*
  - *burst my worm*
  - the selectors *[troupe]* and *the marionette that saw [selector]*.

##### Seq 3: marionettes with a history (Scholar of Yore)
- **Threaded Projections** [O]: a Historical Projection can be given threads and a setting. It plays your setting for as long as the projection lasts and counts as half a marionette toward your limit. Your army includes the dead and the long gone.
- **Rewind the Puppet** [O]: use Borrow the Past on a marionette, which returns it to its state from moments ago (health, position, traits). It shares the Borrowing charges.
- **Recorded Settings** [O] (canon acting: direct plays)
  - Press record and perform the part yourself: walk the route, hit the target, cast the ability.
  - History writes it as a setting in block form, ready to edit and give to any marionette.
  - It is the fastest way to teach a complex play, and it is pure Scholar: the past becomes a script.
- **Curtain Call for the Fallen** [O]: a marionette that dies is written into the Annals at full familiarity. Summon it back as a projection, with its old setting, for a short time.
- **Full Possession** [C] (canon: possess a marionette and use its original powers; earlier steps were view-only)
  - Your input drives one marionette's body and you cast its abilities through the mob-caster runtime.
  - Your own body is HELD and vulnerable while you do it (Q16).
- **New blocks:**
  - *rewind me* (uses one of the owner's charges)
  - *play recording [name]*
  - *when I would die* (a last-moment cue: run a swap, a burst or a rewind)
  - *remember this place in history*, which makes a mark the Annals keep.

##### Seq 2: the city plays along (Miracle Invoker)
Canon puts thousands of marionettes across a city. Ticking thousands of scripted mobs would sink a server, so Seq 2 adds a second, light kind of marionette.
- **The Stage** [O]: declare an area you own as your stage (a zone; a city or a village). Inside it, villagers and animals you seize become **Extras**:
  - Extras are not separate ledger entries and do not run their own scripts;
  - one shared **Crowd Setting** runs per stage, once per wake, and every Extra follows it;
  - a large count therefore costs about as much as one marionette.
- **Crowd Settings** (written in the same editor with crowd blocks):
  - *hide [player]*: the crowd closes around them and breaks line of sight;
  - *watch for [selector]*: everyone on the street is your eye, and you get pinged;
  - *block the road at [mark]* / *clear the way*;
  - *evacuate to [mark]*;
  - *applaud*: the crowd counts as an audience for acting and rituals;
  - *riot against [selector]*: Extras crowd and push a target, with no damage.
- **Wish Hearers** [O]: wishes spoken near your marionettes reach your Ledger of Wishes, and fulfilling them *through* a marionette still counts.
- **The Play Is Yours** [O]: a Miracle Decree with the scope *my stage* or *my marionettes* costs much less, since you are only rewriting your own play.
- **Resurrection through a Worm-Bearer:** when you reform from the Historical Void, you may choose any Worm-Bearer in the world as the place, not only your corpse.
- **New blocks:** the crowd palette above, *when someone near me makes a wish*, *make a wish on behalf of [selector]*.

##### Seq 1: anything that once lived (Attendant of Mysteries)
- **Marionettes without worms** [C]: every marionette can use its own powers and your tricks without a bestowed worm. Conversion takes seconds.
- **Threaded Food** [C] (canon: anyone who eats Regenerated food becomes a marionette)
  - Food you cook or prepare carries a hidden thread.
  - A mob that eats it is seized on the spot.
  - A **player** who eats it starts already half-way through Binding, without knowing it. Pain still breaks it, as always.
  - Counterplay: Soul-layer Spirit Vision shows the thread on the item, and divining the food reveals it.
- **Raise the Recently Dead** [C/O] (canon: Regenerate restores threads to things that once lived)
  - Restore threads to a mob, or a player's body, that died moments ago. It stands up as a marionette that looks alive and keeps its powers.
  - It is not undead: Corpse Collector's undead rules and Purification-versus-undead don't apply. Its threads are what Purification cuts.
- **The Garden Watches** [O]: thread the plants in an area (crops, leaves, flowers). They are your sensors and ping you when someone passes. Stored as block positions in a zone and checked on zone entry, so they cost nothing per tick.
- **Puppet Graft** [O] (Reassembly × puppetry): graft a marionette to an enemy for a short time. **What the marionette suffers, the enemy suffers**, and if it is hurt, they are hurt. Breaking the graft needs a Seq 1 or 0 Door or Error cutter, or killing the marionette.
- **The Marionette Town** [C]: inside your Realm of Mysteries, you can edit every marionette's setting live, and threads can't be stolen there. A town that is rich enough grows a matching place in the Spirit World (the Seq 1 ritual).
- **New blocks:**
  - *feed [selector]* (with Threaded Food)
  - *raise [corpse]*
  - *graft my wounds to [target A]*
  - *when the garden at [mark] sees [selector]*

##### Seq 0: puppetry of concepts (Fool)
Canon: the Fool's puppetry reaches conceptual beings. LOTMCraft lets the Fool grasp the threads of things that aren't creatures at all.
- **Thread a Spell** [O]: grasp a cast in flight (a projectile, a zone or an ongoing cast) and it becomes yours.
  - It re-arms with your snapshot, using the Phase 5 deflect path, so ownership and credit follow.
  - You can turn it around, hold it, or give it a setting: a storm that patrols your gate.
- **Thread a Role** [O] (canon acting at god level: "make enemies play puppet")
  - For a few seconds a player plays a short setting you choose: *walk to [mark]*, *drop your held item*, *turn around*, *attack [target A]*.
  - It is a CONTROLLED grant with a movement override, readable on screen, and broken by sharp pain like Binding.
  - It is the Fool's answer to every PvP standoff.
- **Thread a Place** [O]: a threaded area is itself a marionette. Its doors, lamps, redstone, falling-block traps and furnaces obey your script blocks.
  - The house becomes an actor.
  - Every block change goes through claims and spawn protection.
- **The Setting Is Fate** [O] (Fooling × puppetry): divination about one of your marionettes returns its *setting's role* as the truth. If you set a marionette as "the old merchant from the harbour", every diviner sees exactly that.
- **Spirit World Puppets** [C]: inside the Spirit World dimension you can seize its creatures and its wandering spirits.
- **New blocks:**
  - *redirect [spell] to [selector]*
  - *make [player] [walk to / drop / turn / attack]*
  - *in [threaded place]: open / close / power / trigger [mark]*

##### What the higher steps add in code (on top of §8)
- A `worm` flag on ledger entries, with Interchange and reform targets.
- Ping packets for the Whispering Troupe and the Garden, throttled per source.
- The Stage zone and the Crowd Setting interpreter, one per stage.
- A recorder for Recorded Settings: it samples the owner every 5 ticks and writes blocks.
- Threaded Food as an item data component.
- Puppet Graft as a mirror rule on the marionette's incoming hits, with an aspect for cutters.
- The concept threads at Seq 0, reusing the deflect re-arm, CONTROLLED and zones.

Each step reuses the pieces before it. There is no second marionette system, only new kinds of ledger entry and new blocks.

### Seq 4–0: design rule for the high Sequences

From Seq 4 up, **each Sequence brings a new system, not stronger versions of older abilities**. Each one changes what the Seer *is* in a fight:
- **4:** you stop being one body.
- **3:** the past becomes a weapon.
- **2:** you write rules into the world.
- **1:** you sew unrelated things together.
- **0:** reality believes your lies.

The low-Sequence powers keep scaling quietly through their formulas. The new systems are the headline.

Labels on the new systems: **[O]** original LOTMCraft content, built on a canon idea.

### Seq 4: Bizarro Sorcerer — *The Scattered Self*
Canon core: the body and Spirit Body split into Worms of Spirit, and you survive losing most of them.

**System: Worms of Spirit as a distributed self** [C/O]
- Worms are a visible resource (a HUD counter), not a damage buffer. You *plant* them:
  - in marionettes, which then become Worm-Bearers;
  - in paper figurines;
  - in **Worm Caches**: a worm hidden in a block, chest or item anywhere in the world [O].
- **Death is only a setback.** When you would die, you reform from your nearest planted worm within range. That worm is used up and you lose a large share of your pool. Enemies who want you dead must find your worms first. Thread perception and Spirit Vision reveal them, so the counterplay is built in.
- Losing all worms means a real death. Absorbing Fool characteristics restores worms (canon).

**Bizarro Theatre** [O] (the stage the Seq 4 ritual is about)
- You raise a stage over an area for a short time. The lights die, mist rolls in, and **every marionette and decoy wears your face and name**. Your real body is hidden among them, and Interchange between them is free.
- When an enemy kills a "you" that turns out to be a puppet, they take sanity damage (`SanityUtil.decreaseSanity`): the horror of the show.
- Onlookers inside count as audience for acting.

**Marionettes at Seq 4:** Worm-Bearers, the Whispering Troupe, Chain Seizure, Puppet Costumes, Worm Burst, Troupes. See Seq 5 §9.

**Ritual** [A]: kill a Seq 4-or-higher creature or Beyonder with enough onlookers within range (players count fully, villagers less), then drink within a short window.

*Why it feels like a demigod:* killing you becomes a hunt across the map, and every face in the fight might be you.

### Seq 3: Scholar of Yore — *The Annals of History*
Canon core: borrow the past, summon projections out of the Historical Void, hide inside history.

**Marionettes at this Sequence:** Threaded Projections, Rewind the Puppet, Recorded Settings, Full Possession. See Seq 5 §9.

**System: the Annals** [O]
- Everything the Scholar witnesses is written into their personal history, opened as a book GUI:
  - mobs;
  - Beyonders they fought, with their pathway, Sequence and **the abilities they were seen casting**, plus the cast snapshot;
  - places and structures;
  - Sealed Artifacts they held.
- Each entry has a **familiarity** level that rises with exposure. Familiarity decides how well a projection works (canon: success depends on knowledge of the target).

**Summon from the Fog of History** [C]
- Summon up to three projections from the Annals:
  - a mob;
  - a **Beyonder** (`PlayerMobEntity` wearing their skin and casting the abilities you saw, from the recorded snapshot, weakened by Sequence gap and familiarity);
  - a temporary copy of an artifact you once held.
- Projections have no mind of their own (canon). Uniqueness-tied things can't be summoned.

**Echo of the Battlefield** [O] (signature)
- Any area you stand in remembers its last ~30 seconds. You recall it: **every ability cast there replays once from where it was cast**, but history now aims it at whoever stands there today.
- Enemies are hit by their own past attacks, and your allies' past heals land again.
- Built on the cast snapshots the framework already freezes. Recorded casts go into a short ring buffer near the Scholar only; the damage is credited to the Scholar.

**History abilities**
- **Borrow the Past** (self): return to your state from moments ago.
- **Into the Gap of History** [C/O]: hide in the Historical Void yourself, or **push another entity into it** for a few seconds. While there it can't act and can't be hurt, then it returns where it stood. Use it to pause an enemy's combo or to save an ally from a killing blow.
- **Fog of History** (aura): grey fog and cold. Divination aimed at you finds where you *were*, not where you are.

**Ritual** [A] (canon: cut off from reality for 300 years): stay in the Spirit World dimension for several in-game days without leaving, then drink there.

*Why:* the Scholar turns everything that already happened, including the enemy's own power, into ammunition.

### Seq 2: Miracle Invoker — *Wishes and Decrees*
Canon core: collect and fulfil wishes, then spend that power on miracles that distort when they are vague or too large.

**Marionettes at this Sequence:** the Stage and its Extras, Crowd Settings, Wish Hearers. See Seq 5 §9.

**System: the Ledger of Wishes** [O]
- Wishes are made to the Miracle Invoker by:
  - players, through a prayer key or a "Wish" item with a category: an item, a death, healing, protection or restoration;
  - faithful NPCs, through the existing `Faith` system: Seer-faith villagers trickle in small wishes.
- Fulfilling a wish is detected (the item handed over, the named mob killed, the person healed, the house restored) and grants **Wish Power**.
- The acting matches canon: grant others' wishes.

**Miracle Decrees** [O] (signature)
- Compose a miracle in a GUI:
  - **Scope**: this place, this person, or everyone I see.
  - **Rule**, from a fixed list where every rule is a real implemented effect:
    - *Let this place be as it was*: restore blocks broken nearby in the last few minutes.
    - *None shall fly here* / *None shall leave here*.
    - *No flame burns here*.
    - *Let night fall* / *Let day break*.
    - *No one here shall die*: they stop at 1 HP. Distortion: they can't heal either.
    - *Let them forget me*: aggro and targeting drop you.
    - *Let the sick be whole*: cleanse LOTM states.
    - *Grant me the power above*: borrow Seq 1 power briefly (canon).
  - **Span**: how long it lasts.
- The cost in Wish Power scales with scope, span, the rule and the highest Sequence affected.
- **Distortion** (canon): a vague span, too little Wish Power or a higher-Sequence target makes the decree twist. A neighbouring rule fires as well, or the effect lands on the wrong side.
  - The GUI previews the distortion chance, so precise miracles are a skill.

**Summon a Historical Scene** [C] (nine summons in canon)
- Paste a temporary copy of a place from the Annals over the battlefield: a fortress, a lava lake or a stormy coast. It reverts afterwards. It has a block budget and only replaces air or soft blocks, and never touches containers.

**Other Seq 2 powers**
- **Resurrection from the Void** [C]: four charges. You reform near your corpse.
- **Angel's Flight** (exists).
- **Spirit Body into the Spirit World**: reuses SpiritWorldTraversal.

**Ritual** [C/A] (canon: bring forgotten history into the present): make one Historical Scene from a ruined or forgotten place permanent, then drink there.

*Why:* the Miracle Invoker does not cast spells. They write a rule into the world and pay for how sloppily they wrote it.

### Seq 1: Attendant of Mysteries — *Reassembly*
Canon core: graft unrelated things together; the Realm of Mysteries as an embryonic Divine Kingdom.

**System: Grafting** [C/O]
- A graft links two **handles**: a Place, an Entity, or a Concept (Path, Target, Death, Wound, Prayer, Name). Pick A, pick B, pick a duration.
- Curated graft list, each implemented:
  - **Path ⇄ Path**: the edge of an area is grafted to its centre, so nobody inside can leave (canon).
  - **Place ⇄ Place**: two spots become one step apart, for you or for invited allies.
  - **Their Target ⇄ Themselves**: an enemy's attacks aimed at you hit them instead.
  - **Your Death ⇄ a Marionette**: your next death lands on the marionette.
  - **Your Wound ⇄ an Enemy**: damage you took moves onto them.
  - **Prayers ⇄ You**: in an area, faith flowing to another pathway's deity is redirected to you (the `Faith` system).
  - **Name ⇄ Name**: two players swap name and appearance for every observer.
- Grafts show as faint seams in Spirit Vision. Seq 1 or 0 Beyonders of Door and Error can cut them: their counter.

**Realm of Mysteries** [C/O]: your home ground
- A black-velvet curtain over a large area. You place it once and can move it on a long cooldown. Inside it:
  - no divination crosses the curtain;
  - strangers' names and HUD markers are hidden;
  - you perceive everything inside;
  - you can **graft any position inside to any other at will**;
  - uninvited entities have their path grafted and wander back to the edge.

**Marionettes at Seq 1:** Threaded Food, Raise the Recently Dead, the Garden Watches, Puppet Graft, the Marionette Town. See Seq 5 §9.

*Why:* at Seq 1 you stop fighting inside the rules. You change which things are connected to which.

### Seq 0: Fool — *Fooling*
Canon core: Fooling (Blind Stupidity), Reassembly, the Spirit World, the Anchor of Destiny.

**Marionettes at this Sequence:** Thread a Spell, Thread a Role, Thread a Place, the Setting Is Fate. See Seq 5 §9.

**Fooling** [C/O] (the authority)
- **Fool a Mind**: the target reasons wrong:
  - their targeting picks the wrong entity;
  - allies show as enemies on their markers;
  - mobs forget everything.
  - It is weaker against instinct-driven creatures (canon).
- **Fool History**: declare that the last thing that happened to you or an ally *did not happen*, which undoes that hit's damage and states. Or return a target to the person they were moments ago.
- **Fool Time**: for a moment the order of events is yours. Enemy casts in an area resolve after yours, or in reverse order.
- **Fool the World** (signature): a falsehood the world accepts for a span. In canon it must already have a seed of truth, so each one needs evidence:
  - *"This one is dead"*: the target is treated as dead (no aggro, untargetable). Needs them at low HP.
  - *"This place does not exist"*: the area can't be found by divination or entered. Needs it to be hidden or unexplored.
  - *"I am not here"*: you drop out of divination, targeting and tracking. Needs you out of sight.
  - *"This is mine"*: an item's owner-binding or curse treats you as its owner. Needs you to hold it.

**Other Seq 0 powers**
- **Anchor of Destiny** [C]: once in a long while, speak a fate for a player (fortune, misfortune or protection) that tends to come true, distorted. Reuse the Monster luck events where possible.
- **Lord of the Spirit World** [C]: inside the Spirit World dimension you travel anywhere at once, can expel others and can call its creatures.
- **Mythical Creature Form, pinnacle**: a grey-fog cloak whose tentacles reach into time, fate and secrecy, and a blank mask (Photon, sustained).
- Corruption: the existing layer already clears corruption at Seq 2. Check that this is intended.

*Why:* the Fool is fragile in body (canon). Their power is that the world, history and other minds believe what the Fool says.

## 5. Build order (batches on ability-rework)

Follow the conversion recipe (prep commit, worktree `p<N>-seer`, one commit per ability or system, runData after merge, then reviewer, debugger and knowledge-keeper).

1. **Prep:** fix the Marionettist name, add SeerStates, SeerReactions and tag headers, the creative tab, give the Seer the best divination, and add a seer.json skeleton.
2. **Batch A, Seq 9–7:** the low kit. Playable for PvP on its own.
3. **Batch B, Seq 6–5:** Shapeshift, threads and marionettes. **Fable review.**
4. **Batch C, Seq 4:** worms, planting and reforming, the Bizarro Theatre, Worm-Bearers. **Fable review** (death interception, persistence).
5. **Batch D, Seq 3:** the Annals (data and GUI), projections, Echo of the Battlefield (cast recording), the Gap of History.
6. **Batch E, Seq 2:** the Ledger of Wishes, Miracle Decrees (rules as area states), Historical Scenes (block paste and revert), Resurrection.
7. **Batch F, Seq 1:** Grafting handles and the graft list, the Realm of Mysteries zone.
8. **Batch G, Seq 0:** Fooling, Anchor of Destiny, Lord of the Spirit World.
9. Acting and FX land with each batch.

Rough size: Batches C to G are each a system the size of a whole low-Sequence pathway. A decision is needed on which to build first (Q13).

## 6. Owner questions
- **Q1. Player marionettes** (Seq 5 §6). Recommended: the seizure is lethal, and the body becomes a marionette, with a gamerule fallback to a long hold. Alternatives: a hold only, or mobs only.
- **Q2.** Marionette counts per Sequence, and the server-performance cap at Seq 4 and above.
- **Q3.** How long an owner can stay offline before slack marionettes collapse, and the same for Worm Caches.
- **Q4.** Air Bullet as a hitscan or a projectile?
- **Q5.** Paper figurine fatigue numbers; real paper or a crafted figurine?
- **Q6.** Does Bone Softening clear LOTM holds, or only physical ones?
- **Q7.** Does Shapeshift break when you take damage or cast?
- **Q8.** The Seq 5 ritual substitute: a jukebox in the ocean, a Sailor Seq ≤ 5, or both?
- **Q9.** Seq 3 and Seq 2 ritual adaptations.
- **Q10.** Which wish categories count, and how fulfilment is detected (honour system vs strict checks).
- **Q11.** Seq 1 acting adaptation.
- **Q12.** The readability of Fool a Mind in PvP: how much of the target's HUD may lie?
- **Q13.** Which high-Sequence system is built first? My suggestion: Seq 4 worms (smallest, and it unlocks Worm-Bearers), then Seq 3 Echo of the Battlefield (it reuses cast snapshots).
- **Q14.** The size of the break-on-pain threshold, and whether the 75% warning cue for players stays.
- **Q15.** Can Name ⇄ Name and Fool a Mind affect chat names and the tab list, or only in-world names and markers?
- **Q16.** Full marionette possession (driving the body and casting its powers): which batch, if any?
- **Q17.** Block budgets per Sequence, and whether settings should run out of range from Seq 4 (my suggestion) or earlier.
- **Q18.** Should a later palette add block placing and breaking (within claims), or leave it out for good?
- **Q19.** Should marionettes be able to *say* things in local chat (canon: they speak the languages they knew), or only show emotes?

## 7. Risks
- **Persistence and cleanup** of marionettes, projections, paper figurines and Void hiding on death, logout, dimension change and totems. Everything is a LOTMState or a LOTMEntity, nothing ad hoc.
- **Marionette scripts:** a per-wake block cap, a per-owner budget per tick, server-side validation of every saved setting, and a config switch to turn the editor off.
- **Per-tick cost:** Danger Intuition, the air tube, the History ring buffer and thread perception all throttle (5–20 ticks). Only Thread Control runs every tick, as the active channel.
- **Shadow World and allies:** every entity lookup goes through `BeyonderUtil.getEntitiesNearby` and the related helpers. Grafting a target and Fooling must check `ShadowWorld.separated` and allies.
- **Sin-Bearing:** THREAD_BOUND, MARIONETTE and FOOLED go through `States.apply` and act on the returned entity.
- **High-Sequence persistence:** Worm Caches, the Annals, the Wish Ledger, grafts, and the Realm are all saved data. Store them in a SavedData or attachment, never as loose tags, and give each one a cleanup path for when the owner dies, loses the Sequence or leaves.
- **Block changes:** Historical Scenes and *Let this place be as it was* need a block budget, protected-area and spawn checks, and must never duplicate containers.
- **Echo of the Battlefield:** record casts only near a Scholar of Yore, in a short ring buffer, so nothing is recorded server-wide.
