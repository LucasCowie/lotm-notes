---
title: Marauder Pathway Rework - Nothing Stays Yours
status: proposal (not approved, no code changed)
date: 2026-11-24
branch: overhaul
aliases: [Error Pathway Rework, Marauder Rework, Nothing Stays Yours]
tags: [lotmcraft/spec, lotmcraft/pathways, lotm/pathway/error]
related: ["[[Error Pathway]]", "[[Acting Overhaul - The Role and the Self]]", "[[Authority Dominion and Aspect Stripping]]", "[[Aspects v2 Proposal]]", "[[Dual+ Beyonders Design]]", "[[Monster Pathway Rework - Fate Ledger]]", "[[Spirit Vision Overhaul - The Layers of the Soul]]", "[[Faith Overhaul - Prayers and Anchors]]", "[[Apprentice Pathway Overhaul - The Traveler's Atlas]]", "[[Chaos Sea Rework]]"]
---

# Marauder Pathway Rework: Nothing Stays Yours

Checked against the `worldgen/chaos-sea` branch code (`pathway/marauder/`) and the canon sheet [[Error Pathway]]. This is design, not an implementation spec. Numbers are left out on purpose.

Labels: **[C]** canon, **[A]** canon idea adapted to Minecraft, **[O]** original LOTMCraft content, **[kept]** an existing LOTMCraft ability that stays as it is.

Canon sources: [[Error Pathway]] · [[Sefirah Castle]] · [[Uniquenesses]] · [[Mythical Creature Form]] · [[Hermits of Fate]]

