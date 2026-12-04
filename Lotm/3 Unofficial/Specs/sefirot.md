---
title: The Sefirot in LOTMCraft
status: idea
date: 2026-11-04
tags: [lotmcraft/spec, lotmcraft/world, lotmcraft/sefirot]
---
# The Sefirot in LOTMCraft

Design doc, 2026-11-04. Status: proposal. Nothing below is implemented unless it says so.

Labels: **[C]** canon (from the vault: `1 Official Canon/Terminology/Sefirot.md` and the Sefirah notes),
**[A]** adaptation of a canon idea, **[O]** original LOTMCraft content.

Canon sources: [[Sefirot]], [[Chaos Sea]], [[River of Eternal Darkness]], [[Sefirah Castle]], [[City of Calamity]], [[Malevolent Dragon]], [[Key of Light (Sefirah)]]. Repo copy: `docs/design/sefirot.md`.

## 1. The stance

The novel gives us the *rules* of the Sefirot, not a story to replay. On our servers nobody is Klein, Adam or the
Evernight Goddess: the nine Sefirot are sitting in the world, waiting for players.

Rules we keep (these make it LOTM):

- A Sefirah is a bundle of symbols one level above a Uniqueness: the source every ability in its group is derived
  from. [C]
- **Unique**: only one being can hold it at a time. [C]
- **Indestructible and self-completing**: it can be wounded or torn but never destroyed, and torn halves regrow. [C]
- **Reverse corruption**: knowing about it links you to it, and the link corrupts. [C]
- **Borrowing always costs corruption**; the only question is how much. [C]
- **Convergence**: people tied to Sefirot are drawn to each other. [C]
- **Dormant Sefirot wake on their own**: one with no holder slowly grows a will. [C]
- **Oaths sworn on a Sefirah bind**, even gods. [C]
- **Holding one grows with you** [C]: Klein held the Sefirah Castle from Sequence 9. At first it barely did more
  than hide him. By Sequence 1 he was close to a True God inside it.

Two rules of our own:

- **All nine are equal.** Each has a realm you can go to, a Heart, its own way in and its own law, and all nine are
  built to the same depth. Canon's "seven were sealed" is the reason every Seat sits behind a Gate that has to be
  found. It is not a reason to build only two. [O]
- **Each Sefirah owns its concept.** The River owns death, the Chaos Sea owns possibility, the Key of Light owns
  luck. Whatever touches a concept, wherever it happens, the Sefirah that owns it reacts. [O]

## 2. Where we are

- The Chaos Sea exists in code as a sealed cavern under a far mountain peak, reached through a research facility.
  It copies the novel's Chernobyl scene and has nothing to do once you have seen it. §8 replaces it.
- The other eight do not exist as Sefirot. The Death pathway already has an Underworld, a River of the Dead
  backlash, graves and reincarnation; §9 builds on those rather than next to them.

Fully designed here: the Chaos Sea (§8), the River (§9), the Sefirah Castle (§10) and the City of Calamity (§11).
The other five are seeded in §12.

**Build first: the Chaos Sea and the River of Eternal Darkness, together.** They are the most different pair
(possibility and death; a sea under everything and a river through time). If one framework fits both, it fits all
nine.

## 3. Nine dimensions?

Yes. Each Seat is its own dimension, but there is **one framework, with nine configurations**.

- **Why a dimension each:** the dimension type sets the sky, fog, light, ceiling and time, and those are most of
  what makes a place feel otherworldly. A shared, partitioned dimension would make all nine feel alike.
  Dimension files are cheap; the mod already ships five (`data/lotm/dimension/`).
- **One `SefirahSeat` framework**, written once, does what the nine share:
  - entering and leaving;
  - corruption inside;
  - protection;
  - Spirit World and shadow-world separation;
  - the Will and the holder;
  - holder powers (§6);
  - cleanup on death and logout.
- **What each Seat adds:** a chunk generator, a Heart, a Gate and a Law.
- **Size:** each Seat is as big as its concept needs. The Chaos Sea lies under the whole world. The River is
  endless in one direction. The other seven are finite realms.

## 4. What every Sefirah has

| Part | What it is |
|---|---|
| **Seat** | Its realm: a dimension on the shared framework. |
| **Heart** | The one fixed main location inside the Seat. Claiming, accommodation and the holder's throne all happen here. |
| **Gate** | Its one way in from the world, which players must find or earn. |
| **Law** | One rule inside that breaks a normal Minecraft rule and expresses the concept. |
| **Seeps** | Places in the ordinary world where it leaks through; players meet it here first. |
| **Will** | Its slowly waking intent (Dormant, Stirring, Awake), with its own Awake event. |
| **Holder** | At most one player, whose power grows with **Control** (§6). |
| **Price** | Corruption from its group's pathways. |

### 4.1 The Heart [O]

Every Seat has a Heart: a fixed, known place that everything important orbits.

- It is where the Seat's **Rite of Claiming** and **Rite of Accommodation** happen (§6).
- It is the holder's throne. Inside their Seat, the holder is strongest at the Heart.
- It is where the holder has to return to keep their grip (§6.4).
- Because it is fixed, everyone knows where to go to take a Sefirah from its holder. Every Heart becomes the
  site of server-defining fights.

### 4.2 Seeps [A/O]

Canon: sealed Sefirot leak through as distributaries and reflections. A Seep is a small structure or block cluster,
placed by worldgen or spawned by an event.

- Being near a Seep raises Attunement (§5).
- You can borrow a Boon at one.
- Seeps lead toward the Gate.
- Seeps are where the Will acts.

Seeps tick slowly through a block entity or a `Zone`. Nothing scans.

### 4.3 Will [C → O]

Canon: holderless Sefirot slowly reactivate and grow a consciousness (the Golden Buddha, the Celestial Thearch,
the Malevolent Dragon).

- **Dormant**: Seeps are rare and quiet.
- **Stirring**: Seeps multiply and offer bargains unasked; Attuned players dream and hear whispers.
- **Awake**: the signature event runs (one at a time), and the Sefirah courts a holder.

The Will is raised by time, by borrowing, and by deaths among its group. It is lowered by having a holder, by
sealing rituals at Seeps, and by purification. A holder with enough Control turns the Will from a threat into
a tool (§6).

