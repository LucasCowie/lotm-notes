---
title: Justiciar Pathway Implementation Draft
status: draft
date: 2026-10-14
branch: factions (design targets ability-rework framework)
tags: [lotmcraft/spec, lotm/pathway/justiciar]
---
# Justiciar Pathway: Implementation Draft

How the Justiciar (Arbiter) pathway would go into LOTMCraft on the rework framework. It is a starting point for owner decisions, not a final spec. Canon source: [[Justiciar Pathway]].

Labels: **[C]** canon, **[A]** canon idea adapted to Minecraft, **[O]** original LOTMCraft content.

## 1. Where the pathway stands today

A shell, like the Seer was. Nothing can be cast.

| Piece | State | Where |
|---|---|---|
| Pathway class, names, IDs, stats | Exists. `getColorFormatting` is GOLD | `beyonder/ArbiterClass.java` |
| Ten sequence classes, linked 9→0 | Exist. Acting maps empty, no rituals | `beyonder/pathway/arbiter/*Sequence.java` |
| `getItems` | Only `ALLY_MAKER` at Seq 9 | `ArbiterClass.getItems` |
| `applyAllModifiers`, `add/removeAllEvents`, `sanityEvent` | Empty | `ArbiterClass` |
| Corruption layer | Exists; clears at Seq 2, empty 50–80% thresholds | `LayerClasses/ArbiterCorruptionLayer.java` |
| Pathway JSON | Seq 9 Cogitation, Seq 2 Angel's Flight | `assets/lotm/pathways/arbiter.json` |
| Potions, characteristics, painting | Exist (models) | `models/item/potions/arbiter_*`, `characteristics/arbiter_*` |
| Ability folder | **None** | |

Canon note: Son of Chaos is sealed, so the pathway has **lower corruption pressure** than other Outer-Deity pathways. Keep the corruption layer gentle (slower gain, the existing 200-tick decay is fine).

## 2. Pathway identity

The Justiciar is about **Order: declaring rules, then punishing whoever breaks them.** Other pathways change the fight; the Justiciar changes *what is allowed* in the fight.

Design pillars, by tier:
- **9–8: The officer.** Presence that makes people back down, a policeman's instincts, a home territory (Jurisdiction) that knows them.
- **7: The interrogator.** Attacks on the soul, not the body. Truth extraction.
- **6–5: The court.** Spoken Verdicts that set local rules (the signature system starts here), then Punishment of whoever breaks them.
- **4–3: Demigod.** Imperatives (huge rule zones that change how mysticism works), Contracts, Deprivation of single powers, the Sword of Judgment against disorder.
- **2–0: Authority.** Balance (split and equalise the battlefield), Order Proxy over a whole territory, then permanent world rules.

The one-sentence pitch: **every Justiciar power is a rule, and every rule has a violator.**

### Overlap guard

| Other pathway already has | The Justiciar must not copy it. Instead it gets |
|---|---|
| Bard `JudgmentOfJustice` (marked target is weakened when it breaks *your Justice*) | Justiciar judgment is **zone + announced rule** based, not a single marked target with a moral code. Punishment (Seq 5) marks *violators of a rule*, not a chosen target. |
| Bard Notary contracts (`NotaryContract*TickLayer`, witnessed by the Sun) | Imperative Mage Contracts bind through **Order**, become a state on both signers, no god-witness fire/ray punishment. Reuse the Notary data shape if it fits; different consequence. |
| Apprentice `Exile` (item id `exile` taken) | Ids prefixed `verdict_` (`verdict_exile`). Justiciar Exile is a **push / ejection from a zone**, at Seq 4 a void banishment. |
| Black Emperor (Lawyer) — finds loopholes, distorts rules | Justiciar *enforces and creates* rules. Never "bribe" or "exploit". Keep the pair as mirror images. |
| Prisoner `Binding` chains / `SealedUtils` | Imprison and Confinement are **transparent walls of law**, a new `TeleportLocks.Lock`, not chains. |

## 3. Existing systems to reuse (do not rebuild)

