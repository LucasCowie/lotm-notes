---
title: Reader Pathway Implementation Draft
status: draft
date: 2026-10-15
branch: ability-rework
tags: [lotmcraft/spec, lotm/pathway/white-tower]
---
# Reader Pathway: Implementation Draft

How the Reader (White Tower) pathway would go into LOTMCraft on the rework framework. It is a starting point for owner decisions, not a final spec. Canon source: [[White Tower Pathway]].

Labels: **[C]** canon, **[A]** canon idea adapted to Minecraft, **[O]** original LOTMCraft content.

> [!important] Build the world, not the novel
> The rules stay canon: knowledge is power *and* calamity, imitation is reverse-engineering (never a perfect copy, never an authority), and every analysis can be wrong. Everything that grows from those rules is ours: the Codex, Field Notes, Lectures, Principles, the Future Fragment ritual. Same principle as [[Faction Overhaul - Faction Types]] and [[Divination Overhaul - Divination Methods]].

## 1. Where the pathway stands today

A shell, like the Seer was. Nothing can be cast.

| Piece | State | Where |
|---|---|---|
| Pathway class, names, IDs, stats | Exists | `beyonder/ReaderClass.java` |
| Ten sequence classes, linked 9→0 | Exist. Acting maps empty, no rituals | `beyonder/pathway/reader/*Sequence.java` |
| `getItems` | Only `ALLY_MAKER` at Seq 9 | `ReaderClass.getItems` |
| `applyAllModifiers`, `add/removeAllEvents`, `sanityEvent` | Empty | `ReaderClass` |
| Corruption layer | Clears corruption at Seq 2, empty 50–80% thresholds | `LayerClasses/ReaderCorruptionLayer.java` |
| Ritual magic | Reader can already use rituals from Seq 9 | `BeyonderUtil` (`sequence <= 9` check, ~line 4384) |
| Pathway JSON | Seq 9 Spirit Vision + Cogitation, Seq 2 Angel's Flight | `assets/lotm/pathways/reader.json` |
| Ability folder | **None** | |

Things to fix on the way:
- `getColorFormatting` is `WHITE`; keep it, but the JSON uses `§f`, which reads poorly on the pathway screen. Suggest `§f` for names and a brass `§6` accent for system names (owner taste).
- `SpiritDataHolder` maps the Reader to a Nether Star with the comment "stars / fate". That is the Monster's theme; a **book** or **lectern** fits better.

## 2. Pathway identity (what it should feel like)

The Reader is **the pathway that gets stronger by paying attention**. A Reader who has studied you is far more dangerous than one who hasn't. Every other pathway's abilities are its curriculum.

Design pillars, by tier:
- **9–7: Learn, notice, reconstruct.** A personal knowledge store (the Codex), sharp observation, then replaying what happened in a place.
- **6–5: Imitate, then invent.** Analyse others' powers and copy them weakly; then build your own spells from the principles you've collected. This is the **signature system**.
- **4–3: Demigod.** Prophecy (see the next moment and the likely future), then Principles: see the key weakness of a creature *or a structure* and pull it.
- **2–0: Authority.** Wisdom (always the right move), information omniscience and editing Astral concepts, then the Tower: knowledge as calamity.

The cost theme is canon: **knowledge hungers**. Readers crave it, and too much of it, or the wrong kind, is madness.

### Overlap guard (keep the Reader distinct)

| Other pathway already has | The Reader must not copy it. Instead it gets |
|---|---|
| Apprentice **Scribe Record / Scribe Abilities** (exact copies, limited charges) | **Imitation**: permanent, unlimited count, but *weaker* (20→100% by Sequence), learned through analysis that can fail or mutate. Never an exact copy. |
| Marauder **Ability Theft / Grazing** (take the ability *from* someone) | Imitation takes nothing; the victim keeps everything. It's slower and needs study. |
| Spectator **Discern / Mind Reading / Prophecy** | The Reader reads *bodies, traces and patterns*, never thoughts. Prophecy is about *events and moves*, not someone's mind. |
| Seer **divination** (best diviner) and Seq 3 *History* | Reader divination stays average. Reconstruction (Seq 7) replays the **place**, short-term and evidence-based; the Seer's History borrows the *past self*. |
| Marauder **Decryption / Resource Appraisal** | Observation reads living targets and pathways; appraisal of items and loot stays with the Marauder. |
| Mystery Pryer (Hermit) and Savant (Paragon), both shells | When built, Hermit owns *mystical knowledge and Warlock spells*, Paragon owns *crafting and science*. The Reader owns **analysis, imitation and spell invention from analysis**. Write this into their drafts too. |