### 4.4 Price [C]

Corruption from the group's pathways goes through `Afflictions.addCorruption`, reduced by `MentalStrength` as usual.
Non-Beyonders pay in sanity.

## 5. How a player relates to a Sefirah

One ladder, the same for all nine. Numbers belong in settings.

1. **Unknowing.**
2. **Touched** [C → O]: a per-player **Attunement** to each Sefirah, raised by Seeps, by being in the Seat, by
   handling its things, by reading about it and by borrowing.
   - It unlocks the next rungs and eases claiming.
   - It also lets the Sefirah reach you (dreams, whispers, bargains).
   - Others of its group can divine you through it, following the usual Sequence and Concealment rules.
   - It leaks corruption while the Will is Awake.
   - It is shed by time, by purification, or with Styx water (§9).
3. **Borrower** [C/A]: borrow a themed **Boon** at a Seep, paid in corruption.
   - Any pathway may borrow.
   - The group's own pathways pay less and get more.
   - Boons are traits.
4. **Steward** [C → A]: a Sequence 2 or 1 of the group with high Attunement binds a Seep as their shrine.
   - They borrow cheaply there, and can let others borrow.
   - They feel whoever uses it.
   - They steer Will events toward other people's Seeps.
   - Once the Sefirah has a holder, Stewards bind Seeps only with the holder's consent (§6.2).
5. **Holder**: the one player who has claimed the Heart (§6).

**Oaths** [C → A]: anyone can swear on a Sefirah at its Seep, through the existing contract system
(`util/Contract`), with the Sefirah as notary. Breaking the oath is punished at the strength of the Will, or by the
holder if there is one.

## 6. Holding a Sefirah

The biggest reward in the mod after Sequence 0 itself, and the biggest target.

### 6.1 Claiming [C → A]

Canon: Klein did not need to be a god to hold the Castle, but how much he could *do* with it grew with every
Sequence. We keep that:

- **Who can claim**: any Beyonder of the Sefirah's group, at any Sequence.
- **How**: reach the Heart and complete the **Rite of Claiming** there. This is a trial in the `ApotheosisRite`
  shape (a clock, the Sefirah pushing back, a real chance to lose control), and it is harder the lower your
  Sequence.
- **Taking it from a holder**: a claimant who completes the rite at the Heart while a holder exists *contests* it.
  - The holder feels the contest begin, wherever they are.
  - If the holder does not come and stop it, the claimant takes the Sefirah.
  - A holder with high Control makes the rite much longer.
- **Accommodation**: a Sequence 0 holder can complete the **Rite of Accommodation** at the Heart. They become the
  Sefirah's Great Old One. This is the canon end state, and the only one that cannot be contested, only torn.

### 6.2 Control: what the holder can do

Control grows with the holder's **Sequence**, and inside a Sequence band, with **time held** and **Attunement**.
Each tier keeps everything below it. The general powers below apply to all nine; each Sefirah's own versions of them
are in §8.9, §9.9, §10.9 and §11.9.

| Tier | Sequence | General holder powers |
|---|---|---|
| **Foothold** | 9–7 | **Sanctuary**: the Seat's corruption and its Law spare you. **The Vault**: a store at the Heart where items slowly take on the Sefirah's aura, and with time ordinary items can become Sealed Artifacts [C]. **Shroud**: divination aimed at you passes through the Sefirah and comes back blurred [C: the gray fog hid Klein]. **Watch**: you feel anyone who enters your Seat. |
| **Hold** | 6–5 | **Return**: enter the Seat with a short ritual from anywhere, and leave to where you entered. **Listen**: prayers made at your Sefirah's Seeps reach you, and you can answer them [C: the Castle stored prayers]. **Mark** (the canon crimson stars): give a token to someone; whenever they pray with it, you hear them and can pull them into the Seat for a meeting. **Seep rights**: Stewards need your consent, and you can revoke a binding. **Boons from afar**: grant your Sefirah's Boon to a Marked person anywhere. |
| **Dominion** | 4–3 | **Enter by thought**: no ritual, just a key. **Projection**: carry the Seat's Law into the world as a temporary `Zone` around you. **Servants** [C: Klein's paper angels]: make the Sefirah's own servants and send them into the world. **Exchange** [C: sacrifice and item exchange through ritual]: Marked people can send you items and receive items from you through a ritual. **Inside the Seat you fight a Sequence above your own.** |
| **Throne** | 2–1 | **Barrier** [C: the barrier even a True God could not break]: at the Heart, nothing below Sequence 0 can harm you. **Reshape**: build and reshape your Seat freely; it becomes your divine kingdom. **Borrow** [C]: use abilities of every pathway in the group below your own Sequence, anywhere. **Open the Gate**: open a temporary Gate anywhere in the world. **Call the Will**: start the Sefirah's Awake event on purpose, aimed where you choose. |
| **Great Old One** | 0, accommodated | **The Sefirah is you**: its Will is your will, and the Awake event becomes an authority you use. **All authority**: every group pathway's abilities up to Sequence 0 [C]. **Oath-keeper**: oaths sworn on the Sefirah are sworn to you, and you enforce them. **Cannot be contested**; it can only be torn (§6.4). |

### 6.3 Why everyone wants it, and why it is dangerous

- **A low holder is weak and visible.** A Sequence 8 holder has a hiding place, a vault and an early warning, but
  little real power, and everyone who learns of it will come for the Heart. This is canon's Klein at Sequence 9,
  and it is a great position to play from.
- **A high holder changes the server.** At Throne tier, a holder runs Seeps, Stewards, prayers, a council of Marked
  people, a vault of growing artifacts, and the Will itself. Other players organise around them, for or against.

### 6.4 The price of holding

- **The Heart calls.** If the holder stays away from the Heart too long, Control slips one step at a time. It
  comes back when they return. The holder has to keep coming home.
- **Reverse corruption.** A holder below Great Old One slowly takes corruption from the Sefirah, more at higher
  tiers. Time spent at the Heart lowers it.
- **Convergence.** Holders feel a bearing toward each other, and Will events prefer the regions around them.
  Holders cannot hide from one another for long.
