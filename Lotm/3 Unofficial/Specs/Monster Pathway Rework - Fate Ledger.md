---
title: Monster Pathway Rework - Fate Ledger
status: idea
date: 2026-10-15
branch: ability-rework
tags: [lotmcraft/suggestion, lotmcraft/pathways, lotmcraft/monster]
---
# Monster Pathway Rework: The Fate Ledger

A proposal for reworking the Monster (Wheel of Fortune) pathway around one idea: **fate is a ledger**. Luck and misfortune stop being random buffs on tick timers and become one readable resource, checked only at real moments, plus a world-level **Fate Schedule** that every future-seeing pathway reads. This is a design note, not a spec. Nothing here is implemented yet. Numbers are deliberately left out; they get set during implementation and stay out of player-facing text.

Labels: **[C]** canon, **[A]** canon idea adapted to Minecraft, **[O]** original LOTMCraft content, **[kept]** an existing LOTMCraft ability that stays.

Canon sources: [[Wheel of Fortune Pathway]], [[River of Fate]], [[Die of Probability]], [[Mythical Creature Form]], [[Divination Art]]. Original draft: [Monster Pathway Rework — Design Draft](https://claude.ai/artifact/5QsAE6rLFY7AQUSegVE3pF).

> [!important] Design principle: build the world, don't recreate the novel
> The novel is our **rulebook**, not our **script**. We keep how fate *works* in canon, and invent whatever grows from those rules.
>
> **The rules we never break:**
> - Low and mid Sequences have **almost no direct combat power**. They survive on premonition, divination and luck, and they **attract calamity** as the price.
> - **Fate charges first and pays afterwards.** A Fate Beyonder endures misfortune to earn fortune (Will Auceptin's rule), and avoids Mystical Items for fear of draining their luck.
> - Higher Sequences don't hit harder; they gain **authority**: curse, loop, reboot, and finally bend probability itself.
> - The pathway's authorities are **Fate, Probability, Cycle and Disorder**. Every ability below sits under one of them.
>
> **Everything else is ours.** The ledger, the outcome tables, the Fate Schedule and the lenses are LOTMCraft inventions that follow those rules. Same principle as [[Faction Overhaul - Faction Types]] and [[Divination Overhaul - Divination Methods|Divination Overhaul]].

---

## 1. What exists today

Luck and misfortune are two unbounded numbers (`luck`, `misfortune`) that buy one-shot events on prime-number tick timers. Most of the logic lives in `MonsterClass.java` (~1,660 lines) and `CorruptionAndLuckHandler` (~2,100 lines), with more in `MonsterTickLayer`, `LuckAndMisfortuneLayer` and `MonsterPassiveEvents`.

| System | How it works now |
| --- | --- |
| Luck gain | Sequence 7 and above slowly gain luck on a timer, with no cap and no decay. Other sources: rituals, LuckBottle, Spectator Prophecy, Warrior, Divine Hand. |
| Luck spend | Seven boon counters (regen, diamonds, wind-deflect, halve damage, ignore mobs, poison attacker, ignore damage), each rolled against luck on its own tick interval. |
| Misfortune | Eleven event counters (meteor, lightning, trip, unequip armor, warden, poison, tornado, stone, ability failure, double damage), rolled the same way. A dozen calamities roll on a timer (`MonsterTickLayer`) for Monsters at Sequence 6 or higher who attract them: forced for players at Sequences 6 and 5, by toggle above that. |
| Abilities | Sequence 7 has no items and Sequence 8 has one. Sequences 5 to 0 are mostly "pick a mode from a list" or "roll a random strike on every enemy". |

**The problem:** the pathway's identity sits in dice rolls the player can't read. A lucky dodge happens because tick 503 came around, not because an arrow was coming.

| Area | Problem |
| --- | --- |
| Bugs | Misfortune is wiped to zero on a timer whenever luck is low (`CorruptionAndLuckHandler`). The misfortune prayer in `RitualUtil` **overwrites the target's luck** with their misfortune plus a bonus and never touches misfortune. `luckIgnoreAbility` is written but never read. In `MonsterClass.undeadArmy` the zombie roll can never succeed and Z is computed from X. Two calamities write their meteor and lightning immunity tags onto the caster instead of the victim. |
| Randomness | Bestowal is a flat bucket table. The dodge is pure chance and rolls twice per hit. Implosion, Ripple and Aura all "roll a random strike on each enemy". Luck Prophecies and False Prophecy are another separate luck consumer. |
| Performance | A wide projectile scan every few ticks while the wind boon is active. Danger Sense simulating long trajectories for every projectile before the distance filter. The calamity undead army spawning every tick, several times over. Tremor iterating a huge block box. The Decay domain scans almost every tick (partly gated already). |
| Fairness | The shadow world is respected (the area lookups are used), but allies are not everywhere: Misfortune Redirection takes from allies too, and the calamity breeze, gaze and wind-armor effects hit allies. World Fortune, World Misfortune and Calamity Enhancement are dimension-wide state set by one player. |
| Client messages | Trip, wind/breeze dodge, "you messed up" and "deprived" chat lines; calamity coordinates in chat (`ChaosWalkerDisableEnable`); corruption title spam. |
| Tags | `luck`, `misfortune`, every `luck*` / `calamity*` counter and `cantUseAbility` are in neither `AbilityTags` nor `WorldTags`, and `BeyonderUtil.removeTags` has no luck code. Only death zeroes the counters, and even that leaves `luck`, `misfortune` and `cantUseAbility`. |
| Duplication | Calamity code exists four times. The baby-zombie and undead-army builders are copy-pasted. Weapon proficiency and the Sequence 0 misfortune zeroing exist twice. |
| Identity | No acting method, no rituals, no Mythical Creature Form. Sequence 0 is "more stacks, more reach". `MonsterReboot` is unfinished. The pathway JSON contradicts the code on three abilities. |
| Integration | Error's theft (`MarauderPrometheusUtil`) uses vanilla `Attributes.LUCK`, not LOTM luck. Curses and Profane Word run their own misfortune. Halve and double damage only apply to players. |

---

## 2. The core idea: one number, checked at real moments [O]

Replace the eighteen counters and prime timers with one readout, **Fate**, made of two parts:

| Part | What it is | Who has it | Changes by |
| --- | --- | --- | --- |
| **Luck** | Fortune gathered and held | Mostly Monster Beyonders; others briefly from blessings, bottles, rituals | Passive gain, enduring misfortune, blessings; **spent** when a lucky outcome fires |
| **Ill-Fated** (LOTMState) | Misfortune placed on someone, remembering who placed it | Anyone | Bestowed through one helper; **spent** when an unlucky outcome fires; fades over time |

**Fate = Luck − Ill-Fated.** Every check reads only this. Blessing a cursed ally visibly helps, because the two cancel.

```mermaid
flowchart LR
  L[Luck<br/>gathered, held, blessed] --> F
  I[Ill-Fated LOTMState<br/>via applyMisfortune] --> F
  F((Fate<br/>Luck − Ill-Fated)) --> C[Fate Check<br/>at a real moment]
  C --> G[Lucky outcome<br/>graze, crit, extra drop]
  C --> B[Unlucky outcome<br/>slip, misfire, crit taken]
  C -. every outcome spends fate toward zero .-> F
  I -. at Doomed .-> O[Omen<br/>signs, no chat coords] --> S[Strike<br/>the calamity lands] --> A[Aftermath<br/>fate spent, leaves Doomed]
```

Ill-Fated is a LOTMState, so it goes through `States.apply` and `SinBearing.substitute`, can be cleansed, refuses the caster's allies, and keeps the bestower for kill credit and redirection. The one new chokepoint is `BeyonderUtil.applyMisfortune(source, target, weight)`.

### Bands, not numbers
Players see a band: **Blessed**, **Fortunate**, **Even**, **Ill-Fated**, **Doomed**. Doomed means an Omen is forming.

### Fate Checks
Each hook rolls once against Fate. An outcome **spends** fate toward zero, so a streak runs out and a cursed target recovers after suffering. Repeating damage (`LOTMDamageSource.isRepeating`) never checks; dodges are gated by `isDodgeable`.

| Hook | Lucky | Unlucky |
| --- | --- | --- |
| Hit taken (dodgeable) | Graze, or a clean miss | The blow finds a gap: a critical |
| Projectile incoming | A gust turns it aside | It curves into you |
| Fall | Land well | Twist an ankle: brief stun |
| Melee swing | Find the weak point | The weapon slips: extra wear |
| Mining or harvest | An extra ore or crop | The tool cracks, or gravel comes down |
| Ability cast | Shorter cooldown | The ability fizzles (replaces `cantUseAbility`) |
| A mob notices you | It loses interest | Nearby mobs turn toward you |
| Storm, lava, heights | Nothing | Lightning, a slip, a push |
| Explosion nearby | A creeper fizzles | The blast is worse for you |

Fate also adds a modifier to vanilla `Attributes.LUCK`, so loot and fishing follow it for free, and Error's existing theft of vanilla luck starts stealing real fate without new code.

### Drift and the price of fate [C]/[A]
- Fate drifts back toward zero over time; nothing is wiped on a timer. A Monster's own set point sits above zero and rises by Sequence.
- **Pay first, receive later [C]:** from Sequence 5, an unlucky outcome endured *without* spending luck is banked as Luck. Suffering is how a Fate Beyonder earns fortune.
- **Mystical Item aversion [A]:** every Mystical Item or Sealed Artifact a Monster Beyonder carries equipped lowers their set point. Canon Fate Beyonders wear few, weak items for exactly this reason; here it's a real trade-off instead of flavor.
- Tick cost: one cheap drift step every few seconds per entity in the ledger. No area scans.

### Calamities: one system, three phases [C]/[A]
A Doomed entity draws one calamity from a single registry:
1. **Omen.** Signs in the world: a red-tinted sky, crows, a tremor sound, a darkened sun. No coordinates in chat. Calamity Priests and Soothsayers can read omens.
2. **Strike.** Meteor, tornado, lightning storm, heat wave, freezing wind, tremor, plague, rogue mobs.
3. **Aftermath.** Fate is spent heavily and the target leaves Doomed.

Each calamity is defined once (omen FX, strike, area, ally filter), replacing the four copies.

---

## 3. The Fate Schedule: what is already coming [O]

The ledger handles fate *in the moment*; the **Fate Schedule** handles fate *ahead of time*. It's a per-dimension list of events already set to happen, read by every pathway that sees the future through its own **lens**. Combat is never scheduled; only set things are. Canon calls this the [[River of Fate]]: the Schedule is our readable slice of it.

Vanilla already decides much of the future: weather countdowns and moon phases. The Schedule exposes what the game already knows instead of inventing predictions.

| Event | Comes from | Certainty |
| --- | --- | --- |
| Rain / thunder starts or stops | Vanilla weather countdowns, read on demand | **Fixed**, until someone changes the weather |
| Nightfall, full moon, new moon | Day time and moon phase | **Fixed** |
| Crimson Moon | `CrimsonMoonData`, rolled a few nights ahead instead of at dusk | **Likely** |
| Calamity Omen and strike | A Doomed entity drawing a calamity | **Likely**: can be lured, redirected, or averted by regaining luck |
| A prophecy coming true | Spectator `PROPHESIED` states and the Soothsayer's Prophecy | **Fixed** for the prophet; others need divination |
| World-scale events (ascension, New Sun) | `ApotheosisEventData`, `NewSunData` | **Likely**, read only as a vague sign |
| Destined beacons | A Chaoswalker's ritual beacon (§5) | **Fixed** for its owner |

### Reading: lenses
Each reader sees only some kinds of event, only nearby, only so far ahead, and precision fades with distance ("Rain before tomorrow's dusk" versus "Thunder is close"). Entries tied to a Beyonder pass the divination gate against their anti-divination and read as **Obscured** when concealed or higher-Sequence. Weather and the moon are open to anyone with the right lens.

| Reader | Sees |
| --- | --- |
| Monster (9) | Omens on themselves, felt as dread |
| Calamity Priest (6) | Every Omen nearby, plus storms |
| Misfortune Mage (4) | Any change to an entry nearby (**Shifted**), and destined beacons |
| Soothsayer (2) | The whole schedule nearby, and who set each entry |
| Wheel of Fortune (0) | Everything, and can steer short branches |
| Sailor | Weather only, growing with Sequence |
| Astrologer-type Beyonders | Moon phases, Crimson Moon, world-scale signs |
| Spectator, Visionary and up | Prophecies, their own and others' |
| Anyone divining | One question at a time, through the existing divination system |

### Writing
Some abilities change the schedule. A changed entry shows as **Shifted** to every reader who could see it; a reader who passes divination against the writer also learns who did it. Writers: Spectator Envision Weather and Sailor Hurricane (weather), Spectator Prophecy and the Soothsayer's Prophecy (fixed entries), the Calamity Priest and Misfortune Redirection (Omens), the Chaoswalker's Disorder (un-fixes entries), and the Wheel of Fortune (anything nearby).

### Cost
Nothing ticks per entity. Vanilla entries are computed only when read. Mod entries are added when scheduled and removed when they fire. Readings go to the client on request through a request/response packet pair, like `RequestEntityProphecyC2S`.

---

## 4. Sequence by sequence

Each tier gains one new verb over fate. Low tiers act on their own fate, middle tiers on other people's, top tiers on fate as a concept. Existing abilities stay where they fit, fold into Fate Checks where they were "one counter per boon", and go where they were global or arbitrary.

| Seq | Name | Verb | Authority |
| --- | --- | --- | --- |
| 9 | Monster | Sense | Fate (Foresight) |
| 8 | Robot | Calculate | — |
| 7 | Lucky One | Ride | Fate (Good Luck) |
| 6 | Calamity Priest | Attract | Fate (Bad Luck) |
| 5 | Winner | Hold | Fate (Good and Bad Luck) |
| 4 | Misfortune Mage | Curse and bless | Fate |
| 3 | Chaoswalker | Unfix | Disorder |
| 2 | Soothsayer | Decree | Fate (partial) |
| 1 | Snake of Mercury | Loop | Cycle (Save, Select) |
| 0 | Wheel of Fortune | Own | Fate, Probability, Cycle, Disorder |

### Sequence 9: Monster — Sense
- **Danger intuition [C]:** Danger Sense becomes event-driven: a cue when something aims at you, drawing only that projectile's path. **[kept, reworked]**
- **Glimpses [C]:** your own Fate Checks start working, and you feel Omens forming over you as dread.
- **Too much perception [C]:** reading the band of an entity far above you causes backlash (sanity loss). Monsters see what they should not.
- Ally Maker **[kept]**. Cut: the per-tick wide trajectory scan.

### Sequence 8: Robot — Calculate
- **Body and precision [C]:** physical boost; Projectile Control **[kept]**, limited to your own projectiles.
- **Calculated Odds [A]:** read a target's band. This is the Robot's canon skill in divination and anti-divination, plus "sensing who will bring trouble".
- **Cold mind [O]:** less sanity loss, resistance to frenzy.

### Sequence 7: Lucky One — Ride
- **Fluctuating luck [C]:** your set point rises above Even, but it **tides**: it swings up and down on its own, so luck is common but unreliable, exactly as canon describes. You cannot store it yet.
- **Stroke of Luck [O]:** at a high tide, cash it in so your next Fate Check within a short window is guaranteed lucky.

### Sequence 6: Calamity Priest — Attract
- **Calamity Attraction [C]:** calamities are drawn to you, but you foresee them, dodge them with luck, and later steer them. Passive drawback here; control from Sequence 4. **[kept]**
- **Invoke Calamity [C]:** actively pull a calamity onto a target: an Omen forms over them.
- **Psyche Storm [C]:** strikes a foe's spirit body; they become dizzy and their Fate Checks lean unlucky, so the calamity snowballs. **[kept, reworked]** (Canon Calamity Priest ability; the draft's idea to move it to Visionary is dropped.)
- **Read Omens [A]:** the Calamity Priest lens on the Fate Schedule.

### Sequence 5: Winner — Hold
- **Accumulated luck [C]:** the Luck pool opens. Misfortune endured without spending luck is banked (§2). Banked luck **saves you at a key moment**: a lethal hit triggers a dramatic lucky outcome automatically, at a heavy cost.
- **Curse of Misfortune [C]:** Misfortune Bestowal now applies Ill-Fated weight through `applyMisfortune`, with no instant roll. Limited at this Sequence: missed attacks, stumbles.
- **Psyche Storm waves [C]:** Psyche Storm can spread over every spirit body nearby.
- **Keen foresight [C]:** better anti-divination; Danger Sense covers allies near you.
- Cut: Luck Manipulation's seven modes (the Fate Checks cover them), the flat bestow table.

### Sequence 4: Misfortune Mage — Curse and bless
- **Mercury Body [C]:** passive anti-divination and anti-prophecy, plus a big physical boost.
- **Misfortune Field [C]:** everyone non-allied who enters a wide area around you gains Ill-Fated. Replaces the Decay domain's per-tick scan with an enter/leave check.
- **Blessing / Group Blessing [C]:** Luck Gifting renamed. Give from your own pool, or **borrow the target's future luck** (they get luck now and owe Ill-Fated later). Can cancel a long curse. Group Blessing covers chosen allies at heavy cost. **[kept, reworked]**
- **Curse of… [O]:** choose which hooks a target's misfortune lands on (weapons, footing, sky, powers, beasts). Curse of Misfortune can now be life-threatening [C].
- **Absolute Perception [C]:** sense changes in fate (Shifted entries), destined beacons, and beings of higher mystical status nearby.
- Domain of Providence and Luck Channeling **[kept]**, Luck Channeling's duplication fixed. Incomplete Mythical Creature Form (§6). Cut: the twelve one-off modes.

### Sequence 3: Chaoswalker — Unfix
"Chaos" here is really **Disorder** (混乱), not primordial Chaos.
- **Disorder [C]:** un-fix a predestined fate: break a Prophecy on a target, or knock a Fixed Fate Schedule entry down to Likely. Or push a target's spirit toward disorder: their Fate Checks roll twice and take the worse.
- **Aura of Disorder [A]:** the old Aura of Chaos, reworked: inside it, enemies roll twice and take the worse result and you take the better. Ripple merges into it. Cut: "random strike on every enemy".
- **Fate Keeper [C]:** spot the disordered elements in a tangled fate and seal them: you and a chosen ally ignore the next fizzle or unlucky critical.
- **Spiritual Baptism [C]:** cleanse a spirit back to order: removes Ill-Fated, frenzy and recent sanity loss from an ally.
- **Answering prayers [C]:** hook for the faith system (see [[Faction Overhaul - Faction Types]]).
- Calamity Incarnation and Misfortune Redirection **[kept]**; Redirection moves yours and allies' Ill-Fated onto one enemy.

### Sequence 2: Soothsayer — Decree
- **Prophecy [C]:** bind one outcome to a target's next matching hook ("the next arrow will find him", "she will not fall"). Written into the Fate Schedule as Fixed. Resisted by anti-divination and Sequence gap.
- **Revelation of Fate [C]:** read the whole Fate Schedule nearby, including who set each entry. A misread risk [C]: a reading can be wrong, and a believed false revelation can make itself true. False Prophecy merges in here.
- **Connection of Fate [C]:** store an ability in an object fated to a target (a paper crane, a painting, a cup) and trigger it at a distance when they touch it.
- **Words of Fortune and Misfortune [C]:** bless or curse every non-allied living thing in a huge radius. Deadly to non-Demigods.
- Fortune Appropriation **[kept]** (already ally- and shadow-safe). Full Mythical Creature Form (§6). Cut: Fate Viewer particle spam.

### Sequence 1: Snake of Mercury — Loop
- **Cycle of Fate [C]:** trap an area in a repeating stretch of time its victims don't notice. Each loop costs you luck. Broken by destroying its medium (a block you anchor it to). **[kept, reworked]**
- **Reboot [C]:** overwrite an area with a saved earlier state; what happened since is voided, but luck spent or gained stays. Reboot and RebootSelf merge here; `MonsterReboot` is finished or removed.
- **Embryo Reboot [C]:** facing certain death, reboot yourself to an embryo: it counts as a death, but resets corruption and madness. Replaces Fate Reincarnation's current behavior.
- **Fate Exchange [O]:** swap the ledgers and bound prophecies of two entities.
- **Concealed fate [C]:** your own band reads as Obscured to everyone below you.
- Cut: Chaos Amplification (dimension-wide).

### Sequence 0: Wheel of Fortune — Own
- **Probability [C]:** push the odds of any Fate Check toward success or failure for anyone you can see. Fortune and Misfortune become absolute, targeted settings.
- **Save and Select [C]:** restore your own fate from a short time ago, or pick one branch of a coming event in the Fate Schedule.
- **Turn of the Wheel [O]:** invert everyone's fate in an area: the blessed become doomed and the doomed blessed. Also flips scheduled events there.
- **Light Cone World [A]:** the canon Divine Kingdom becomes a domain where every outcome inside is yours to set.
- Cut: World Fortune and World Misfortune as dimension-wide state (now area-bound); Infinite Fortune / Infinite Misfortune timers.

---

## 5. Acting and rituals

### Acting [O], built on canon behavior
The pathway has no acting today (every `digestionActing` map is empty). Canon doesn't spell out the Monster acting principles, so these are ours, each grounded in what the Sequence canonically does, and each fed by a Fate Ledger callback.

| Seq | Principle | Digests when… |
| --- | --- | --- |
| 9 Monster | Trust what you perceive | You avoid damage right after a Danger Sense cue |
| 8 Robot | Act without emotion | You win fights where frenzy or awe never lands on you |
| 7 Lucky One | Ride the tide | Lucky Fate Checks fire for you |
| 6 Calamity Priest | Stand where disaster falls | You survive an Omen striking within range |
| 5 Winner | Pay first, win later | You bank luck from endured misfortune, then win with it |
| 4 Misfortune Mage | Curse and bless | Misfortune you bestowed lands, or a blessing you gave saves someone |
| 3 Chaoswalker | Keep disorder in order | You Baptize, seal or redirect disorder |
| 2 Soothsayer | Speak fate | Your Prophecies come true |
| 1 Snake of Mercury | Loop your fate | You Reboot or loop and the new outcome holds |

### Advancement rituals [C]→[A]
Canon gives the pathway rituals from Sequence 5 up. These are adaptations of the canon rituals, not inventions.

| Seq                | Canon ritual                                                                                     | LOTMCraft version                                                                                                                                  |
| ------------------ | ------------------------------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------- |
| 5 Winner           | Stay in bad luck for a whole month with no stroke of good fortune                                | Spend a long stretch of in-game days Ill-Fated with **no lucky Fate Check firing**. Any lucky outcome resets it.                                   |
| 4 Misfortune Mage  | At your luck's lowest, meet a major calamity head-on, unprepared, and survive                    | While **Doomed**, let the calamity strike you with no protective ability active, and survive.                                                      |
| 3 Chaoswalker      | Fix a beacon your fate is certain to reach within ten years                                      | Set a **destined beacon** (a place and a deadline, written into the Fate Schedule as Fixed) and reach it in time.                                  |
| 2 Soothsayer       | Read a major revelation about a nation in the River of Fate and make it come true exactly        | Read a Revelation about a **faction** and make it come true exactly as read. Ties the pathway into [[Faction Overhaul - Faction Types\|factions]]. |
| 1 Snake of Mercury | Extract all your memories and pour them back after drinking, so you don't get lost in the reboot | A ritual that **saves your full state** before drinking and restores it after; failing to restore is a loss of control.                            |
| 0 Wheel of Fortune | Drink at the right moment in the flow of fate, which can't be divined, predicted or locked in    | A hidden window that **only appears in your own Fate Schedule** as Likely, never Fixed. Clear obstacles and wait for it.                           |

Also fix the deity prayer in `RitualUtil`, whose "misfortune" answer currently raises luck.

---

## 6. Mythical Creature Form: Snake of Mercury [C]/[A]

**Canon:** a giant scaleless silver snake with cold red eyes, covered in linked wheel symbols, each one a different possible future. The head and tail wheels are halves, completed only when it bites its tail. Incomplete at Sequence 4, full at Sequence 2 (not Sequence 1, as the draft had it).

The mod has no Mythical Creature Form system yet. The closest pattern is the `ToggleAbility` transformations (Gigantification, Sunlight Transformation, Wraith Transformation) on `util/Morph`.

- **Sequence 4, incomplete [A]:** a silver sheen and wheel markings; your own Fate Checks roll twice and take the better.
- **Sequence 2, full [C]/[A]:** the full serpent. **Body of Mercury:** after being hit you briefly cannot be hit or affected, then gain a burst of luck. Enemies striking you roll twice and take the worse.
- **Cost:** steady spirituality drain and corruption gain; a growing sanity cost the longer it's held.

---

## 7. Interactions

| System | How it connects |
| --- | --- |
| Divination | Reading a band (Calculated Odds, Read Omens, the Luck Perception overlay) is a divination check through `DivinationTaskManager.passesPlayerGate`; concealed or higher-Sequence targets read as **Obscured**. Fits [[Divination Overhaul - Divination Methods]]. |
| Prophecy | Resisted by anti-divination and Sequence gap (`BeyonderUtil.sequenceGap`); a resisted Prophecy fails quietly and refunds part of its luck. Mercury Body resists it outright. |
| Sin-Bearing | Ill-Fated goes through `States.apply`, so `SinBearing.substitute` redirects it automatically. |
| Allies | `States.apply` already refuses harmful states on the caster's allies; area abilities use `getNonAlliesNearby`; calamities filter the bestower's allies. |
| Shadow world | Fate Checks are personal; every bestow, steal and area effect uses the `BeyonderUtil` area lookups. |
| Error (Marauder) | Steals real fate through the vanilla-luck modifier for free. Optional: steal the Luck part directly. Canon Error can also steal a Snake of Mercury's regrowth years. |
| Pathway swaps | Canon: Wheel of Fortune has **no neighbouring pathway**; it reaches the Circle of Inevitability only through a fate "bridge" pathway. Any swap system should respect this. |
| Other luck users | Spectator Prophecy, Warrior, Divine Hand, Tinder, Twilight Freeze, Spatial Maze move from raw `luck` / `misfortune` tags to `FateUtil`. |
| Other misfortune users | Curses, Profane Word, Exile, Profane Sentence, Wraith Possession route through `applyMisfortune`, with a Curse of… bias where it fits, so there is one misfortune system. |

### Counterplay
- Spiritual Baptism, cleanses and Blessings remove Ill-Fated.
- An Omen is visible to the right lenses: a Calamity Priest ally can warn you, a Chaoswalker can unfix it.
- Monster Beyonders who carry many Mystical Items weaken their own luck.
- Anti-divination and Sequence gap resist Prophecy and band reading.

---

## 8. Implementation sketch (for when this is picked up)

Build the ledger first and move every caller onto it; then delete the counters and rebuild the abilities on top.

1. **Foundation.** A `FATE_LEDGER` attachment (Luck, set point, bound Prophecies, current Omen; syncs only when the band changes; cleared in `BeyonderUtil.removeTags`), the `ILL_FATED` LOTMState in `MonsterStates` (`power` is the weight; the helper adds to it and re-applies), `BeyonderUtil.applyMisfortune` (added to the CodingGuidelines chokepoint list), and `FateUtil` (`getFate`, `getBand`, `addLuck`, `spendLuck`, `check(entity, FateHook)`). Hooks wired in `ModEvents` and the existing `cantUseAbility` sites. Migrate saved `luck` into Luck and `misfortune` into Ill-Fated. Fix the bugs in §1. Register remaining keys in `AbilityTags` / `WorldTags`.
2. **Calamities.** One registry with Omen / Strike / Aftermath, ticked through `EventManager` only for entities carrying an Omen. Delete the four copies and the chat coordinates. Add `FateScheduleData` (per-dimension SavedData modelled on `CrimsonMoonData`; vanilla weather read from `ServerLevelData`), `FateSchedule.read(reader, horizon)` and `FateSchedule.write`.
3. **Sequences 9 to 5.** Rework abilities, add acting (`ActingClass.custom` / `fractionalGain` fed by `FateUtil` callbacks), add the Winner ritual, strip client messages, update the pathway JSON.
4. **Sequences 4 to 0.** Rework abilities, add rituals (modelled on `SilverKnightRitual`), the Snake of Mercury form, and make World Fortune / Misfortune area-bound. Factor a shared snapshot utility out of `CycleOfFate` and `RebootSelf` for Reboot and Save.
5. **Integration and polish.** Move other pathways onto `FateUtil` / `applyMisfortune`; author FX; a performance pass with no per-tick area scans.

**FX:** new `LOTMFX` ids under `monster/`, authored with `FXKit`. One-shots: a gold glint (lucky), a grey-violet crack (unlucky), Prophecy fulfilled, Turn of the Wheel. Sustained (`sustainFX` / `stopFX`): the Omen over a Doomed entity, the Aura of Disorder, Misfortune Field, the Snake of Mercury. A Fate Check never costs more than one short effect.

Each phase ships playable on its own; phase 1 alone fixes most of the bugs players notice.

---

## 9. Open questions for the owner

1. **Storage:** one `FATE_LEDGER` attachment (recommended), or persistent-data keys registered in `WorldTags` to match the older convention?
2. **Mystical Item aversion:** should equipped Mystical Items really lower a Monster's luck, or stay flavor?
3. **Non-Monster luck:** should other pathways gain Luck at all, or only briefly from blessings, bottles and rituals?
4. **Calamity Attraction:** a forced drawback at Sequences 6 and 5 (canon), or toggleable as the JSON currently says?
5. **Dimension-wide effects:** is making World Fortune, World Misfortune and Chaos Amplification area-bound acceptable?
6. **Error theft:** a direct "steal Luck" interaction now, or later?
7. **Migration:** convert old saved luck and misfortune, or reset them?
8. **Schedule lenses:** are Sailor, astrologer-type Beyonders, Spectator and divination the right non-Monster readers? Should a non-Beyonder item give a lens?
9. **Crimson Moon:** fine to roll it a few nights ahead so it can be foreseen?
10. **Reading UI:** an almanac screen on a keybind, or readings only through each pathway's own ability?
11. **Sequence 0 ritual:** does the mod have (or want) the Uniqueness requirement (Die of Probability) for Sequence 0, as canon requires?
