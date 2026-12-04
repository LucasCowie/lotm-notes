---
title: Spirit Vision Overhaul - The Layers of the Soul
status: proposal (not approved, no code changed)
date: 2026-10-23
branch: overhaul
supersedes: "[[Spirit Vision Rework]]"
aliases: [Spirit Vision v2, Spirit Vision Overhaul]
tags: [lotmcraft/spec, lotmcraft/perception, lotm/terminology]
related: ["[[Spirit Vision]]", "[[Soul]]", "[[Cogitation]]", "[[Spirit World]]", "[[Divination Art]]", "[[Eye of Crystal]]", "[[Divination Overhaul - Divination Methods]]", "[[ability-framework-v2]]", "[[Dual+ Beyonders Design]]", "[[Seer Pathway Implementation Draft]]", "[[Moon Pathway Implementation Draft]]", "[[Apprentice Pathway Overhaul - The Traveler's Atlas]]"]
---
# Spirit Vision Overhaul: The Layers of the Soul

A fresh design for Spirit Vision. It was written from canon and the official wiki, **without reading [[Spirit Vision Rework]]** (the owner asked for a clean pass). Where other specs point at the old doc, §11 lists what they need from this one.

This is design, not an implementation spec. Numbers are left out on purpose.

Labels: **[C]** canon, **[A]** canon idea adapted to Minecraft, **[O]** original LOTMCraft content.