## 3. Existing systems to reuse (do not rebuild)

| Need | Reuse | Note |
|---|---|---|
| Seeing what abilities others cast nearby | `AbilityUseUtils.register(AbilityUseListener)` (called from `AbilityCaster` on every successful cast) | Polymath observation listens here. No new hook in the caster. |
| Casting someone else's ability | The off-pathway path in `Snapshot.of` (`borrowed`, `offPathwayPenalty`) + `AbilitySource` (OWN / SCRIBED / GRAZED / THEFT) | Add `AbilitySource.IMITATED` and an imitation factor instead of the normal off-pathway penalty. |
| Knowing an ability can't be copied | `Aspect.AUTHORITY` (`Aspects.has(ability, Aspect.AUTHORITY)`) | Authorities are never imitable (canon). |
| Moded single-item casting | `ModedAbility` | One "Imitation" item and one "Mystic Arts" item cycle through prepared entries, instead of one item per copy. |
| Rituals | `RitualClass` / `RitualType`, ritual table, `RitualUtils` | Readers already have ritual access at Seq 9. |
| Acting | `ActingClass` / `ActingType` (KILL, HURT, CUSTOM) | |
| Prayers (Seq 3) | `Faith` (`Faith.READER` exists), `FaithCommand` | Hearing prayers reads the existing faith data. |
| Morph/illusion for replays | `entity/Mobs/PlayerMobEntity` (non-interactive ghost copies) | Reconstruction ghosts. |
| Framework | `.claude/team/conversion-brief.md` | Sailor is the reference implementation. |

### New shared pieces (prep commit, before any ability)
- **The Codex** (a player attachment, saved): `knowledge` per pathway (0–100), `observed` abilities with an analysis % each, `imitated` list, `principles` learned, `arts` (Seq 5), `prophecies` (Seq 4). Synced to the owner only. A simple read-only screen opened from the pathway menu. *This is the pathway's spine; everything else reads or writes it.*
- `ability/state/pathway/ReaderStates.java`: `OBSERVED` (marker on a target being studied, source = Reader), `WEAK_POINT` (Seq 3), `SIMPLE_MINDED` (Seq 2), `CONCEPT_EDITED` (Seq 1, holds an aspect + a mode).
- `ability/rules/pathway/ReaderReactions.java`: the WEAK_POINT damage bonus, the CONCEPT_EDITED rule, and the imitation factor (§4 Seq 6).
- `// Reader (Phase 4)` headers in `AbilityTags`, `WorldTags`, `WITHER_ABILITY_TAGS_EXEMPT`; creative tab; `getItems` map; lang; item models.

## 4. Abilities by Sequence

Numbers are *starting points* for `value()` formulas. Tooltips and the pathway JSON stay number-free.

### Seq 9: Reader
Canon: better memory and learning, hunger for knowledge, ritual magic.
- **Codex** [O], passive: opens the Codex screen. Knowledge comes from:
  - **Reading** [A]: reading a written book, an enchanted book or a lectern book you haven't read before (hash of title + author) gives a little general knowledge. Mystical books (new loot in strongholds, ancient cities, woodland mansions; *or* books written by other Beyonders — see Field Notes) give **pathway** knowledge.
  - **Watching** [O]: being near a Beyonder when they cast gives a trickle of knowledge of their pathway.