- **Tearing** [C]: a holder killed by a Sequence 0 of the group, or by an outer-deity Reclamation (§13), is torn.
  - The killer, or the event, takes half the Sefirah, and both halves regrow.
  - The server then has two half-holders, each at reduced Control, until one claims the other's half at the Heart.

## 7. The nine at a glance

Mod pathway names are in brackets.

| Sefirah | Group | Seat | Heart | Gate | Law | Seeps | Boon | Awake event |
|---|---|---|---|---|---|---|---|---|
| **Chaos Sea** | Visionary, Sun, Tyrant, White Tower, Hanged Man (Spectator, Bard, Sailor, Reader, Secrets Supplicant) | An endless oil sea under the bedrock, under the whole world | **The Maelstrom** at the Sea's (0, 0) | **The Wound** in the bedrock | **Real and illusory** | Crude in the deepslate | *Possibility* | **The Sea Rises** |
| **River of Eternal Darkness** | Darkness, Death, Twilight Giant (Sleepless, Corpse Collector, Warrior) | A straight dark river that is the server's history of death | **The Source**, upstream of the first death | **The Styx**: every distributary drains into it, and it carries you to the River | **Forward only** | Distributaries | *Repose* | **The Dead Walk Back** |
| **Sefirah Castle** | Fool, Error, Door (Seer, Marauder, Apprentice) | A palace above the grey fog, over the Spirit World | **The Door of Light** [C] | **Pulled up** by someone inside, or the **Ritual of Ascent** | **Anonymity** | Fog banks and fog-touched objects in the Spirit World | *Shrouding* | **The Door Opens** |
| **City of Calamity** | Demoness, Red Priest (Assassin, Hunter) | A great city of two eras at once, always heading for its next disaster | **The Lock Tower**, with the Dragon chained in the well beneath | **A Reflection** where great destruction happened | **The cycle**: the city breaks and rebuilds on a timer | Reflections and scorched ground | *Ruin* | **Calamity Comes** |
| **Knowledge Moor** | Hermit, Paragon (Mystery Pryer, Savant) | An endless fog marsh with sunken libraries | **The Drowned Lectern** | **The right book** in a rotting stronghold library | **Knowing costs** | Mire libraries | *Revelation* | **The Moor Spreads** |
| **Key of Light** | Wheel of Fortune (Monster) | A kingdom of light above the clouds [C] | **The Golden Seat** where the Great Buddha sits [C] | **The Lotus Door**, appearing at random | **Fortune decides** | The Door itself | *Fortune* | **The Wheel Turns** |
| **Brood Hive** | Mother, Moon (Planter, Apothecary) | A living hive of flesh and bloom | **The Mother Cell** | **The heart-flower** in a hive garden | **Everything is reborn** | Hive gardens | *Fecundity* | **Spawning** |
| **Tenebrous World** | Abyss, Chained (Criminal, Prisoner) | A shadowed mirror of the world, loud with desire | **The Hollow Throne** | **A shadow pit** in the Nether or the deep dark | **Desire binds** | Shadow pits | *Indulgence* | **Desire Floods** |
| **Nation of Disorder** | Black Emperor, Justiciar (Lawyer, Arbiter) | Tiers of sky courts (canon's Thirty-Three Heavens) [C] | **The Highest Court** at the top tier | **Lawless ground** in a collapsed faction claim | **The Decree**: one law each day | Lawless ground | *Loophole* / *Edict* | **Anarchy** |

## 8. The Chaos Sea (build first)

### 8.1 The idea

| Canon says [C] | Minecraft already has | So in LOTMCraft |
|---|---|---|
| It lies deep underground, almost filling the world's core. | Bedrock, and "what is under it?" | **The Chaos Sea is under the bedrock, beneath the whole world.** [A] |
| Those who could not wipe out its pollution sealed it and guarded it. | Unbreakable bedrock. | **Bedrock is the seal over the Sea.** [O] |
| Oil is the Sea corroding the underground. | Deepslate above bedrock. | **Crude** seeps up through the deepslate. [A] |
| The only Sefirah mixing real and illusory, with a real-world entrance. | Dimensions; blocks that drop nothing. | One real **Wound**; inside, most things are illusory. [A] |
| A sea of every colour and possibility. | Oceans and the void. | A shifting sea with islands that are what the world above could have been. [A] |
| The first Blasphemy Slate was born there, unfinished. | Mobs and items. | The Sea births **Unfinished** things. [A] |

### 8.2 The Seat

The Seat is the dimension `lotm:chaos_sea`, laid out **1:1** under the Overworld: wherever you stand, the Sea is
under your feet. From top to bottom:

1. **The Underside**: inverted bedrock and deepslate, with crude dripping off it.
2. **The Surface**: a shoreless oil sea of slowly shifting colour.
3. **The Possibilities**: drifting islands of illusory land, each shaped from the Overworld terrain directly above
   it and then twisted into another biome or height, or turned upside down. The generator reads the Overworld's base
   height; it never copies real chunks.
4. **The Deep**: you swim down through oil, and corruption rises fast.
5. **The Cradle**: the sea floor, where the Sea makes things and never finishes them.

### 8.3 Heart: the Maelstrom at (0, 0)

At the Sea's (0, 0), under the world's origin, a vast whirlpool turns down through the Deep to the Cradle.

- The Rite of Claiming is performed riding the Maelstrom down. Its pull is the trial.
- The **Throne** is at the bottom of the Maelstrom, in the Cradle: an island of real stone in the middle of
  everything unfinished.
- Hanged Man's apotheosis happens here, at the deepest point of the Sea.
- Every player knows where the Heart is (under spawn), and almost nobody can survive the swim from the Wound to it.

### 8.4 Gate: the Wound

Canon allows one real entrance, so each world has one **Wound** [O], placed far from spawn:

- At the bottom of the deepslate is a crater of corroded bedrock around a hole into the Underside.
- The land around it looks wrong: crude-stained deepslate, dead sculk, silent caves.
- Falling in lands you in the Sea at the same (x, z).
- You find it by following crude: seeps grow denser toward the Wound, and at high Attunement the whispers come
  from its direction.

There are two costly side routes:

- **Breach rite** [O]: a God Almighty Sequence 4+ ritual at a crude seep opens a temporary hole that heals
  afterwards. The Will rises, and the ritualist takes heavy corruption.
- **The Sea catches its own** [O]: a Beyonder with very high Attunement who falls into the Overworld void lands in
  the Sea instead of dying.

The Wound and the Heart are far apart, so a journey to the Heart is an expedition across the Sea.

### 8.5 Seeps: crude [A/O]

- Crude is a bucketable fluid: long-burning furnace fuel and a ritual ingredient for the five pathways.
- Bucketing or burning it raises Attunement a little, so players who fuel their bases with it slowly become
  Touched.

### 8.6 Law: real and illusory [A]

- Most blocks in the Sea are illusory: you can stand on them, but they drop nothing.
- Loot found in the Sea is illusory. At the Wound you choose: pay corruption to make it real, or watch it
  dissolve into crude.
- Real things in the Sea: the Wound, the Heart's throne island, crude, and whatever the Cradle makes.
- Blocks players place are real, but the Sea slowly corrodes them into crude.

### 8.7 What there is to do

- **The Possibilities**: wander the what-ifs of the land above.
- **The Five Tides**: five depth bands, one for each God Almighty pathway. Enduring your own tide gives a large
  acting push and a large dose of corruption.
- **The Unfinished**, born in the Cradle:
  - **Mobs** caught halfway: a faceless creeper, a villager still forming, a golem with no core.
  - **Unfinished Formulas**: potion formulas for the five pathways with ingredients missing.
- **The Sun's apotheosis**: stand in the Wound and **burn the Sea back** [A: canon's Sun god walked out of it].
  Success lowers the Will and narrows the Wound.
