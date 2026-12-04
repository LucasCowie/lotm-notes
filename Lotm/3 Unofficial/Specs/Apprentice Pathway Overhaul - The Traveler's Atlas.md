---
title: Apprentice Pathway Overhaul - The Traveler's Atlas
status: proposal (not approved, no code changed)
date: 2026-10-23
branch: overhaul
supersedes: "[[Apprentice Pathway Rework - The Thousand Doors]]"
aliases: [Door Pathway Overhaul, Apprentice Overhaul v2]
tags: [lotmcraft/spec, lotmcraft/pathways, lotm/pathway/door]
related: ["[[Door Pathway]]", "[[Apprentice Pathway (Mod)]]", "[[Apprentice Pathway Rework - The Thousand Doors]]", "[[Acting Overhaul - The Role and the Self]]", "[[ability-framework-v2]]", "[[Aspects v2 Proposal]]", "[[Authority Dominion and Aspect Stripping]]", "[[Spirit Vision Rework]]", "[[Faith Overhaul - Prayers and Anchors]]", "[[Sailor Pathway Rework - Walking Calamity]]", "[[Monster Pathway Rework - Fate Ledger]]", "[[Cosmos and Astral World - Plan]]", "[[Divination Overhaul - Divination Methods]]"]
---
# Apprentice Pathway Overhaul: The Traveler's Atlas

The second design pass for the Apprentice (Door) pathway. It builds on [[Apprentice Pathway Rework - The Thousand Doors]] (v1, 2026-10-22). v1 keeps its **code audit (§1)** and its **full visual plan (§10)**; this page does not repeat them. What is new here:
- two pathway-wide mechanics, **the Atlas** and **Getting Lost**;
- a full re-check of every Sequence against the official wiki's Abilities, Advancement and Misc pages;
- acting rewritten in the [[Acting Overhaul - The Role and the Self]] template;
- a fix for each conflict with the approved shared specs (Aspects v2, Authority Dominion, Divination, Spirit Vision);
- a set of canon Door Sealed Artifacts.

This is design, not an implementation spec. Numbers are left out on purpose.

Labels: **[C]** canon, **[A]** canon idea adapted to Minecraft, **[O]** original LOTMCraft content, **[kept]** an existing LOTMCraft ability that stays as it is, **[v1]** taken from v1 unchanged.