- **Quick Study** [C], passive: more vanilla XP from all sources, and enchanting/anvil costs reduced. A cheap, very "Reader" body buff.
- **Knowledge Hunger** [C], passive: craving. If you go a long time without learning anything new, sanity slowly falls (`SanityUtil.decreaseSanity`); learning anything restores the calm. Throttled check (once every few seconds).
- **Field Notes** [O], active: write what you know of one pathway into a book-and-quill. Another Reader who reads it gains part of that knowledge; a non-Reader gains nothing (or a little sanity damage from mystical text at high levels). This is how Readers teach each other and trade.
- Acting [C]: *learn*. Digest by gaining knowledge from sources you haven't used before (new books, new pathways observed). ActingType CUSTOM.

### Seq 8: Student of Ratiocination
- **Observation** [C], active: look at a target for a moment. You get what a sharp eye could see: health, armour, active states, and **a guess at their pathway and Sequence** whose accuracy depends on your Codex knowledge of that pathway. Low knowledge can give a *wrong* guess (canon: analysis can be wrong). Applies `OBSERVED`.
- **Deduction** [A], passive: once you've seen a target cast enough distinct abilities, the Codex deduces their pathway with certainty and gives a knowledge burst.
- **Trace Sight** [A], toggle with upkeep: recent footprints of entities that passed nearby show as faint particles for a short time (throttled, small radius, only entities that moved within the last half-minute). Good for tracking invisible players by their effects, not seeing them.
- **Expert Rituals** [C], passive: ritual success up, and you may skip one supplementary ritual material.
- Acting [C]: *reason it out*. Digest by correctly deducing a Beyonder's pathway (Deduction or a correct Observation guess) and by finishing rituals.

### Seq 7: Detective (Knowledge Keeper)
- **Reconstruction** [C], channel through `ActiveCasts`: replay what happened in an area over the last few minutes as faint ghosts (`PlayerMobEntity` copies, client-side only for the caster), plus a short text log of notable events ("a Beyonder cast fire here", "a chest was opened", "someone died here"). Names show only if your knowledge or Sequence is high enough versus theirs; otherwise "an unknown Beyonder of the Sailor pathway".
  - Needs a **trace log**: see Q2 and Risks. Proposal: a per-dimension ring buffer of notable events only (deaths, casts, container opens, block breaks by players), short retention, capped per chunk.
- **Detective's Eye** [A], passive: hits on an `OBSERVED` target deal a bit more (a PHYSICAL rule in ReaderReactions). Rewards studying first.
- **Weapon Skill** [C], passive: attack speed and agility through `applyAllModifiers`. Canon: decent by normal standards, weak next to combat pathways. Keep it modest.
- Acting [C]: *solve cases*. Digest by Reconstructing a scene that contains a death or a crime against another player, and by finding the person responsible (Observing them afterwards).

### Seq 6: Polymath (**the signature system**)
Canon: analyse, remember and imitate powers; it can be wrong; it never copies authorities.

- **Analysis** [C], passive + Codex:
  - Every ability you *see* cast (via `AbilityUseListener`, within range, same shadow-world side, line of sight) gains analysis %. Being **hit** by it gains more. Your Codex knowledge of its pathway multiplies the gain.
  - Higher-Sequence abilities analyse slower; Demigod abilities (Seq 4 and below) need much more and can only start once you're Seq 6 with high pathway knowledge.
  - **Passives** can't be analysed by watching. They need a corpse or a Beyonder Characteristic of that pathway (an *Anatomy* ritual at the ritual table, consuming nothing but taking time) [C].
  - Never: anything with `Aspect.AUTHORITY`.
- **Imitation** [C], one moded item (`ModedAbility`) holding your prepared imitations:
  - An ability at 100% analysis can be *imitated*. You may know any number, but only a few are **prepared** at once (slots grow by Sequence).
  - Cast through the normal off-pathway path with `AbilitySource.IMITATED`. The snapshot gets an **imitation factor** instead of the usual penalty: about 20–50% at Seq 6 (scaling with knowledge and digestion), 60% at 5, 80% at 4, 90% at 2, 100% at 1 (canon numbers, code only).
  - Spirituality cost is the original's, a little higher. Cooldown is its own (shared per imitated ability).
  - **Imitations always differ** [C]: each imitation gets one *quirk* rolled when it's learned (shorter duration, wider but weaker, slower projectile, different colour of FX). The quirk is visible in the Codex.
  - **Botched analysis** [C]: if you imitate from analysis gathered mostly at low knowledge, there is a chance the imitation *mutates* (a worse quirk) or *fails* on cast with a small backlash. Re-studying fixes it.
