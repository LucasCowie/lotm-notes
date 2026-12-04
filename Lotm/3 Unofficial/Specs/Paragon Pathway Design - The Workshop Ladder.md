---
title: Paragon Pathway Design - The Workshop Ladder
status: draft
date: 2026-11-10
branch: pathways/paragon (Seq 9–6 built, 09bf3f549)
tags: [lotmcraft/spec, lotm/pathway/paragon]
---
# Paragon Pathway: The Workshop Ladder

A forward design for the whole Paragon pathway (code package `savant`), built around one through-line: **the things a Paragon makes**. It is a design pass, a starting point for owner decisions, not a final spec. It builds on what the `pathways/paragon` branch already has (see [[Paragon Pathway Branch Review]]) and on that branch's own Seq 5–0 plan (v4). Canon source: [[Paragon Pathway]].

Labels: **[C]** canon, **[A]** canon idea adapted to Minecraft, **[O]** original LOTMCraft content.

## 1. Where the pathway stands

| Piece | State |
|---|---|
| Seq 9–6 | Built on the branch: Recall, Study, Volatile Flask, Ruin Lore, Appraisal, Manufacturing; passives; acting with "shadow" penalties |
| Manufacturing | Built: 6 worn and held vessels, Mystical Items (ring, brooch, belt), Spirit Revolver, Steam Grenade, tiers Crude→Miracle, rolled drawbacks, appraisal on the stack, ability **lending**, Maintenance, Blueprints |
| Seq 5–0 | Stubs. The branch's v4 plan has good canon research; it is reused below wherever it holds up |
| Known design holes | Any core can be bound by a Seq 6 with no risk (**B1**); failed crafts can be abandoned for free (**B2**); no power budget across everything a player carries; half the affixes do nothing. §3 answers the first three as **rules of the workshop** |

## 2. Pathway identity

The Paragon pathway is about **knowledge turned into made things**. Its symbol is Knowledge, and its god is the God of Steam and Machinery. A Paragon doesn't win by being strong. They win by having **already built the answer**: the right artifact on the belt, a gun loaded with the right bullet, a doll standing guard, a machine with three pathways' powers humming in balance.

Canon gives the shape of the ladder: every Sequence of this pathway makes something new.
- Savant: gears and bolts.
- Artisan: Sealed Artifacts.
- Alchemist: things with souls.
- Arcane Scholar: giant robots.
- Knowledge Magister: anything, with a gesture.
- Illuminator: art and civilization.
- Paragon: devices that carry divine authority.

So the spine is not "the same crafting with better numbers". **Each Sequence changes what a made thing is.**

### Design pillars, by tier
- **9–7: Know, find, judge.** Everything you see becomes knowledge you keep. Ruins give you old designs. Appraisal tells you what any made thing does and what it costs.
- **6–5: Make.** Characteristics become cores, cores become artifacts, weapons and machines. The sky becomes a material.
- **4–3: Make it live, and unmake.** Made things get a soul and a will, including your own body. Then you learn to take anything apart, down to its knowledge, and build on a giant scale.
- **2–0: Make without hands, make for many, make authority.** Creation by gesture from what you know. Works that change a whole settlement. Ordinary objects that carry a god's power.

### The ladder at a glance (the spine)