| Need | Reuse | Note |
|---|---|---|
| Banning powers in a zone (Prohibition) | **`Aspect` on every `AbilityDef`** (`TELEPORT`, `CONCEALMENT`, `SUBSTITUTION`, `FIRE`, `MENTAL`, …) | The core trick: a Prohibition bans an **Aspect**, and the cast gate refuses any ability whose `aspects()` contains it. One check, works for every reworked pathway for free. |
| Banning teleports / escapes | `TeleportLocks` (add `Lock.CONFINED`, `Lock.IMPRISONED`) | Already checked by mixins, ender pearls, traversal and the cast gate (`refuseCast`). |
| Afflictions | `BeyonderUtil.applyStun / applyAwe / applyAbilitySeal / applyBleeding`, `States.apply` | Awe = Authority, Stun = Intimidation, ABILITY_SEALED as the fallback for Deprivation. All go through Sin-Bearing. |
| Marking | `LOTMStates.MARKED` exists (neutral, generic) | Punishment gets its **own** state (§3 new pieces) because it carries stacks and an owner. |
| Mind/soul damage | `Aspect.MENTAL`, `Aspect.SPIRIT`; `Trait.SPIRIT` / `INCORPOREAL` targets; `LanguageOfTheDead.weakenMind` | Psychic Piercing is a `SPIRIT` hit that ignores armor and hits spirits. |
| Territory | **`FactionData` chunk claims** (factions branch) | Jurisdiction = your faction's claimed chunks, or a personal radius if factionless. See §4 Seq 8. |
| Area lookups | `BeyonderUtil.getNonAlliesNearby / getEntitiesInArea` | Shadow world + allies handled. |
| Damage | `LOTMDamage.deal/area`, `LOTMDamageSource.isDodgeable` | Death verdict's punch is one non-repeating blow. |
| Rituals, acting | `RitualClass`/`RitualType`, `ActingClass`/`ActingType` (see `bard/JusticeMentorSequence` for an example) | |
| Angel's Flight, Cogitation | Already in arbiter.json | Keep. |
| Proximity chat | `proximitychat/` | Optional: speaking a Verdict is heard by nearby players (canon: rules work only once announced). |

### New shared pieces (prep commit, before any ability)