- Acting [C]: *be a jack of all trades*. Digest by using imitations from **several different pathways** in one fight, and by completing analyses.

### Seq 5: Mysticism Magister
Canon: Mystic Arts, built by analysing principles; fast, subtle, sometimes without materials; arts that need preparation are unusually strong.
- **Principles** [O]: every completed analysis also unlocks the *principles* inside it, read from its hits and values: its nature aspects (fire, cold, mental, purification…), its form (bolt, burst, aura, ward, mark), and its effect states. Principles are shared across abilities: analysing three fire abilities doesn't give three fire principles.
- **Mystic Arts** [C]/[O], one moded item: compose your own spell at a writing desk (or the ritual table) from **one form + one or two natures/effects** you hold. Example arts:
  - Bolt + Fire = a firebolt. Ward + Purification = a holy barrier. Mark + Bleeding = canon's *mirror curse* (worsens the wounds of a marked target).
  - **Quick** arts cast instantly with no materials but are weak; **Prepared** arts need materials and a short channel but are strong (canon).
  - Power is budgeted from your Sequence; every art uses the existing hit/value framework, so damage still goes through `LOTMDamage` and states through `States.apply`.
- **Starter Arts** [C]: on advancing you receive 6–13 random arts (canon: from the holder of Omniscience). In LOTMCraft: from the server's White Tower if one exists, otherwise from the Tower itself (flavour).
- **Steady Mind** [C] (canon: delay loss of control): an art on an ally that slows their sanity loss for a while.
- **Mystical Crafting** [C], unreliable: try to turn Beyonder ingredients into a one-use mystical item. Low success, chance of a cursed result.
- **Ritual** [C]/[A] (canon: teach 50 all-rounders, or 5 Mid-Sequence Beyonders who found the acting method themselves): **Lectures**. Give your Field Notes or teach at a lectern; each *distinct* learner counts. Two routes:
  - 50 learners (players or librarian villagers who "attend" a lecture at your lectern) → a balanced Magister: bonus to every principle.
  - 5 Beyonders of Seq 7 or lower who reached their current Sequence (owner: tracked through acting completion) → strongest in **their** pathways: faster analysis of those.
- Acting [C]: *invent*. Digest by creating new arts and by teaching.

### Seq 4–0: design rule for the high Sequences
As in the Seer draft, **each Sequence brings a new system**; earlier abilities scale quietly through their formulas and the imitation factor.
- **4:** you see what comes next.
- **3:** you see what holds things together, and pull it out.
- **2:** you always choose right.
- **1:** you know everything about a target, and you can rewrite what a concept means.
- **0:** knowledge itself becomes a weapon.