Contents: [[#1. Today]] · [[#2. Canon rules we keep]] · [[#3. Core idea]] · [[#4. Opening and keeping it open]] · [[#5. Glance and Gaze]] · [[#6. The four layers]] · [[#7. Aptitude by pathway]] · [[#8. The gaze goes both ways]] · [[#9. Hiding from Spirit Vision]] · [[#10. Spiritual Perception]] · [[#11. Hooks for other specs]] · [[#12. Sealed Artifacts and tools]] · [[#13. Visuals]] · [[#14. Performance and safety]] · [[#15. Build order]] · [[#16. Owner questions]] · [[#17. Risks]]

> [!important] Build the world, not the novel
> **The rules we keep from canon:**
> - Spirit Vision sees the **non-physical layers of a being**. What you see depends on **how deep you can look**, not on how far.
> - It is **opened through Cogitation**. Some pathways do it at will.
> - **Aptitude differs by pathway.** It is a common skill, not an equal one. Some pathways barely use it and lean on spiritual perception instead.
> - **Knowledge sharpens it.** The more mysticism you know, the more you read from the same aura.
> - **Looking is not free.** Spirit Vision strains the spirit body, draws spirits, and some things should not be looked at.
>
> **Everything else is ours**, as long as it follows those rules.

---

## 1. Today

The mod wiki describes it the same way for every pathway: press **V**, see spirits more clearly, see entities through walls, see their health. One flat wallhack with a health readout, the same for a Seer and a Warrior.

What that misses:
- No difference between pathways, though canon makes aptitude the main point.
- No depth. Canon Spirit Vision reads health, mood, Beyonder status, pathway, Sequence, threads, parasites and lifespan, each at a different depth.
- Little real cost below Seq 6 and none above it. The one risk (perception corruption) is good but invisible to players.
- No counterplay: nothing hides from it.

### 1.1 Code audit (factions branch, 2026-10-23)
Paths are under `src/main/java/net/swimmingtuna/lotm/`.

| Area | What exists |
| --- | --- |
| Toggle | No ability item: a passive on the **V** key → `SpiritVisionC2S` → `SpiritVisionHelper.setActive`. The state is the NBT boolean `"spiritVision"`. A testing item, `SpiritVisionTestItem` ("Spirit Vision (Testing)"), toggles it without the unlock check. |
| Who gets it | `BeyonderUtil.canUseSpiritVision`: any pathway with max spirituality ≥ 500, **or** Monster/Reader/Seer from 9, **or** Apprentice from 7. It is rechecked every 200 ticks. Ten pathways never mention it in their JSON, and some get it silently through the spirituality rule. |
| Cost | Drain ramps the longer it stays open (`DivinationConfig`), and the ramp decays when it's closed. Seq 0–5, or divination > 7, pay **nothing**. There is no cooldown. |
| Look-at risk | **Perception corruption** already exists (`SpiritVisionHelper.findPerceivedSources`/`tickPerception`): looking at a source of Seq 4 or higher that is 2+ Sequences above you builds corruption. At 25% you get a warning, at 50% it force-closes with a screen flash and a lockout. It respects the shadow world. |
| Rendering | Client mixins only (`GhastlyTransformationRendererMixin`, `GeoEntityRendererGhastlyMixin`): every living entity in render distance is drawn as a through-walls silhouette plus a glow, coloured green → red by health. Spirits render fully opaque. Shadow Concealment nametags show. |
| Divination ties | Divination ribbons, guidance highlights, anti-divination bubbles and thread names are visible only with Spirit Vision. Cutting a ribbon needs it. `canDivinate` requires it. |
| Server → client | One boolean. No per-target data. |

Problems this spec fixes:
- **No range cap, and no concealment, invisibility or shadow-world check on rendering.** Every entity is drawn three times, and invisible mobs still get a silhouette. That's a performance cost and an information leak (§14).
- **Free at Seq 5 and higher**, so the drain only matters for Seq 6–9 (§4.2).
- **The JSON text doesn't match the code**, and it says "Press V" though the key can be rebound.
- `"spiritVision"` is a raw string in 5 places and is in neither tag list (it's turned off by hand before a wipe).
- `tickSpirituality` runs every tick for every player.

Overlapping powers to keep distinct: Sailor **Rain Eyes** (already reads location, Sequence, pathway, name; closest to lore Spirit Vision, so it stays the Sailor's long-range version), Spectator **Mind Reading**, Warrior **Eye of Demon Hunting** (shares the health glow), Monster and Warrior **Danger Sense**, Sleepless **Sleep Perception**, Apprentice **Dimensional Sight**.

---

## 2. Canon rules we keep

| Rule | Source | What it becomes |
| --- | --- | --- |
| Spirit Vision sees the aura of the Ether Body: anything with a spirit body, and its health from colour and brightness. | [[Spirit Vision]] | Layer 1, the **Ether** layer (§6.1). Everyone who has Spirit Vision gets it. |
| Fool and Hermit Beyonders also see the Astral Projection's aura: emotions. Higher Sequences look deeper into the soul. | [[Spirit Vision]], [[Soul]] | Layer 2, the **Astral** layer (§6.2), with a depth that grows by Sequence. |
| Strong Spirit Vision sees a Beyonder, their pathway (as imagery at the aura's core) and their Sequence. | [[Soul]] | The **Core** (§6.4). Seq 8 Fool still cannot tell who is a Beyonder, so this is gated. |
| Spirit Body Threads: thin black lines from the spirit body. Thread tracing finds invisible targets, marionettes and Parasites. | [[Soul]], [[Fool Pathway]] | Layer 3, the **Spirit Body** layer (§6.3). |
| Mystical knowledge reveals more: lifespan, a monster's weak point (Klein at Bansy Harbor). | [[Spirit Vision]] | **Insight** (§6.5). |
| Dunn and Leonard (Sleepless) only see faint white or pale blue; they prefer spiritual perception. | [[Spirit Vision]] | **Aptitude** (§7) and **Spiritual Perception** (§10). |
| Opened and closed through Cogitation; with practice, by a personal trigger like tapping the glabella twice. Seers and Mystery Pryers use it without Cogitation. Hunters need incense or a crystal ball until Seq 7, then a gesture. | [[Cogitation]], [[Red Priest Pathway]] | **Opening** (§4). |
| Low-Sequence Spirit Vision strains the Spirit Body. | [[Soul]] | **Strain** (§4.2). |
| The Eye of Crystal shows spirits and shadows but draws wraiths and slowly ruins the eyes. Eternal Aeon trance perception draws unwanted entities. | [[Eye of Crystal]], [[Eternal Aeon Pathway]] | **Drawing spirits** (§8.3) and the artifact itself (§12). |
| Monster danger intuition often stops them looking at things they should not see. | [[Wheel of Fortune Pathway]] | **Looking up** (§8.2) and the Monster exception. |
| Ether Body colours: red limbs, purple head, orange excretion, yellow digestion, green heart, blue throat and nerves. Balanced is white; dark or thin marks illness. Astral colours: red passion, orange content, yellow happy, green calm, blue rational, white driven, dark sorrow, purple spirituality taking over. | [[Soul]] | The **colour language** (§6.1, §6.2). |
| Spectators show a clear, still, lake-like aura; Seafarers a deep stormy blue. | [[Soul]] | Pathway imagery at the Core (§6.4). |

---

## 3. Core idea

Spirit Vision stops being a wallhack and becomes **a way of reading people**.

- **Depth, not range.** The soul has four layers (Ether Body, Astral Projection, Body of Heart and Mind, Spirit Body). Spirit Vision reads three of them, outer to inner. The fourth (Heart and Mind) belongs to dreams and mind powers, not sight. Your **depth** decides how many layers you reach. Depth grows with Sequence and differs by pathway.
- **Glance and Gaze.** Opening Spirit Vision gives a light **Glance** at everything nearby (outer layer only). Holding your eyes on one being turns it into a **Gaze**: the deeper read, which is also when it can notice you and when it can hurt you.
- **Lenses.** Each pathway has the layer it reads best. A Doctor reads the body, a Seer reads the mood, a Corpse Collector reads the dead.
- **A two-way gaze.** Looking is an act in the spirit world. It costs, it strains, it draws spirits, the strong feel it, and looking at something far above you hurts.

The player-facing pitch: *"Open your Spirit Vision and you see people as they are. Look too long, or at the wrong thing, and it looks back."*

---

## 4. Opening and keeping it open

### 4.1 Opening [C → A]
The keybind stays (V). How it opens depends on the pathway's aptitude (§7):

| Opening | Who | Feel |
| --- | --- | --- |
| **At will** [C] | Seer, Mystery Pryer, and anyone at Seq 4+ | Instant. |
| **Trigger** [C] | Most pathways once they've practised (from Seq 8, or from 9 for spiritual pathways) | Instant, with a small gesture animation (two fingers to the brow). |
| **Cogitate** [C] | Everyone at Seq 9 on a non-spiritual pathway | A short focus. You must stand still; taking damage breaks it. |
| **With an aid** [C] | Hunter until Seq 7 | Needs lit incense nearby or a crystal ball in the off-hand. From Seq 7, a gesture. |

The Cogitation step is short. It exists so Spirit Vision can't be flicked on mid-fight by a pathway that canonically isn't good at it, and so the existing Cogitation passive has a reason to exist.

### 4.2 Upkeep and Strain [C → A]
- **Spirituality** drains while it is open, scaled by aptitude: poor pathways pay more for less.
- **Strain** [A] is a hidden value that rises while Spirit Vision is open and drains when it is closed. It rises faster at low Sequence, during a Gaze, and in places dense with spirits. At high Strain the edges of the view darken and blur and the read gets worse. If it maxes out, Spirit Vision closes itself and can't be reopened for a while (a headache, not damage).
- High Sequences barely build Strain. A Seq 4+ can keep it open as long as they want, which is the canon picture.

Why Strain and not just spirituality: spirituality is shared with every ability, so a full bar would make Spirit Vision free in practice. Strain is specific: it says "you can look for a while, then you have to rest your eyes."

**Built from what exists:** the current drain already ramps with time open and decays when closed. Strain *is* that ramp, made visible and scaled by aptitude and band. The current "free at Seq 5 and higher" rule goes away: high Sequences pay little, not nothing.

---

## 5. Glance and Gaze

### 5.1 Glance [A]
While open, every being with a spirit body within range shows its **Ether aura** (§6.1), even behind blocks. That is the old "see through walls", kept but softened:
- Range is short and depends on depth.
- Behind blocks the aura is dim and shows only *that something is there* and roughly how strong its aura is, not its health colours.
- Only the Ether layer is read in a Glance. No moods, no threads, no Beyonder status.

### 5.2 Gaze [A]
Keep the crosshair on one being for a moment and the Glance turns into a **Gaze**. A thin ring closes around the target while it focuses. Then every layer you can reach is read on that one target, shown as a small panel beside it (icons and colours, no numbers).
- Line of sight is required. You can't Gaze through walls.
- Breaking line of sight or looking away ends it.
- A Gaze raises Strain faster, can be **felt** by the target (§8.1), and can **backfire** if the target is far above you (§8.2).

Why split it: a Glance is the cheap ambient layer that makes the world feel haunted. A Gaze is the deliberate act of reading someone, and that is what canon puts weight on.

---

## 6. The four layers

Depth decides which layers a Gaze reaches. Lenses (§7) make one layer clearer than the rest.

| Depth | Layer read | What you learn |
| --- | --- | --- |
| 1 | Ether Body | Presence, health, body condition |
| 2 | Astral Projection | Mood and intent |
| 3 | Spirit Body | Threads, parasites, curses, marks, possession |
| Core | Beyonder core | Beyonder or not, pathway, Sequence band |

### 6.1 Ether Body: the body [C]
- **Brightness** is health. A dying target's aura is thin and dim.
- **Balance**: a healthy target glows white. Damage, poison, disease and hunger darken the matching **region** of the aura (canon colours: limbs red, head purple, digestion yellow, heart green, nerves blue). A poisoned target's middle goes dark yellow; a stunned or dazed one dims at the head.
- **Spirits** show as auras with no body, so wraiths, ghosts, evil spirits and spirit-world creatures become visible [C]. The Death lens sees them without Spirit Vision (§7).
- **Lifespan** [C]: with the Health lens and enough Sequence, an aged target (the mod's age system) shows grey at the edges. The closer to the end, the greyer.

### 6.2 Astral Projection: the mood [C]
A soft coloured haze above the Ether aura, using the canon astral colours. In Minecraft terms:
- **Red**: hostile to you right now (a mob that has you as its target; a player who has hit you recently).
- **Dark**: afraid or hurt. A fleeing mob, a player at low health.
- **Green / blue**: calm or calculating. A neutral mob, a player who isn't fighting.
- **White**: driven. A player in the middle of acting or a ritual.
- **Purple** [C]: *spirituality taking over*. A Beyonder close to **losing control**, or a frenzied target. This is the single most useful read in the system: it tells you who is about to break.

It does not read thoughts. Spectator mind reading stays the mind power; Spirit Vision only sees the colour of the feeling.

### 6.3 Spirit Body: what is attached [C]
The deepest layer you can see. It shows what has been **done to** a soul, not what the soul is:
- **Spirit Body Threads** [C]: thin black lines leaving the target. A target being controlled shows threads running off to whoever holds them. This is where Fool marionettes, Seer thread control and Visionary Mental Plague show up.
- **Parasites** [C]: a ball of ringed worms inside the aura (Error/Marauder parasitism, Seer worms).
- **Attached afflictions** [A]: curses, Seeds of Filth, the Depravity shadow, Sin-Bearing links, marks from divination, contracts. Each shows as a small sign on the aura (a dark knot, a hook, a seal). This is the only way short of divination to find a hidden Seed of Filth.
- **Possession** [C]: a second aura overlapping the first.
- **Grafts** (Seer spec): faint seams.

### 6.4 The Core: who they are [C]
- **Beyonder or not**: a Beyonder's aura has a bright point at its centre. Non-Beyonders don't.
- **Pathway**: the core shows the pathway as **imagery** [C], one per pathway. Examples from canon: Spectator a still lake, Sailor a stormy sea. The rest are ours (Seer a fog, Apprentice a door, Corpse Collector a black river, Warrior a sunset blade...). The player learns to recognise them; the panel does not print the pathway's name until you've seen that imagery once and identified it (§6.5).
- **Sequence band**: the core's brightness and the number of rings around it show the Sequence **band** (low, mid, demigod, angel), not the exact number. Exact Sequence is only read if the target is in **your own band or below**.
- **Dual+ Beyonders**: see [[Dual+ Beyonders Design]] §(Spirit Vision). This spec answers its open question: Seq 4+ observers see every held pathway's imagery, layered; lower observers see only the active one.

### 6.5 Insight: knowledge sharpens it [C → A]
Canon: more mystical knowledge means more detail. The mod has no knowledge stat, so knowledge becomes **what you've studied**:
- **Bestiary of auras** [O]: the first time you Gaze long enough at a creature type, you record its aura. A per-player list, saved, never shown as a book (it's in your head).
- Pathway imagery works the same way: once you've seen a pathway's imagery on someone whose pathway you **knew** (they told you, you divined it, they're your faction-mate), it's recorded and the panel names it from then on.
- Insight never shows numbers. It is "you know what you're looking at."

Why this and not a flat unlock: it makes Spirit Vision something a player gets better at by using it, which is the canon arc, and it gives Seers and Mystery Pryers (the scholar pathways) a natural lead.

---

## 7. Aptitude by pathway

Every pathway gets Spirit Vision, but not the same one. **Aptitude** sets how it opens (§4.1), how much it costs, how fast your depth grows and how clearly you read. A **lens** makes one layer clearer than the rest, and sometimes one layer deeper than your depth.

| Mod pathway | Canon pathway | Aptitude | Lens | Notes |
| --- | --- | --- | --- | --- |
| Seer | Fool | **Adept** | Astral | At will from 9 [C]. Reads mood from 9. Thread layer from Seq 5 (Marionettist) [C]. Grows fastest. |
| Mystery Pryer | Hermit | **Adept** | Astral | At will from 9 [C]. Reads mood and magical auras [C]. Best Insight gain (knowledge pathway). |
| Apprentice | Door | **Adept** | Spirit World | Sees doors, rifts and concealed-space entrances as auras [A]. |
| Apothecary | Moon | Good | **Health** | Canon: Spirit Vision shows health. Full body-region read from 9, lifespan early. |
| Planter | Mother | Good | **Health** | Canon: reads a patient's health; sees illness at a glance. Disease shows even in a Glance. |
| Corpse Collector | Death | Good | **Dead** | Sees spirits, wraiths and evil spirits **with it closed** [C]. Undead and spirit-world creatures show their weak point without Insight. |
| Reader | White Tower | Good | Core | Reads Sequence bands one band higher than normal [A]: the analyst pathway. |
| Savant | Paragon | Good | Core | Reads the "make" of things: artifacts and Beyonder items show their aura too [A]. |
| Secrets Supplicant | Hanged Man | Fair | Astral | Strong spiritual perception [C] (§10). Sees corruption as a stain in the aura [A]. |
| Spectator | Visionary | Fair | Astral | The mind is their tool, not sight. Mood read from 9; deeper reads go through their mind powers. |
| Monster | Wheel of Fortune | **Weak** | — | Perception beyond Spirit Vision [C] (§10). Their danger intuition **closes it for them** before a Look Up backfires (§8.2). |
| Sleepless | Darkness | **Weak** | — | Faint white or pale blue auras only [C]. Spiritual perception instead (§10). Sees spirit creatures without Spirit Vision from Seq 7 [C]. |
| Hunter | Red Priest | Weak | — | Needs an aid until 7, gesture after [C]. Gets better at 7 [C]. |
| Prisoner | Chained | Weak | Dead | Wraith form at 5 shares the Dead lens [A]. |
| Assassin | Demoness | Fair | Astral | Reads charm and desire (red/orange) clearly [A]. |
| Criminal | Abyss | Weak | Astral | Sees **sin**: purple and red show brighter, the rest dim [A]. |
| Marauder | Error | Fair | Spirit Body | Threads from early, because they steal them [C]. |
| Lawyer | Black Emperor | Fair | Core | Sees whose authority a target is under: contracts and pacts show at the Spirit Body layer [A]. |
| Arbiter | Justiciar | Weak | — | Canon: they **sense** Beyonder status and Sequence through intuition [C]. Gets the Core read without a Gaze, but nothing else deep. |
| Bard | Sun | Weak | — | Sun relies on light that reveals, not sight. Unshadowed Domain stays the reveal tool. |
| Sailor | Tyrant | Weak | — | Sees storms in auras (Seafarers' stormy blue) [C]. Relies on their aura stripping invisibility at high Sequence [C]. |
| Warrior | Twilight Giant | Weak | — | Light of Dawn stays the reveal tool [C]. |

Aptitude meanings:
- **Adept**: opens at will, cheapest, deepest, grows fastest.
- **Good**: opens with a trigger from early, normal cost, its lens is one layer deeper than its depth.
- **Fair**: normal everything.
- **Weak**: Cogitation needed longer, expensive, depth capped one layer short until the demigod band. These pathways get **Spiritual Perception** (§10) to make up for it.

Every Seq 4+ Beyonder reaches at least the Astral layer. Canon: high Sequences see deeper whatever their pathway.

This replaces today's gate (`canUseSpiritVision`: the 500-max-spirituality rule plus a few named pathways). Canon says most Beyonders can learn it, so every pathway gets it from 9, and aptitude does the differentiating instead of an on/off unlock. Divination still requires Spirit Vision, as `canDivinate` does now.

---

## 8. The gaze goes both ways

### 8.1 Being watched [A]
A Gaze is felt. The target notices if **any** of these holds:
- they're in a higher band than you;
- they have Spiritual Perception (§10) or danger intuition;
- they have their own Spirit Vision open (two open eyes see each other).

What they get: a small **eye** indicator at the edge of their screen, pointing toward you, while the Gaze lasts. No chat line, no name. They don't learn who; they learn that someone is reading them and roughly from where.

### 8.2 Looking up [C → A]
Some things should not be looked at. A Gaze on a target **two or more bands above you** backfires:
- the Gaze shows only a blinding light at the core, nothing else;
- you lose spirituality, take a hit of sanity loss (through `SanityUtil.decreaseSanity`), and your vision whites out briefly;
- Spirit Vision closes and your Strain is maxed.

The bigger the gap, the worse. Looking at an **Angel** as a Seq 9 is the kind of thing that ends badly. Looking at a Sealed Artifact of Grade 0 or 1 counts as looking up.

**Monster exception** [C]: Monsters' danger intuition stops them. Their Spirit Vision closes itself just before a Look Up lands, with a warning sting instead of the backlash.

A Glance never backfires; it only reads the Ether layer, which shows a strong being as a bright aura and nothing more.

**Built from what exists:** perception corruption already punishes looking at a much stronger source (2+ Sequences up, Seq 4 or higher). Keep its corruption build-up, warning and forced close, and make three changes:
- trigger it on a **Gaze** instead of any look;
- measure the gap in **bands**;
- add the visible feedback (the white core, the whiteout) so players learn the rule instead of just finding corruption on their bar.

Its existing lockout becomes the maxed-Strain lockout.

### 8.3 Drawing spirits [C → A]
An open Spirit Vision is a light in the spirit world:
- spirit-type mobs (wraiths, evil spirits, shadows) that would otherwise ignore you **notice** you while it is open;
- in places dense with spirits (the Underworld's aura, graveyards, a haunted structure, a Corpse Collector's domain), keeping it open long enough can **call** a spirit to you [O]. It's a small, readable event (a cold sound, a flicker at the edge of the Glance), not a spawn storm.

The Corpse Collector lens is immune to the call (the dead already know them).

---

## 9. Hiding from Spirit Vision

All concealment against Spirit Vision answers one question: **which layer, at what depth, beats which band?** It uses the same rule as divination: the concealer's power against the observer's, by **band gap**, not hand-written Sequence maths.

| Hider | Effect on Spirit Vision | Source |
| --- | --- | --- |
| **Full concealment** (`CONCEALED` with concealment data) | Hides every layer from observers who don't beat it by band. A Glance shows nothing. | existing system |
| **Chained Wraith invisibility** | Hidden from Ether and Astral below high Sequences, but its **threads** still show at the Spirit Body layer. | [C] Chained |
| **Psychological Invisibility** (Spectator) | Beats Spirit Vision completely **until they strike**, then breaks. | [C] Visionary |
| **Demoness aura hiding** | Hides the Ether aura; the Astral mood still leaks if they feel strongly. | [C] Demoness |
| **Dimension Shifting** (Sublunary Eye, if added) | Hard to spot: only a Gaze at depth 3 shows a faint outline. | [C] |
| **Shadow Concealment** (Assassin) | Hides from sight, including the Glance. A Gaze can still find it at a high enough band. | existing decision 2026-10-19 |
| **Become a Secret** (Apprentice) | Can't be seen by Spirit Vision for its duration. | [[Apprentice Pathway Overhaul - The Traveler's Atlas]] |
| **Fake auras** [O] | Seer **Fog of History**, Faceless disguise and Error **Deceit** can show a **false Core**: a different pathway or band. Only a Gaze two bands above sees through it. | [A] |
| **Shadow world** | No reading across the shadow-world boundary in either direction. | mod rule |
| **Unshadowed Domain, Light of Dawn, Tyrant aura** | Not Spirit Vision. They strip invisibility; once stripped, Spirit Vision reads the target normally. | [C] |

Rules:
- **Hiding a layer is not hiding the being.** Most hiders cover one or two layers. A deeper or different lens can catch what one hides.
- **False reads look true.** A fake Core looks exactly like a real one (same rule as Murky divination answers).
- **Concealment never reaches below the Spirit Body layer for free.** Threads are the hardest thing to hide [C].

---

## 10. Spiritual Perception

Canon: Sleepless, Monster and Hanged Man Beyonders lean on spiritual perception and don't enjoy Spirit Vision. So Weak-aptitude pathways get a **passive** in its place:
- Always on, no toggle, no cost.
- No visuals on bodies. It gives **directional pulses**: a faint ripple at the screen edge toward hidden, invisible or spirit beings within a short range. Stronger beings pulse harder.
- It does **not** read health, mood or Core. It answers "is something there, and how strong?"
- It lets the holder **feel a Gaze** (§8.1).
- It is beaten by the same concealment rules as Spirit Vision (§9), but it is not fooled by fake Cores, since it doesn't read them.

Pathway flavour:
- **Sleepless**: strongest at night; senses spirits with eyes closed (Death canon too, at Seq 6).
- **Monster**: also pulses toward **danger** (an incoming hit, a primed trap) [C].
- **Secrets Supplicant**: senses hidden horrors and unconcealed strong Beyonders [C].
- **Arbiter**: senses Beyonder status and Sequence [C], as in §7.

---

## 11. Hooks for other specs

Other specs already point at Spirit Vision. This is what each gets:

| Spec | What it needs | Where it lands |
| --- | --- | --- |
| [[Seer Pathway Implementation Draft]] | Thread perception at Seq 5; worms and grafts visible | Spirit Body layer (§6.3) and the reveal registry |
| [[Moon Pathway Implementation Draft]] | Health Sight; scent trails; full moon makes Spirit Vision free | Health lens (§7); a full moon sets Strain gain to zero and upkeep to zero for everyone in it |
| [[Hunter Pathway Implementation Draft]] | Spirit Vision with a gesture; traps revealed | §4.1 aid rule; traps register as Ether-layer reveal entries |
| [[Apprentice Pathway Overhaul - The Traveler's Atlas]] | Adept; Worms of Star, doors, Pins visible; Become a Secret; Spirit Vision can't be a Page | §7 Adept; reveal registry; §9; Spirit Vision is a passive, not a recordable ability |
| [[Dual+ Beyonders Design]] | Do Seq 4+ observers see all pathways? | Yes (§6.4) |
| [[Divination Overhaul - Divination Methods]] | Dreamers seen in the spirit world; band gaps; false answers | §8.1, §9 share its gate and band rules; fake Cores mirror Murky answers |

### 11.1 The reveal registry [A]
One registry where anything visible to Spirit Vision declares **what layer it shows on** and **what depth a Gaze needs**. Traps, worms, threads, marks, curses, grafts and doors all register there. Spirit Vision never has a special case for a pathway; the pathway registers its things. This keeps the overhaul from becoming a list of `if` checks across 22 pathways.

---

## 12. Sealed Artifacts and tools

### 12.1 Eye of Crystal (Grade 3, 3-1328) [C]
- **Ability**: a monocle (head slot). Anyone wearing it, Beyonder or not, sees spirits, ghosts and shadows directly, with no Strain and no opening. It reads the **Ether layer only**.
- **Restriction**: it doesn't Gaze. It shows, it doesn't read.
- **Side effect** [C]: it **draws** wraiths and shadows (§8.3, always on while worn).
- **Corruption / risk** [C → A]: long wear damages the eyes. Over time the wearer's normal sight narrows (a growing vignette that persists after taking it off and only heals slowly). This is the "irreversible damage" made survivable.
- Owned by the Church of Steam and Machinery in canon: a faction loot or reward item.

### 12.2 Aids [C]
- **Incense** and the **crystal ball** (existing items where they exist) let Hunters open Spirit Vision before Seq 7, and let any Weak-aptitude pathway skip the Cogitation step while held.
- **Spirit-vision drops** [O]: an Apothecary brew that opens a non-Beyonder's Spirit Vision for a short while, Ether layer only, with heavy Strain. A Moon trade good.

---

## 13. Visuals

Restrained and readable. Spirit Vision is a **mood change**, not a filter that hides the world.
- **Opening**: a quick ripple out from the centre of the screen; the world desaturates slightly and the sky darkens a touch. Closing reverses it. One-shot each, never replayed while open.
- **Ether auras**: a soft outline glow around the body, coloured by region for Health-lens readers and plain white/dim for everyone else. Behind walls, a faint silhouette only.
- **Astral haze**: a small coloured cloud above the head. Purple pulses slowly (the loss-of-control warning).
- **Threads**: make black
- **Core**: a small bright point at the chest with ring count for the band; the pathway imagery fades in around it during a Gaze.
- **Gaze ring**: a thin ring closing around the target while the Gaze focuses.
- **Spirits**: translucent, pale, slightly drifting.
- **Look Up backlash**: a white flash from the target's core, then a short vignette.
- **Strain**: the edges darken and blur as Strain climbs.

All of this is client rendering of data the server already allowed (§14). Use vanilla-style outline rendering and a light post shader for the desaturate; No per-tick effect recreation.

---

## 14. Performance and safety

- **The server decides what you may see; the client only draws it.** Health is already synced for living entities. Everything else (mood, Core, Spirit Body signs) is sent **only on a Gaze**, for one target, and only what the band and concealment rules allow. Nothing hidden ever reaches the client, so a modified client can't read it.
- **The Glance needs no server scan.** It draws auras for entities the client already tracks **within range** (today there's no cap, so everything in render distance is drawn three times). It skips anything vanilla-invisible, anything behind the shadow-world boundary, and anything with a small "hidden from Spirit Vision" flag the server syncs when concealment changes. No per-tick level scans. The existing silhouette and glow passes stay as the drawing method.
- **Divination visuals stay gated on Spirit Vision** (ribbons, bubbles, highlights, thread names). They become reveal-registry entries at the Spirit Body layer, so a pathway's depth decides who sees them.
- **The toggle state** gets a proper key in `AbilityTags` instead of the raw `"spiritVision"` string, so the wipe clears it like everything else.
- **Gaze is one raycast** from the client's crosshair, confirmed on the server once when the focus completes. It must check `ShadowWorld.separated`.
- **Being watched (§8.1)** is one packet when a Gaze starts and one when it ends.
- **Drawing spirits** checks on a slow period, not every tick, and only for players with Spirit Vision open.
- **Strain, aptitude and Insight** live on the player (Strain as a ticking ability value that decrements to 0; the Bestiary in saved player data, cleared with the pathway wipe if the owner wants Insight to reset).
- All rendering in `ClientUtil`. No client classes in gameplay code.

---

## 15. Build order

1. **Aptitude table and opening rules** (§4.1, §7): a data table per pathway. Smallest change that makes pathways feel different.
2. **Glance rework**: dim behind walls, Ether colours, the server-synced hidden flag. Fixes the wallhack feel.
3. **Gaze and the Core** (§5.2, §6.4): one target, server-sent reads, band-limited.
4. **Strain** (§4.2).
5. **Astral layer** and the purple warning (§6.2).
6. **Reveal registry and Spirit Body layer** (§6.3, §11.1), then move existing reveals onto it.
7. **Two-way gaze**: being watched, Look Up, drawing spirits (§8).
8. **Spiritual Perception** (§10).
9. **Insight** (§6.5).
10. **Eye of Crystal and aids** (§12).

Steps 1–3 are already a playable overhaul on their own.

---

## 16. Owner questions

1. **Being watched indicator** (§8.1): OK to show a target a HUD eye when someone Gazes at them? It's a client-side cue Yes
2. **Look Up hurts** (§8.2): sanity loss and a forced close when Gazing two bands up. Too harsh for a Seq 9 who doesn't know who they're looking at? (A Glance never hurts, so you can always see *that* something is very bright first.) Yes sanity loss
3. **Weak pathways**: is "capped one layer short until demigod, but get Spiritual Perception" a fair trade, or do Warrior, Sailor and Bard players expect the old wallhack?
4. **Insight resets**: does the Bestiary of auras reset when a pathway is wiped, or is it the player's own knowledge and stays? on pathway wipe
5. **Pathway imagery**: canon only gives two (Spectator lake, Sailor storm). OK to invent the other 20? yes, only placeholder art
6. **Through walls**: keep the dim Glance through walls at all, or make Spirit Vision line-of-sight only and leave wall sight to Spiritual Perception? keep through walls at seq 2 it has the same kind of range as now

---

## 17. Risks

- **The Glance is still a wallhack**, just a dimmer one. If PvP players complain, question 6 is the fallback.
- **Gaze readouts can turn into a stat screen.** Keep them icons and colours, never numbers, or the system stops reading like LOTM.
- **Reveal registry adoption.** It's only good if pathways actually register their things; until then, the Spirit Body layer will look empty.
- **Fake Cores** need every disguise power to set them, or they'll be inconsistent.
- **Balance of aptitude**: Adepts get a lot of information. The counterweights are Strain, being felt, and Look Up. Watch whether Seers feel oppressive in PvP.

---

[[Spirit Vision]] · [[Soul]] · [[Cogitation]] · [[Spirit World]] · [[Divination Art]] · [[Eye of Crystal]] · [[Divination Overhaul - Divination Methods]] · [[ability-framework-v2]] · [[Dual+ Beyonders Design]] · [[Seer Pathway Implementation Draft]] · [[Moon Pathway Implementation Draft]] · [[Apprentice Pathway Overhaul - The Traveler's Atlas]] · [[Spirit Vision Rework]]