1. **`RuleZone` (the signature system) [O]** — a server-side registry of active rules.
   - Data: owner UUID, dimension, shape (sphere radius or chunk set), expiry tick, `RuleKind`, payload (a banned `Aspect`, a banned movement like flight, or a `Lock`), strength (caster's sequence).
   - Kept in a `SavedData` per level (survives relog), synced to clients only for the border visual.
   - **One** query: `RuleZones.violates(LivingEntity, RuleKind, payload)`. Called from the cast gate, flight tick, and `TeleportLocks`. No per-zone ticking of entities — check on action, not every tick.
   - **Announcement [C]:** creating a rule sends one line to every non-ally player in the zone ("§6Flight is prohibited here.§r"). An unannounced rule doesn't exist; that's the canon cost.
   - **Strength [C]:** a rule fails against a target 2+ Sequences higher than the caster (`BeyonderUtil` sequence compare); same pathway, higher Sequence is immune.
   - Rules bind the **owner** too [C], except where noted. This is the pathway's real cost.

2. **Violation ledger [O]** — `ability/state/pathway/ArbiterStates.java`:
   - `VIOLATOR` (stacks, owner UUID): added whenever an entity breaks an active rule (refused cast, broke flight ban, attacked inside Jurisdiction, hit the Justiciar or an ally). Decays over time.
   - `PUNISHED` (Seq 5 mark, owner, stacks).
   - `IMPRISONED`, `CONFINED` (back the new `TeleportLocks` locks).
   - `DEPRIVED` (payload: one ability Item, Seq 4).
   - `CONTRACT_BOUND` (contract id).
   - Every Justiciar damage scaling reads VIOLATOR stacks: **the more disorder you caused, the harder the law hits.** This is the pathway-wide identity in one number.

3. `ability/rules/pathway/ArbiterReactions.java` — Disciplinary Paladin's interrogation resistance vs. Spectator mind-reading / Hypnosis; Balancer equalisation hook.

4. A `// Arbiter` header in `AbilityTags`, `WorldTags`, `WITHER_ABILITY_TAGS_EXEMPT`, `removeTags`; creative tab; `getItems` map; lang; item models.

5. Entities: `TortureDeviceEntity extends LOTMob` (illusory, spirit-only damage), `SwordOfJudgmentEntity extends LOTMProjectile`, `BrassPillarEntity` (Seq 4/2 creature form visual only).

## 4. Abilities by Sequence

Numbers are starting points for `value()` formulas. Tooltips and pathway JSON stay number-free.

### Seq 9: Arbiter
- **Authority** [C], passive: non-ally mobs within a short range sometimes hesitate (brief `applyAwe` on first aggro, throttled per target); villagers give better trades. Players get a tiny attack-damage debuff when *they* hit you first (they "lose confidence"). Checked on hurt/aggro events, not per tick.
- **Combat Instinct** [C], passive: small attack speed + knockback resistance via `applyAllModifiers`.
- **Cogitation**: exists.
- Acting [A]: uphold order. KILL acting on hostile mobs that are attacking a villager or a player; CUSTOM for being in a faction role (officer/leader). *Canon: holding an official post strengthens the instinct.*

### Seq 8: Sheriff
- **Jurisdiction** [C/A], passive + one active (claim):
  - Factioned: your faction's claimed chunks **are** your jurisdiction (cap 5× the base size if you are leader/officer — canon "official appointment").
  - Factionless: claim a radius around a point (one at a time, re-claim on cooldown).
  - **Familiarity** [A]: a per-player counter that rises while you spend time inside (store minutes in WorldTags, check once a minute). Higher familiarity → stronger buffs inside: regen, speed, and Sheriff's Sense range.
- **Sheriff's Sense** [C], passive: inside jurisdiction, glow (client-only via ClientUtil) non-allies who are hostile or carrying corruption/high VIOLATOR for a few seconds when they enter. Outside, a short-range version. Throttled every 20 ticks.
- **Recognition** [C], active: look at a player → remembered. Later, use on the item to get a direction + rough distance to a remembered player (respects anti-divination; reuse divination's anti-divination check).
- **Weapon Proficiency** [C], passive: bonus with swords, crossbows, tridents.
- Acting: arrest — KILL acting on VIOLATORs inside your jurisdiction; CUSTOM: catching a player you Recognized.

### Seq 7: Interrogator
- **Psychic Piercing** [C]: short-range beam from the eyes, `SPIRIT` aspect, ignores armor, full damage to spirits and `INCORPOREAL`.
- **Psychic Lashing** [C], toggle: your melee weapon carries lightning that hits spirits (adds `SPIRIT` to melee). Spirituality drain while on.
- **Whip of Pain** [C/A]: lash a target; while lashed, **they can't use CONCEALMENT abilities or disguises**, and you see their pathway and Sequence (the "confession"). Players also get their sanity nudged (`SanityUtil.decreaseSanity`).
- **Illusory Torture Devices** [C]: summon a few `TortureDeviceEntity` (branding iron, rack) around a target; damage only the spirit (mental damage + mental-strength weakening via `LanguageOfTheDead.weakenMind`).
- **Demolitions** [C/A], passive: TNT and explosive damage you cause is stronger; you take less from explosions.
- Acting: interrogate — CUSTOM on Whip of Pain revealing a Beyonder; HURT with Psychic Piercing.

### Seq 6: Judge — *Verdicts* (signature system begins)
One item, **Verdict**, with a selectable sub-verdict (left-click cycles, like other multi-mode abilities). Each one is announced to the area.
- **Prohibition** [C]: creates a `RuleZone` banning one thing. Options at Seq 6: *Flight* (wings, elytra, creative-style flight), *Teleportation* (`Aspect.TELEPORT`), *Invisibility* (`Aspect.CONCEALMENT` + vanilla invisibility). Shadow-merged is not "invisible" [C] — don't reveal SHADOW_RULER.
- **Imprison** [C]: freeze a single target in transparent law: `IMPRISONED` state (stun + `Lock.IMPRISONED`). Pre-used substitution still escapes [C]. Use again on them to "Release".
- **Confinement** [C]: a transparent cell (small cube). Inside entities can't leave by walking or teleporting (`Lock.CONFINED`); substitution puts them back inside [C].
- **Death** [C]: declare a target dead, then dash in a line of afterimages for one big unblockable punch (one non-repeating blow).
- **Flog** [C]: invisible whip, damage + `applyBleeding`.
- **Exile** [C]: knockback blast that throws targets (spirits too) far away.
- **Maintain Secrecy** [C]: skip for now (pure roleplay; see Q5).
- Authority upgrade: Awe aura becomes stronger (Judge's gaze makes mobs avert).
- Acting [A]: pass judgment — CUSTOM each time a Prohibition refuses an enemy action; KILL on a VIOLATOR.

### Seq 5: Disciplinary Paladin
- **Punishment** [C], passive + active: anyone who is a VIOLATOR, attacked you, or is "out of place" (undead in daylight jurisdiction, Deviants, Spirits) can be **Punished**: mark with `PUNISHED`; you glow dawn-light (sustained FX, played once on apply), deal bonus damage to them, and they get invisible shackles (slowness, no sprint) and a fear cue.
- **Stacked Prohibitions** [C]: a target can be hit by the same Prohibition twice — the second layer works against targets one Sequence higher.
- **"Violators will be punished"** [C]: a declared Prohibition now auto-hits the first person who breaks it with a guaranteed Flog.
- **Self-Restraint** [C], passive: resists Spectator mind reading, hypnosis, Whip-like truth effects (`ArbiterReactions`).
- **Death (upgrade)**: targets a body part — the punch also applies a lasting debuff (legs: slow, arms: weakness).
- Ritual [C]: hunt down and kill, alone, a **wanted** Beyonder of Seq 5 or higher. *Adaptation:* the target must have a bounty (faction system) or high VIOLATOR stacks, and no ally may hit them during the fight. `RitualType.KILL`.

### Seq 4: Imperative Mage — *Imperatives* (Demigod)
Design rule for 4–0: abilities express **authority over rules**, not bigger numbers.
- **Imperative** [C]: a large `RuleZone` that rewrites *how mysticism works*, for a short time. Bigger area → shorter. Affects **everyone, own side included** [C]:
  - *Weaken Mysticism, Strengthen Reality*: every ability cast costs more and deals less; vanilla weapons deal more.
  - *Strengthen Mysticism*: the reverse.
  - *Levitation / Slowed Missiles*: projectiles (`LOTMProjectile` and arrows) slow down inside.
- **Contract** [C]: two players sign (both right-click within a window). Choose a clause from a short list ("will not attack each other", "will not leave this area", "will not use [ability]"). Breaking it: `CONTRACT_BOUND` violation → instant Punishment from the world (damage + ability seal). Order, not a god — no fire or sunray.
- **Deprivation** [C]: block **one** ability of the target for a while (`DEPRIVED` with that Item; cast gate refuses it). Not stolen [C]. Can't be dodged, only resisted by level. Seeing their power colours → a menu listing the target's abilities to pick from.
- **Position Sight** [C], passive: see whether a looked-at entity is a Beyonder and their Sequence; concealment hides the level, not the status.
- **Prohibition upgrades** [C]: ban *Substitution* (`Aspect.SUBSTITUTION`), ban *leaving the area* (zone border acts as Confinement), ban marionette swaps.
- **Execution** [C]: downward fist from afar — a delayed strike at the looked-at spot. **Exile (upgrade)**: into the void — removes the target to a short Spirit-World-like banishment, then returns them.
- Incomplete brass pillar form: visual only for now.
- Ritual [C/A]: "write a law and see it broken ten thousand times". *Adaptation:* keep one Prohibition zone you created alive and have it refuse/punish N actions (counter in WorldTags). `RitualType.ACTION`.

### Seq 3: Chaos Hunter — *Disorder & Judgment*
- **Sword of Judgment** [C]: summon a brass sword that strikes a target and **can't miss**; damage scales with the target's VIOLATOR stacks. Optionally steps you to them through order (teleport to target — this ability tags `TELEPORT_LOCK` so your own Prohibitions don't block it).
- **Cut Away** [C]: the sword can sever a curse or transformation on yourself (clear CURSE-aspect states).
- **Disorder Sense** [C]: lock on and track the highest-VIOLATOR or highest-corruption entity in range.
- **Calm Disorder** [C]: end lingering chaotic effects in an area (put out fires from abilities, remove frenzy, wrath).
- **Balancing (early)** [C]: split the area into two zones; nobody can cross the line for a short time (TeleportLock + barrier).
- **Prohibition upgrades** [C]: ban concealment — hidden enemies are revealed; ban marionettes.
- **New Imperatives** [C]: *Eternal Rest* (undead and spirits inside take steady damage, can't revive); *Weaken Truth* (reverse — rare, for illusion play).
- Jurisdiction grows; near-instant travel between familiar spots inside it.
- Ritual [C/A]: single-handedly end an incident of Angel-level power and restore order. *Adaptation:* defeat a Seq 2-or-higher Beyonder/boss inside your own jurisdiction while losing no blocks/allies above a threshold.

### Seq 2: Balancer — *Balance*
- **Battlefield Division** [C]: split the area into several balanced zones; Saints and Angels can't cross until their fight ends. Anyone too strong is ejected for a while.
- **Equalise** [C]: in a duel, pull the enemy's strength to roughly yours for a while (a multiplier state on their damage/resist); shorter against higher targets.
- **Laws and Decrees** [C]: place **several Prohibitions and buffs at once** as one zone (e.g., ban CURSE, CORRUPTION and FLESH aspects together).
- **Imbalance Sense** [C]: reveals concealed targets.
- Angel's Flight: exists. Full brass pillar form.
- Ritual [C/A]: create a lasting balance. *Adaptation:* your faction keeps a non-aggression arrangement with N others for a long real-time span; or end a war between two factions. **Needs owner input (Q3).**

### Seq 1: Hand of Order — *Order Proxy*
- **Order Proxy** [C]: set rules on an **entire faction territory** (your jurisdiction), not just a radius: e.g., "no PvP here", "no block breaking by non-members", "no flight", "no teleport out". Can also **suspend** another faction's rules in a zone you're in. Nothing permanent [C].
- **Sense Order** [C]: notified when an ally dies or a rule of yours is broken anywhere in your jurisdiction.
- **Isolation** [C]: stand apart — immune to area effects of other zones.
- Ritual [C/A]: found or rule a nation. *Adaptation:* lead a faction with N members (Beyonders count more) and a territory over a threshold.

### Seq 0: Justiciar — *Order, Judgment, Balance*
- **World Rules** [C/A]: create **permanent** rules across a territory, up to a server-config limit. Rules bind you too; you can repeal them. Examples [C]: "lost items count as abandoned", "all beings are equal under the law" (Sequence damage scaling disabled inside), "resurrection is banned here" (blocks REVIVAL aspect), "no one leaves without permission".
- **Judgment** [C]: remotely judge anyone with VIOLATOR stacks against your rules; repeat violations escalate the punishment up to death.
- **Balance (Abstract)** [C]: force balance on abstract things for a few minutes (reason vs. madness: freeze sanity/corruption change for a target).
- **Divine Kingdom: Ancient Court of Judgment** [C]: reuse the `DivineKingdomBlockEntity` pattern.
- Ritual [C/A]: a fair trial involving a True God. *Adaptation:* judge (with Judgment) a Seq 0 of another pathway under rules you set earlier, and the verdict lands.

## 5. Build order

1. **Prep commit**: `RuleZones` + `ArbiterStates` + new `TeleportLocks` locks + cast-gate Aspect check + headers/registration. Gametest: a Prohibition of TELEPORT refuses a Teleportation cast inside, allows it outside, and spares an ally.
2. **Seq 9–7** (cheap, proves the pathway): Authority, Jurisdiction (factions hook), Sense, Recognition, Psychic Piercing, Whip of Pain.
3. **Seq 6–5**: Verdict item (all sub-verdicts), Punishment. This is the batch that makes the pathway feel unique — review with `lotm-reviewer` (cast gate + locks are cross-cutting).
4. **Seq 4–3**: Imperatives, Contract, Deprivation, Sword of Judgment.
5. **Seq 2–0**: Balance, Order Proxy, World Rules. Depends on the factions branch landing.
6. Acting and rituals per sequence as each batch lands; pathway JSON lines; FX pass (fx-specialist): brass/copper and transparent "glass of law" palette, one-shot verdict stamps, sustained zone borders.

## 6. Owner questions

- **Q1. Rules bind the caster too?** Canon yes. Proposal: yes for Imperatives and World Rules, no for Seq 6 Prohibition (otherwise it's only a downside early).
- **Q2. Jurisdiction = faction claims?** Proposal yes, with a personal-radius fallback. Needs factions merged into the target branch.
- **Q3. Seq 2/1 rituals** depend on faction politics — OK to tie them to the faction system, or prefer a PvE alternative?
- **Q4. Prohibition targets.** Ban by `Aspect` (clean, generic) or by named ability (more canon-flavoured, more upkeep)? Proposal: Aspect.
- **Q5. Maintain Secrecy / chat verdicts.** Should Verdicts actually be typed or spoken (proximity chat in "Hermes") or just announced by the system? Proposal: system announcement, optional chat flavour.
- **Q6. World Rules (Seq 0) scope.** Which rules are allowed to be permanent on a public server? Needs a config allow-list.

## 7. Risks

- **Cast-gate check is cross-cutting.** Every reworked ability goes through it — must be a cheap lookup (zones indexed by chunk). Legacy (non-rework) abilities have no aspects and will slip past Prohibition until converted.
- **Permanent rules (Seq 0)** persist in SavedData; a bug can brick an area. Needs an op command to list/clear rules.
- **Self-binding rules** can lock the owner out of their own kit; make sure the owner can always repeal.
- **Flight ban** must cover several sources (Angel wings, elytra, creative-ish flight abilities); missing one is an obvious exploit.
- **Shadow world**: zones must use the shadow-world separation (a zone cast outside doesn't touch those inside).