### Seq 4: Prophet — *What Comes Next*
- **Foresight** [A], toggle with upkeep: in combat, ghost previews of incoming projectile paths and the next lunge of mobs targeting you appear a moment early. Information only, no auto-dodge (that's Seq 2).
- **Prophecy** [C], active: ask the Codex about a known target or place and get the *most likely* near future as a vague line ("they will return to the place they sleep", "a raid will come to this village before the next dawn"). Built from real data (respawn point, raid odds, weather, the target's recent habits), worded vaguely. Not a divination: no anti-divination interaction except against Seq ≤ 4 targets.
- **Astral Arts** [C]: new principles only a Demigod can analyse, including **Worm Bane**: an art that kills individual worms (canon). This is a designed counter to the Seer's Seq 4 worms and the Monster's/Marauder's Worms of Time and Stars.
- **Seal Reading** [C]: Observation now reveals what's inside seals (Prisoner seals, sealed artifacts, Door seals): what's sealed and roughly how strong.
- **Incomplete Mythical Form** [C]: illusory bookshelves with eye-pools around you (FX), small resistance boost. Short, costly.
- **Ritual** [C]/[O] (canon: find fragments of your own future in the spirit world and make them come true): **Future Fragment**. When you're ready, the potion shows you three fragments drawn from a list ("you stand on the highest point in sight at midnight", "you hold a book you have never read", "a Beyonder of another pathway thanks you"). Fulfil all three within a time window, then drink. Each fragment is a simple, server-checkable condition.
- Acting [C]: *prophesy*. Digest when a Prophecy you made comes true.

### Seq 3: Cognizer — *Principles*
- **Essence Sight** [C], passive: Observation can't be fooled by disguises, illusions or concealment of same or lower Sequence (a CONCEALMENT rule).
- **Weak Point** [C], active: mark a target's weak point (`WEAK_POINT` state). Hits on the marked target from you **and allies** deal much more for a short time.
- **Leverage** [C], active: canon "topple a mountain by removing one key rock". Look at a structure (a player build, a cliff, a tree): the ability finds the block whose removal makes the most unsupported blocks above it fall, and pulls it. The rest collapse as falling blocks. Block budget, protected-area and spawn checks, never containers (see Risks).
- **Hear Prayers** [C], passive: reads `Faith` data within range: who is praying to you or to the White Tower faith.
- **Ritual** [C]/[A] (canon: study an Angel of Hermit or Paragon): study a Characteristic or corpse of a **Mystery Pryer or Savant at Seq 2 or lower** with the Anatomy ritual, or receive a blessing from such a player, or use a matching sealed artifact.
- Acting [C]: *understand*. Digest by bringing down targets through Leverage or Weak Point rather than raw damage.

### Seq 2: Wisdom Angel — *The Right Choice*
- **Right Choice** [C], passive with a long cooldown: when a hit would kill or nearly kill you, you automatically take the best available response: a short blink out of the area, a block, or casting a prepared ward art. Information + reflex, once per cooldown. Never against true damage.
- **Flaws** [C]: Observation shows the best exploit for each target: the nature it is weakest against and which of your imitations or arts hits that.
- **Simple-Minded Seal** [C] (canon: a seal that left its victim simple): `SIMPLE_MINDED` state. The target can only cast its lowest-Sequence abilities and mobs lose complex AI goals, for a while.
- **Complete Mythical Form** [C]: the tower of books with brass eyes. Nearby non-allies who **look at it** take sanity loss (knowledge as calamity, foreshadowing Seq 0).
- Angel's Flight already exists here.
- **Ritual** [C]/[A] (canon: bring down an Angel with intellect, not strength): defeat a Seq ≤ 2 Beyonder (or a boss of that tier) while dealing **little or no direct damage yourself**: traps, environment, Leverage, allies, imitations. Tracked from `LOTMDamage` sources.
- Acting [C]: *be wise*. Digest by winning fights where Right Choice or Flaws decided the outcome.

### Seq 1: Omniscient Eye — *Information*
- **Omniscience (information)** [C]: Observation on anyone or anything you've met before, at any distance: full state, past (a Reconstruction of their last actions), present (location and what they're doing) and future (a Prophecy). Same-dimension only; heavily blocked by anti-divination of Seq ≤ 1.
- **Astral World Mentor** [C], active: briefly redefine **one aspect** for a target (`CONCEPT_EDITED`): their hits of that nature (say, WATER or FIRE) **fail, misfire, or grow stronger** (your choice) for a short time. Never touches the target's own body (canon: one aspect, never the subject itself). This is a natural fit for the existing `Aspect` system.
- **Imitation at 100%** [C], still never authorities.
- **Ritual** [C]/[A] (canon: drink while half-chaotic but still aware): drink while under a chaos/corruption effect (high corruption, Frenzy, or a Demoness/Chaos source) but above a sanity floor.

### Seq 0: White Tower — *Knowledge Is Calamity*
- **Tower of Omniscience** [C] (Divine Kingdom): a pocket dimension, a tower of books. Inside, the White Tower's analysis is instant and imitation is above 100%. Builds on whatever Divine Kingdom framework exists (Death has one).
- **Open Source** [C]: write a weak art onto a scroll that **ordinary players** can cast with materials and spirituality (canon). Lets a White Tower "found" a school of magic on a server.
- **Calamity** [C]: Forbidden Knowledge. Show a target knowledge they can't bear: heavy sanity loss and corruption through the central helpers; weaker Beyonders may lose control.
- **Imitate anything** [C]: full strength, but authorities only in **outward form** (a visual-only version with no authority effect).
- **Ritual** [C]/[A]: survive a calamity caused by a being beyond Sequence 0: in LOTMCraft, a server event (owner Q).

## 5. Build order (batches on ability-rework)

Follow the conversion recipe (prep commit, worktree `p<N>-reader`, batch commits, runData after merge, then reviewer, debugger and knowledge-keeper).

1. **Prep:** the Codex attachment + screen, ReaderStates, ReaderReactions, tag headers, creative tab, reader.json skeleton, `AbilitySource.IMITATED`.
2. **Batch A, Seq 9–7:** Codex, reading, Field Notes, Observation, Deduction, Trace Sight, Detective's Eye. Reconstruction last (it needs the trace log decision).
3. **Batch B, Seq 6:** Analysis + Imitation. **Fable review**: it touches `Snapshot` and casting any ability in the mod.
4. **Batch C, Seq 5:** Principles and Mystic Arts. The biggest single system; consider a first cut with a fixed list of ~10 art recipes before the free composer.
5. **Batch D, Seq 4–3:** Foresight, Prophecy, Worm Bane, Weak Point, Leverage.
6. **Batch E, Seq 2–0.**
7. Acting, rituals and FX land with each batch.

Batches A–B alone make a playable, distinct PvP pathway.

## 6. Owner questions
- **Q1. Imitation reach.** Can Polymaths imitate *every* converted ability, or should some be flagged "not imitable" besides authorities (summons, transformations, domains)?
- **Q2. Reconstruction's trace log.** (a) A global, bounded ring buffer of notable events; (b) only record near Readers of Seq ≤ 7; (c) only replay the Reader's *own* past (cheap, much weaker). I suggest (a) with a short retention.
- **Q3.** Prepared imitation slots per Sequence (suggest 3 / 4 / 5 / 6 / 8 / 10 / unlimited).
- **Q4.** Does a player get notified when a Reader finishes analysing one of their abilities? Canon says no; PvP fairness might say a subtle hint.
- **Q5.** Knowledge Hunger: real sanity drain or only a flavour message?
- **Q6.** Mystic Arts: a free composer, or a fixed list of recipes first?
- **Q7.** Seq 5 ritual: do librarian villagers count as learners, or players only?
- **Q8.** Leverage on player builds: allowed in PvP, only in claimed-free areas, or never?
- **Q9.** Seq 0 ritual: what counts as a calamity "beyond Sequence 0" on a server?
- **Q10.** Should mystical books be new loot, or should only Beyonder-written Field Notes give pathway knowledge (more player trade, less world-gen work)?

## 7. Risks
- **Imitation touches every ability.** Each converted ability must cast correctly from a non-owner with a factor below 1. Toggles, ActiveCasts and summons owned by an imitator need testing per pathway; anything that breaks gets the Q1 flag.
- **Observation feed cost.** The `AbilityUseListener` runs on every cast server-wide; it must only look up Readers in range (a cheap nearby-players query), never scan the level.
- **Trace log memory.** Bounded per chunk and per dimension, short retention, notable events only, saved or dropped on restart (decide).
- **Shadow World and allies.** Observation, Analysis, Weak Point, Reconstruction and the Mythical Form gaze all check the shadow-world separation; AoE gazes skip allies.
- **Sin-Bearing.** OBSERVED, WEAK_POINT, SIMPLE_MINDED, CONCEPT_EDITED go through `States.apply`; Calamity uses the sanity and corruption helpers.
- **Block changes.** Leverage needs a block budget, protected-area and spawn checks, and must never move containers.
- **The Codex is saved data.** Attachment, synced to its owner only, with a clear rule on death (kept) and on losing the Sequence (keep knowledge, lose imitations above the new Sequence).