- Dying in the Sea writes a Death Imprint in the River (§9).

**Getting out:**

- Climb back up through the Wound.
- If you lose control, you are spat up through the bedrock at your (x, z) and lose your illusory loot.

### 8.8 Will

- **Dormant**: crude stays small.
- **Stirring**: crude rises into ordinary caves, Attuned players dream of the Sea, and the Wound widens.
- **Awake** — **The Sea Rises**: one region's caves flood with crude, and the Unfinished climb out.

### 8.9 Holding the Chaos Sea

| Tier              | What it adds to the general powers                                                                                                                                                                                                                                                                                          |
| ----------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Foothold**      | Your loot is never illusory, and the Sea never corrodes what you place. You and your Vault are hidden under the bedrock: divination of you returns a *possible* answer, not the true one.                                                                                                                                   |
| **Hold**          | **Through the crude**: enter and leave the Sea through any crude seep in the world, not only the Wound. **What-if sight**: look at the Possibility island under any place you have stood, and see roughly what is built there above.                                                                                        |
| **Dominion**      | **Made real**: for a short time, draw an illusory island structure or copy of an item up into the world; it fades back to crude. **The Unfinished serve you**: they rise with you as your servants. **Five-pathway insight**: Unfinished Formulas you find come with one more ingredient filled in.                         |
| **Throne**        | **Reroll**: once in a while, force an outcome in front of you to be decided again (an enemy's dodge, a ritual's failure, a loss-of-control check). **Raise the Sea**: flood a chosen region's caves with crude; everything inside becomes harder to see, find and divine. **Borrow** the five pathways below your Sequence. |
| **Great Old One** | **Possibility is yours**: rerolls become routine. **The Sea shields** [C: Adam used the Sea to shield the Protected Zones]: raise the Sea under a region so that nothing from outside can strike into it for a time. You are the Sea's will: it births what you want.                                                       |

## 9. The River of Eternal Darkness (build first)

### 9.1 The idea

| Canon says [C] | Minecraft already has | So in LOTMCraft |
|---|---|---|
| A broad, straight, dark river flowing silently forward. It never loops, and even death dissipates in it. | Rivers, currents, darkness. | An endless straight river whose current goes one way. [A] |
| It records every death and revival as a **Death Imprint**. | Every death has a message, a place and a time; recovery compasses remember the last. | **Every death on the server is written into the River**, in order. [A] |
| Enough deaths pull a being's true body in, and imprints drag their owner toward them. | Respawning. | Players who die too often can be **taken by the River**. [A] |
| Its distributaries' water clears memories, heals spirit damage, sharpens perception and serves rituals. | Bottles and potions. | **Styx water** does all of these. [A] |
| The Underworld's River Styx is a distributary: a branch that flows into it. | The Death pathway's Underworld. | **The Styx is the way in.** Every distributary drains into it, and it carries you to the River. [C → A] |
| The Oath of the River Styx cannot be undone, even by a Sequence 0. | Contracts. | **Styx oaths** are the one unbreakable contract. [C] |
| The River has a source, from which every branch flows. | The head of a river. | **The Source is the Heart**, upstream of everything. [C → A] |

### 9.2 The Seat: the river is time

The Seat is the dimension `lotm:eternal_darkness`: one straight, dark, endless river with low black banks under a
starless sky.

- **The river runs through time.** Its length is the server's history:
  - **the Mouth**, downstream, is now;
  - going upstream goes back through every death the server has had, in order;
  - **the Source**, past the very first death, is the Heart.
- Each **Death Imprint** stands on the bank where its time falls: a faint, still figure that shows who died, how,
  where and when.
- Imprints of players who rarely die fade with time [C: death dissipates]. Imprints of those who die often stay,
  and grow clearer.
- Imprints are a capped list in saved data. Their markers are placed when that stretch of river loads.

### 9.3 Gate: the Styx

The Styx is not the River. It is what leads there.

- **Every distributary drains into the Styx.** Drown in one and you do not die: the water sweeps you down the Styx,
  a narrow black channel, and out at the River's Mouth. The drowning writes an imprint.
- **From the Underworld**, the Death pathway's realm, Corpse Collectors of high enough Sequence can step into the
  Styx directly. Their pathway hooks this in from its own Rules.
- **Oaths** [C]: oaths sworn on Styx water, at any distributary, are unbreakable. Breaking one means the Styx takes
  you to the River.