Contents: [[#1. What exists today]] · [[#2. The core idea: Lack and Claim]] · [[#3. Pathway identity]] · [[#4. Shared systems]] · [[#5. Sequence by sequence]] · [[#6. Acting]] · [[#7. Rituals and potions]] · [[#8. Mythical Creature Form and Corruption]] · [[#9. The Error in the world]] · [[#10. Sealed Artifacts]] · [[#11. Interactions and counterplay]] · [[#12. Visual effects]] · [[#13. Build order]] · [[#14. Owner questions]] · [[#15. Risks]]

> [!important] Build the world, not the novel
> **The rules we keep from canon:**
> - Error **takes**. It never copies (Reader, Door Scribe) and never borrows (Hunter). What it holds, someone else is missing.
> - Theft widens with every Sequence: objects → powers → thoughts → life and place → rules → fate and identity → time → the world's own bugs.
> - Deceit climbs the same ladder: people → rules → fate.
> - The thief's self spreads out: worms, hosts, avatars. One Error is many places at once, and every piece can be stolen back.
> - High-level tricks need a **precondition** (knowledge, a medium, a connection, a contradiction). Once the precondition holds, they are very hard to stop.
> - A higher Error can rob a lower one. The parasite can be parasitized.
>
> **Everything else is ours**, as long as it follows those rules.

> [!tip] Pitch
> ==Every other pathway adds something to the world. Error leaves a hole in it, and the hole has a shape the victim can feel.==

---

## 1. What exists today

Sequences 9–3 are built and mostly on-theme. Sequences 2–0 are empty.

| Area | State |
|---|---|
| Seq 9 Resource Theft, Resource Appraisal | Works. Theft is players-only, ingots/gems/gear only. Appraisal is a loot scanner. |
| Seq 8 Thought Misdirection, Eloquence | Misdirection is good (shared `CoreTraits.MISDIRECTED`). Eloquence is a flat trade discount. |
| Seq 7 Decryption | Anti-invisibility plus a chat "find block/entity" search. Not canon decryption (which needs evidence). |
| Seq 6 Ability Theft | The strongest part of the pathway: watch → steal → projectile back → seal on the victim. **Keep the whole flow.** |
| Seq 5 Mind Theft | Good (thoughts stun, memories cut relations). |
| Seq 5 Combat Theft | Attacks mode is good. Organs mode is a %max-HP nuke with a theft name. |
| Seq 4 Parasitism, Worm Extraction, Space Theft | Parasitism is good. Worms are only a currency. Distance Theft plays as a dash. |
| Seq 3 Deceit Authority, Avatar | Deceit is passive only. Avatars exist, but their Combat/Mobility modes are saved and never read. |
| Seq 2, 1, 0 | Nothing. No Apotheosis class. |
| Acting / rituals | None. Every Sequence passes empty acting maps and a `null` ritual. |

**Bugs found while checking** (fix regardless of this rework):
1. The Avatar item is in `heldAbilities` but missing from `MarauderClass.getItems()`, so it is not in the abilities menu.
2. Avatar Combat/Mobility modes are stored and never acted on; the screen itself says so.
3. Deceit's evasion suppression is only checked by Apprentice `BlinkAfterimage` and `TrickEscapeTrick`. Every other dodge ignores it.
4. `MarauderParasiteUtil.resolveDetectionTarget` and `MarauderResourceUtil.isPotionIngredient` have no callers. `MarauderBloodline` is an empty stub.
5. `marauder.json` has no Sequence 2 header and empty entries for 1 and 0.
6. `MarauderAttributes` is a copy of Apprentice's ("Mirrors ApprenticeAttributes").
7. Sequences 5–0 have no ritual, which `ActingGuide` requires.
8. `MAX_WORMS_SEQ4` and the Parasitism timings never scale past Seq 4.

---

## 2. The core idea: Lack and Claim

Every pathway rework has one system that every ability touches. Error's is **the hole it leaves behind**.

### 2.1 Lack [O mechanic · C idea]
When Error steals something that isn't a plain item (an ability, a thought, a stride, a name, a stretch of fate, an hour), the victim gets a **Lack**: a small sigil on the HUD that shows **what** is missing, never **who** took it.

- One Lack per stolen thing. A sealed ability from Ability Theft *is* a Lack (it generalises today's `SealedUtils` seal and the `THOUGHTS_STOLEN` / `MEMORIES_STOLEN` traits).
- A Lack has a kind (Power, Thought, Motion, Memory, Life, Place, Name, Fate, Time) and a strength (how much was taken, at what Sequence gap).
- When the Lack ends, the thing goes home. Error's death sends everything home **[kept]**.

### 2.2 Claim [O]
The victim **owns** the thing they lack, and ownership pulls.

- **Reclaim by touch.** Each time the victim lands a real hit on the thief, there is a chance one Lack snaps back. Theft is strong at range and fragile up close. The odds follow the Sequence gap.
- **Reclaim by knowledge.** A Seer who divines who caused a Lack, or a Cryptologist who decrypts it, turns the sigil into the thief's name. Being named makes reclaiming easier. Theft is safest when nobody knows.
- **Reclaim by the owner's god.** Canon: a host can pray out deep parasitism. A believer's prayer to their patron (Faith overhaul) can lift one Lack, if the patron is strong enough.

### 2.3 Unnoticed [C idea · O mechanic]
Canon says Seq 9 steals unseen. That becomes the pathway's skill expression:

- A theft made **out of the victim's sight** (from behind, through a host, by an avatar, by stolen thought) is **unnoticed**. The Lack still appears, but with no ping or sound, and the victim's allies don't see a thief outline.
- An unnoticed theft pays more acting. A noticed one gives the victim a short **Grudge**: their next hit on you reclaims at better odds.

### 2.4 Laundering: when a theft stops being theft [O]
Below Seq 2, everything stolen goes home in the end. From **Seq 2** (Trojan Horse of Destiny, canon: fate theft is permanent), Error can **launder** one stolen thing: cut the owner's Claim so the Lack fades from the victim's HUD. The owner **forgets it was ever theirs**. This is the pathway's angel threshold. Before it, you are a thief. After it, the world agrees with you.

---

## 3. Pathway identity

Four threads run through every Sequence:

| Thread | 9–7 | 6–5 | 4–3 | 2–1 | 0 |
|---|---|---|---|---|---|
| **Theft** | items, materials, secrets | powers, thoughts, actions | life, place, multiple powers | fate, identity, characteristics, time | authority |
| **Deceit** | people (words, counterfeits) | minds (misdirected intent) | rules (lies the world believes) | fate (planted errors) | errata (bugs made real) |
| **Seams** | where valuables are | what you watched being cast | what a rule rests on | where a fate is thin | where reality contradicts itself |
| **Swarm** | — | — | worms, hosts, avatars | avatars that outlive you | one Avatar holds the Uniqueness |

**Overlap guard:**
- **Not Fool.** Fool fools history and grafts concepts together. Error takes a piece away or tells one rule a lie. Error's "time" is the clock itself (speed, stop, drain); Fool's is the order of events (canon: "Amon rings the bell, Klein presses the hands").
- **Not Reader or Door.** Copying leaves the original alone. Error's original is always missing something.
- **Not Monster.** The Fate Ledger is read and shifted by Monster. Error **takes entries** out of someone's ledger and wears them.
- **Not Visionary.** A persona is another mind. An avatar is the same self in more places.
- **Not Apprentice.** Space Theft steals *distance as a property*; it is not travel. Error never opens a door.

---

## 4. Shared systems

| Need | Existing system |
|---|---|
| Stolen ability items, the theft gate, return on death | `ability/theft/` (shared with Tinder), `StolenAbilities`, `AbilitySource.THEFT` |
| Victim's sealed copy | `SealedUtils` (becomes the Power Lack) |
| Deceit misfires | `Gates` CAST/TELEPORT check returning MISFIRE (no polling) |
| Memories cut relations | `Relations` veto provider **[kept]** |
| Hosts, rides | `ActiveCasts`, `CONTROLLED` traits |
| Luck/fate theft | Fate Ledger (already reads vanilla `Attributes.LUCK`) |
| Aging | `Age.addAge` |
| Characteristic theft | `Characteristics.expel(entity, filter, cause)` from Dual+ |
| Authority vs authority | Authority Clash suppression (ρ by Sequence gap) |
| Clock fields | `Zones.place` with a Marauder zone type |
| Seeing parasites | Spirit Vision layer 3 ("a ball of ringed worms") |

**New shared infrastructure** (flag to the maintainer):
1. **Lack** as a core trait family with a kind and a reclaim hook, so Seer divination, Purification and prayer can lift any Lack without knowing Error exists. Core declares it; Marauder grants it.
2. **Reclaim on hit**: a `Rules.react` on damage from the Lack's owner, not a per-entity tick.
3. **Counterfeit items**: a data component that shows one item and is another (Seq 8). Client tooltip only; the server always knows the truth.
4. **Borrowed name/skin** (Seq 2 identity theft). The Forge mixin was removed in the port. This is the biggest client job in the doc.

---

## 5. Sequence by sequence

| Seq | Name | Verb | Signature |
|---|---|---|---|
| 9 | Marauder | take | Light Fingers |
| 8 | Swindler | mislead | Counterfeit |
| 7 | Cryptologist | read the seam | Decryption from evidence |
| 6 | Prometheus | steal fire | Ability Theft, Steal Fire |
| 5 | Dream Stealer | take what was meant | Thought Usurpation |
| 4 | Parasite [Demigod] | live inside | Parasitism, living worms |
| 3 | Mentor of Deceit [Saint] | lie to the world | Lies |
| 2 | Trojan Horse of Destiny [Angel] | wear a fate | Fate Theft, Laundering |
| 1 | Worm of Time [Angel] | steal the hour | Steal Time, the Stone Clock |
| 0 | Error [True God] | be the bug | Errata |

### Seq 9: Marauder — *it was never yours*
- **Physical enhancement** [C] *(Sean)*: Error gets its own small, steady body curve (speed, swing, dig, a little bonus damage) instead of the copy of Apprentice's table.
- **Light Fingers** [A] *(reworks Resource Theft; inventory pick from Sean)*: take from **any** target, not only players. Mobs give up their held item or a piece of their loot, villagers a trade good, players anything in their inventory.
  - Use it on a player and their **inventory opens**: you click what you want. Loose inventory is easier to take than the hotbar or worn gear.
  - **From behind** the odds are better and a theft is unnoticed. **From the front**, or on a failed attempt, the victim is told.
  - Containers on someone else's claim can be looked into, never emptied. Protection holds.
- **Superior Observation** [C] *(Sean; replaces Resource Appraisal)*: canon senses valuables without an exact spot. You feel the **direction** of the nearest valuable in a chest or inventory, and its exact place only when close. The cone narrows and the count grows with each Sequence, until at Seq 6 it is exact at a good distance. It **finds hidden people carrying valuables** through weak concealment.
- **Quick Hands** [C] *(new passive)*: daggers and short blades swing faster; picking up, swapping and dropping items is instant.
- [kept] Cogitation.

### Seq 8: Swindler — *say it like it's true*
- **Thought Misdirection** [kept].
- **Counterfeit** [A] *(reworks Eloquence; the discount is kept as a passive)*: dress any item up as something else. A cobblestone becomes an emerald to a villager, a gold ingot to a piglin, a diamond in another player's tooltip. It turns back after the trade or after a while.
  - Cryptologists and Spirit Vision see the truth.
  - Being caught (someone inspects it with Spirit Vision) is a Reversed acting entry.
- **Charm** [C] *(Sean; merges with Eloquence)*: people and creatures bear you less malice. Mobs that only fight back when struck (golems, spiders) often don't. Villagers trade at a discount **[kept]**.
- **Mental Disruption** [C] *(folded into Thought Misdirection, Sean)*: the target hallucinates. A false mob, or a few false copies of you, appear only on their screen. On a hostile mob, it chases a random target for a moment.
- **Slip** [C] *(new; Sean asked for a dash, but Error gets its own, not Warrior's)*: a short sideways slide that breaks a grab or a leash. Canon Swindlers dodge a Clown's paper daggers.
- Light Fingers reaches a few blocks; it is free only at arm's length.
- **Lift Materials** [C]: canon Swindlers steal spiritual materials at short range, even through soil. Pull one potion or ritual ingredient out of a nearby container or buried chest. This is the caller `isPotionIngredient` has been waiting for.

### Seq 7: Cryptologist — *every lock was written by someone*
- **Decryption** [C] *(rework; anti-invisibility kept)*: canon decryption is **not divination**. It needs evidence. Decrypt a **trace**: a death site, a broken block, a dropped item, a spent ritual, a footprint in snow. You get a plain answer: who, roughly when, what pathway. Concealment and anti-divination still apply.
  - Decrypt an **item**: reveal a Sealed Artifact's hidden rules and side effect, or a Mystical Item's incantation.
  - **Understanding** [O] *(Sean)*: each Decryption on a person adds a little **Understanding** of them (lost on your death). Understanding is the precondition for theft from Seq 6 on: it raises your odds, and enough of it lets you **pick** what you steal instead of choosing blind.
  - **Decrypt a location** [A] *(Sean; replaces the chat-search mode)*: name a person. Their footprints, the things they touched and the places they spent spirituality start to glow near you. Gather enough clues and you decrypt where they are. This is canon decryption: it works from evidence you walk to, not from divination. From Seq 4, a person who used an ability nearby or left something linked to you can be found from the name alone.
  - **Decrypt a dream** [A] *(Sean)*: inside a dream (Sleepless, Visionary, Dream Theft), find the glowing flaws that prove it's a dream, and wake.
- **Traces** [A] *(Sean; passive)*: you see the footprints of invisible players. Every so often you see through an illusion or invisibility close by, and from Seq 5 always when it's your Sequence or lower. Research goes faster (Paragon Library).
- **Seams** [O] *(new toggle)*: the monocle glint. Through it you see **ownership**: who placed a block, whose tamed animal this is, which items in a chest belong to which player, which ally links bind which people. Every later theft that needs a precondition reads it here.

### Seq 6: Prometheus — *fire belongs to whoever is holding it*
- **Ability Theft** [kept] *(the whole watch → steal → return → seal flow)*, with canon's choice rule:
  - With enough **Understanding**, a menu of the powers you have **seen them use** opens and you choose. Without it, the target shows a few **coloured lights** and you pick one blind. Sneak-cast still takes the last one used **[kept]**.
  - Odds rise with Understanding and each time you've stolen that same power before *(Sean)*.
  - A power already running keeps running after it's stolen [C].
  - Spending a stolen power shortens how long you keep it *(Sean)*: hoarded powers last, used ones fade fast. The victim gets it back on the original schedule either way.
  - The victim's sealed copy is now their **Power Lack**, with Claim.
- **The Pocket** [O] *(Sean's "theft inventory")*: one item that shows everything you hold that isn't yours, in tabs: **Powers**, **Things** (held fire, water, lava; returned as a filled bucket or a mended flint and steel), **Actions** (from Seq 5), and **Lacks you caused**, with how long each lasts.
- **Item Theft** [A] *(Sean)*: a menu of the containers and people around you. Open one and pick. Hotbar and worn gear are much harder than loose inventory. Protection holds.
- **Plant** [C]: pickpocketing in reverse. Slip an item into a target's inventory unseen: a tracker, a cursed charm, a stolen thing someone else is hunting for.
- **Steal Fire** [C]: canon Prometheus steals fire, and later natural phenomena. Snuff a fire, a burning mob or a fire projectile and **hold the flame**, then release it as your own. The rain over your head and lightning come at later Sequences. The ability takes a nature, not damage.
- **Steal Corruption** [C]: take an ally's mental corruption into yourself. It cleanses them and costs you. The thief's only kindness, and canon. In Sean's doc corruption is simply one more entry in the Ability Theft menu, which is the cleaner build.
- [kept] Mental Fortitude.

### Seq 5: Dream Stealer — *what were you about to do?*
- **Mind Theft** [kept] (Thoughts and Memories).
- **Thought Usurpation** [C] *(new)*: the next action a nearby non-ally takes is stolen. They stand blank for a moment, and canon's price applies: **you must perform it**, at once.
  - **From Seq 4** *(Sean)*: you no longer have to. The stolen action goes into the Pocket's Actions tab as a held item. Use it on the nearest foe to make *them* do it, on the nearest ally to make them do it, or do it yourself.
- **Attack Theft** [kept] *(Combat Theft · Attacks, two additions from Sean)*:
  - If the attack carries a price for its caster (a backlash, a self-debuff), **you take the price** too. It's yours now.
  - **Use it on an ally** to steal the blows meant for them. The thief as bodyguard.
  - It catches one blow at a time, briefly, and costs what the attack cost. A flurry still gets through.
- **General Theft** [C] *(Sean; replaces Combat Theft · Organs as the headline)*: canon Dream Stealers steal general abilities. Take a target's **walk, sprint, swim, climb, flight or speech**. They can't sprint, can't take off (wings, elytra, flight abilities), or can't speak (no chat, no incantation-type casts). Each is a Motion Lack, stored in the Actions tab. Organ Theft stays as a smaller mode that leaves a lingering wound; life theft grows from it at Seq 4.
- **Dream Theft** [C]: steal a sleeping target's dream and keep it. Give it to another sleeper to steer them. Dream divination about either of them turns up the wrong dream. *(Sean)* A dream given to a **villager** turns their faith; given to a **player**, it raises or lowers their sanity, your choice.
- **False Believer** [C → A] *(Sean; this is canon Theft of Heavenly Secrets)*:
  - **Passive**: inside a faction's land you can pass as one of its members. You get its buffs, you shrug off enemy factions' buffs against you (their damage reduction, their divination shelter), and you overhear faction talk nearby. A strong enough Decryption or Spirit Vision sees you aren't one of them.
  - **Active**: when a believer near you receives something by prayer (Faith overhaul), you can take it before the rite completes. To them, their god didn't answer.
  - **Borrowed rites**: you can build ritual magic out of other faiths' charms and words, the way curses and Hermit language are built.

### Seq 4: Parasite [Demigod] — *a body is just somewhere to stand*
- **Parasitism** [kept], with canon's two depths spelled out:
  - **Shallow**: hide, heal, see and hear through the host, and **push divination onto the host**. Anyone divining you finds them.
  - **Deep** [kept]: drive the body.
  - **Leaving always takes something** [C]: when you leave a host, choose what to take: life, a power or an action *(Sean)*. They get the Lack.
  - **The voice inside** [O] *(Sean)*: while you're inside someone, only your host sees your chat. You are the old man in their head (canon: Pallez in Leonard).
  - **Worms regrow** *(Sean's original doc)*: you hold a few worms that slowly regrow to your limit. Heavy wounds cost worms.
  - Bard abilities cast on the host can hurt the parasite inside **[kept]**.
  - **Animal hosts erode you** [C]: time in a non-human host costs Self (Acting overhaul). Canon's warning, and the one Amon is rumoured to have deleted (see §9.5).
- **Living Worms** [A] *(reworks Worm Extraction)*: a Worm of Time is now a small creature as well as a currency. Drop one and it crawls to a target and makes a **shallow** parasitism of its own: a remote eye. Killing it hurts you a little.
- **Life Stealing** [C] *(moves here from Combat Theft)*: shallow hosts slowly feed you life.
- **Space Theft** [kept]. Distance mode is reframed: you **steal the distance** between you and a target, so the gap closes for you only.
- **Worm Body** [C] *(passive, Mythical Creature Form begins)*: only a blow to a vital part is fatal. A killing blow anywhere else sheds a worm instead, while you have worms to shed.
- **Theft at a demigod's reach** *(Sean)*: Ability Theft holds more at once **[kept]**, keeps them far longer, and the target's **three most recent** powers can always be taken, seen or not. The theft menu stays open, so one cast can take several things, though only one power. Lower Sequences can't resist.
- **Mass General Theft** [C] *(Sean)*: take a general ability from every non-ally around you at once. Canon Parasites steal en masse.

### Seq 3: Mentor of Deceit [Saint] — *rules are just people who haven't noticed yet*
- **Deceit Authority** [kept] (passive misfires, misled teleports, missed projectiles, calm mobs).
- **Avatar** [kept] + finish the Combat/Mobility modes (Hostile/Normal, Roam/Follow/Travel). An avatar **is you**: it shares stolen powers and Lacks, and a theft by any avatar counts as yours. Each nearby avatar improves your theft odds. Between you and your avatars, you can't hold more than a few thefts from one target. An avatar can drink its way up, but never to your own Sequence *(Sean's original doc)*.
- **Lies** [C → A] *(new)*: tell one rule something false. Each Lie needs a precondition you can see in Seams:
  - **"It still burns."** A furnace, beacon, torch or campfire keeps running with no fuel (canon: the lamp that burned a week).
  - **"I belong here."** A Zone, barrier or artifact that admits only its owner or allies admits you, as if you were one of them.
  - **"You arrived."** Redirect a teleport that's already under way to where you choose. The active twin of the passive misled teleport.
  - **"That was someone else."** Retarget a lock-on or homing cast to an avatar or a host. Or, from Sean's original doc, tell a hostile mob its enemy is someone else: touch the mob, then the new target.
  - Lies against higher Sequences go through Authority Clash. A Lie against an Authority holder is a coin toss at best.
- **Triple Theft** [C]: Ability Theft takes the target's **last three** powers. Stealing from a marionette or avatar takes from the main body.
- **Hear Prayers** [C]: hear prayers spoken nearby, to any god.

### Seq 2: Trojan Horse of Destiny [Angel] — *wear them until they fit*
- **Fate Theft** [C/A]: take a target's **identity**. You show their name, and with the client work in §4 their skin. Their tamed animals and their allies' auto-targeting treat you as them.
  - The victim becomes **Fateless**: a Name Lack plus a falling Fate in the Fate Ledger.
  - Claims, spawn protection and real permissions **never** transfer. You fool beings, not the server.
- **Laundering** [O, see §2.4]: cut the Claim on one stolen thing so it stays yours. A limited number at a time.
- **Loophole** [C]: every power has a crack. Once in a long while, break out of anything holding you: a teleport lock, a seal, a Zone's hold, a `CONTROLLED` trait, a destined death mark.
  - **Death's loophole** *(Sean)*: set it on yourself or one ally. The first killing blow finds a crack instead, and you stand back up whole. It's used up once it fires.
  - **Small cracks** *(Sean, passive)*: fire doesn't take hold of you, water doesn't drown you, falls don't count. Not the void, and never breaking blocks the world says are unbreakable.
- **Fate Sense** [C] *(Sean)*: you feel ripples in your fate. You're warned when a prophecy, a calamity or a targeted rite is aimed at you, when one of your avatars is hurt (and where), and when a strong non-ally Beyonder comes near. What you learn about *them* stops at whatever their concealment and anti-divination allow.
- **Steal Characteristic** [C]: canon's expel route in Dual+. From a downed or helpless target, pull out a lower characteristic, cheapest from a neighbour pathway (Fool, Door).
- **Steal Threads** [C]: cut and take a mystical link: a Fool's marionette thread, a Door Atlas Link, a borrowed Hunter bond. You hold the other end.
- **Fate Siphon** [C]: swap a stretch of fate (Ledger values) between two targets for a while.
- Avatars gain Angel traits and may carry characteristics back to you.

### Seq 1: Worm of Time [Angel] — *the bell rings when I say*
- **Steal Time** [C]: one cast, four modes:
  - **Lifespan**: the target ages (`Age.addAge`), you gain the life. Canon limit: it only takes years; it never makes someone grow up.
  - **Duration**: burn down the time left on their active casts and buffs.
  - **Wait**: their cooldowns grow by what you take; yours shrink.
  - **Hour**: steal the time of day over a place. Midnight at noon, inside a Zone.
- **Every limit is a bug** [C] *(Sean's "abilities loophole", moved here)*: canon Worms of Time treat any time limit as an exploitable flaw. Once in a long while, wipe every one of your cooldowns at once.
- **The Stone Clock** [C]: a great stone clock phantom whose hands are Worms of Time stands over the field (a Zone). Inside, time slows for non-allies. At the cost of a lot of spirituality it **stops** for a breath.
- **Fog of History** [C]: a curtain that shows what happened here a short while ago, as ghost outlines. It's information, not authority. Fool's history is the authority.
- **Steal Anchor** [C]: during someone's advancement or ritual, steal their Anchor (Faith overhaul) and the rite falters.
- **You die when the last of you does** [C]: avatars go up to Seq 2, and one can take over if the main body dies.

### Seq 0: Error [True God] — *the world has a bug, and it is me*
- **Errata** [C idea · O mechanic]: authority over bugs. Write an **Erratum**, a single wrong rule, onto a target or a place. Each needs canon's precondition:
  - **Similarity**: hitting a stand-in (an avatar, a statue in their likeness, their marionette) counts as hitting the original.
  - **Connection**: parasitize a historical projection or a stolen thread, and you parasitize the real person.
  - **Admitted lie**: a lie the target agreed to becomes true for a while. *(How the target "agrees" is an owner question.)*
  - **Contradiction**: a rule that disagrees with itself (a Zone overlapping its own counter, a seal on a door that is open) breaks in your favour.
- **Step Out** [C]: dodge by leaving reality through a loophole, or swap with your shadow or an avatar.
- **Steal Authority** [C]: through Authority Clash, take a Seq 2–1 holder's Dominion for a while.
- **Dream Road** [C]: travel through other creatures' dreams. Appear beside anyone who prays to you.
- **One Avatar holds the Uniqueness** [C]: only one body can wield the Uniqueness's authority at a time. You choose which, and the rest go quiet.

---

## 6. Acting

Canon records almost no acting for Error (Seq 9 steals "as a calling, not from need"; Seq 8 enjoys fraud). Sequences 7–0 are Adaptation. ★ pays more against stronger targets. Across the whole pathway: **unnoticed** pays more, **noticed** pays less.

Sean's acting is folded in below: **value** matters (rare loot and high-value items pay, common ones barely count), and **repetition** wears thin (stealing the same power, dream or action again and again is Reversed).

**Seq 9 Marauder**
- **Principle** [C]: you steal because it is what you are.
- **Upright**: an unnoticed theft · a theft from someone who would care★ · a rare item or rare loot · keeping what you took.
- **Reversed**: buying what you could have taken · stealing out of plain need (hunger, a missing tool).
- **Overflow**: kleptomania. Your hands pick up small things on their own (canon Broken Finger flavour).
- **Taboo**: stealing back from your own avatars or allies' stashes for gain.
- **Remnant**: your cursor drifts to other people's items.

**Seq 8 Swindler**
- **Principle** [C]: the fraud is the fun.
- **Upright**: a Counterfeit trade that holds · a Misdirection that makes the target strike their own ally★ · a lie that's never found out.
- **Reversed**: a Counterfeit caught · telling a mark the truth.

**Seq 7 Cryptologist**
- **Principle** [A]: truth is built from evidence, never handed down.
- **Upright**: decrypt a trace to a real answer · decrypt an artifact's hidden rule · decrypt a concealed Beyonder★.
- **Reversed**: asking divination for what evidence could tell you.

**Seq 6 Prometheus**
- **Principle** [A]: fire is for whoever dares take it.
- **Upright**: steal a power and use it on its owner★ · Steal Fire from a burning foe.
- **Reversed**: a stolen power that runs out unused.

**Seq 5 Dream Stealer**
- **Principle** [A]: the most valuable thing a person has is what they meant to do.
- **Upright**: usurp a cast and spend it well · play a part in someone's dream.
- **Taboo**: stealing an ally's ideal (their will to act).

**Seq 4 Parasite**
- **Principle** [A]: a parasite lives quietly inside another life.
- **Upright**: time spent hosted and unnoticed · leaving a host having taken something★.
- **Overflow**: too long in animals wears the Self.

**Seq 3 Mentor of Deceit**
- **Principle** [A]: rules can be lied to like anyone else.
- **Upright**: a Lie that lands against a stronger rule★ · a misfire your aura caused in a fight.
- **Reversed**: being deceived yourself.

**Seq 2 Trojan Horse of Destiny**
- **Principle** [A]: wear a life until it fits.
- **Upright**: time inside a stolen identity that the victim's allies never question★.

**Seq 1 Worm of Time**
- **Principle** [A]: time is the last thing anyone thinks to guard.
- **Upright**: burn out a stronger foe's power by stealing its time★.

**Seq 0 Error**
- **Principle** [A]: be the mistake the world can't correct. Per the Acting overhaul, Seq 0 never fully digests.

**Pre-acting**: Seq 9 players who steal before drinking get the usual small head start. **Role bleed**: at high Immersion, an Error player's avatars begin acting on their own small whims. Mostly harmless, sometimes not.

---

## 7. Rituals and potions

Canon gives a ritual for every Sequence from 5. The adaptations keep the shape of the deed and make it something you do in Minecraft.

| Into | Canon | LOTMCraft version | State |
|---|---|---|---|
| 5 Dream Stealer | Be a key figure in the dreams of many sleepers as you drink. | At night, stand unseen beside sleeping villagers (or players) one by one, quickly *(Sean: many sleepers within a minute)*. Each one dreams of you. Drink while enough sleepers near you still dream of you. | [A] |
| 4 Parasite | Persuade nine people to willingly give you everything they have. | *(Sean)* Nine people each **give you their blood**, almost all of it, at a ritual table. It nearly kills them and they must choose to. Players only, or villagers at Hero-level reputation. No Counterfeits. It must be real. | [A] |
| 3 Mentor of Deceit | Without violence, exploit loopholes until a region's order collapses. | Pick a village. With Lies and Misdirection, and without hurting anyone, swap its beds, jobs and bells until the village's order fails (villagers panic, the golem walks off). | [A] |
| 2 Trojan Horse of Destiny | Take over a person's identity by mundane means and keep their circle's trust until that identity dies naturally. | Take a villager's place by disguise alone: their name, their bed, their job, their bell. Live it for a long stretch without the village or its golem noticing. | [A] |
| 1 Worm of Time | Throw a city into temporal disorder for days. | Plant Worms of Time around a large settlement. For several days its clocks, crops, furnaces and schedules run wrong. | [A] |
| 0 Error | Replace someone during their own apotheosis. | Be there when another Beyonder performs their Seq 0 rite, and steal it. If no one on the server is ascending, see Owner question 6. | [C → A] |

**Potion flavour** [C]: canon gives every formula. The main ingredients become drops or worldgen finds. Highlights: Seq 9 needs nail fragments from nine people (from Light Fingers on nine different players). Seq 6 needs freshly stolen wine and a tinder. Seq 4's characteristic is a diamond with worms inside. Seq 2 needs "false history believed true, on paper" (a written book someone else signed as true). Seq 1 needs an ancient clock and a used almanac. Seq 0 needs the Error Uniqueness and three Worm of Time characteristics.

**Failed Seq 4** [C]: a failure that neither kills nor causes loss of control leaves you **parasitized by your own potion**. You get a permanent worm-host debuff until purified.

**Apotheosis**: Error needs its own `ApotheosisRite` (it has none, unlike Sun and Death). It is the Seq 0 ritual above.

---

## 8. Mythical Creature Form and Corruption

**Worm of Time** [C]:
- **Seq 4 (incomplete)**: clear worms with eight rings and time-swirl patterns. Your body is partly worms (Worm Body).
- **Seq 2 (complete)**: twelve rings. In form you are a **swarm**: damage spreads across worms, you pass through one-block gaps, and touching a target takes from them passively.
- **Seq 0**: the worms twist into a phantom twelve-part clock with Roman numerals, and its hands rewrite time.

**Corruption tiers** [A]:
1. **Kleptomania**: you take small things without deciding to.
2. **Scattering**: you lose track of which body is you; avatars act on their own.
3. **The Toy Box**: other people become things to take apart and see what's inside (canon: Amon's playfulness).

---

## 9. The Error in the world

This is the part the novel can't give us. Error should leave marks on the Minecraft world that other players find.

### 9.1 Errata sites [O]
Rare worldgen places where one rule is already wrong: scars from an old war between Error angels.
- A meadow where it's always the same hour, whatever the sky says.
- A well where what you drop comes out as a different item.
- A staircase that comes back to its own first step.
- A shrine whose lamp has burned for centuries with no fuel.

Anyone can find them. A Cryptologist reads them as Seams and can harvest an **Erratum Fragment**, a ritual and potion reagent. They give Error players a reason to explore and give everyone else a strange place to point at.

### 9.2 The Monocle in the Chaos Sea [C idea · O placement]
Canon: the Ancient Sun God found the Error Uniqueness in the **Chaos Sea**. LOTMCraft now has a Chaos Sea dimension ([[Chaos Sea Rework]]). The **crystal monocle** should be there: lost in the ruined rotunda under the Maelstrom's eye, or drifting in a Wound. Only one exists per world. Whoever carries it is the pathway's Uniqueness holder.

### 9.3 Stray worms [O]
Now and then, a wild mob carries a stray Worm of Time left by a long-dead angel. It behaves oddly: it watches players, steals a dropped item and runs, and catches the light with a monocle glint. Killing it drops a worm fragment. Error Beyonders recognise it at once; everyone else just has a weird fox.

### 9.4 The Hermits of Fate [C]
A faction for the Faction overhaul. Members carry a **badge** that, when charged with spirituality, shows the time and place of the next meeting (canon). Players run it; the badge is the item. Thieves and frauds who happen to target time and fate.

### 9.5 Amon's edit [O from a 🔥 Discord suggestion]
Canon: Amon altered the pathway so later Beyonders benefit him, and is rumoured to have deleted the warning about animal hosts. In LOTMCraft, **the first player to hold Seq 1 of Error may rewrite one line** of the guidance lower Error Beyonders see (an acting hint, a tooltip warning). Their lie lives in the pathway until someone higher edits it back. It's a small, permanent mark on the server's history.

### 9.6 Contraband [C items · O economy]
From Seq 4, killed worms make **Worm bullets and charms** (canon: Deceit, Deprivation, Parasite, Aging), at a real cost to the Spirit Body. They can be traded. Error becomes the supplier of a server's underworld without lending out its own powers.

---

## 10. Sealed Artifacts

| Artifact | Canon grade / Seq | Ability | Activation | Side effect |
|---|---|---|---|---|
| **Tinder** [kept] | Grade 2 · Seq 6 | Steal one power nearby | Gloved hand toward a target | Your belongings go missing; each use seals one of your own powers |
| **Broken Finger** | Grade 3 | Perfect pickpocketing | Held | Kleptomania: you take things, manhole covers included |
| **Blood Vessel Thief** | Grade 2 | Steal one power for a short while | Touch | Ages whoever holds it |
| **Specter Portrait Frame** | Amon-made | Seals the spirit body of anyone it lights into a portrait | Light falls on the target | A careless holder can be sealed too |
| **The Crystal Monocle** | Uniqueness | Seams for anyone; Error authority for an Error holder | Worn | Every so often it takes something small from the wearer, and it goes missing for good |
| **Hermits' Badge** | Mystical Item | Shows the next meeting's time and place | Spirituality | Marks you as a Hermit to anyone who decrypts it |

---

## 11. Interactions and counterplay

| Against | Interaction |
|---|---|
| **Fool** | Spirit Body Threads reveal parasite infestations. Marionettes can't be fully stolen (theft hits the Fool). The Fool's Gambit is canon: let the parasite in, then take it over through Sefirah Castle. Error's Seq 2 steals the threads back. |
| **Door** | Sealing traps a worm or a host. Space Theft is blocked by teleport locks [kept]. Error's Seq 2 links similar doors. |
| **Sun / Purification** | Expels parasites, strips stolen powers, can lift a Lack. The natural enemy. |
| **Seer, Spectator (Spirit Vision)** | Layer 3 shows the ringed-worm ball in a host. Divination names a Lack's thief. Error Deceit can show a **false Core**, which only a Gaze two bands higher sees through. |
| **Monster** | Fate Ledger entries are what Seq 2 steals and Fate Siphon swaps. Misfortune makes Error's thefts misfire. |
| **Reader** | Worm Bane exists to kill Worms of Time. Reader keeps the copy, Error keeps the original; no overlap. |
| **Paragon** | Lent abilities can't be stolen, but the item can. A living artifact may refuse its thief. Paragon Seq 0 Analysis strongly counters deceit. |
| **Sleepless / Visionary** | Dreams are shared ground: Dream Theft and Dream Road walk in, dream guardians push out. |
| **Twilight Giant** | Hidden neighbour through time. Their characteristics are compatible. |
| **Error's own weaknesses** | Close range (every hit can reclaim) · being named (divination, decryption) · purification · a higher Error · animal hosts eating the Self · Lies need preconditions · avatars can rebel if not capped. |

---

## 12. Visual effects

**Palette**: glass-clear, pale amber (time), the grey-white of a clock face, and **one black hand**. Signature: a **monocle glint**, a single bright flick of light at the eye, on every theft and every Error body (including hosts under Spirit Vision).

| New | Type | Look |
|---|---|---|
| Theft | event | A monocle glint at the thief's eye, a thin amber thread snapping from victim to thief. Unnoticed thefts show only to the thief. |
| Lack sigil | state (victim HUD, caster-only) | A small hollow outline of what's missing. |
| Reclaim | event | The thread snaps back with a clock tick. |
| Counterfeit | state (client tooltip) | None to the fooled; a faint seam line to Cryptologists. |
| Seams | state (caster-only) | Faint threads from things to their owners. Restrained, never a web. |
| Living worm | entity | A small clear ringed worm. Pixel-art, eight rings. |
| Lies | event | A brief "wrong frame": the target rule's block or effect flickers with a hairline crack. |
| Stone Clock | state (Zone) | A great translucent clock face over the field; worms for hands, ticking slowly. |
| Steal Time | event | Grey dust drifts off the target toward you; a single bell toll. |
| Worm swarm form | state | Clear worms in loose formation; one black-hand silhouette in the middle. |

---

## 13. Build order

1. Fix §1 bugs (Avatar in `getItems`, Avatar modes, evasion check, json headers, attributes).
2. **Lack and Claim** as core infrastructure; convert the existing seal and mind traits onto it.
3. Acting for 9–0 and rituals for 5–0; the `ApotheosisRite`.
4. Seq 9–7 reworks (Light Fingers, Counterfeit, Decryption from evidence, Seams).
5. Seq 6–5 additions (choice rule, Plant, Steal Fire, Usurpation, Steal Motion).
6. Seq 4–3 (Living Worms, Worm Body, Lies).
7. Seq 2 (Fate Theft, Laundering, Loophole, characteristic and thread theft).
8. Seq 1 (Steal Time, Stone Clock, Steal Anchor).
9. Seq 0 (Errata).

**Later**: Errata worldgen sites · the Monocle in the Chaos Sea · stray worms · Hermits of Fate faction · Amon's edit · Contraband · the borrowed-skin client work.

---

## 13a. Merged from Sean's Error doc

Sean's Google Doc ("Error doc - sean") is a numbers-first pass on Sequences 9–4 plus an earlier draft of 4–2. Most of it fits this doc's spine and is now folded into §5–§7, marked *(Sean)*. The rest:

| Idea | Verdict | Why |
|---|---|---|
| Per-Sequence stat curve, spirituality, max health | **Adopt** as tuning | Fixes the Apprentice-copy attributes (§1 bug 6). Numbers live in the implementation, as formulas of the Sequence. |
| Inventory-open theft, notify on fail | **Adopt** | Readable and fair; "notify on fail" *is* §2.3's Noticed. |
| Superior Observation (direction cone, then exact) | **Adopt** | Closer to canon than a value overlay. |
| Understanding per Decryption → theft odds | **Adopt** | Better than an on/off "decrypted" flag. It's canon's "knowledge of the pathway" as a gradient. |
| Location / Dream Decryption | **Adopt** | Evidence-based, so it stays Cryptologist and not divination. |
| Theft inventory with tabs | **Adopt** as the Pocket | It's the Lack and Claim system's UI. |
| Attack Theft takes the side effects, guards allies | **Adopt** | Canon-flavoured and gives the thief a support role. |
| False believer in factions; stolen prayers | **Adopt** | Strong world-building. Needs the Faction overhaul. |
| Stored stolen thoughts used on others | **Adopt** at Seq 4 | Keeps canon's "must perform it" at Seq 5. |
| Chat visible only to the host | **Adopt** | Cheap, eerie, very Pallez. |
| Blood ritual for Seq 4 | **Adopt** | A concrete "give everything". |
| Warrior's dash at Seq 8 | **Adapt** to Slip | An ability may not reference another pathway's. |
| Loophole: no burn/drown/fall | **Adapt** | Kept as small cracks, minus the void. |
| Loophole: break unbreakable blocks | **Cut** | Breaks bedrock, protection and claims (`BlockOps`). |
| Death loophole: kill anything at low health | **Cut** | A generic execute. Error takes; it doesn't finish. The self-save half stays. |
| Abilities loophole (reset all cooldowns) | **Move** to Seq 1 | Canon puts "every time limit is a bug" on the Worm of Time. |
| Fate sense naming pathway and coordinates | **Adapt** | Must stop at concealment and anti-divination, or it beats every Seer for free. |
| Sean's Seq 3 and up | Thin/tbd | Covered by §5 here. |

## 14. Owner questions

1. **Lack on the HUD** (§2.1): is a victim-side sigil acceptable UI, or should a Lack only show on Spirit Vision?
2. **Reclaim on hit** (§2.2): does fragility up close fit the pathway, or does it make Error too easy to shut down in PvP?
3. **Borrowed skin** (§4, §5 Seq 2): is the client work worth it, or is a name alone enough?
4. **Laundering** (§2.4): should *anything* be permanently stealable in multiplayer? Characteristics especially (the Discord worry about same-Sequence characteristic theft).
5. **Admitted lie** (§5 Seq 0): how does a player "admit" a lie? A chat "yes"? Accepting a trade? Taking an offered item?
6. **Seq 0 ritual** (§7): needs another player's apotheosis. What's the fallback on a server where nobody else ascends?
7. **The Monocle** (§9.2): does it live in the Chaos Sea dimension, and is it one per world?
8. **Amon's edit** (§9.5): fun, or a moderation headache?
9. **Error's nature** (Authority doc): Error has no governed nature today. Does Seq 1 take **TIME** as its Dominion nature, or does Error stay function-only (THEFT, DISTORTION)?

---

## 15. Risks

- **Theft feels bad to receive.** Every Lack must end on its own, be visible, and be reclaimable. The victim always has something to *do*.
- **Identity theft and protection.** Fate Theft must never pass claims, permissions or chat-trust tools. It fools beings, not the server.
- **Lies are open-ended.** Keep a short fixed list; never "pick any rule".
- **Avatars and hosts multiply entities.** Cap them, and keep their thinking on existing AI, not new per-tick scans.
- **Overlap with Fool at the top.** Error's time is the clock, Fool's is the order of events. Hold that line in every Seq 1–0 review.

## Related
[[Error Pathway]] · [[Acting Overhaul - The Role and the Self]] · [[Authority Dominion and Aspect Stripping]] · [[Aspects v2 Proposal]] · [[Dual+ Beyonders Design]] · [[Monster Pathway Rework - Fate Ledger]] · [[Spirit Vision Overhaul - The Layers of the Soul]] · [[Faith Overhaul - Prayers and Anchors]] · [[Apprentice Pathway Overhaul - The Traveler's Atlas]] · [[Chaos Sea Rework]] · [[Discord Suggestions]]