| Seq | What a made thing becomes | New bench step | New vessel families | Maker's ceiling (§3.2) |
|---|---|---|---|---|
| 9 Savant | a **design you remember** | Draft (from Recall) | parts (polished gear, spring) | — |
| 8 Archaeologist | a **relic you recovered** | Restore | ancient blueprints, rite fragments, unearthed relics | — |
| 7 Appraiser | a thing **understood** | Reverse-engineer | (none: judges others' work) | — |
| 6 Artisan | a **cored artifact** | Forge, Assemble, Inlay, Binding | worn, weapons, bombs, devices, Mystical Items, ritual-fixed items, 2-core machines | core Seq 4 |
| 5 Astronomer | a thing **touched by the sky** | Alignment | star metals, Orreries (captured phenomena) | core Seq 3 |
| 4 Alchemist | a thing **that lives** | Animate | dolls, golems, sentinels, Gems, prosthetics, the Tracking Disk | core Seq 2 |
| 3 Arcane Scholar | a thing **taken apart, or built huge** | Dissociate, Integrate (3 cores) | the Colossus, Mystical Machines | core Seq 1 |
| 2 Knowledge Magister | a thing **made with a gesture** | (the bench is optional) | Creation, Principle inlays, Apprentice work | core Seq 1 |
| 1 Illuminator | a thing **made for a civilization** | Compose | Paintings, Music, Civic Works | core Seq 1 |
| 0 Paragon | a thing that **carries authority** | Inscribe | everyday devices with authority, the Uniqueness Construct | any |

### Overlap guard

| Other pathway has | The Paragon gets instead |
|---|---|
| Hermit Seq 5 Constellations Master (astral divination) | The Astronomer **steers real physical sky events** and makes things from them. No divination. |
| White Tower (Reader): Polymath, deduction, wisdom | The Paragon knows **physical, mechanical and historical** things and turns them into designs. It does not read minds or deduce hidden intent. |
| Marauder `ResourceAppraisal`, theft | Appraisal reads **what a thing is and what it costs**, never loot value. Lent abilities can never be stolen. |
| Seer marionettes, Planter "Classical Alchemist" | Paragon creations are **metal, stone and clockwork**, ensouled from Spirit World remnants. They are never flesh and never a captured living target. |
| Justiciar laws | Principles bends **physics only** (canon: the weaker version). |
| Apprentice Scribe / Marauder copying | Learning is **temporary and takes nothing**. The Library stores designs, never abilities. |
| Mounts and transformations | The Colossus is a **vehicle you build, fuel and repair**, not a form you take. |

## 3. The rules of the workshop (shared by every Sequence)

These rules are the spine's physics. Every made thing obeys them, whatever Sequence made it. They also close the branch's balance holes.

### 3.1 Knowledge is the first material: the Library [A/O]
Canon: Recall is the Savant's core ability ("can recall any knowledge or experience ever seen"). In LOTM this pathway's symbol is Knowledge itself. So the pathway's first resource is not spirituality or ore. It is **what you know**.

- **The Library** is the Paragon's personal record, opened from Recall as a book GUI. It holds **designs**: items, blocks, machines and creatures you have Studied, artifacts you have Appraised, blueprints you found or drafted.
- Each entry has a **familiarity** level, raised by Studying, Appraising, building and dismantling the thing.
- Familiarity is what the bench reads. You can only draft a vessel you know. A familiar design gives a bonus stage ("you've done this before"). A design you know perfectly can be Created with a gesture at Seq 2.
- Every later system writes into it: ruins (Seq 8), reverse-engineering (Seq 7), steered phenomena (Seq 5), Animate souls (Seq 4), dismantling (Seq 3), Learning at a glance (Seq 2), and works taught to students (Seq 1).
- It is never a copy of anyone's **abilities**, only of things. That keeps it clear of Marauder and Scribe.

*Why:* it turns the Savant's "perfect memory" from a tracking mark into the foundation everything else stands on, and it makes the Seq 2 "create anything with a gesture" bounded by something players earn.

### 3.2 The Maker's Ceiling [C idea · O mechanic] (fixes B1)
Canon: Artisan makes are "individually not very powerful"; a crafted artifact's side effects depend on **the Artisan's own Sequence**; "a crafted artifact's stronger power can itself be the downside".

- Every crafter has a **ceiling**: the strongest core Sequence they can work in full, two steps above their own (Seq 6 → Seq 4, Seq 5 → 3, Seq 4 → 2, Seq 3 and above → 1, Seq 0 → any).
- A core **above** the ceiling can still be bound, but the excess **does not become power**. The artifact lends at the ceiling's Sequence. The excess becomes **drawback**: one extra rolled drawback per step over, and lower stability. That is the canon "stronger power is the downside".
- Above the ceiling, the bench refuses **Auto-craft** and **skipping**. You have to play every stage.
- The core is never destroyed, but a disaster over the ceiling is certain if Inlay fails.

### 3.3 Stakes are real (fixes B2)
- Once a stage has failed, **Abandon** and closing the screen apply the losses earned so far (a broken part, a cracked frame). Only an untouched craft is returned whole.
- Practice mode stays risk-free and produces nothing.

### 3.4 Grades [C]
Canon Sealed Artifacts have a **Grade** (0 is the most dangerous, 3 the least). Crafted artifacts get one too, from the lent Sequence and how bad the drawbacks are. Study shows only the grade; Appraisal shows everything (already how the branch works). Grades are the vocabulary other pathways' rules can read (e.g. "Door sealing holds Grade 2 and below").

### 3.5 Resonance: the carry budget [C idea · O mechanic]
Canon: Beyonder items of different pathways near each other **interfere**, which is why the churches store Sealed Artifacts apart. An Artisan's machine can mix pathways only **if they are balanced**.

- Every lending artifact you carry or wear has a **resonance** weight (by grade).
- Artifacts from the **same or a neighbouring pathway** resonate gently. Unrelated pathways clash harder.
- Above the holder's tolerance (it grows with Sequence; a non-Beyonder tolerates little), drawbacks fire more often and stability falls faster.
- **Machines** (Seq 6 two-core, Seq 3 three-core) are the exception. Their cores are balanced on the bench (a Balance stage), so the machine counts as one artifact.
- The Appraiser and higher see each carried item's resonance and the total.

*Why:* it is the missing power budget across everything a player carries, and it comes from lore instead of a flat cap. A Paragon can arm a whole team, but no single person can carry the whole armoury.

### 3.6 Who can use a made thing [C]
Canon: ordinary people use Sealed Artifacts all the time; that is what the churches' Nighthawks and Punishers do. So **anyone** may hold one. The holder pays Spirituality; what they can't pay comes back as drawback (already on the branch). Resonance (§3.5) is what keeps non-Beyonders from carrying five.

### 3.7 Lifespan and upkeep
| Kind                                    | What keeps it working                                                                                  |
| --------------------------------------- | ------------------------------------------------------------------------------------------------------ |
| Mystical Items (temporary, no core) [C] | A lifespan, then they fade                                                                             |
| Sealed Artifacts (cored) [C]            | Stability; restored by Maintenance                                                                     |
| Living things (Seq 4+) [C]              | **Feeding**: life, Spirituality Gems or souls. Starved, they turn on their holder (Face of the Arcane) |
| Machines and vehicles (Seq 3+) [A]      | Fuel (Gems; a Fusion Core from Seq 2) and repair                                                       |
| Civic Works (Seq 1) [O]                 | A settlement that uses them                                                                            |

### 3.8 The Maker's Mark [A/O]
Every made thing remembers who made it.
- **Appraisal** reads the mark (Concealment can hide it).
- At Seq 4, the **Tracking Disk** [C] uses it to point an item at its maker or owner.
- At Seq 0, inside **Mechanical Heaven**, everything bearing your mark answers to you.
- An artifact made by a dead or lost Paragon keeps working; the mark is history, not a leash.

## 4. Abilities by Sequence

Numbers are starting points. Tooltips and the pathway JSON stay number-free.

### Seq 9: Savant — *the Library opens*
Canon: broad mysticism, strong chemistry and mechanics (aqua regia, nitroglycerin, gears and bolts); **Recall**.

- **Recall** [C], reworked as a ring:
  - **Remember:** commit what you're looking at (creature, block, item, place) to the Library.
  - **Recollect:** call it back. A creature glows where it is (the branch's mark, kept). A place gives a direction. A design opens as a **Draft** you can work from later.
- **Study** [A] (exists): facts about a thing, plus Library familiarity.
- **Chemistry** [C], renamed from Volatile Flask, a ring:
  - **Nitroglycerin** (blast that can hit you);
  - **Aqua Regia** (corrodes armour, and **etches** plates for later Inlay work).
  The flasks are also crafting materials, so the Savant's attack is already part of the workshop.
- **Polishing** (exists): a grindstone turns parts into polished parts. A gear you polished yourself is a canon Seq 6 potion ingredient (§7).
- **Knowledge** (passive) [C]: knows its own potion formulas once those exist (§7).
- **Acting** (exists) [O]: study new things, read others' books; shadow side is compulsive study.

### Seq 8: Archaeologist — *recovered things*
Canon: a stronger body; ritual magic that is **barely** possible; history, wilderness survival, **taboos and mysticism of ruins**.

- **Physique** (exists) [C].
- **Ruin Lore** (exists) [A]: Sense / Dig / Unearth, with trap outlines.
- **Finds** [A/O], the workshop step:
  - **Ancient Blueprints:** buried in structures. They add designs to the Library no one else can draft (old vessels, rare inlays).
  - **Rite Fragments:** inscriptions copied from ruins. They become Incantation lines on the bench. This is the canon "barely ritual magic": the Archaeologist can't cast rituals, but can copy what old ritualists carved.
  - **Unearthed Relics** [C] (canon Seq 8 supplementary: "an ancient item with slight mystical power, picking the wrong one is dangerous"): weak natural Mystical Items with **unknown drawbacks**. Using one blind is a gamble until Seq 7 appraises it.
- **Restore** [O]: a broken relic can be restored on a simple bench (Forge only) once familiar.
- **Acting** (exists) [O].

### Seq 7: Appraiser — *things understood*
Canon: Appraisal identifies a Beyonder item's powers **and problems**, so it can be used with minimal danger; it works on other things too.

- **Appraisal** [C] (exists): creatures and items, limited by Concealment and anti-divination. It shows the **grade**, every drawback, the maker's mark and the resonance weight.
- **Safe Handling** [C] (exists as appraised relief): an appraised item's drawbacks are weaker for the one who appraised it.
- **Reverse-engineering** [O]: appraise an artifact (natural or crafted) to add a **partial design** of its vessel and inlays to the Library. You don't get its core or its powers, only how it was made. A full design needs Seq 3 Dissociation.
- **Weak Point** [O], renamed from Flaw Finder: hits land harder on what you've appraised, creatures and constructs alike. Against made things (dolls, golems, other Paragons' machines) it is much stronger: you know where they come apart.
- **Acting** (exists) [O].

### Seq 6: Artisan — *cored things* (the core system)
Canon:
- Manufacturing, with the characteristic as the core and spirituality as the hammer and fuel; forging, assembling, inlaying.
- Symbolic materials help.
- Crafted Sealed Artifacts are stronger with milder side effects than natural ones.
- Weapons: **axes, guns and bullets, cannons and cannonballs, bombs**.
- Worn Mystical Items with a limited life.
- **Summoning rituals fixed into items** (Messengers).
- A Beyonder item built into a machine affects the whole machine, so **one machine can carry several pathways if they are balanced**.
- A well-equipped Artisan fights at Seq 5 level.

**Manufacturing** (exists) [C/A], with the §3 rules applied. The vessel families grow:

| Family                                                    | Label                                 | What it adds                                                                                                                                      |
| --------------------------------------------------------- | ------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| Worn and held (ring, brooch, belt, mask, gauntlet, blade) | [C]                                   | Exists                                                                                                                                            |
| **Firearms** (pistol, rifle, scattergun)                  | [C] guns · [A] types                  | The **bullet** carries the lent ability; the gun only fires it. Bullets are made in batches on the bench                                          |
| **Axe**                                                   | [C]                                   | A melee Mystical weapon with a lifespan                                                                                                           |
| **Bombs**                                                 | [C]                                   | Thrown. A cored bomb returns its core where it went off                                                                                           |
| **Devices** (placed)                                      | [C] machines · [A] trap, ward, turret | A machine you place in the world, triggered by redstone or proximity. It pays from a Gem or its owner, never from a passer-by                     |
| **Spirit Cannon** + cannonballs                           | [C]                                   | Placed and aimed; solid, explosive, chain and **purifying** shot (the Machinery Hivemind's)                                                       |
| **Ritual-Fixed items**                                    | [C]                                   | A summoning ritual fixed into an item. **Messenger Whistle**: one use, a messenger carries an item to a named player                              |
| **Two-core Machines**                                     | [C]                                   | A device or heavy weapon with two cores from different pathways. A **Balance** stage on the bench: unbalanced cores raise resonance and drawbacks |

- **Mystical Items** [C] (exists): no core; spirituality imbued into a ring, brooch or belt, with a lifespan.
- **Acting** (exists) [O], plus: a made thing of yours decides a fight in someone else's hands.

### Seq 5: Astronomer — *things touched by the sky*
Canon:
- **Astronomy:** guide a real phenomenon you understand (concentrate a solar storm at the Astral Barrier, steer a meteor shower's fire rain). Sequence 5 scale. Dangerous: studying the Blood Moon can leave you strangely pregnant or no longer yourself.
- **False Constellations:** a fake sky that disrupts astrology and can **simulate weaker versions of phenomena**, local tides and electromagnetic disturbance.
- **Star of Curses:** starlight rays for weakness, mutation or trauma.
- **Blessing of Stars:** starlight that changes gravity on a target or an area.

**The sky-event calendar** [A] (from the branch plan, kept): meteor showers on some clear nights, solar storms during some thunderstorms, the Blood Moon on rare full moons. Everyone sees them. Only an Astronomer can **steer** them.

Abilities:
- **Astronomy** [C]: steer the event that is happening now onto an area. No event, no power.
- **False Constellations** [C]: a Zone with a false sky that disrupts astrological divination in and out, and simulates (weaker) a phenomenon you have steered before.
- **Star of Curses** [C]: a held ray; weakness, then mutation-style slowness, then sanity loss.
- **Blessing of Stars** [C]: lighter gravity for allies, crushing for enemies, on a target or an area.

Workshop step:
- **Star metals** [O]: meteors you steer leave **Meteor Iron**, a frame metal that raises stability.
- **Alignment** [O], a new bench stage: crafting **during a sky event** adds an Alignment stage. Doing it well lets the artifact roll one **sky imprint** (a meteor-shower blade burns, a solar-storm ring disrupts).
- **Orrery** [C idea · A], a placed device: canon says False Constellations can simulate a phenomenon you understand, and Seq 6 can fix rituals into items. Together: a phenomenon you've steered can be **fixed into an Orrery**. Placed and wound, it plays a weaker false sky over its area on its own (anti-astrology field, local tide, electromagnetic disturbance that jams devices).
- **Ritual** [C idea · A]: discover and name a phenomenon. During a sky event, watch it through a spyglass long enough, then name it in a written book. The name is recorded server-wide; the first to name each event type gets credit.
- **Acting** [O]: steer real events in a fight; name new phenomena. Shadow side: studying the Blood Moon too long (Corruption and a "no longer yourself" affliction, canon).

### Seq 4: Alchemist (demigod) — *things that live*
Canon:
- **Alchemy:** give made things a **soul** (fragments from the Spirit World) and **life** (drawn from the surroundings). Nothing from nothing.
- Lifelike humanoid machines that pass as human; golems from incomplete spirits and metals, barely imitations of the Ancient Alchemists.
- Quick dolls from local materials; stronger prepared dolls; with high-Sequence materials, things that can fight Angels.
- **Spirituality Gems** powered by human lives.
- Mechanical bodies with built-in cannons, flight devices and cybernetic eyes, **including your own**. The brain can't be replaced yet.
- The **Tracking Disk** (points to whatever is linked to an item placed on it, even historical projections).
- Incomplete Mythical Creature Form at a cost.

**The Animate stage** [C idea · A], the headline step: Soul and Life are matched on the bench.
- **Soul** comes from **Spirit World remnants**, gathered with a new tool (a Soul Lantern) in the Spirit World or where many died.
- **Life** comes from **Spirituality Gems** or Drain.
- A good Animate gives the made thing a **temperament**: steady, eager, hungry, proud. A failed one wakes something hostile on the bench.

**What a living made thing does** (the Face of the Arcane model) [C]:
- It **acts on its own**: a living ring warns of danger, a living blade parries, a living device chooses its targets.
- It **must be fed** (§3.7). Starved, it drains its holder, then everyone near, then turns on them.
- It **can be reasoned with**. A good temperament obeys; a proud one sometimes refuses a cast it disagrees with.
- It **tempts**. Canon: the Face craved a full body. A living artifact may whisper its holder toward more machinery.

Builds:

| Build                 | Label         | What it is                                                                                                                                                                                                                                                                                                               |
| --------------------- | ------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **Machine Doll**      | [C]           | Passes as a villager or a player (skin and name). One or two cores. Follows simple orders                                                                                                                                                                                                                                |
| **Rapid Doll**        | [C]           | Folded from local blocks in seconds; temporary; its power depends on what it was made from                                                                                                                                                                                                                               |
| **Golem**             | [C]           | A heavy stone-and-metal guardian. An imitation of the Ancient Alchemists, slow and strong                                                                                                                                                                                                                                |
| **Sentinel**          | [A]           | A turret construct                                                                                                                                                                                                                                                                                                       |
| **Spirituality Gems** | [C], softened | Filled by Drain or a mob's life. A villager's life fills it faster but raises Corruption                                                                                                                                                                                                                                 |
| **Prosthetics**       | [C]           | Installed in body slots. **Arm Cannon** (the wrist folds back into a barrel), **Steam Jet** (flight burst), **Emerald Eye** (sees living things through mist and darkness). You become a made thing yourself. Every prosthetic raises **Mechanisation**, which the living artifacts like and the Church of Steam praises |
| **Tracking Disk**     | [C]           | Place an item on it: it points to whoever made it, owned it, or is linked to it. Anti-divination blocks it                                                                                                                                                                                                               |

- **Alchemy** [C], a ring: **Rapid Doll** / **Drain** (life from an area into Gems, Spirituality and health).
- **Ritual** [C idea · A]: drain all life from an area until the soil is desert and the water gone. It's done at Seq 5, before Drain exists, so it's a **state check**: a large area must be barren, by any means.
- **Acting** [O]: a creation of yours wins a fight; a made thing keeps someone alive; you replace part of yourself. Shadow side: starving a living creation; filling a Gem with a villager's life.

### Seq 3: Arcane Scholar — *things taken apart, and things built huge*
Canon:
- **Dissociation** (from Analysis and Principles): a beam that breaks most objects' structure into fragments, even their colour fading.
- **Knowledge Spirit:** become a piece of knowledge for a time.
- **Environment Controller:** read a place's past (a battle, its Sequence, the leftover aura) and use the environment to strengthen yourself and weaken the target.
- **Absorption:** drain life over a wide radius.
- **Giant robots**; mystical items combined with complex machines.
- Appraisal that **fully avoids** an item's side effects.
- Answering prayers within a range.

Abilities:
- **Dissociation** [C]: the beam. Structures fall into fragments, armour comes apart, barriers and Zones below a Sequence threshold come undone. It is the pathway's anti-made-thing weapon: against dolls, golems and devices it is devastating (canon: it breaks structure).
- **Environment Controller** [C], a ring: **Read** (replay a place's recent fights: who, roughly what Sequence, what aspects) / **Command** (inside an area you've read, the ground favours you).
- **Knowledge Spirit** [C idea · A]: become drifting text. Physical hits pass through you, divination on you lies, and anyone who **Studies or reads** you takes sanity damage.
- **Absorption** [C]: Drain becomes wide.
- **Mastered Handling** [C]: Safe Handling now removes an appraised item's drawbacks **for you** entirely. The Scholar can carry what no one else can.

Workshop step:
- **Dissociate** [C idea · O mechanic], a new bench step: take apart **any** artifact, natural Sealed Artifacts included.
  - You recover its core (the characteristic) and learn its **full design** into the Library.
  - Natural artifacts fight back: a Dissociate run on one has the stakes of Hell difficulty. That is how a Paragon gets a characteristic out of a dangerous Sealed Artifact, at real risk.
- **Integrate** [C], three-core **Mystical Machines**: mystical items and complex machines combined. The Balance stage now juggles three cores.
- **The Colossus** [C giant robots · A/O piloting]: built part by part (frame, legs, two arm hardpoints, a cockpit with 1–3 core sockets, a Gem reactor). Piloted. Animate optional, so it can fight on its own. One per Paragon, 7–8 blocks tall (owner decision on the branch). The full spec is a later batch (§9).
- **Ritual** [C idea · A]: find a piece of Spirit World knowledge that is alive or can lock onto you, **let it lock on** (Corruption and sanity loss for a set time), survive it, and drink before it fades.
- **Acting** [O]: unmake defences; learn a natural artifact's design by taking it apart; read a battlefield of a higher Sequence than your own.

### Seq 2: Knowledge Magister (angel) — *things made with a gesture*
Canon:
- **Manufacturing:** create most things imagined, supernatural ones included, and beyond-era technology (fusion, giant robots, starships) **with a gesture**. Missing materials get temporary stand-ins.
- **Principles:** alter physics (fire without flame, warming frost, ground that bears no weight, less gravity).
- **Analysis:** see an Angel's essence.
- **Mentor:** test others; teach superbly.
- **Learning:** learn at a glance.
- Mythical Creature Form: the civilization-scroll being; can become pale-white fog (steam) and reform.

Abilities:
- **Creation** [C]: with a gesture, make **anything in your Library at full familiarity**. The Library is the limit, not the imagination.
  - With the materials, it's permanent. Without them, a stand-in that fades.
  - **Always Fine tier** (branch owner decision, kept). Masterful and above, multi-core work and Animate still need the bench. The bench stays the place for masterpieces; Creation is for the fight.
  - Never creates characteristics, potion ingredients or consumables that get their value from being used (totems, pearls, golden apples, TNT, ammunition) unless priced in materials.
- **Principles** [C], a Zone ring: Weightless, Cold Fire, Warm Frost, Unbearing Ground.
  - **Principle Inlay** [O], the workshop step: a principle you've cast can be **inlaid into an artifact**. A weightless brooch, a blade of cold fire, a belt that makes the ground under you hold. Made things that break a law of physics.
- **Analysis** [C] (Appraisal upgrade): pierces Concealment and illusions and shows a target's true nature and abilities.
- **Mentor** [C]:
  - **Teach:** an ally digests faster and is steadied.
  - **Test:** set a target a test; failing it slows and confuses them.
  - **Apprentices** [O], the workshop step: teach a player one of your designs. They can then build it on a **Teaching Bench** at their own Sequence, any pathway, under your ceiling. Canon Education, and the way a Paragon becomes a school instead of a lone crafter.
- **Learning** [C]: watch a cast and keep a temporary copy with limited uses (it takes nothing from the caster); or fill a Library entry to full familiarity at a glance.
- **Mythical Creature Form** (owner question Q4): the steam-fog body.
- **Starship** [C] (owner question Q6).
- **Ritual** [C idea · A]: a groundbreaking contribution to a field. At Seq 3: your first Miracle-tier craft of a vessel family you have never made, **or** an Apprentice's design used by many other players.
- **Acting** [O]: teach, test, learn, create. A student succeeds with your design.

### Seq 1: Illuminator — *things made for a civilization*
Canon:
- **Civilization:** order from chaos, life from destruction, light from darkness. The weight of civilization binds and crushes. Painted scenes of history shield and immerse. **Deny technology.** Purge corruption (sanitation), rebuild a city fast (infrastructure), speed or block transport.
- **Manufacturing** of **art**: music that sways emotion, paintings that inspire or pull viewers in.
- **Education:** raise intelligence, inspire, trap enemies in a mathematical maze.
- Full Mythical Creature Form.

Abilities:
- **Civilization** [C], a ring: **Painted Cage** (a barrier of painted history that also blocks information attacks), **Denial** (the target can't use tools, crossbows, redstone or **made things** for a while; the ultimate counter to other crafters), **Weight** (crush or bind).
- **Education** [C] (Mentor upgrade): **Inspire** (allies' cooldowns shorten), **Enlighten** (an ally sees a target's weak points as if Appraised), **Maze** (a Zone that turns enemies around).

Workshop step:
- **Compose** [C], the art bench stage:
  - **Paintings** pull in whoever looks at them, held until the painting breaks or time runs out.
  - **Music** (a music box or player piano, canon Creator's Hammer's self-playing piano) sways hearers toward calm, courage or dread.
- **Civic Works** [C civilization effects · O form]: canon's Illuminator miracles become **built works** placed in a settlement. They act on everyone who lives there, not on a target.

| Work | Canon effect | What it does |
|---|---|---|
| **Waterworks** | sanitation purges corruption | Corruption slowly falls for anyone living nearby |
| **Foundry of Renewal** | infrastructure rebuilds fast | Recently broken blocks in the settlement are restored over time |
| **Station** | speed or block transport | Allies travel fast between your Stations; enemies are slowed near them |
| **Lamp Tower** | light from darkness | No hostile spawns, and illusions fail in its light |

  They are big, expensive and visible: a town grows around them, and enemies know where to strike. One of each per Illuminator.
- **Ritual** [C idea · A]: spread knowledge to renew a civilization. At Seq 2: raise a village by teaching its villagers to master level, with Civic Works standing in it.
- **Acting** [O]: uplift settlements; rebuild what others destroyed. Shadow side: Denial used on your own people.

### Seq 0: Paragon — *things that carry authority*
Canon:
- **Reality Knowledge:** hold, alter and strip knowledge; make knowledge reject someone, or turn their knowledge against them; collapse media into static and an Information Vortex.
- **Civilization:** hold a people in barbarism or advance it; turn people into words in an illusory book; a light that **reverts objects to their basic structure**.
- **Learning** can make a thing **impossible for others to learn**.
- **Manufacturing** puts authority into **everyday devices**: the Information Shredder, a program on a phone, used against the Hidden Sage. Characteristic-free devices fade in months or years. A construct that lets you **wield a Uniqueness** for a while.
- **Analysis** sees essence; it strongly counters Error deceit and Visionary envisioning.
- Partial Spirit World authority. Divine Kingdom: **Mechanical Heaven**.

Abilities:
- **Reality Knowledge** [C], a ring: **Strip** (a target loses access to what it knows: abilities sealed by the Sequence gap, learned and copied ones torn out), **Turn** (its next cast turns on it), **Unlearnable** (a target can't learn, copy or Study for a long while), **Vortex** (a Zone of static that beats divination and information effects below Seq 0).
- **Civilization** grows: **Into the Book**, **Uplift / Stagnate**, **Restore** (a blurry light reverts blocks and made things to raw materials: the end of every other crafter's work).
- **Mechanical Heaven** [C name · O effects]: the Divine Kingdom. Inside it, everything bearing your Maker's Mark is empowered, and everyone else's made things stop working (never stolen).
- **Answered Prayer** [C]: a faithful follower who prays can have one held thing made real or repaired.

Workshop step:
- **Inscribe** [C]: put authority into an **everyday object**. The headline:
  - **Information Shredder** [C]: a "program" on a book, clock or lectern-like object. Whoever holds it can run Strip and Vortex once per charge. Bound to its maker, with limited charges.
  - **Unlearnable designs** [C]: anything you make can be marked so no one can reverse-engineer, Dissociate-learn or copy it. Your work stays yours.
- **Uniqueness Construct** [C]: a towering cloaked construct. Put a Uniqueness in it and wield that pathway's top authority for a limited time. One per Paragon, a long and costly craft.
- **Ascension** [C idea · A]: a custom Apotheosis rite from the canon ritual. Nurture a civilization from its rise to its decline, over a long span, without interruption: a settlement with your Civic Works grows, peaks and is finally left to fade, while the Paragon records it in a Chronicle.

## 5. Counterplay: other pathways against made things

A pathway built on objects must be beatable by going after the objects. All of these are rules keyed by aspects and grades, never special cases.

| Counter | How it plays |
|---|---|
| **Purification** (Sun, Moon) | Weakens living artifacts and dolls; a strong cleanse puts a living artifact to sleep |
| **Theft** (Marauder, Error) | The **item** can be stolen; its lent abilities still can't be copied out of it. A stolen living artifact may refuse its thief |
| **Sealing** (Door, Prisoner) | Seals a Device or an artifact by grade |
| **Corrosion and decay** | Lower stability faster |
| **Dissociation, Restore, Denial** (Paragon's own) | The pathway's own high Sequences are the hardest counter to lower Paragons. Mirror matches are about whose machines come apart first |
| **Concealment** | Hides the Maker's Mark and blocks the Tracking Disk |
| **Information attacks** (Hermit) | Painted Cage and Vortex answer them; the Library itself can be read by a Hermit (canon neighbours) |
| **Weak Point** (the Paragon's own) | Every Paragon is good at breaking every other Paragon's work |

## 6. Mythical Creature Form

The branch decided "none". I recommend reversing that, because canon gives the pathway one at Seq 4 (incomplete), Seq 2 and Seq 1, and the pathway checklist asks for it. It also fits the spine.

- **Seq 4, incomplete [C]:** a brief flicker. Your made things show as illustrated pages around you; costly, short.
- **Seq 2 [C]:** the **steam form**. You become pale-white fog and reform elsewhere nearby (information reconstruction). Hits pass through while you're fog.
- **Seq 1 [C]:** the **civilization scroll**. You become a towering being of layered depictions. Every made thing you carry or own nearby appears as a living illustration on the scroll and acts at once; Civilization powers are stronger.

## 7. Potions through the workshop

The branch decided "no potion recipes". This spine argues for reconsidering it, because canon has the pathway's **own work** in its ingredients:

| Seq | Canon supplementary ingredient | Where it comes from in this design |
|---|---|---|
| 8 | an ancient item with slight mystical power | an **Unearthed Relic** (§4 Seq 8) |
| 6 | a gear you polished yourself; a newly devised mechanical design drawing | **Polishing**; a **Blueprint** you drafted |
| 5 | a full set of lenses | made parts (crystal lens) |
| 4 | a core part of a Spirit of Machinery's construct; an item symbolising good fortune | a golem or doll part |
| 2 | a copy of your own work used by 100,000 people; thanks from 1,000 students | your **Apprentices' builds** (§4 Seq 2), scaled to a server |
| 1 | one of a civilization's finest mechanical creations; idols carved by your students | a **Miracle**-tier work; Apprentices' carvings |

So advancing as a Paragon would literally mean making things and teaching others to make them. Owner question Q5.

## 8. Acting for Seq 5–0 [O]

Canon gives no acting, so all of this is original. Each one rewards making and using made things, with a shadow side, like the branch's Seq 9–6 acting.

| Seq | Digest by | Shadow side |
|---|---|---|
| 5 | steering real sky events in a fight; naming a phenomenon; an Orrery protecting a place | studying the Blood Moon too long |
| 4 | a creation wins a fight or saves someone; feeding a living creation well; replacing part of yourself | starving a creation; filling a Gem with a villager |
| 3 | unmaking a defence; taking apart a natural artifact; reading a battlefield above your Sequence | Dissociating your own allies' work |
| 2 | an Apprentice builds your design; a tested target passes; learning something new at a glance | Creating stand-ins and letting them fade in others' hands |
| 1 | a settlement with your Works grows; rebuilding what someone else destroyed | Denial on your own people |
| 0 | the Apotheosis rite | |

## 9. Build order

1. **Fix the workshop's rules first:** Maker's Ceiling and Stakes (§3.2–3.3), then Resonance (§3.5) and Grades (§3.4), then make the dead affixes do something or remove them. These change balance for everything that follows.
2. **Batch A, the Library** (Seq 9–7 rework): Recall ring, the Library GUI, familiarity, Finds, Reverse-engineering, the Chemistry and Weak Point renames.
3. **Batch B, Seq 6 families:** Firearms and bullets, Axe, Bombs, Devices (placed vessels), Cannon, Messenger Whistle, two-core Machines with Balance.
4. **Batch C, Seq 5:** the sky-event calendar, the four abilities, Meteor Iron, Alignment, the Orrery.
5. **Batch D, Seq 4 living things:** Animate, Soul Lanterns, Gems, temperaments and feeding, dolls, golems, sentinels, Tracking Disk.
6. **Batch E, Seq 4 body:** prosthetics, Mechanisation, the incomplete Mythical Creature Form.
7. **Batch F, Seq 3:** Dissociation, Dissociate and Integrate on the bench, Environment Controller, Knowledge Spirit. The **Colossus** as its own later batch (new infrastructure).
8. **Batch G, Seq 2:** Creation from the Library, Principles and Principle Inlay, Analysis, Mentor and Apprentices, Learning, steam form.
9. **Batch H, Seq 1:** Civilization, Education, Compose, Civic Works, scroll form.
10. **Batch I, Seq 0:** Reality Knowledge, Inscribe, Shredder, Unlearnable designs, Mechanical Heaven, Uniqueness Construct, the rite.

**Suggested first release:** the rules (step 1), the Library, and Seq 6–4 (A–E). That is a complete "make things, then make them live" pathway. The Colossus, Space and Seq 2–0 follow.

## 10. Owner questions
- **Q1. Maker's Ceiling.** Two steps above the crafter's Sequence, excess power becomes extra drawback, no Auto-craft above it. Agree, or a hard refusal instead?
- **Q2. Resonance.** Is the carry budget the right lore-based limit, and should non-Beyonders tolerate one artifact or two?
- **Q3. The Library.** Replace Recall's tracking mark with the Library ring (keeping the glow as one mode)?
- **Q4. Mythical Creature Form.** Reverse the "none" decision for the three forms in §6?
- **Q5. Potions.** Reverse "no potions", with the pathway's own work as ingredients (§7)?
- **Q6. Starship and Space.** A real hostile dimension (6+ weeks), or a cheaper version: a high-flying ship whose "space" is a corrupting layer above the clouds?
- **Q7. Living artifacts.** Can a proud temperament refuse its holder's cast? How hard should starvation bite?
- **Q8. Apprentices.** May any pathway's players use a Teaching Bench, and at what ceiling?
- **Q9. Civic Works.** One of each per Illuminator, placed only inside a settlement (a village or a faction territory)?
- **Q10. Dissociate on natural Sealed Artifacts.** Recover the characteristic at Hell-level risk, or never recover it from the mod's hand-made Sealed Artifacts?
- **Q11. Renames.** Volatile Flask → Chemistry, Flaw Finder → Weak Point, and the pathway's json name → Paragon?

## 11. Risks
- **Power stacking.** Resonance is the budget for carried things. Dolls, Devices and the Colossus need their own per-Paragon caps on top of it.
- **Living artifacts acting on their own** must run on the cast framework (an ActiveCast or a carried trait), throttled, never a per-item tick.
- **Placed things** (Devices, Orreries, Civic Works, golems) need clear behaviour on chunk unload, owner logout and owner death, and must respect claims through `BlockOps` and `Protection`.
- **Creation exploits:** stand-ins made permanent through anvils, smelting, trading or hoppers; consumables valued by use. Everything Created carries a stand-in tag the whole game respects.
- **Library size:** it's per player and grows forever. Store it compactly as an attachment; cap familiarity entries per category.
- **The sky-event calendar** is server-wide state. Keep it rare enough to feel like an event, and sync it once per change, not per tick.
- **Denial, Restore and Mechanical Heaven** switch off other players' made things. They must be timed and visible, and they never destroy a core.

## Related
- [[Paragon Pathway]]
- [[Paragon Pathway Branch Review]]
- [[Seer Pathway Implementation Draft]]
- [[Face of the Arcane]]
- [[Creator's Hammer]]
- [[God of Steam and Machinery]]
- [[Mythical Creature Form]]
- [[Beyonder Characteristics]]