- **Taken by the River** [A]: players with many imprints may, on any death, be swept down the Styx instead of
  respawning.
  - A totem of undying prevents it.
  - The three group pathways resist it.

### 9.4 Heart: the Source

Past the first death the server ever had, the river rises out of the dark at the **Source**. The holder's throne is
there.

- **The current forbids going upstream**, so the only way up is **remembering**:
  - Step into an imprint on the bank and relive that death (a brief echo of how it happened, at a cost in health
    and sanity).
  - Doing so carries you to the next older imprint.
- Reaching the Source means reliving the server's deaths in reverse, one after another, each pulling at you.
  - On a young server the walk is short. On an old server it is a pilgrimage.
  - Your own imprints pull hardest.
- The Rite of Claiming is completed at the Source.

### 9.5 Seeps: distributaries [C → A]

Distributaries are still, dark pools in deep caves, crypts and ancient cities. They shift between black and
pale-white with the moon.

**Styx water** is a bottle filled from a distributary. Its uses:

- **Repose** (the Boon): heals spirit damage and sanity.
- **Sight**: sharper spiritual perception for a while.
- A ritual ingredient for the three group pathways, and the City of Calamity's sealing rite (§11).
- **The Rebirth rite** [A: "become a new person"]: clears corruption, all Attunement and your Death Imprints, at
  the cost of digested acting progress.

### 9.6 Law: forward only [A]

- **The current runs one way.** Swimming, boats and movement abilities cannot go upstream. Only remembering can.
- **Darkness**: light barely reaches. The Darkness pathway (Sleepless) sees normally.
- **Silence**: the only sound is the water.
- **Death does not let you go.** Dying inside drops nothing. You become a **Wanderer**: you wake at your own
  oldest imprint, and the current carries you back down to the Mouth.

### 9.7 What there is to do

- **Read the dead.** Imprints are information: who killed whom, where and how.
  - The group pathways read more (who struck the killing blow).
  - Concealment and Sequence still apply.
- **Relive your own deaths** to see exactly where they happened.
- **The Mouth** returns you to the living, back up the Styx to where you entered, or to your spawn.
- **The group's pilgrimage**:
  - Sleepless walk the dark.
  - Corpse Collectors call imprints up as spirits.
  - Warriors take the least [C], but can still swear on and drink the water.

### 9.8 Will

- **Dormant**: distributaries stay still.
- **Stirring**: distributaries overflow into nearby caves, and the often-dead dream of the river.
- **Awake** — **The Dead Walk Back**: the clearest imprints rise as hostile echoes at their death places in the
  Overworld, and the Styx takes more players.

### 9.9 Holding the River

| Tier | What it adds to the general powers |
|---|---|
| **Foothold** | The Styx never takes you, and your imprints never pull. **Death's tally**: you feel every death on the server as a faint toll. |
| **Hold** | **Read from anywhere**: know where anyone last died. **The Ferry**: bring a Wanderer home, or leave them to walk. Styx water fills any bottle you hold. Your Return lands at the Source, not the Mouth. |
| **Dominion** | **Shades**: raise a player's imprint into the world as a shade servant with a weak echo of their pathway. **Claim a death**: mark a living player; their next death sends them down the Styx. **Darkness Projection**: a region falls into the River's dark and silence for a time. **Tighten the Lock**: strengthen the City of Calamity's seal (§11). |
| **Throne** | **Oath-keeper**: you feel every Styx oath and deliver its punishment. **Decide who returns**: let a player who just died get up where they fell. **Borrow** Darkness, Death and Twilight Giant abilities below your Sequence. |
| **Great Old One** | **No death escapes you** within your domain. **The endpoint** [C: destination, endpoint]: what you declare finished stays finished; a fallen enemy cannot be revived by any pathway while you will it. |

## 10. The Sefirah Castle (build next)

### 10.1 The idea

| Canon says [C] | Minecraft already has | So in LOTMCraft |
|---|---|---|
| A space above the gray fog, above the Spirit World. | The mod's Spirit World dimension. | **The Castle is above the Spirit World's fog ceiling.** [A] |
| The true Sefirah is a **Door of Light** in the palace. Faint grey-white fog pours from it: the Historical Void. | — | **The Door is the Heart**, and its fog holds the server's history. [A] |
| The palace, a long bronze table and its chairs were shaped by its owner's thought. | Building. | **The holder shapes the Castle by will**, early. [A] |
| Crimson stars in the fog link to people in the real world. They pray, and their prayers are stored. | The Honorific prayer system. | **Seats and stars**: the holder links people, who can pray up and be pulled in. [A] |
| It strips interference from divination, boosts its owner's divination, and hides its owner from gods. | Divination and Concealment systems. | **The best divination and anti-divination in the mod.** [A] |
| Items kept there take on its aura and can become Sealed Artifacts. | Items and data components. | **The Vault**, at its strongest here. [C] |
| Cocoons of sleeping souls hang from the Door. | — | **Sleepers** that sometimes fall into the world. [A/O] |
| Klein first reached it with a four-step luck ritual. | Rituals. | **The Ritual of Ascent** for the group pathways. [A] |

### 10.2 The Seat

The Seat is the dimension `lotm:sefirah_castle`: an endless sea of grey fog under a pale, sunless sky.

- In the middle stands **the palace**: grey stone halls, a long bronze table and empty high-backed chairs.
- Fog fills everything beyond it. Walking out into the fog brings you back to the palace steps.
- Time does not pass here (fixed light, no weather).
- At night in the Overworld, players linked to the Castle see one **crimson star** that no one else can see.

### 10.3 Heart: the Door of Light

Up the steps behind the palace is a towering door made of layered spheres of light, with grey-white fog pouring
from it. Pale cocoons hang from it on black threads.

- The Rite of Claiming is completed standing before the Door while the fog shows you things you did not want
  to see (Historical Void visions).
- The holder's seat at the head of the bronze table faces it.
- **The fog is the server's history** [A: Historical Void]. Fog drawn from the Door at the Heart can project a
  past moment back into the world (holder power, §10.9).

### 10.4 Gate: an answered prayer, or the Ritual of Ascent

The Spirit World's sky ends in a grey fog ceiling that nothing passes through on its own. There are two ways up.