Contents: [[#1. What changed from v1]] · [[#2. Core idea]] · [[#3. Pathway identity]] · [[#4. Shared systems and rules]] · [[#5. Sequence by sequence]] · [[#6. Acting]] · [[#7. Rituals and apotheosis]] · [[#8. Divine Kingdom]] · [[#9. Mythical Creature Form and Worms of Star]] · [[#10. Sealed Artifacts]] · [[#11. Interactions and counterplay]] · [[#12. Visual effects]] · [[#13. Build order]] · [[#14. Owner questions]] · [[#15. Risks]]

> [!important] Build the world, not the novel
> **The rules we keep from canon:**
> - The Door pathway is **freedom of movement**: hard to trap, always finding a way out. Any build of it should feel slippery first and strong second.
> - It **records**: "I came, I saw, I recorded." Places, powers and people all go in the book. Copies are always weaker and never touch a Uniqueness.
> - It is the **Magician**: a distraction is half of every trick.
> - It belongs to the **stars**: astrology, starlight, Worms of Star, the Cosmos.
> - Its traps are **seals**, and every seal is a **door**: a cage has one exit, a maze still needs a door and a destination, a starlight seal is an illusory door merging into the target.
> - Its price is **getting lost**. Every canon Door item makes its user lose their way. The pathway does too when pushed.
>
> **Everything else is ours**, as long as it follows those rules.

---

## 1. What changed from v1

| Topic | v1 | v2 |
| --- | --- | --- |
| Destinations, links, recorded powers | Three separate ideas: Star Chart items, "mystical links" infrastructure, the Grimoire menu. | One book, **the Atlas**, with three chapters: Places, Pages, Links (§2.1). |
| Cost of mobility | Spirituality and cooldowns only. | **Getting Lost** (§2.2): overusing doors and teleports scatters your landings. A canon cost that never stops you outright. |
| Escape Trick and the Routine | The Routine gives a free Escape Trick charge. | Canon: Escape Trick needs a **distraction**. Any trick, prop or bright power arms it. The Routine is the combo layer on top. |
| Scribe copy strength | "Casts at the level it was shown at." | Wiki: it lands **between** the level shown and the page's tier (§5, Seq 6). |
| Self-Opening | A Seq 9 cleanse that costs health. | Cut at 9 (canon says it is near-suicide there). **Open the Self** at Seq 5: become ethereal for a moment and let a projectile pass. |
| Secret Keeping | Seq 4, full. | Seq 4 **distorts**, Seq 3 **blocks**. This matches the Divination overhaul ("no reading through a Wanderer+"). |
| Replication of authorities | From Seq 2. | It conflicts with Aspects v2 §5 (MIMICRY cannot copy Seq 2+ authority). v2 proposes one override, Seq 1+, suppressed (§4.3). |
| Position / Dimensional Sight | Pin by link. | Pin by link, and the target **feels the gaze** and can cut the link. This fixes the "killed from afar with no counter" report. |
| Clones and worms | Not capped. | Capped and owned (`CONTROLLED`, `Relations.owner`). This fixes the free-clone report. |
| Acting | Old Digestion/Immersion table for 4–0. | Full Acting Overhaul template for 9–0 (§6). |
| Sealed Artifacts | Only the Sealed Door. | Seven canon Door items, all sharing the "lost" side effect (§10). |
| Cut | Folklore Pages (moved to Later), Gas Transfer as its own mode (folded into Wind), Self-Opening at 9. | |

Still valid from v1 and not repeated: the bug list in v1 §1 (missing `starfall_impact.fx`, server-wide Seal Strengthening, wrong names in `apprentice.json`, the Telekinesis and Gravity scans), the systems table in v1 §3, and the whole of v1 §10 (visuals).

---

## 2. Core idea

### 2.1 The Atlas [A]
Canon Scribes use the soul as the pen and the spirit body as the paper. Canon Travelers draw star charts in spirit blood. Canon Position works through mystical links. v2 makes these **one book**: the Atlas. It is a menu bound to the Beyonder (it is their spirit body, so it can't be stolen or dropped). It grows with the Sequence:

| Chapter | Holds | Filled by | Used by |
| --- | --- | --- | --- |
| **Places** | Charted locations | Crystal Ball: Chart (7), Wandering (3) | Traveler's Door (5), Wandering (3), Doors to Anywhere (2), the Divine Kingdom hall (0) |
| **Pages** | Recorded powers and states | Record (6), state recording (4) | Casting copies (6), Replication once a page is understood (2) |
| **Links** | Mystical links to beings | Touching what they held, their blood, a successful divination, a chart drawn of them, Dimensional Sight | Traveler's Door to an ally (5), Dimensional Sight (2), Position (1) |

- **Tearing out a page** [O]: a Place or Link can be torn out as a physical page item and handed to someone. An ally holding your torn Place can follow your door. That page is lost from your Atlas until it is returned or redrawn.
- **Capacity** grows with Sequence and digestion. Places and Links have a soft cap: past it, the oldest unused entry fades. Pages keep the canon tiers (§5, Seq 6).
- **Links go stale.** A Link records the target as they were. If they conceal themselves after it was made, it still works until it is **cut** [C]: they break the item it was made through, get cleansed, or a higher Sequence severs it.
- **Chat input goes away**: Traveler's Door, Waypoint, Dimensional Sight and Position read the Atlas. The authority exemption that Position's chat teleport has today (`GateContext.authority()`, decided 2026-10-19) moves to the Atlas path unchanged.

Why one book: v1's three systems were the same verb ("record what you saw") in three places. One book gives the pathway a single thing to grow, and it makes "I came, I saw, I recorded" true from Sequence 7 to 0.

### 2.2 Getting Lost [C → A]
Canon Door items share one side effect: the user gets lost. The Master Key leaves its user lost in awkward places, the Circus leads its user astray, and Leymano's Travels leaves its user dangerously lost after each use. The Sequence 5 backlash pulls the body into the depths of the Spirit World. v2 makes this the pathway's pressure valve.
- **Disorientation** [A] is a hidden value that rises with each door, Blink and teleport in a short window and drains back quickly when you stop.
- While it is high, landings **scatter**: Traveler's Door arrives near the target, not on it, and Blink drifts sideways. At its peak, a door can drop you in the Spirit World for a moment before spitting you back out.
- **Positioning** (Seq 5) and **Position** (Seq 1) raise how much you can take before you scatter. A Key of Stars is almost never lost; an Apprentice who spams doors is.
- It never makes an ability fail and never deals damage. It costs **precision**, which is the right cost for a pathway whose strength is reaching exactly where it wants.
- Lost is also the pathway's **Remnant** and corruption flavour (§6, §9): compasses spin near you and doors open onto the wrong rooms.

### 2.3 Hard to hold [C]
Every Sequence adds one new way out, always through the **aspect clash** (SPACE against TRAP, BINDING, HELD and TELEPORT_LOCKED). Nothing is a hard immunity (Authority Dominion §0): a higher Sequence holds the Apprentice.

| Seq | New way out |
| --- | --- |
| 9 | Walls, webs, powder snow, burial (unless buried too deep: canon says it depends on the ground) |
| 8 | Escape Trick after a distraction |
| 7 | Takes others through walls; Escape Trick reaches further |
| 5 | Teleport suppressed? Blink still works in a small area [C] |
| 4 | Teleport bans show as **rusty doors** that can be forced; so can the illusory door a Judge uses to bar the Spirit World [C] |
| 3 | Breaks almost any barrier except special ones; Integrate survives hostile spaces |
| 1 | Never loses its own position |
| 0 | Only certain Great Old Ones can trap a Door [C] |

---

## 3. Pathway identity

Five threads (v1 §2) stay: **Passage, Performance, Record, Starlight, Seal**. Each Sequence advances at least two. The Atlas carries Record and Starlight, Getting Lost is Passage's price, and "every seal is a door" ties Seal back to Passage.

**Overlap guard** [v1, extended]:
- Not **Seer/Fool**: no grafting, marionettes or history. Astrology answers *where* and *what*, not *fate*.
- Not **Marauder/Error**: Scribe copies what it *sees* and pays a page; it never takes a power away.
- Not **Reader/White Tower**: copy-paste, not analysis.
- Not **Sailor**: never wind or lightning travel. The Sailor rework already says "Not Door" back.
- Not **Monster**: the Astrologer reads **sky signs** (Monster's Fate Schedule mentions Astrologer-type readers; see owner question 9), never fate threads.
- Knowing where (Places, Links, Dimensional Sight) is information. Reaching it (doors, Position) is authority. They stay separate abilities.

---

## 4. Shared systems and rules

### 4.1 Hooks into the approved specs

| Spec | Hook |
| --- | --- |
| [[Aspects v2 Proposal]] §4 | Door aspects: TRAP; SPACE, STAR, GRAVITY; TELEPORT, SEALING, BINDING, MIMICRY, DIVINATION. Tricks carry ILLUSION and break against REVELATION. STAR is stronger under open sky: Star Charts, Starfall and starlight seals are best outdoors at night. |
| [[ability-framework-v2]] | Rusty doors read `TELEPORT_LOCKED` and clash it (a SPACE + AUTHORITY hit breaks a lower lock, Aspects §5b). Maze = SUSPENDED, Exile and Symbolized = MARKED, Crushed = PERIODIC [kept]. Copies run at `max(seq, u)` (§2.4). Spirit World travel asks `Gate.TELEPORT` (§17). Clones and worms use `CONTROLLED` + `Relations.owner`. |
| [[Authority Dominion and Aspect Stripping]] | Door governs **SPACE**. Dominion from Seq 2: weaker SPACE casts near the holder lose power. Deprivation at Seq 0 strips SPACE in a zone. Door authority (Open/Close) is **suppression by Sequence gap**, never a hard switch. |
| [[Spirit Vision Rework]] | Apprentice is a Specialist (Spirit Vision from 9, layers one Sequence early). Worms of Star, concealed-space doors and Pins register with the reveal registry. The hidden Spirit Vision item can never be a Page. |
| [[Divination Overhaul - Divination Methods]] | Interference (7) and the Veil (4) fuzz threads. Become a Secret (4) and Wanderer+ (3) give "no reading". Concealment authority (0) is the **false answer** in the shared post-gate step. Apprentice divination affinity: Astrolabe and Locate. |
| [[Faith Overhaul - Prayers and Anchors]] | Hears prayers from Seq 3. No canon absent god, so the throne shows a pathway title. A bad prayer answer can be "a shove into the Spirit World", which is Door-flavoured. |
| [[Acting Overhaul - The Role and the Self]] | §6 below uses the §10 template. The **Trick Deck counts each mode as its own ability** for the §9 "once per ability per fight" baseline, so merging the items doesn't shrink acting income. |
| [[Cosmos and Astral World - Plan]] | Door is the Cosmos pathway. Wandering, the Seq 3/2/1 rituals and Astral Places are written to move there once it exists. |
| [[Sailor Pathway Rework - Walking Calamity]] | Dance of Thunder destroys information: it strips the Veil, Become a Secret, Pins and concealed-space doors, and unravels Symbolization and Conceptualization. Kneel stops Seq ≤3 Door teleports. These are the two hardest counters in the game, and they're intended. |

### 4.2 New infrastructure (flag to the maintainer)
1. **The Atlas** store: per-player Places, Pages and Links, plus torn-page items. It replaces v1's "mystical links" and "Grimoire" as separate systems.
2. **Disorientation**: one decaying value in cast data, read by the teleport helpers to scatter landings.
3. v1 §3 items 2–4 stay: the afterimage renderer, caster-only FX, and a local seal level that replaces the server-wide one.

### 4.3 The one rule override: Replication and authority
Aspects v2 §5 says MIMICRY can't record or copy Sequence 2+ authority hits. That rule is right for Scribe, Polymath and Faceless. Canon Replication, though, carries "Inconceivable" symbolism and **can** copy authorities (never a Uniqueness). Proposal:
- **Scribe (Record)** follows Aspects v2 as written: no Seq 2+ authority pages.
- **Replication**, from **Seq 1**, may replicate an authority it has *understood* (§5, Seq 2). It replicates at heavy suppression: the replica is clashed as if cast from a Sequence well below the caster, and Dominion of that authority's real holder suppresses it further.
- At **Seq 0**, authority replication runs at the caster's own Sequence. It can't copy another god's symbolism [C].
- The pathway's Uniqueness holder is not alerted [C]. If the holder **tuned** their power for you in advance, the replica is stronger [C].

This is owner question 1.

---

## 5. Sequence by sequence

| Seq | Name | Verb | Signature |
| --- | --- | --- | --- |
| 9 | Apprentice | slip | Door Opening, Way Out |
| 8 | Trickmaster | distract | Trick Deck, Escape Trick, the Routine |
| 7 | Astrologer | chart | Crystal Ball, Atlas: Places |
| 6 | Scribe | record | Record, Atlas: Pages |
| 5 | Traveler | travel | Traveler's Door, Blink, Positioning |
| 4 | Secrets Sorcerer | hide | Space Concealment, Transfiguration, Secret Keeping, Worms |
| 3 | Wanderer | wander | Wandering, Space Tearing, the One Exit cage |
| 2 | Planeswalker | replicate | Teleportation authority, Replication, Starlight Seals |
| 1 | Key of Stars | locate and seal | Position authority, Seals authority, Space Fragmentation |
| 0 | Door | open and close | Door authority, Omnipresence |

### Seq 9: Apprentice — *there is always a way out*
- **Door Opening** [C] *(Create Door rework, v1)*: knock on a wall people would still call a wall, and a door opens through it via the Spirit World. Carried items come along; other people don't. It fails on walls held by powers, and it respects claims and the destruction setting. Mundane locks open: iron doors and iron trapdoors open by hand.
  - **New limit** [C]: buried deep underground, the way out depends on the ground. Below a depth, or inside solid bedrock, no door forms.
  - Works even when cut off from the Spirit World [C]. It is the one door the cut-off weakness (§11) doesn't stop.
- **Way Out** [A] *(passive, v1)*: webs, powder snow and slows hold you for less time. Suffocating in a wall opens a door out instead of hurting you, on a cooldown.
- Ritualistic magic, Cogitation [kept]. Door Opening (right-click passive) [kept].
- *Cut from v1:* Self-Opening as a cleanse. Canon says doing it to yourself at this level is near-suicide, so it stays a taboo (§6) and comes back as Open the Self at Seq 5.

### Seq 8: Trickmaster — *the hand is quicker than the eye*
- **The Trick Deck** [A] *(v1)*: the tricks become one item with modes. Ten modes: Flash, Black Curtain, Fog, **Wind** (also moves gases: drag a potion cloud or smoke, canon Gas Transfer), Freezing, Electric Shock, Ignition, Tumble, Object Manipulation, Loud Noise. Each mode counts as its own ability for acting (§4.1).
  - **Loud Noise** [C] can be aimed to **fake an explosion** somewhere else: mobs turn toward it, and players hear it there.
  - **Object Manipulation** [C, v1]: short pulses (shove, yank, flip a lever at range), never a per-tick field.
  - **Ignition** [C]: a finger-snap spark at short range; keeps burning projectiles and smelting.
  - **Electric Shock** [C]: touch only. It reaches further when you or the target stand in water or hold metal (canon: it needs a conductor).
- **Escape Trick** [C] *(rework)*: canon Escape Trick shifts your position **after a distraction**. Any distraction arms it for a moment: a Deck trick, a thrown prop (snowball, egg, ender pearl), **or another Beyonder's flashy power near you** [C]. While armed, the next hit you take triggers it free: you vanish in smoke and leave an afterimage that mobs keep attacking. Unarmed, it still works from stored charges [kept].
- **The Routine** [O] *(v1, trimmed)*: three **different** tricks in a short window make a **Flourish**: the third is free and arms Escape Trick for longer. Repeating one trick back to back is "seen through", and each repeat is weaker.
- Acting tie-in: canon's "perform, fool, deceive" pays most when a trick makes a stronger target waste an attack (§6).

### Seq 7: Astrologer — *astrology is not all-powerful*
- **Crystal Ball** [C] *(v1; one item with modes)*:
  - **Recall**: your own recent footsteps appear as star-prints only you see, and your last death point is marked.
  - **Overlay**: lay two silhouettes over a being to reveal disguises, transformations and illusions. A higher-Sequence disguise resists.
  - **Chart**: write the place you stand on into **Atlas: Places**. It needs open sky (from Seq 5, the Spirit World also works). It is clearer at night and slower under cloud or rain (STAR, Aspects §5).
  - **Sky Reading** [A, new]: read the night sky for **world signs**: the moon phase and what it does to pathways, a coming Crimson Moon, the Starfall season, Astral barrier stages once they exist. This is the "Astrologer-type reader" Monster's Fate Schedule needs (owner question 9).
- **Fallible astrology** [C, acting made mechanic]: a Chart or Sky Reading drawn in bad conditions can be **slightly wrong**: a Place a few blocks off, a sign misread. The Astrologer is told the reading was "uncertain", never which part is wrong. This is canon's principle as gameplay, and Getting Lost makes it bite.
- **Spiritual Intuition** [C, v1]: a flicker at the screen edge when something aimed from out of sight, or a stronger Beyonder's ability, targets you. Checked once on cast, never scanned. Canon use: it tells you an object is dangerous or whose it is (holding an item from a stronger Beyonder gives a warning).
- **Divination Interference** [C, v1]: fuzzier threads for divination aimed at you.
- **Door Opening**: brings **companions** (anyone touching you) and opens a **peephole** (caster-only outlines beyond a wall) [C, v1]. **Escape Trick** reaches much further [C].
- Star Gazing, spirituality and divination boosts [kept].

### Seq 6: Scribe — *I came, I saw, I recorded*
- **Record** [C] *(v1, corrected)*: hold Record while watching an active power. Ink strokes flow from the caster to you; being hit or losing sight breaks the page. On success: "I came, I saw, I recorded." Passive powers can't be recorded [C]. Seq 2+ authority hits can't be recorded (Aspects v2 §5).
  - **Willing teachers** [A]: a power an **ally casts for you to record** (the ally consents through a short prompt) records more easily and more reliably. Canon Scribes are trained this way by their families.
- **Atlas: Pages** [C]:
  - Three canon tiers: **Seq 9–7**, **Seq 6–5**, **Demigod**. Many slots in the lowest tier, fewer in the middle, one or two Demigod pages. The proportions are canon; slots grow with digestion.
  - **Copy strength** [C, corrected from v1]: a page casts **between** the level it was shown at and its tier. A low power shown by a strong caster comes out stronger than the tier, weaker than the show. Strength falls with tier: low powers come out almost whole, mid powers at more than half, Demigod powers at half or less.
  - **Success**: certain for low powers, uncertain for Demigod ones (canon: many tries may fail).
  - Each page is used up on cast. From **Seq 1** pages are unlimited [kept].
  - **Grey Ink** [O, v1]: copies look like the original drawn in grey-white ink with star flecks.
- **Scribe's Swell** [C, backlash flavour]: overfilling a tier (recording into a full tier) gives a short backlash: the head throbs and the body blurs into cells (nausea, slowness), with a whisper of Mr. Door's ravings. It never kills; it's the canon warning sign.
- Copy success rates by Sequence difference [kept].
- *Moved to Later:* Folklore Pages (v1). It's a good idea, but it is its own system.

### Seq 5: Traveler — *never lost*
- **Traveler's Door** [C] *(v1, Atlas edition)*:
  - Destinations: an **Atlas Place**, an **Atlas Link** (an ally), or an anchored Worm of Star (4+).
  - A short **transit** through the Spirit World in which you still see the real world faintly. Longer trips take longer [C]. Anyone touching you comes along [C].
  - A teleport lock or a cut Spirit World link makes the door **bounce** back to the start. Cut off, you can choose to **linger** in transit: hidden, unable to act [C].
  - "Instant" stays as a costlier mode [kept].
  - It adds to **Disorientation** (§2.2). Chained trips scatter.
- **Blink** [C, kept]: short hops with afterimages. **Teleport suppressed? Blink still works in a small area** [C]. This is the pathway's last-ditch move against locks.
- **Positioning** [C] *(passive, v1)*: you always know where you are, and you can take much more Disorientation before you scatter. Mazes, Rob Position and disorientation effects are weaker on you. A star-needle points to your Places. Canon caveat: it is limited by your own sense of direction, so it never shows a map.
- **Open the Self** [C] *(new; canon "open the body to become ethereal")*: open your own body for a moment and a projectile or a single blow passes through. Short window, cooldown. Sneak-casting it outside combat is the old Self-Opening: it opens a wound that bleeds out a poison or wither effect at a health cost. It is safe now that you're strong enough.
- **Invisible Hand** [kept, C], Blink Afterimage [kept], Hand Concealment [kept].
- **Pages**: the Demigod tier holds up to **four** pages at close to Sequence 4 strength [C, corrected].

### Seq 4: Secrets Sorcerer (Demigod) — *a secret is a space only you can enter*
- **Space Concealment** [C] *(Concealed Space, reworked to canon)*: cut an area off into a hidden space. **Every concealed space has exactly one door, placed by you**, as an exit or as a window to look out [C].
  - Trap enemies in combat: they must find the door. **You can dismiss the space faster than anyone can walk out of it** [C].
  - Concealed Bundle [kept] = the canon pocket-space item (a bag holding a room). It needs **recharging** with spirituality or its contents spill into the Spirit World, and Sealed Artifact side effects inside still reach the wearer [C].
- **Transfiguration** [C] *(Door Mirage rework)*: become layers of illusory doors with the true body in another space. **Each destroyed layer hops you to the next** [C] (canon: a Sorcerer outlasted a homing spear this way). Doors take **varied looks**: stone, iron studs, a fist-sized hole, carved patterns. Homing attacks lose you for a layer at a time instead of hitting.
- **Exile** [C, kept, refined]: illusory doors throw the target into space-time turbulence for a short time. It returns **through the same door**, and only whole if it survives the turbulence [C]. The door stays visible: stand at it to greet them.
- **Secret Keeping** [C] *(moves here from Seq 0, partial)*:
  - **Veil** (toggle): divination, tracking and intuition aimed at you are **distorted** (fuzzier threads, not blocked), and nearby conversation can't be overheard by Beyonder hearing.
  - **Become a Secret**: shatter your Crystal Ball. For a short time you can't be targeted by aimed abilities, divined, or seen by Spirit Vision. Attacking ends it. You must remake the ball.
  - Full blocking comes at Seq 3 (Divination overhaul). The name block stays at Seq 0.
- **Starry Eyes** [C]: illusions break for you **after a short look**, not instantly. Intuition warns of Demigod illusions, also not instantly.
- **Rusty doors** [C]: teleport bans and a Judge's barred Spirit World door appear to you as rusty doors that you can force at a cost. This is a clash: higher Sequences hold.
- **Blink State** [kept, C]: canon's burst of fast casting comes from the worms acting separately, so it costs Worms of Star. It dodges mental attacks briefly (Virtual Persona, Charm).
- **Record a state** [C]: write a **state** you see (a buff, a transformation, an Abomination's form) into a Demigod page. Casting it **puts the state on you**, flaws included. Canon: a Sorcerer recorded an Abomination's state, and his arm mutated and spread madness around him. Powerful states are dangerous pages.
- **Worms of Star** (§9). Angel-tier pages open, much weaker [C].

### Seq 3: Wanderer (Saint) — *the Spirit World no longer holds them*
- **Wandering** [C/A, v1]: open a starlit door to another dimension without a portal (Overworld, Nether, End, Spirit World), to an Atlas Place there. When the Cosmos exists, this is how Door reaches it, **ferrying** others (Cosmos plan question 6: yes, at a cost per passenger).
- **Space Tearing** [C, v1]: touch-range tear. The space **collapses gradually** [C], growing from the touch point into a space-time storm. The existing `SpaceTearEntity` stays.
- **Space Integration** [C]: the passive stays [kept]. **Integrate** (active, v1): adapt to a hostile space for a while (no drowning, no lava burns, slow fall in the void).
- **One Exit** [C] *(Spatial Cage mode)*: seal an area so everything inside can leave only through **one door you place**. Canon: a Wanderer bracelet walled a target in on every side but one and cut off her mirror escape. It also blocks other teleports out unless they beat your Sequence.
- **Secret Keeping, full** [C/A]: "no reading" for divination aimed at you below your Sequence band (Divination overhaul).
- Door Opening breaks almost any barrier except those that declare themselves **special** through a trait [C, v1]. Hears prayers within a range [C]. Masterful Wandering [kept].

### Seq 2: Planeswalker (Angel) — *a step, and you are elsewhere*
- **Teleportation authority** [C]:
  - **Rapid Blinking** [kept, capped]: blink so fast you're in several places at once (clones). Clones are owned (`CONTROLLED`) and **capped**, which fixes the free-clone report. A constant blink also shrugs off charm-type control [C].
  - **Doors to Anywhere** [C, v1 + canon]: doors to the **Underworld** (existing `UNDERWORLD` mode), to **deep space** (a pocket starfield for a few seconds; a cruel trap and a refuge), and to a **dream**. A dream door you can't enter still works as a **channel**: speak or send a small effect into a sleeping player's dream [C]. With a Mirror World later, a door there too, with or without a mirror.
  - **Starlight Procession** [C, v1]: a group walks a starlit road toward an Atlas Place.
- **Replication** [C] *(Replicate rework)*: a Page used enough times becomes **understood** (the page turns gold). Understood powers replicate **without a page**: a cooldown instead, always weaker than the original. Powers that passively change a state are hard to understand [C].
  - **Scene replication** [C]: replicate a scene you charted to **arrive** there (an instant Traveler's Door to a Place you've stood in many times). Moving whole buildings is out of scope.
  - **Person replication** [C, kept as a mode]: re-create a person you've recorded, using one of their powers once. This is the entity Replicate, folded in.
  - Authorities: from Seq 1 (§4.3). Never a Uniqueness.
- **Starlight Seals** [C, v1]: a starlight ring, drawn as **layered illusory doors merging into the target** [C], seals one concept: Teleport, Flight, **Hearing** (protects an ally from sound-borne madness, canon), Healing, or all abilities of one Sequence [kept]. Each is a gate the seal imposes.
- **Miniaturize** [C, v1 + canon]: the target or area becomes a **toy in a snow-globe** item. Toys move stiffly, like wind-up toys [C].
  - Information-form and self-resurrecting beings can escape it [C]: anything turned into information (Symbolization, a Sage form) or that can die and return breaks out.
  - Living toys must be freed within a day. If not, mobs are changed for good. Players are released with heavy sanity loss instead (no permanent player harm, owner question 5).
  - One region at a time [C]. Seq 3+ can resist [C]. The destruction setting and claims apply.
- **Dimensional Sight** [C, kept + fix]: a circular veil showing an **Atlas Link** target. **The target feels watched** (an intuition flicker that a Seq 7+ can trace back) and can **cut the link** by breaking it (§2.1). Acting through the sight stays [kept], but at a cost per cast and with Sequence suppression. This fixes the "killed from afar with no counter" report.
- Symbolization [kept], Unsealing [kept, back as an item]. **Dominion** over SPACE begins (§4.1). **Mythical Creature Form, full** (§9).

### Seq 1: Key of Stars — *nothing is lost to the one who holds the key*
- **Position authority** [C]:
  - **Pin** a target through an Atlas Link. Canon look: starlight forms a dreamlike **key that points** at them. Concealment made **after** the link was made doesn't stop it, until the link is cut [C]. Spectator psychological invisibility and Seq 0–1 concealment still block it [kept].
  - The pinned target **knows** they've been found (a key-shaped glint at the edge of their sight). Being located should feel like being located.
  - Act on a pin: **Fetch** (bring them), **Go** (go to them), **Seal Position** (no teleport or long movement), **Rob Position** [C] (displaced; compasses spin; their beds, Places and waypoints don't work for a while; their **Disorientation** spikes, so their own teleports scatter).
  - **Anchor** [C]: Seal Position on a fleeing being keeps it anchored to reality. Teleport, Spirit World and dimension escapes fail while it holds. Door counters other movement pathways.
  - Never loses its own position: Disorientation barely affects a Key of Stars.
- **Seals authority** [C]:
  - **Space-Time Maze** [kept, C]: canon says the maze **still needs a door and a destination**. Cast it on a doorway (any door block, your door, a concealed-space door). Its exit is pushed as far away as it can be, inside a starry dark with no paths.
  - **Seal Possibility** [C/A, v1]: on an ally, seal away the next killing blow (once, long cooldown). On an enemy, seal away escape for a while.
  - **Starlight Barrier** [C] = Protective Seal [kept]. It repairs itself, and its seals grow stronger the longer they hold.
  - **Seal the battlefield** [C/A, new]: seal one **rule** in an area for a short time: no flight, no healing items, no ender pearls, no summoning. One rule at a time. The area is a SEALING zone (framework E3).
- **Space Fragmentation** [C, kept, look updated]: canon splits the Key into **nine figures**, each with a coloured planet behind it pulling gravity its own way. The existing fragmentation clones become planet-backed figures, and the gravity pull comes from them.
- Gravity Manipulation [kept, smaller and slower, v1], Starfall [kept, O], Gravity Resistance [kept]. Dimensional Sight follows targets between dimensions [C].

### Seq 0: Door — *every door in the world*
- **Door authority** [C, v1]: over a huge area, for a time.
  - **Open**: every door, gate and trapdoor opens, seals weaken, and teleport bans break. Concealed spaces show their doors.
  - **Close**: every door locks, nothing teleports in or out, portals go inert, seals strengthen, and **Sealed Artifacts in the area can't be activated** [C]. This replaces server-wide Seal Strengthening with a local, timed effect.
  - Both are **suppression by Sequence gap** (Authority Dominion §0). A descending True God breaks them, given time [C]. Claims are respected.
- **Space** [C]: Collapse (outline a target in a starlight oval and tear; the space folds; canon Amon) as a Conceptualization-tier strike. **Deprivation** strips SPACE in a zone (Authority Dominion §5).
- **Omnipresence** [C]: the limit of Blink. Rapid Blinking clones at full strength with their own health [kept]. It's a state, not an authority.
- **Concealment authority** [kept, C]: Door Concealment, plus the Secret Keeping name block (things about it can't be spoken of directly). Divination aimed at a Door gets a **false answer** (Divination overhaul).
- **Replication** [C]: understood authorities replicate at the caster's Sequence (§4.3). It can't copy another god's symbolism.
- **Position** [C, hook]: Position reaches into fate as the "Beacon of Destiny". It hooks into Monster's Fate Ledger if that lands; otherwise it's flavour.
- **Conceptualization** [kept, C]. Gamma Ray Burst and Door Layering [kept, O]. Honorific Name [O, until canon gives one]. **Divine Kingdom** (§8). **King of Angels buff** [O, v1]: Star-Flecked Cane. Charts never fail or scatter, and Traveler's Door has no transit time.

---

## 6. Acting

Template: [[Acting Overhaul - The Role and the Self]] §10. **Principle** is [C] where the wiki has an acting method (9, 8, 7, 6) and [O] from the Sequence name above that. Seq 9–5 Upright acts are already in code (`ApprenticeActingPlan.txt`) and are kept. The rows below **add** to them. ★ marks acts that pay more against stronger targets (Stakes, §3.3).

**Seq 9 Apprentice**
- **Principle** [C]: don't flaunt superiority; accept how small your strength is; keep learning.
- **Upright**: [kept] + escape a fight you'd lose through a wall★ · learn a ritual you haven't performed · open a lock for someone else.
- **Reversed**: open walls to show off · walk into a fight to prove you can always get out.
- **Taboo**: opening your own body (canon: near-suicide at this level).
- **Remnant**: faint knocking from inside walls; locks click open by themselves.

**Seq 8 Trickmaster**
- **Principle** [C]: perform, fool others, deceive.
- **Upright**: [kept] + make a stronger enemy waste an attack on a trick★ · finish a Flourish in front of witnesses · fake an explosion that draws a mob off.
- **Reversed**: trick allies for fun · repeat one trick until it's seen through.
- **Overflow**: the Routine. Past its pacing, you can't stop performing.
- **Remnant**: stage-smoke puffs; a card flickers in your hand.

**Seq 7 Astrologer**
- **Principle** [C]: remember that astrology is not all-powerful.
- **Upright**: [kept] + chart under a clear night sky · act on an "uncertain" reading carefully and survive · read a world sign before it happens.
- **Reversed**: trust a reading over what you see · chart obsessively in bad weather.
- **Taboo**: acting on a reading marked uncertain as if it were certain (canon principle; it costs digestion when it goes wrong).
- **Remnant**: star-specks in the corners of your vision.

**Seq 6 Scribe**
- **Principle** [C]: record every kind of Beyonder power, local custom and folklore, and what the world doesn't yet understand.
- **Upright**: [kept] + record a power from a stronger Beyonder★ · record a power you've never seen before · let a willing teacher fill a page.
- **Reversed**: record the same power again and again · steal a page from a fight you shouldn't be in.
- **Overflow**: Record. Past its pacing, you stop fighting to watch.
- **Remnant**: grey ink stains on your hands; whispered page-turns.

**Seq 5 Traveler**
- **Principle** [O]: never be lost; keep moving.
- **Upright**: [kept] + chart a Place in a new biome or dimension · bring a companion home through the Spirit World · arrive exactly, no scatter, after a long trip.
- **Reversed**: spam doors until you scatter · leave companions behind.
- **Taboo**: getting lost on purpose (lingering in transit to hide from your own fights).
- **Remnant**: your compass spins near you; footsteps sound from the wrong direction.

**Seq 4 Secrets Sorcerer**
- **Principle** [O]: a secret is a space only you can enter. Keep yours.
- **Upright**: stay Veiled while a stronger Beyonder searches for you★ · hide a valuable in a concealed space · trap an enemy in a concealed space and let them find the door.
- **Reversed**: hide from allies and friends · Become a Secret when nothing threatens you.
- **Overflow**: Transfiguration.
- **Taboo**: telling a secret you keep (revealing your concealed space's door to a non-ally).
- **Remnant**: small doors drawn in frost on nearby windows; a worm-glow under the skin.

**Seq 3 Wanderer**
- **Principle** [O]: the Spirit World no longer holds you. Don't let anything else.
- **Upright**: chart a Place in a new dimension · survive a hostile space with Integrate · answer a prayer.
- **Reversed**: never stay anywhere (never rest near your bed or spawn) · leave your own fights by door.
- **Overflow**: Wandering.
- **Remnant**: you smell other worlds: Nether ash, End dust.

**Seq 2 Planeswalker**
- **Principle** [O]: every place is one step away; every power can be understood.
- **Upright**: understand a page (turn it gold) · free a toy in time · bring a group somewhere by Starlight Procession.
- **Reversed**: keep living toys past their day · replicate one power over and over.
- **Taboo**: making a player's toy permanent (canon would allow it; the role forbids collecting people).
- **Remnant**: snow-globe glitter; a ticking like wind-up toys.

**Seq 1 Key of Stars**
- **Principle** [O]: nothing is lost to the one who holds the key.
- **Upright**: find a concealed target through a Link★ · seal a dangerous being · anchor a fleeing being.
- **Reversed**: rob the position of the harmless · seal allies "for their safety".
- **Overflow**: Pin.
- **Remnant**: a faint key-shaped glint follows people you've Linked.

**Seq 0 Door**
- **Principle** [O]: open what should be open; close what should be closed.
- **Upright**: bring followers through your doors · hold a seal against a strong being★ · keep your kingdom's doors.
- **Reversed**: close every door around you and stay inside · open seals that should stay shut.
- **Overflow**: Door authority.
- **Remnant** (Seq 0 never fully digests): doors in the world turn toward you as you pass.

**Pre-acting** (Acting §3.4): every Upright act banks before drinking except Seq 0's (you need the authority). **Role bleed** (§5.3): near the top of Immersion, Seq 4–3 switch the **Veil** on by themselves, and Seq 2–0 start **Rapid Blinking** in calm moments.

---

## 7. Rituals and apotheosis

Each ritual must be doable with the powers of the Sequence below. Results are tiered (Acting §7.2).

| Into | Canon | LOTMCraft version | State |
| --- | --- | --- | --- |
| 5 | Four coordinates deep in the Spirit World guide you home | **[v1]** Four Atlas Places charted in the Spirit World, far apart and in four different kinds of terrain. On advancing, the potion flings you into the Spirit World and the four Places pull you back. Fewer than four: you come back **lost**, somewhere far and random, with Disorientation maxed. | exists, adjust |
| 4 | Seal a hostile Demigod creature, with little outside help | **[v1]** Seal a demigod-level hostile. **Less outside help = better tier** [C]: solo is the top tier, and each helping player lowers it. The finished seal becomes a **Sealed Door** (§10). | exists, extend |
| 3 | Find three Astral World projections in the Spirit World, enter their scenarios, record everything | **[v1]** Star-Fallen Scenes: Sky Reading finds a projected scene, and entering it opens a short pocket-space trial. **Record must run to the end without a break** [C: "record everything without forgetting"]. Moves to the real Astral World later. | new |
| 2 | Leave legends at 9 places off this planet | **[v1]** Nine Legends: witnessed feats (`FaithUtil`) at 9 far-apart places of different kinds. Off-planet places replace them once the Cosmos exists. | new |
| 1 | Land on a heavy rotating planet that emits signals, build links with it | **[v1]** The Beacon: a signalling meteorite (Sky Reading senses it). Stand on it through a night and write it into **Atlas: Links** three times from far away. | new |
| 0 | Break free of a True God's seal or banishment | **[v1]** Break the Seal: be sealed at Seq 0 strength (or the singleplayer maze-prison trial) and escape by your own power. | new |

**Potion ingredients** [C]: the wiki gives full formulas for all ten Sequences ([[Door Pathway]]). Two canon formulas match v2 mechanics and are worth keeping exact: the Seq 5 potion needs **a star chart drawn with spirit blood** (a torn Atlas Place page, §2.1), and the Seq 2 potion needs **a Worm of Star, a Worm of Time and a Worm of Spirit** (your own separated worm counts for the first).

**Apotheosis: All Doors Open** [C/A, v1]. Standing in a doorway, the ascendant opens every door: doors swing open, Sealed Artifacts stir, and seals weaken in loaded chunks near players. It ends with a starlight door, the seed of the kingdom. On failure the body splits into Worms of Star and scatters into the Spirit World.

---

## 8. Divine Kingdom: The House of Doors

[v1 §7, kept] A rules-based pocket kingdom [C]: the **Hall** (an endless corridor with a door to every **Atlas Place** the owner holds; keyholders hold a torn Hall page), **Replicated Rules** (rules from *understood* powers, enforced on everyone inside except the owner and keyholders), and **the Lock** (keyless intruders loop back to the Hall). Seq 0 only; partial **Room** at Seq 1. Can't be stolen, scribed or grazed (`isDivineKingdom`). Walking out the entry door always works, so no one is soft-locked.

v2 addition: the Hall **is** the Atlas made walkable, so the owner's charting during their whole climb furnishes their kingdom.

---

## 9. Mythical Creature Form and Worms of Star

**Worms of Star** [C] *(v1, plus canon fixes)*:
- The meter stays. **Separate Worm** makes real worm entities: small glowing insects curled like doors. They're **owned and capped**. Each has a Spirit Vision reveal entry.
- Uses:
  - **Anchor** [C]: build a worm into a **fixed-destination door**. Canon: a plain wooden door that always opens onto one place. Place a door block, feed it a worm, and it becomes a permanent two-way door to an Atlas Place. This answers the "permanent offline space at high Sequence" request. From Seq 4 one anchored door; more at 2.
  - **Sponge** [C]: mental attacks spread to nearby worms first. Canon caveat: it works well only with a mental power backing it, so it's strong with a Pages copy of a mental defence and weak alone.
  - **Fast cast** [C]: Blink State's burst comes from worms acting on their own (§5, Seq 4).
  - **Sacrifice** [C]: a killed worm leaves a **Star Worm Shard** (charm and Beyonder-bullet material) at the cost of spirit-body damage.
- `WORM_STARVED` stays true damage that bypasses totems (owner decision 2026-10-16). Worms regrow by digesting Door characteristics [C]. The cooldown use stays [kept].

**Mythical Creature Form** [v1 hook]: `INCOMPLETE` from Seq 4 (the body breaks into worms that dodge one blow each), `FULL` from Seq 2 (the door-and-worm giant). Hits carry `Aspect.MYTHICAL`. Pinnacle: a figure inside nested star-doors like a key in a lock.

**Corruption** (`ApprenticeCorruption`), all Getting Lost:
- low: Disorientation drains slower;
- mid: doors open onto the wrong place, sometimes letting a Spirit World creature through;
- high: worms crawl out of your skin (losing worms); at the full moon you hear Mr. Door's ravings (canon Abraham imagery; flavour only);
- end: the body slips into the depths of the Spirit World (the Seq 5 backlash made permanent).

---

## 10. Sealed Artifacts

Canon Door items share two traits worth keeping: they make the user **get lost**, and Abraham-made ones carry a **full-moon link to Mr. Door**. All of these are [C] items adapted [A]. Each feeds the wielder's **Disorientation** (§2.2), so even non-Apprentices feel the pathway's price.

| Artifact | Canon grade / Seq | Ability | Activation | Side effect |
| --- | --- | --- | --- | --- |
| **Master Key** | Grade 3, Seq 9 | Opens mundane locks and opens a passage through a wall (Door Opening for anyone) | Use on a door or wall | Each use, the next teleport or respawn lands you somewhere awkward nearby; full-moon whispers |
| **Circus** (white glove) | Grade 3, Seq 8 | Wind, fog, flash, a freezing touch, door-opening (a mini Trick Deck) | Gesture modes | You lose your way: compass and map spin while worn |
| **Leymano's Travels** (notebook) | Grade 2, Seq 6 | Lets **anyone** record a witnessed power for one use (a small external Atlas: Pages) | Hold open while watching | Dangerously lost after each use, unless your **blood is smeared on the cover** (a blood-binding ritual, canon) |
| **Traveler Bracelet** | Mystical item | Five stones, one Spirit World trip each | Pull a stone, say "Door" (keyword use) | After three uses, a permanent full-moon link to Mr. Door (madness pulses at the full moon) |
| **Traveler Robe** | Grade 2, Seq 5 | Pull the door-shaped emblem to Traveler's-Door to a Place | Use | Tightens with each use (stacking slowness and suffocation until taken off to rest) |
| **Magician's Traveler's Bag** | Seq 4 | Concealed Bundle as an item for anyone | Open | Needs recharging or the contents spill into the Spirit World; side effects of artifacts inside still reach the wearer |
| **Staff of the Stars** | 0-62, Seq 2 | Teleport to any Place you picture; re-create an imagined power once | Use while picturing (select a Place or Page) | You must keep your mind empty: casting other abilities while holding it can **misfire** the staff (canon: a misunderstood Lightning Storm turned its user into a frog); it sometimes teleports away on its own |
| **Sealed Door** [O] | from the Seq 4 ritual | Holds the creature you sealed; releases it once on whoever stands before it | Open | Leaks a side effect matching what's inside (canon: the Devil's Oil Painting holds sealed demigods) |

Grades follow the existing Sealed Artifact system. Grade 0–1 artifacts are rare world loot, never crafted.

---

## 11. Interactions and counterplay

All rules live in `ApprenticeRules`, keyed by aspects and trait families, and never name a pathway. Allies are filtered before every applier, and the shadow world never interacts with anything outside it.

| Against | Interaction |
| --- | --- |
| Teleport locks | Rusty doors (4) clash them; Blink still works in a small area (5); higher Sequence wins. |
| Illusions, disguises | Overlay (7), Starry Eyes (4) after a short look. Tricks themselves are ILLUSION and break against REVELATION. |
| Divination | Interference (7) fuzz, Veil (4) distort, Become a Secret (4) and Wanderer+ (3) no reading, Door (0) false answer. |
| Traps, cages, mazes | Way Out (9), Positioning (5), Integrate (3), Anchor-proof only above your Sequence. |
| Information destruction (Sailor's Dance of Thunder) | Strips the Veil, Become a Secret, Pins, concealed-space doors and Atlas Links made through the target; unravels Symbolization and Conceptualization. |
| Kneel (Sailor 0) | Door Seq ≤3 can't teleport. Door Opening and Blink in a small area still work. |
| Seals from others | Unsealing (2), Door: Open (0). |
| **Being located by Door** | The target feels Dimensional Sight and Pins and can cut the Link (break the item, cleanse, conceal at a higher Sequence). Psychological invisibility blocks Position. |
| **The Apprentice's weaknesses** | **Cut off from the Spirit World**: Traveler's Door bounces and Wandering fails (Door Opening and small Blinks still work). **Getting Lost**: pressure makes them imprecise. **Copies run dry**: Pages are used up until Seq 1. **Low Sequences are fragile**: they win by not being there. |

---

## 12. Visual effects

v1 §10 is the visual plan and stays in full: palette, the `door_open`/`trick_card`/`glyph_ring`/`ink_strokes`/`afterimage`/`space_crack` kits, the per-ability table and the priority order. v2 adds only:

| New | Type | Look |
| --- | --- | --- |
| Getting Lost (scatter) | event, caster | Landing spot smears a few blocks; a brief compass-spin icon. No world particles. |
| Atlas: Place written | event | v1 `chart_draw` constellation folds into a page. |
| Atlas: Link made | event, caster | A thin star-thread from the item to the Atlas, then gone. |
| Pin felt by target | event, target only | A key-shaped glint at the edge of the screen. |
| Transfiguration layers | event | v1 `door_layers`, but each layer a different door style (stone, studded iron, hole, carved). |
| Starlight Seal | state | v1 `glyph_ring`, plus illusory doors that fly in and merge into the target. |
| Space Fragmentation | entity | Nine figures, each with a small coloured pixel planet behind it. |
| Anchored worm door | entity FX | A worm-glow outline around the door block's frame. |
| Open the Self | event | The body goes translucent along a vertical slit for a few ticks. |

---

## 13. Build order

1. **v1 fixes** (v1 §1 list), `apprentice.json` names, number-free descriptions.
2. **Acting 9–0 rows and rituals 3–0** (§6, §7). Progression past Seq 4 is broken without them.
3. **The Atlas** store and torn pages; **Disorientation**. Chat input is removed only once the Atlas covers the same cases.
4. **Low Sequences 9–6**: Door Opening depth limit, Way Out, the Trick Deck with distraction-armed Escape Trick, Crystal Ball (Recall, Overlay, Chart, Sky Reading), Record with corrected copy strength and willing teachers.
5. **Seq 5–4**: Traveler's Door on the Atlas, Positioning, Open the Self, Space Concealment's one-door rule, Transfiguration layer hopping, Secret Keeping (partial), rusty doors, Record a state, worms as owned entities and anchored doors.
6. **Seq 3–2**: Wandering, gradual Space Tearing, One Exit, Integrate, Replication (understood pages, scenes, persons), Doors to Anywhere with dream channel, Starlight Seals, Miniaturize globe, Dimensional Sight fix, capped Rapid Blinking.
7. **Seq 1–0**: Position with Anchor and felt Pins, Seal the battlefield, Maze-needs-a-door, Door authority, Collapse.
8. **Sealed Artifacts** (§10), Divine Kingdom, apotheosis.
9. **Later**: Mythical Creature Form, Folklore Pages, Cosmos versions, King of Angels buff.

VFX: v1 §10.5 priority runs alongside. The v2 additions land with the step that introduces each mechanic.

---

## 14. Owner questions

1. **Replication and authority** (§4.3): allow Replication to copy *understood* authorities from Seq 1 at heavy suppression, as one exception to Aspects v2 §5?
2. **The Atlas**: replace chat input entirely, or keep chat as a fallback during migration?
3. **Getting Lost**: is a precision cost (scatter) acceptable instead of more cooldowns?
4. **Trick Deck**: merge into one item (each mode counts separately for acting), or keep separate items?
5. **Miniaturize**: permanent for mobs only, sanity loss for players?
6. **Anchored worm doors** as permanent two-way doors from Seq 4: how many, and should they survive the owner logging off? (Discord asked for permanent offline spaces.)
7. **Seal the battlefield** (Seq 1): which rules are on the list?
8. **Sealed Artifacts** (§10): add all eight, or start with the Seq 9–5 ones?
9. **Sky Reading** for Monster's Fate Schedule: confirm Apprentice is the Astrologer-type reader (Monster Q8).
10. **Willing teachers**: should consensual recording also work across factions or only between allies?

---

## 15. Risks

- **Scope.** Steps 1–4 deliver most of the felt change. The high Sequences already have plenty.
- **Atlas migration.** Removing chat input touches Traveler's Door, Waypoint, Dimensional Sight and Position at once. Keep the authority exemption path identical and migrate one ability at a time.
- **Mobility abuse.** Door Opening, Way Out, Master Key, peepholes and anchored doors are claim and base-raid risks. Everything goes through `BeyonderUtil` block checks, claims and the destruction setting (the Discord report says Blink and Freezing ignore them today).
- **Scatter griefing.** Disorientation must never put a player inside blocks, in lava or in the void. Scatter picks safe spots only.
- **Copy creep.** Pages, Replication and Record a state all copy. Copies stay weaker, page-limited until Seq 1, and blocked from Seq 2+ authority except through §4.3.
- **Control stacking.** Seal Position, Seal Possibility, Starlight Seals, One Exit, the Maze and Seal the battlefield all hold. A shared hold-immunity window is likely needed.
- **Counterplay visibility.** Felt Pins and felt Dimensional Sight are the main fairness fixes; they must ship with Position and Sight, not after.
- **Area effects.** Door: Open/Close and the apotheosis touch many blocks. Limit them to loaded chunks near players, spread the work over ticks, and respect claims.

## Related
[[Door Pathway]] · [[Apprentice Pathway (Mod)]] · [[Apprentice Pathway Rework - The Thousand Doors]] · [[Acting Overhaul - The Role and the Self]] · [[ability-framework-v2]] · [[Aspects v2 Proposal]] · [[Authority Dominion and Aspect Stripping]] · [[Spirit Vision Rework]] · [[Divination Overhaul - Divination Methods]] · [[Faith Overhaul - Prayers and Anchors]] · [[Sailor Pathway Rework - Walking Calamity]] · [[Monster Pathway Rework - Fate Ledger]] · [[Cosmos and Astral World - Plan]]