- **Pulled up**: someone already inside answers your prayer and lifts you through.
  - With a holder, this is how the Council meets.
  - Without one, any group Beyonder who has once ascended can pull others up.
  - Any player can be pulled, whatever their pathway.
- **The Ritual of Ascent** [A: the four-step ritual]: a Seer, Marauder or Apprentice with enough Attunement walks
  four steps counter-clockwise around a ritual circle in the Spirit World and chants to "the Fool who does not
  belong to this era".
  - The fog opens and lifts them into the Castle.
  - It is harder at low Sequence, and it fails while the Castle's holder refuses them.

### 10.5 Seeps: fog and stars [A]

- **Fog banks** drift low in the Spirit World. Standing in one raises Attunement and blurs divination of you.
- **Fog-touched objects** are found in Spirit World structures: ordinary things with grey fog clinging to them.
  Carrying one raises Attunement, and it is a ritual ingredient for the three group pathways.
- The **crimson star** in the night sky marks every player the Castle (or its holder) has linked.

### 10.6 Law: anonymity [A]

- **Nobody inside is who they are.** Every figure is wrapped in fog, without a name tag or skin.
  - The holder may give each person a title, which is all others see. The canon club used arcana names; your
    server picks its own.
  - The holder can reveal anyone to anyone.
- **Nothing inside can be divined from outside**, and divination made *from* inside the Castle ignores
  interference [C].
- **Thought shapes it**: the holder edits the palace by will (no breaking or placing blocks by hand). Everyone else
  can change nothing.

### 10.7 What there is to do

- **The Council of the Grey Fog** [A]: the holder's secret society.
  - Seated members pray to the holder's title and project in for meetings, unknown to each other.
  - Every server gets its own Tarot-Club-style order, with its own titles, secrets and betrayals.
- **Divination from the Castle**: any group Beyonder inside divines with no interference. The Castle becomes where
  the server's mysteries get solved.
- **The Vault**: items placed at the Heart slowly take on the fog. With time, ordinary items become Sealed
  Artifacts with a random fog-themed quirk. This is the strongest Vault of the nine.
- **Exchange** [C]: seated members can send items to the Castle and receive items from it through a ritual.
- **Sleepers** [A/O]: when the Will is Awake, a cocoon breaks, and a **Sleeper** falls into the world.
  - A Sleeper is a rare, strange wandering NPC from somewhere else.
  - It knows one thing nobody on the server knows: a complete formula, a lost ritual, or where a Seat's Gate is.
  - Convergence draws Sleepers toward Fool, Error and Door players.

### 10.8 Will

- **Dormant**: the fog ceiling is still, and the crimson star is faint.
- **Stirring**: fog banks spread through the Spirit World, divination across the server gets noisier, and group
  Beyonders dream of the Door.
- **Awake** — **The Door Opens**: cocoons break and Sleepers fall into the world, and the Castle pulls a Seer,
  Marauder or Apprentice up uninvited to try to claim it.

### 10.9 Holding the Castle

This is the holding Klein had [C]. The Castle's holder powers are the originals the general ones were drawn from,
and they are the strongest of each kind.

| Tier | What it adds to the general powers |
|---|---|
| **Foothold** | **The fog blocks fate** [C, Seq 6]: your luck cannot easily be changed, good or bad. **Seeing spirits**: you see lingering spirituality. **Shroud** is total: divination of you returns fog. **Thought shapes the palace** from the start. |
| **Hold** | **Seats** [C]: give titles and seats at the bronze table. Seated members hear each other only by title, project in when they pray, and receive Boons from afar. **Clear sight**: your own divination ignores interference anywhere, not only inside. |
| **Dominion** | **Figures** [C, Seq 4]: project a person's figure and actions at a distance, as a short-lived puppet of them. **Hidden aura** [C, Seq 4]: the Castle stops showing up in Convergence, so other holders cannot feel you. **Paper servants** [C, Seq 3: paper angels]: make fog-paper servants of the three pathways. |
| **Throne** | **Historical Void** [A]: draw fog from the Door to project a past moment of a place or person back into the world for a short time (an echo of who stood there, what was built there). **A fog kingdom outside** [C, Seq 2]: raise a pocket of grey fog in the world as a `Zone`, where you are as strong as in the Castle. **Borrow** Fool, Error and Door abilities below your Sequence. |
| **Great Old One** | **Everything in the Vault, anywhere** [C, Seq 1]. **All authority** of Fool, Error and Door [C]. **The Door answers only you**: no one enters the Castle unless you lift them. |

## 11. The City of Calamity (build next)

### 11.1 The idea

| Canon says [C] | Minecraft already has | So in LOTMCraft |
|---|---|---|
| A vast metropolis of two intersecting timelines: wide streets, trams and rickshaws, buildings of mixed styles. | Villages, rails, every building block. | **A great city built from two eras at once**, laid over each other. [A] |
| Its citizens are corrupted: a head dragging a bloody spine, headless gentlemen, swollen faceless figures. | Mobs. | **The Calamitous**: the city's own population. [A] |
| Its consciousness is a three-headed dragon, sealed in a well under the **Dragon Lock Tower**. Its middle head is chaos and keeps the other two apart. | Bosses, wells. | **The Lock Tower is the Heart**, and the dragon in the well is the City's Will made flesh. [A] |
| The seal's chains were empowered by the River of Eternal Darkness. | — | **Styx water and River oaths strengthen the Lock.** [A] |
| Under the well lies a blood-red sea of rust and corpses: a mirror of the sealing site. | — | **The Mirror Sea** under the Heart. [A] |
| It is calamity and destruction, with a masculine half (Red Priest) and a feminine half (Demoness). | Hunter and Assassin pathways. | **It can be held by two**: one of each half. [A] |
| Its reflections appeared in real cities. | — | **Reflections** flicker in where destruction happened. [A] |

### 11.2 The Seat

The Seat is the dimension `lotm:city_of_calamity`: one great, finite city under a smoke-red sky.

- **Two eras at once**: every district is built from two palettes laid over each other, an old era of wood, tile
  and stone, and a newer era of concrete, brick and iron. Streets run where both agree.
- Minecart trams run on rails through the avenues.
- The **Calamitous** walk the streets: a head dragging its spine, well-dressed headless gentry, swollen faceless
  things. They are mostly harmless until a calamity starts.
- In the city's centre, behind a yellow wall, stands the Lock Tower.

### 11.3 Heart: the Lock Tower

A tall wooden temple over an ancient well. Black iron chains carved with demons run down into the dark, binding
**the Dragon**: three heads, one horned and crimson, one a beautiful woman's on a white serpent's body, and one in
the middle that is only swirling colour.

- **The Dragon is the City's Will.** Its state is the Will's state (§11.8).
- **The Mirror Sea** lies under the well: a blood-red sea of rust and corpses where the Dragon's shadow moves.
  The Rite of Claiming happens here: you go down the well and bind the Dragon to yourself while it fights back.
- **Wardens of the Lock**: spectral bound guardians at the tower door who test anyone who comes near. Defeating
  them is the first half of claiming.
- **The Lock** has a strength, shown by its chains.
  - It is raised by sealing rites at the well using Styx water, or by a River holder (§9.9).
  - It is lowered by violence anywhere in the world, and by anyone who borrows from the City.

### 11.4 Gate: Reflections

Destruction calls the City. Where great destruction has happened (many players killed in one area, big explosions,
a base razed), a **Reflection** flickers into being for a short time.

- A Reflection is a burning street from the City, half-laid over the real place.
- Step into it while it is there and you arrive on the same street inside the City.
- Reflections are the City's Seeps as well as its Gate.
- Implementation: kills and explosions add to a per-region counter that decays slowly. A Reflection appears when a
  region crosses the threshold. No scans.

### 11.5 Seeps: Reflections and scorched ground [A]

- After a Reflection fades, the ground stays **scorched**: soot-black blocks that stay warm. Standing there raises
  Attunement, and it is where you borrow the City's Boon.
- **Ruin** (the Boon): resistance to fire, explosions and disaster damage for a time.
- **Ash of Calamity**: scraped from scorched ground. A ritual ingredient for Hunters and Assassins, and the fuel of
  Sacrifice (§11.9).

### 11.6 Law: the calamity cycle [A]

- **The City destroys itself on a timer.** Every cycle a calamity sweeps it: a firestorm, an earthquake, a flood of
  blood, or a plague. The coming one is announced by the sky.
- **Whatever stands when it hits is lost.** Placed blocks are wiped, items left lying are destroyed, and anyone still
  in the streets takes the calamity's full force.
- **Then the City rebuilds itself, changed.** Its two eras shuffle, districts move, and its loot comes back.
- The only shelter is the Lock Tower's wall. Inside the wall the calamity cannot reach, but the Wardens are there.

### 11.7 What there is to do

- **Runs between calamities**: enter, loot the districts (both eras have their own loot), fight the Calamitous when
  they turn, and get out or reach the wall before the sky breaks. It is the City's core loop, and it is different
  every cycle.
- **Acting**:
  - Hunters find their war here: districts that turn into battles between the Calamitous.
  - Assassins find the City's charm and plague: the beautiful head whispers to them.
- **Ride out a calamity**: Beyonders of the group who survive a full calamity in the open get a large acting push
  and a large dose of corruption.
- **The paired hold** (§11.9): finding a partner of the other half.
- **Sealing**: anyone can strengthen the Lock with Styx water. Players who fear the Dragon have a reason to go to
  the River.

### 11.8 Will: the Dragon

- **Dormant**: the Dragon sleeps chained in the Mirror Sea. Calamities in the City are mild.
- **Stirring**: the chains strain and the tower shakes, calamities in the City grow worse, and Reflections appear
  more easily in the world.
- **Awake** — **Calamity Comes**: the Dragon's shadow leaves the well, and one real disaster falls on the Overworld
  region with the most violence (a firestorm, a quake, a blood rain or a plague, struck as hits through `Strike`).
  - It ends early if someone claims the City, or a strong sealing rite is done at the well.

### 11.9 Holding the City

**The paired hold** [A]: the City has two halves, held apart by chaos.

- One Hunter and one Assassin may complete the Rite of Claiming together.
- **Both hold the City.** Each gets Control as if one Sequence higher than they are.
- If either of them strikes the other, the City tears between them (§6.4).
- A lone holder of either half is allowed, but their Control is not raised.

| Tier | What it adds to the general powers |
|---|---|
| **Foothold** | **Calamity spares you**: the cycle and the City's disasters, inside and out, pass you by. **Destruction's tally**: you feel great destruction anywhere, as the River's holder feels death. The Calamitous ignore you. |
| **Hold** | **Through any Reflection**: enter the City through any Reflection, anywhere, while it lasts. **Shelter**: name one building in the City that survives every cycle. It is your hall inside the City, the only lasting base there. **Ruin from afar**: grant the Boon to Marked people. |
| **Dominion** | **Calamity Projection**: carry a small calamity into the world as a `Zone` around you: fire, quake or plague strikes everyone in it except you and your allies. **The Calamitous follow you** out of the City as servants. **Sacrifice** [C: Red Priest power burst]: burn Ash of Calamity and offerings at the Lock for a short, huge surge of power. |
| **Throne** | **Choose the calamity**: start Calamity Comes on purpose, aimed where you choose. **Remake the City**: decide each cycle's calamity and which era rises. **The Dragon answers**: call its shadow over a region for a moment. **Borrow** Red Priest and Demoness abilities below your Sequence. |
| **Great Old One** | **You are the Calamity**: the Dragon merges with you (a paired hold merges into one being [C]). Disasters you start cannot be stopped by anything below Sequence 0. The Lock is yours to open or close. |

## 12. The other five

Each will get a full section like §8–§11. The seeds:

- **Knowledge Moor** (Heart: the Drowned Lectern). The explorer's Sefirah.
  - The fog lifts only where you have learned, and every inspection teaches something and costs sanity.
  - Holder: knows any one recipe or ritual, and can deny knowledge to others.
- **Key of Light** (Heart: the Golden Seat [C]). The server-wide treasure hunt.
  - Its Door is never in the same place twice, and inside everything is luck.
  - Holder: decides whom fortune favours. It is the one Heart that luck alone can claim, for a short time.
- **Brood Hive** (Heart: the Mother Cell). A living realm where death is not final.
  - It is already half-awake [C], so it bargains with its own holder.
- **Tenebrous World** (Heart: the Hollow Throne). The greed trap: every taking adds a chain.
  - Holder: grants or chains desires.
- **Nation of Disorder** (Heart: the Highest Court). The day's Decree changes how you must play.
  - Holder: writes the Decree, and can carry it out into faction land.

## 13. Between the Sefirot

- **Concept ownership**:
  - every death writes to the River, including deaths in the Chaos Sea and the City;
  - every great destruction calls the City;
  - every great run of luck stirs the Key of Light;
  - every collapsed faction claim feeds the Nation of Disorder.
- **Convergence** [C → A]: holders and Stewards feel each other, and Will events prefer places near the Attuned.
  The two Pillar Sefirot's holders (Chaos Sea and Sefirah Castle) cannot hide from each other, unless the Castle's
  holder hides its aura (§10.9).
- **The Fourth Pillar** [C]: the River and the City together are the symbol of a hidden Pillar.
  - The River's water and oaths hold the City's Lock, and its holder can tighten it.
  - A player holding both would be the most feared person on the server. Allowing that is the team's call (§16).
- **The Dragon's chaos head** [C]: the City's Dragon has the Chaos Sea's chaos as its middle head. A Chaos Sea
  holder at Throne can soothe or rouse the Dragon, lowering or raising the City's Will.
- **Reclamations** [C → O]: three Sefirot were torn from outer deities (the Brood Hive, the Tenebrous World and the
  Nation of Disorder). When one of them is Awake, its outer deity may attack its Heart. If nobody stops it, the
  holder is torn and the Heart becomes outer-deity ground until it is retaken. This gives rivals a reason to
  cooperate.

## 14. Build order

**First: the Chaos Sea and the River.**

1. **The `SefirahSeat` framework and `SefirahData`**: per Sefirah, the Gate and Heart positions, the Will, the
   holder (with Control) and the Stewards. Entering and leaving, corruption, protection, separation, cleanup.
   `/sefirah` takes any of the nine.
2. **Attunement, Boons and Seeps for both**: crude and distributaries, Styx water, and oaths through contracts.
3. **Both Seats, Hearts and Gates**:
   - the Chaos Sea with the Maelstrom and the Wound (retire the peak facility);
   - the River with Death Imprints, the Styx Gate, remembering upstream and the Source.
4. **Both Laws and their content**:
   - real and illusory, the Unfinished and the Five Tides;
   - forward-only, Wanderers, reading imprints and the Rebirth rite.
5. **Holding**:
   - Claiming and contesting at the Heart.
   - Control tiers with the general powers (Foothold and Hold first, then Dominion and Throne).
   - The Chaos Sea's and the River's own tables.
   - The price of holding.
6. **Both Wills and apotheosis ties**: the Sun's and Hanged Man's rites; the River's pull and The Dead Walk Back.
7. **Accommodation and tearing.**

**Next: the Sefirah Castle and the City of Calamity.**

8. **The Sefirah Castle**:
   - the Seat above the Spirit World's fog ceiling and the Door of Light;
   - both Gates (pulled up, and the Ritual of Ascent);
   - the anonymity Law;
   - the Council and Seats through the Honorific prayer system;
   - the Vault, Exchange and Sleepers;
   - its holder table.
9. **The City of Calamity**:
   - the Seat with its two eras, the Calamitous and the calamity cycle;
   - the Lock Tower, the Wardens, the Dragon and the Mirror Sea;
   - Reflections from the destruction counter, and scorched ground;
   - the Lock's strength and its sealing with Styx water;
   - the paired hold and its holder table.

**Then:**

10. **The other five**, one at a time, each complete.
11. **Reclamations.**

## 15. Rules for whoever implements this

- **Core stays pathway-free.** The framework lives in core (`world/`). A pathway joins its Sefirah's group from
  its `<P>Rules.bootstrap`. Pathway-specific behaviour, such as Corpse Collectors reaching the Styx, hooks in
  through a `Hook` declared next to the decision, as `ChaosSea.SPARED` does.
- **Holder powers are abilities on the cast framework**, granted while held. Control tier is read from the snapshot
  like Sequence. Powers are removed cleanly when the Sefirah is lost.
- **Reuse before adding**:
  - areas are `Zone`s (Projection, Raise the Sea, Darkness);
  - Boons and the holder's grip are traits;
  - corruption goes through `Afflictions.addCorruption`;
  - rites follow `ApotheosisRite`;
  - oaths use `util/Contract`;
  - Marks and prayers use the Honorific prayer system;
  - the River reuses the Underworld.
- **Performance**: no per-tick scans. Seeps tick slowly; the Will and the Heart's call update on a slow server
  timer; imprints are capped.
- **Separation**: shadow-world and Spirit World rules apply in every Seat.
- **Reusable from the current Chaos Sea**: the oil shader (it already has a whirlpool, for the Maelstrom), the
  whispers, the corruption logic, the `SPARED` hook, and the no-Terraform gate. Old worlds keep the peak facility
  as a ruin.
- **Labels**: keep canon names where canon has one, and label inventions [O].

## 16. Open questions for the team

- Should claiming be open to every Sequence as above, or start at Sequence 7 or 5 so new players are not crushed
  at the Heart?
- How long may a holder stay away before the Heart's call costs Control?
- How far from spawn should the Wound be? The Heart is under spawn, so the distance sets the length of the
  crossing.
- Should crude be a strong fuel, or mostly a ritual ingredient?
- How often may a player be taken by the River before it stops being fun?
- Should the River record every death, or only Beyonder deaths?
- Is the Rebirth rite's price right?
- Should the Key of Light's Door be announced server-wide?
- May one player hold both halves of the Fourth Pillar (the River and the City) at once?
- How long should the City's calamity cycle be? It sets the length of every run.
- Should the Castle's Sleepers be able to reveal a Seat's Gate, or is that too strong?
- Can a lone holder of one City half ever reach Great Old One, or does accommodation need the pair?
