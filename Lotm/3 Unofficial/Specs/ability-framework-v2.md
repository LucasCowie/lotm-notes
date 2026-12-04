# LOTMCraft v2 — Mod Restructure Proposal

Status: proposal, design only. Nothing is implemented.
Worlds: new worlds only, so there are no data migration constraints.

**What this is:** the groundwork every pathway builds on, and a new layout for the code that holds it. It is not a feature.
- **What changes:** how abilities are declared, how damage lands, what can sit on an entity, what may be done, how projectiles meet, how numbers scale with Sequence, and where code lives.
- **Who builds on it:**
  - every pathway (the 14 playable ones and the 8 still to come);
  - factions, divination, Sealed Artifacts, Beyonder mobs, characteristics and dual+ Beyonders.

**Scope:** nearly every file is touched. This is a rework on the scale of the faction rework, the divination rework and the older pathway reworks (the Sailor pilot, then the Bard, Prisoner and Monster conversions), and it is run the same way:
- a long-lived branch, phases, a playtest jar per phase;
- a changelog for testers;
- one pathway at a time where pathways are involved.

The difference is depth. Those reworks rebuilt *one* system on top of the shared floor. v2 rebuilds the floor, so every system above it gets touched once.

Goals:
1. Projectile interaction.
2. Shared building blocks that pathways and abilities reuse.
3. Aspect × trait interaction.
4. Gates that are easy to add or edit in one place.
5. Hit, AoE and DoT as the three damage shapes.

All of it must be modular, expandable and fully customisable, and it must lower server TPS, MSPT and GC cost for large player counts.

**How to read this doc:**
- **Part A** says what is wrong today and weighs keeping the current system against v2.
- **Sections 1–15** design the groundwork, and §16 shows what builds on it.
- **§17** moves every other system that would otherwise need its own rework later.
- **§18** lists the extension points that let future features (e.g. the Monster Fate Ledger) plug in without core edits.
- **Part R** designs the code layout.
- **§12** lists what changes in each pathway.

## A. The case for v2

### A.1 How the mod is set up today

Measured on 3.0.0.a7 (`src/main/java/net/swimmingtuna/lotm`, 2492 Java files).

**Systems:**
- **Abilities:** run on the a7 cast framework (`ability/`): declared hits and values, a frozen caster snapshot, `LOTMDamage`, reaction rules, `LOTMState` effects, `ActiveCasts` and toggles. All 14 playable pathways are converted.
  - **Already there, so v2 extends rather than rebuilds:** the staged rule pipeline (CANCEL, STATE, ADD, RESIST, MULTIPLY, PAIR, CAP) with an `inert()` fast exit (`HitPipeline`); `ValueKind` values precomputed to `float[10]`; the `HIT_RATE` limiter for repeating hits; `States.apply` as the central state applier (ally/shadow check, `SinBearing.substitute`, creative/spawn refusal via `applyMobEffect`).
- **Old engine around it:** `BeyonderUtil`, `ModEvents`/`ServerEvents`, 124 `NewEventLoop` tick layers plus 14 passive-event classes, ~1000 persistent-data tag keys, and the legacy damage handlers still run around the framework.
- **Other systems:** factions (53 files, mostly packets and screens) and divination (`divination/`, its own query/strategy/task system) each built their own plumbing on that engine.

**Layout:**
- **Type-first packages:** `item/`, `entity/`, `beyonder/`, `events/`, `util/`, `capabilities/`, `networking/`, ...
- **One pathway is spread over 6+ packages:** `item/BeyonderAbilities/<P>`, `beyonder/pathway/<p>`, the flat `entity/`, `ability/state|rules/pathway`, `events/NewEventLoop`, `util/<P>*Util`.

### A.2 What is not great

**Systems:**

| Problem | Evidence |
|---|---|
| States are one-offs | 135 LOTMStates; ~25 are "hold the bearer" with their own `hold` code; ~9 "can't cast" variants; 8 do nothing at all |
| No single gate | 8+ mechanisms answer "can cast/move/teleport": `canUseAbility`, `isStunned`, `hasAbilitySeal`, a 14-branch `checkIfCanUseAbility`, `abilitiesArentSealed`, `TeleportLocks` (8 hardcoded locks), Night Domain `smothers`, mixins. 169 call sites each pick a different subset |
| Aspects barely read | 45 aspects are declared everywhere but read in ~22 places. State aspects are read only by the state-block check in `States.apply` (no state blocks are registered) and by `StateInstance`; `clearAll` is never called. There is 1 dev combo. 7 of the 13 pathway `*Reactions` files are empty stubs |
| Two damage paths | 187 raw `hurt(` in 93 files; legacy LivingHurtEvent handlers run before the new stages; 19 `getDamage` callers |
| Projectiles | One behaviour (the weaker is discarded). Each projectile scans the level every tick for clashes. Interactable hits are `lotmHurt(round(amount))` |
| Scaling | 1438 hand-written `s ->` formulas and no shared curve, so balancing means editing 1438 lambdas. Digestion changes no ability number |
| Sequence reads | `getSequence` (647 calls) recomputes every time; 520 inverted comparisons like `sequence <= 7`; "not a Beyonder" is `-1` in one place and `9` in another; one int cannot hold dual+ Beyonders |
| Tick cost | `ModEvents.handleLivingTick` runs layers for every living entity, across 124 `NewEventLoop` layers. `ActiveCasts` allocates a new record per cast per tick and carries per-cast data as a `CompoundTag`. Rule matching is a linear lambda scan per damage event. Some ticks sweep radius 100–1000 |
| Stringly-typed state | ~2350 `getPersistentData()` calls; ~1000 tag keys that must be listed by hand for cleanup |

**Layout and code health:**

| Problem | Evidence |
|---|---|
| God classes | `BeyonderUtil` 9782 lines in ~25 unrelated jobs; `ModEvents` 3465 lines / ~120 handlers; `ClientUtil` 3060; `SimpleAbilityItem` 1129; `ServerEvents` 768 |
| Pathways scattered | One pathway across 6+ packages; pathway-specific helpers in `util/`; core files import pathway classes (`BeyonderUtil` imports Apprentice, Bard, Monster, Prisoner, SecretsSupplicant, Sleepless, Spectator and Warrior classes and calls Prisoner's `Binding`; `AbilityCaster` imports Lawyer, Marauder, SecretsSupplicant and Sleepless classes) |
| Client code outside `client/` | 132 renderers/models in `entity/`, 20 packets and others import client classes (dedicated-server crash risk) |
| Two of everything | `caps/` + `capabilities/`; `AttachmentInit` + `CapabilityInit` + `CapabilitySyncer`; two `AttributeAdder`s; two `LOTMProjectile`s; `ModEvents` and `ServerEvents` both handle logout, dimension, clone, death and projectile impact |
| Copy-paste families | 22 `<Pathway>CorruptionLayer`s; Monster's calamity block twice; Criminal's stacking 3× |
| Dead code | ~35 classes referenced only by themselves |
| Monolithic registration | `ItemInit` 1530 lines; every ability is listed in `ItemInit` and again in `BeyonderUtil.getAbilities` |
| Networking | 231 packet classes behind a Forge-emulating shim; client-to-server validation is uneven (2 of 5 spot-checked validate fully) |

### A.3 The current system: pros and cons

**Pros:**
- **It works and ships.** All 14 pathways run on the a7 cast path and have been playtested through 3.0.0.a7. Nothing has to be rebuilt to keep releasing.
- **A real foundation already exists.** Declared hits and values, frozen snapshots, `LOTMDamage`'s ally/shadow/spawn gate, aspects, reaction rules and armed projectiles are all in place and proven.
- **Fast to add one-off content.** Any ability can do anything its author wants in its own class, with no shared vocabulary to learn first.
- **Familiar to contributors.** Type-first packages and one big `BeyonderUtil` are what most Minecraft modders expect, and `BeyonderUtil` makes helpers easy to find.
- **Each pathway feels distinct.** Hand-written behaviour means no pathway is forced into a shared mould.
- **No migration risk.** Feature work (factions, divination, new pathways, dual+ Beyonders) can continue on it today.

**Cons:**
- **Every new rule is a scavenger hunt.** A new universal gate (or a fix to an existing one) means finding and editing 8+ mechanisms and the call sites that use a subset of them.
- **Abilities can't build on each other.** Interactions are hand-wired between specific abilities, so cross-pathway reactions (fire melting any freeze, lightning on anything soaked) are rare and inconsistent.
- **Projectiles barely interact,** and checking for clashes costs a scan per projectile per tick.
- **Damage numbers can't be trusted.** Legacy handlers and raw `hurt` calls change damage outside the pipeline, so balance changes don't do what they say.
- **Balance is 1438 separate edits,** and digestion and Sequence bands have no shared effect.
- **Server cost grows with entity count, not with what is happening.** Per-entity tick layers, per-tick NBT, large-radius sweeps and per-projectile scans all add up.
- **Every system re-invents plumbing.** Factions, divination and each pathway bring their own tags, ticks, packets and checks.
- **Maintenance cost:** god classes, duplicates, dead code, client code in common packages and ~1000 hand-registered tag keys.

### A.4 The v2 rework: pros and cons

**Pros:**
- **One vocabulary for everything.** Aspects on what happens, traits on who it happens to, gates for what may be done. A pathway, artifact, faction perk or mob speaks the same language, so content composes: a reaction written once works for every matching trait.
- **Gates in one place.** A new universal gate is an enum value plus the traits that block it, and editing a gate is one registered check.
- **Damage you can trust.** One Strike/Resolver path for Hit, AoE and DoT, with no raw `hurt`, so a rule or balance change applies everywhere.
- **Projectiles interact.** Clash rules (deflect, absorb, merge, forced loser) work through a spatial index that costs nothing for a lone projectile.
- **Balance from one table.** `SequenceBands` sets the tier jumps, curves use two endpoints per ability, and digestion raises every number, counts included.
- **Built for large servers.** Only active entities tick, and only at their own period. There are no per-tick NBT reads and no large-radius sweeps, hits and gate checks allocate nothing, zones replace area entities, and saves stay small.
- **Groundwork for what is planned:**
  - factions (relational gates, zones for territory);
  - divination (CONCEALED/REVEALED traits, REVELATION vs CONCEALMENT rules, band gaps);
  - dual+ Beyonders (per-pathway `Seq`, `Gate.ADVANCE`);
  - characteristics (the ledger);
  - the 8 stub pathways.
- **One folder per pathway.** Adding, reviewing or deleting a pathway touches `pathway/<p>` and its `client/pathway/<p>` twin.
- **Healthier code:** no god classes, no duplicates or dead code, client code isolated, and one validated network path.

**Cons and risks:**
- **It touches nearly everything.** Every pathway, most entities, events, networking, registration, and the faction and divination plumbing get changed at least once. Review load is high, and regressions are certain until playtests catch them.
- **Merge pain with parallel branches.** Any branch in flight (factions, divination, a pathway branch, dual+ Beyonders) will conflict with moved and rewritten files.
  - Feature work either waits for a phase to land or rebases onto it.
  - The pathway-first move (Phase 3) is the worst for this.
- **Long road before the payoff.** Eight phases; the biggest wins (no tick layers, one damage path) arrive in Phases 4 and 6.
- **Temporary double APIs.** Old helpers live on as deprecated wrappers during migration, so for a while there are two ways to do things.
- **New infrastructure to own:**
  - the trait store and its HUD row, client sync, the tick wheel, the zone manager, the spatial index and the snapshot table;
  - all of it is code we maintain instead of vanilla.
- **Lost vanilla interop for traits:** no `/effect`, beacons or potions acting on them.
- **Balance reset.** Moving to shared curves and digestion changes numbers in every ability, so a full balance pass is needed (Phase 7).
- **Behaviour drift.** Collapsing 135 states into ~20 behaviours will smooth over some pathway quirks. Each conversion must check that a pathway still feels like itself, and keep `.custom` where it should.
- **Contributors relearn the rules.** CLAUDE.md, `CodingGuidelines.txt`, the conversion brief and the agent briefs all need rewriting.
- **Other work waits.** New pathways and dual+ Beyonders should wait for the vocabulary core (Phase 1), and ideally for traits (Phase 3), or they will be built twice.

### A.5 Recommendation

Do v2, the same way the earlier reworks were done:
- Run it on its own branch, with one playtest jar per phase.
- Land Phases 1–3 before starting new pathways or dual+ Beyonders.
- Freeze or rebase other feature branches at each phase boundary.

The current system is a working base, but each new feature now pays the cost of its missing groundwork. v2 pays that cost once.

The parts that can be dropped if the effort must shrink:
- the full pathway-first move (Part R §R2), since v2 works in the current packages;
- native networking (§R6).

Everything in sections 1–15 is the groundwork itself.

## 1. Architecture at a glance

```
            DEFINITIONS (immutable, built at registration, shared)
  Aspect(bitmask)  Trait(registry)  Gate(enum)  Curve/SequenceBands  HitDef  Shape  Rule
                                 │
            RUNTIME (per entity, flat, only for entities that need it)
  Body (saved): trait grants[] · casts[] · characteristics ledger      Derived (transient): Seq · trait bitset · gateMask · hitRate
  ActiveSet (who to tick) · TickWheel (when to tick) · InteractableIndex + ZoneManager (where things are) · SnapshotTable (per level)
                                 │
            RESOLUTION (one path each)
  Gates.check(...)      Strike → Resolver (Hit / AoE / DoT)      Clash resolver
                                 │
            RULES (indexed by bitmask, lambda only after the mask matches)
  modify · react · block · clash · cast · acting
```

Rules for every developer:
1. An ability never references another ability or another pathway's trait. It talks in aspects, traits and gates.
2. Declarative first, hook second, bypass never. Every building block has an escape hatch (`custom(...)`) that still runs inside the pipeline.
3. Nothing ticks unless it registered to tick, and nothing ticks more often than it asked to.

## 2. Shared vocabulary

There are two vocabularies and one rule shape:
- **Aspect:** what a *hit, ability or interactable* is made of (FIRE, PROJECTILE, SEALING, ...). It lives on definitions.
- **Trait:** what an *entity* is or is under right now (UNDEAD, SOAKED, CHAINED, HELD, BURNING, ...). It lives in the entity's `Body`.

Every rule reads `aspects of what is happening × traits of who it happens to, or who does it`.

### 2.1 Aspects
Keep the 4-axis enum (FORM, NATURE, FUNCTION, MARKER). An `AspectSet` is a `long` bitmask (45 < 64), so matching a rule is `(rule.any & hit.mask) != 0`. There are no `EnumSet` copies on the hit path.

### 2.2 Traits
A trait is a registered definition (`lotm:trait` registry), so pathways and add-ons define traits without editing a core enum. A trait on an entity comes from one of three sources:

| Source | Lifetime | Example |
|---|---|---|
| **Innate** | Permanent. Derived from entity type tags, pathway and Sequence; computed once and cached, never saved | UNDEAD (zombie), SPIRIT, BEAST |
| **Granted** | Timed or until removed, stored with power, source snapshot and typed data | CHAINED for 200 ticks at power 1.4 from caster X |
| **Conditional** | True while a condition holds; re-checked lazily (see below) or set by an event | SOAKED (in water or rain), CONCEALED |

**Two attachments:**
- **`Body` (saved):** granted traits and the characteristics ledger only.
- **`Derived` (transient, never saved):** the cached `Seq` (§15), innate and conditional trait bits, the combined trait bitset and the gate mask. It is rebuilt on load and on change. Derived values never reach save files, and they cannot come back stale after a load.

`has(trait)` is one bit test, whatever the source. Only granted traits are stored, ticked or cleansable; clearing an innate trait is refused.

**Lazy checks, no world pass:**
- Each innate and conditional trait keeps a *last-checked tick*. `has()` re-evaluates the condition only when that is older than the trait's period (20 ticks for SOAKED), then updates the bit.
- No entity is ever walked just to keep a trait fresh: a cow in the rain is soaked the moment a lightning rule asks, and an entity nobody asks about costs nothing.
- Events that change an innate source (transformation, pathway change) call `Traits.refresh(entity)` to update at once.
- **Fast paths refresh first:** `Gates.check`, the Resolver and `inert()` read the cached bitset and gate mask directly, so each first calls `Traits.refreshStale(e)`. That is one tick compare per lazy trait, re-evaluating only the stale ones. Without it, a soaked cow nobody has asked about reads as inert and skips the lightning reaction, and a carried trait (E9) never reaches the gate mask.

Behaviour hangs on the definition:
```java
HELD     = Trait.define("held").blocks(Gate.MOVE);
SEALED   = Trait.define("sealed").blocks(Gate.CAST);
CHAINED  = Trait.define("chained").is(HELD, TELEPORT_LOCKED).fx(LOTMFX.CHAINS);   // a family member, no new code
FROZEN   = Trait.define("frozen").is(SLOWED, COLD);                              // COLD is a trait family too
UNDEAD   = Trait.define("undead").innate(e -> e.getType().is(UNDEAD_TAG) || ...);
SOAKED   = Trait.define("soaked").conditional(20, e -> e.isInWaterRainOrBubble());
```
- **Families (`is(...)`):** a trait can be a kind of other traits. `has(HELD)` is true for CHAINED, MAZE_TRAPPED and TWILIGHT_FROZEN, and a rule on HELD hits all of them.
  - Each trait's **closure mask** (itself plus all its families) is computed once when the registry freezes.
  - On any change (grant, end, innate refresh, conditional flip) the entity's bitset is **rebuilt** as the OR of the closure masks of every trait it currently holds, from any source.
  - So ending CHAINED never clears HELD while MAZE_TRAPPED still holds it. A query is still one bit test.
- **Hooks** (periodic hit, attribute modifiers, onGrant/onTick/onEnd, `.custom`) exist only on granted traits. Innate traits are static and cost nothing per tick.
- **Bitset size:** sized once when the registry freezes, `long[(traitCount + 63) / 64]`. Add-ons can register traits without hitting a fixed limit. The 64-bit aspect mask on hits is unchanged.

### 2.3 Gates — what an entity *may do*
```java
enum Gate { CAST, MOVE, TELEPORT, SUBSTITUTE, USE_ITEMS, PASSIVES, HEAL, REGEN, BE_TARGETED, RECEIVE_BENEFICIAL, ACCOMMODATE, ADVANCE }
```
- **The mask:** each entity's `gateMask` is the OR of the `blocks(...)` of every trait it holds, from any source, taken over each trait's closure (itself and its families).
  - **Per grant, not per family:** a *filtered* grant (Arrogance, a list seal) adds no bits, even though its family `SEALED` blocks CAST. Each grant adds `grant.filter == null ? closureBlocks : 0`, and its filter is enforced by a registered gate check. Family membership still counts for `has()`, rules and cleansing.
  - It is recomputed only when its traits change (dirty flag), so `Gates.blocked(e, Gate.CAST)` is one AND.
- **Each value has a user today:**
  - SUBSTITUTE: No Escape.
  - USE_ITEMS: incorporeal forms.
  - PASSIVES: a sealed Characteristic.
  - RECEIVE_BENEFICIAL: the beneficial-effect blocker.
  - ACCOMMODATE and ADVANCE: §13.
- **New values:** a gate is added when a trait or check needs it, not in advance.
- **Absolute vs conditional blocks:** a mask bit is an *absolute* block (no cast at all, nobody may target you).
  - A block that depends on *who* or *what* never sets a bit. It is a registered gate check (§4) that reads the grant's data.
  - Relational examples: the charmed may not target their charmer.
  - Filtered examples: Arrogance blocks only abilities above your Sequence; a list seal blocks only listed abilities.
  - So `SEALED` with a filter sets no CAST bit. Only an unfiltered seal does.

See §4.

### 2.4 Curves — shared Sequence scaling
Bands: **Low** 9–7 · **Mid** 6–5 · **Demigod** 4–3 · **Angel** 2–1 · **God** 0.

`SequenceBands` holds one progress value per Sequence, `p(s)` ∈ [0, 1]. Steps are small inside a band and jumps are big between bands:

| Seq | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
|---|---|---|---|---|---|---|---|---|---|---|
| p (starting values) | 0 | .04 | .08 | **.20** | .26 | **.45** | .53 | **.72** | .82 | **1** |

A curve only states its endpoints: its value at the ability's **unlock Sequence** `u` and at Sequence 0. Every Sequence in between comes from the table, rescaled to the ability's own range, `q(s) = (p(s) − p(u)) / (1 − p(u))`:
```java
Curve.of(atUnlock, at0)       // geometric: atUnlock * (at0/atUnlock)^q(s)  (damage, radius, durability, duration)
Curve.linear(atUnlock, at0)   // atUnlock + (at0-atUnlock) * q(s)           (counts, small integers, anything that may be 0)
Curve.flat(v)                 // same at every Sequence
Curve.custom(s -> ...)        // escape hatch; still precomputed to float[10]
```
- **The unlock Sequence comes from the ability's constructor.** A Sequence 4 ability states its Sequence 4 and Sequence 0 values; nobody invents a Sequence 9 number.
- **Registration validates curves:** a geometric curve whose endpoints are not both above 0 is rejected with an error naming the ability. It must use `linear`.
- **Sequence 0 abilities:** when `u == 0`, `1 − p(u) = 0`, so the curve is `flat(at0)`. Registration rejects a Sequence 0 ability whose `atUnlock != at0`. With both rules no NaN or divide-by-zero can reach a cast.
- **Geometric is the default** because power in LOTM multiplies across tiers rather than adding. It also handles falling values such as cooldowns and costs (`Curve.of(200, 40)`).
- **Below the unlock Sequence:** stolen, copied and borrowed casts, and Sealed Artifacts used by anyone (§17), run below `u`. As in a7's `Snapshot.formulaSequence()`, curves read `max(seq, u)`, and a `Seq.NONE` caster reads at `u`. So the table entries below `u` are never read, and no curve calls `number()` on `Seq.NONE`.
- **No curve name needed:** each `ValueKind` picks its default interpolation, so `value("radius", RADIUS, 8, 120)` is enough.
- **Presets:** `DAMAGE_MINOR/MAJOR/ULTIMATE`, `RADIUS_*`, `DURATION_*`, `COST_*` and `COOLDOWN_*` are just stored endpoint pairs.
- **Rebalancing:**
  - Moving a column of `p` moves every ability at that Sequence.
  - Widening a gap (e.g. .53 → .72) makes the Angel jump bigger everywhere.
  - Endpoints stay per ability.
- **Sequence-gap rules:** the PAIR rule (§5.1) reads the same bands, so "a Demigod vs a Mid-Sequence" is one band-difference lookup.
- **Digestion:** the table is also how digestion raises numbers (§14). The values are a starting point for the curves balance pass (§10 phase 7).

## 3. Trait store and trait behaviours

### 3.1 Off MobEffect, into our own store
Granted traits live in the `Body` attachment as `TraitGrant {short def; int ticksLeft; float power; byte stacks; long castId; Object data}`.
- **Snapshots are saved with their grant and shared in memory:** each grant saves its `Snapshot` inline in the entity's `Body`. A grant stays whole across a dimension change, and across a crash between the entity save and a level's SavedData save.
- On load, snapshots are interned by cast id, so a storm that marks 100 mobs holds one `Snapshot` object in memory, not 100.
- The per-level `SnapshotTable` (reference-counted, dropped at 0) is used only by zones, which never leave their level.
- **Ticking:** only entities in the `ActiveSet` are ticked, on the `TickWheel` at each trait's own period (a 20-tick DoT costs nothing on the other 19 ticks).
- **Sync:** sent to trackers only when the *visible* set changes (icon, sustained FX), coalesced to one packet per entity per tick.
- **One entry point:** `Traits.grant(target, trait, ticks, power, snap)` keeps Sin-Bearing substitution, the ally/shadow-world check and the creative/spawn refusal. It returns the entity that actually received the trait.
- **Client mirror:**
  - A `ClientTraits` map per entity, filled by a `TraitSyncS2C` packet (def id, ticksLeft, power band, visible flag).
  - Sent on grant, end and refresh to the entity's trackers and the entity itself.
  - The client counts ticks down locally, with no per-tick sync.
- **HUD row:** drawn next to the vanilla effect row and in the inventory effect list, using `textures/trait/<id>.png`. A trait without an icon stays hidden. This code lives in `ClientUtil` and the client package only.
- **Commands:** `/lotm trait give|clear|list <entity> <trait> [ticks] [power]` replaces `/effect` for testing. `give` and `clear` need permission level 2 (ops), like `/effect`; `list` is level 2 too, since it reveals other players' traits. `list` shows each bit's source: innate, granted (with who granted it) or conditional.
- **Lifecycle:**
  - Granted traits are cleared on death (onEnd runs) and on pathway wipe (beneficial only).
  - They are persisted with the entity through the attachment codec.
  - Totem: `cleansedBy(TOTEM)` is on by default for harmful traits. Milk is off by default.
- **One API for effect-walking code:** the 28 files that walk `getActiveEffects()` (stealing, copying or cleansing effects, such as Fortune Appropriation, Cycle of Fate, Reboot, Placate, Cleansing Charm, Twilight Freeze/Accelerate, Seed of Filth, PlayerMob) and the 7 direct `hasEffect(...States.X)` reads use `Traits.forEach`, `Traits.copy(from, to, filter)` and `Traits.clearIf(entity, predicate)`.
- **Datagen:** trait hits keep their damage types. The 135 MobEffect registrations become `lotm:trait` registrations, still data-addressable by id.
- **Trade-off:** no vanilla `/effect`, beacon or potion interop for traits. In return we get control over stacking, typed data instead of NBT, gate masks, wheel-scheduled ticking, and no vanilla effect packets.

### 3.2 Behaviour traits and pathway traits
About 20 behaviour traits, each written once:

| Trait | Blocks / does |
|---|---|
| `HELD` | MOVE (+ client key-lock, speed −100%, server hold) |
| `SEALED` | CAST. With a filter (by aspect, by Sequence, list) it sets no mask bit and blocks through a gate check instead (§2.3) |
| `STUNNED` | is HELD + SEALED |
| `TELEPORT_LOCKED` | TELEPORT |
| `SLOWED` / `HASTENED` | speed attribute by power |
| `WEAKENED` / `EMPOWERED` | outgoing damage multiplier |
| `VULNERABLE` / `WARDED` | incoming multiplier, optionally per aspect |
| `PERIODIC` | DoT: a hit every N ticks (Bleeding, Holy Burn, curses) |
| `MARKED` | marker, readable by rules; optional reveal (glow) |
| `CONTROLLED` | AI/target override (Charm, Frenzy, Hypnosis, Battle Hypnotism) |
| `CONCEALED` / `REVEALED` | divination / targeting interaction |
| `NO_HEAL` | HEAL, REGEN |
| `BURNING`, `SOAKED`, `FROZEN` | elements (FROZEN is SLOWED + COLD) |
| `IMMUNITY` | a timed trait whose closure carries an immune-to-family marker; the one `Rules.block` mechanism (§6) reads it (Sun Stun immunity) |
| `TRANSFORMED` | grants innate-like traits + an attribute set (Wraith, Deviant, Werewolf) |

A pathway trait is a family member: a behaviour trait plus a name, FX and tuning, with no new code.
```java
CHAINED    = Trait.define("chained").is(HELD, TELEPORT_LOCKED).fx(LOTMFX.CHAINS);
STORM_SEAL = Trait.define("storm_seal").is(SEALED, LIGHTNING).fx(...);
HOLY_BURN  = Trait.define("holy_burn").is(PERIODIC, PURIFICATION).hit(HOLY_BURN_HIT).every(20);
```
- **Stacking policy** per definition: `REFRESH | STRONGEST | STACK(n) | EXTEND`.
- **Expected result:** 135 states become ~20 behaviour traits plus ~60 one-line pathway traits. The ~25 hold variants and ~9 cast-seal variants disappear into `HELD`/`SEALED`.
- **Escape hatch:** `.custom(onGrant, onTick, onEnd)` for the genuinely unique ones (Reboot, Woven Curse). That custom code is still gated, ticked by the wheel and cleaned up by the store.

## 4. Gates

One class, `Gates`, answers every "may X happen" question:
```java
Verdict Gates.check(LivingEntity e, Gate gate, GateContext ctx)   // ctx: ability, its aspects, target, destination
```
1. **Fast path:** `gateMask & ~exemptMask(ability)`, one AND. Exemptions (step 3) are applied *inside* the fast path, so a sealed player can still cast an exempt ability.
2. **Registered gate checks**, run in priority order, for sources that are not traits, and for filtered and relational blocks (§2.3). The ability's exemptions are passed in, so a check can honour them too:
```java
Gates.register(Gate.CAST, "spawn_protection", (e, ctx) -> ...);
Gates.register(Gate.CAST, "bard_trials", ...);
Gates.register(Gate.CAST, "night_domain", (e, ctx) -> ctx.has(LIGHT|LIGHTNING) ? Verdict.smother(0.3f) : Verdict.ALLOW);
Gates.register(Gate.TELEPORT, "space_locked", ...);
```
   `Verdict` is one of `ALLOW`, `DENY(reason)`, `SMOTHER` (pays the cost, does nothing) or `MISFIRE(redirect)` (Deceit).
3. **Exemptions** go by tag or aspect, never by item constant. An ability tagged `#lotm:gate_exempt/cast` (Discern), or one carrying `TELEPORT_LOCK` itself, ignores that gate.

**Rules for gate checks:**
- **Pure:** a check gives the same answer every time for the same input, and never rolls dice.
  - A chance-based outcome is returned as a *chance* (`Verdict.smother(0.3f)`, `Verdict.misfire(0.1f, redirect)`).
  - The cast path rolls it **once per cast attempt** and carries the result in the `CastContext`.
  - Wrappers, AI can-cast checks and tooltips can ask as often as they like without changing the odds.
- **Switching a toggle off never asks a gate.** It is free and always allowed, so a sealed, stunned or smothered caster can still stop paying upkeep (as in a7).

This replaces:
- the held-off list in `canUseAbility`;
- `isStunned`, `hasAbilitySeal`, `checkIfCanUseAbility` and `abilitiesArentSealed`;
- the `TeleportLocks` enum and `smothers`;
- the scattered movement checks.

They become one-line wrappers over `Gates` for one migration window, then they are deleted. A new universal gate is one enum value plus the traits that block it. Editing a gate means editing one registered check.

## 5. Damage: Hit, AoE, DoT

### 5.1 One currency: the Strike
Every source of LOTM damage builds a `Strike` (snapshot, hit def, direct entity, base, falloff, flags). There is one `Resolver`:

```
Gate      shadow world · spawn shield · self · ally · BE_TARGETED · hit rate      (cheap, no allocation)
Intercept rules: CANCEL / dodge / shield / absorb / redirect (Sin-Bearing, mirror)
Modify    ADD → RESIST (built-in attributes + nature) → MULTIPLY → PAIR (Sequence gap) → CAP   (indexed rules)
Apply     the only living.hurt(...) call, with the final amount; true damage skips RESIST/MULTIPLY
After     inflicts(...) grants · reactions (aspect × trait) · on-hit passives · kill credit
```
The legacy LivingHurtEvent multipliers and handlers are deleted rather than run first.

**Interplay with vanilla's damage pipeline:**
- **Resolved sources are skipped.** `Apply` calls `hurt` with a `LOTMDamageSource` marked *resolved*, and the event adapter skips resolved sources. LOTM damage is never modified twice.
- **What vanilla still does to a resolved hit:**
  - It applies i-frames (the invulnerability window after a hit), totems and armor/protection, unless the hit is `bypassArmor` or true damage.
  - **Repeating hits skip i-frames entirely:** they neither start nor respect them. These are PERIODIC trait ticks, zone strikes and any hit with `.everyTicks(n)`. They are rate-limited per hit by the hit-rate record instead (a7's `HIT_RATE` attachment already does this). a7's one i-frame workaround, the save-and-restore of `invulnerableTime` in `AfflictionStates.bleed`, goes away.
    - So a Bleed tick never shields the target from the sword hit that follows.
    - A zone striking every 5 ticks deals all of its damage.
  - Every other reduction (Resistance, absorption-style mod reductions) is zeroed with reduction modifiers. (a7 zeroes armor and enchantments this way for `bypassArmor`; for true damage it instead restores the delivered amount and skips RESIST/MULTIPLY.)
  - The Resolver's amount is therefore the pre-armor amount, and the RESIST stage does not model armor.
- **Unresolved damage** (vanilla and other mods) enters the adapter at `Modify`, so aspect and trait rules still apply to it, then continues through vanilla normally.

**Nested strikes:**
- **Their own context:** strikes started inside the After stage (`chain`, mirror, thorns, reactions) get their own context (§8).
- **Depth limit:** nesting stops at depth 4.
- **No mirror loops:** a mirrored hit is never mirrored again (`mirrorOf`).

Hit options stay declarative:
- `.inflicts(trait, ticks, chance)`
- `.repeating()` (dodge and luck passives skip it)
- `.trueDamage()`, `.bypassArmor()`, `.everyTicks(n)`, `.lifesteal(pct)`, `.knockback(k)`

Each hit keeps its own damage type (`lotm:<hit>`, from datagen, so death messages stay specific), tagged with its nature aspects (`lotm:aspect/nature/*`) for interop.

### 5.2 The three shapes, one API
```java
// Hit: one target
ctx.strike(BOLT).at(target);

// AoE: shape + falloff; hits interactables unless .ignoresProjectiles()
ctx.strike(BLAST).in(Shape.sphere(r)).falloff(Falloff.LINEAR).maxTargets(20);
ctx.strike(BEAM).in(Shape.line(from, dir, len, width));      // also cone, ring, box, cylinder

// DoT on a target: a PERIODIC trait (cleansable, Sin-Bearing-aware)
ctx.strike(BLEED).over(target, ticks, every(20));

// DoT in a place: a Zone (no entity), ticked by the wheel
ctx.zone(Shape.cylinder(r, h), ticks).every(10, z -> z.strike(BOLT).random(3));
```
`Shape` is an interface (`aabb()` + `contains(pos)`), so a custom shape is one class.

### 5.3 Zones
Lingering areas are non-entity Zones. Entities are used only where something must be visible as a model or collidable.

A `Zone` is `{id, level, center, Shape, Snapshot, aspectMask, ticksLeft, period, typed data, InteractableState?}`.
- **Owner and storage:**
  - A per-level `ZoneManager` holds the zones, not the caster, so a zone outlives its caster's logout or death as an entity did. Zones are saved in level `SavedData`.
  - The cast that made it holds its id, so it can move, resize or end it (`ctx.zone(id).moveTo(...)`).
- **Every zone has an end:** finite `ticksLeft`, or it is bound to its owning cast or toggle and ends with it.
  - A bound zone whose owner has been offline for 1200 ticks ends, so a domain left by a logged-out player does not live in the save forever.
  - Owner-offline time is counted from the saved zone, so it also survives restarts.
- **Pausing:** a zone ticks while its center chunk is loaded *or* any player is inside its bounding box (a check on `level.players()`, run at the zone's period). Otherwise it pauses: it neither ticks nor expires. A radius-200 domain keeps working for players at its edge.
- **Ticking:** each zone is scheduled on the `TickWheel` at its period. Its strikes are AoE strikes through the Resolver, so allies, the shadow world (a zone keeps the side its caster was on) and spawn protection come for free.
- **Visuals:** a zone has no client presence. Its look is a position-anchored sustained FX (`sustainFX` at a position, `stopFX` on end), which needs one small extension of `PlayFXS2C` for a position anchor with keep-alive.
- **Interaction:** a zone may carry an `InteractableState` (form FIELD or BARRIER). It then sits in the `InteractableIndex` and clash rules apply to it (a WATER field douses FIRE projectiles; a BARRIER absorbs them).
- **Queries:** `Zones.at(level, pos)` and `Zones.overlapping(aabb)` use the same section index. They answer "am I in a Night Domain", and a zone can register a gate check scoped to its area.
- **When it stays an entity:** when it has a model or renderer players must track (Meteor, Kraken), physical collision or riding, or vanilla systems must see it (AI targeting, pathing). Storms, rains, domains, leftover auras, fields and clouds all become zones.

## 6. Rules

One rule builder, every rule keyed by bitmasks:
```java
Rules.modify(FIRE).target(UNDEAD).multiply(1.5f);
Rules.react(FIRE).onTrait(COLD).consume().multiply(1.5f);         // fire melts ANY cold trait
Rules.react(LIGHTNING).onTrait(SOAKED).multiply(1.5f).chain(3);   // any pathway's lightning, any soak
Rules.react(onGrant(BURNING)).onTrait(SOAKED).consume().grant(STEAMED);   // two traits meeting: a react rule on a grant
Rules.block(MENTAL).target(MENTALLY_IMMUNE);                      // a grant carrying MENTAL never lands; IMMUNITY traits feed the same mechanism
Rules.cast().caster(...).power(1.2f);                             // replaces Snapshot.of special cases (Performance, castFactor)
Rules.acting().caster(...).multiply(0.5f);                        // acting/digestion gain (§13)
Rules.clash(WATER, FIRE).loser(FIRE);                             // projectiles, §7
```
- **No separate combo kind:** a grant is an event like a hit, so "two traits meet" is a react rule keyed on `onGrant(trait)`.
- **Index:** per stage, rules are bucketed by their key aspect, and a hit only visits the buckets of the bits it carries.
- **Lambdas last:** a `.when(...)` lambda runs only after the masks match.
- **Fast exit:** `inert()` is `hit.mask == 0 && traitsEmpty(target) && traitsEmpty(attacker)`, which is O(1) for the vanilla zombie-hits-cow case. It does not depend on whether a `Body` or `Derived` attachment exists, because nearly every Beyonder and generic mob has one.
- **Write once:** because traits come in families, a reaction is written once and works for every pathway's matching trait.

## 7. Projectile interaction

### 7.1 Interactable as a component
Every LOTM projectile, entity, zone and barrier holds an `InteractableState {Snapshot, aspectMask, form, durability, maxDurability}`. The base classes and the 5 direct implementers delegate to it, which removes the duplicated logic in `LOTMProjectile`/`LOTMEntity`. Durability comes from the snapshot's power on a shared curve, not hand-set.

### 7.2 Clash rules with outcomes
```java
enum ClashOutcome { DESTROY_WEAKER, DEFLECT, ABSORB, MERGE, CUSTOM }
Rules.clash(WATER, FIRE).loser(FIRE);                      // DESTROY_WEAKER with a forced loser
Rules.clash(BARRIER, PROJECTILE).absorb();                 // projectile drains barrier durability
Rules.clash(LIGHTNING, LIGHTNING).merge();                 // Lightning Ball absorbs bolts
Rules.clash(PROJECTILE, FIELD).deflect();                  // Sailor's storm field, Monster's reversal
Rules.clash(any, any).destroyWeaker();                     // the fallback
```
- **Each outcome has a user in §12.** More outcomes (destroy both, pass-through, partial damage) are added when a rule needs one; until then `CUSTOM` covers it.
- **Fallback:** when no clash rule matches two non-allied interactables, the one with the lower strength (durability, then max durability as tie-break) is destroyed. A true tie destroys neither, and the winner is unchanged.
- **Consistent strength:** strength comes from the shared durability curve, so a Sequence gap decides a clash the same way across pathways.
- **Checks first:** the ally, same-caster and shadow-world checks run before any clash rule. Interactables at Sequence -1 never clash.
- **Deflect** re-arms the projectile with the deflector's snapshot, so ownership, allies and credit follow automatically. A deflector with no cast (Monster's passive reversal, a field or zone) uses `Snapshot.ofPassive(entity, aspects)`: a snapshot built on demand from the entity's current stats, or from the zone's own snapshot.
- **Damaging interactables:** AoE strikes and beams go through the same Resolver; `Apply` drains durability instead of health.

### 7.3 Spatial index instead of per-projectile scans
A per-level `InteractableIndex` hashes live interactables by section (16³), updated when one crosses a section boundary.
- Once per tick, the level pass checks pairs only within each occupied section and its neighbours, and resolves each pair once. One projectile alone in its section costs nothing.
- **Fast movers:** two projectiles crossing in one tick never overlap at their tick positions.
  - When a pair's summed speed exceeds their combined box size, the pass tests the closest distance between their two motion segments for that tick instead.
  - A swept test also covers a mover that crosses more than one section per tick.
- AoE-vs-projectile queries go to the index, not the level's entity list.

## 8. Cast runtime and the tick budget (TPS / MSPT / GC)

| Change | Effect |
|---|---|
| `ActiveSet`: the framework ticks only entities with granted traits, casts or zones. Entries leave on entity removal, unload and dimension change (`EntityLeaveLevelEvent`), and every entry also checks `isRemoved()` before ticking and drops itself if so. Entries come back on `EntityJoinLevelEvent` (dimension change, login, chunk load): an entity whose `Body` holds grants, casts or bound zones is re-added and rescheduled on the new level's wheel, so a chained player who takes a portal keeps counting down | removes the per-living-entity layer walk for the 99% that have nothing; the set never grows past live entities |
| `TickWheel` (timing wheel, 64 slots): traits, casts and zones scheduled at their period. An entry carries a rounds-remaining count, so periods longer than 64 ticks (mob digestion, Convergence) fire on time. Entries of removed owners drop when reached | a 20-tick behaviour runs 1/20 as often; no `duration % period` checks |
| Mutable `CastInstance` with a typed `data` object (codec only on save) | no record or `CompoundTag` per tick; no NBT string lookups in hot paths |
| Bitmask aspects, trait bitsets and gate masks | rule matching and gate checks are integer ops |
| Cached `Seq` view (§15) | Sequence reads are a field read |
| Server-thread `HitContext` stack, one context per nesting depth (max 4), reused; `area` takes a consumer instead of returning a list | zero allocations per hit in the common case; nested strikes never overwrite the outer one |
| `InteractableIndex` | removes every-projectile-every-tick `getEntitiesInArea` |
| Large sweeps (radius ≥ 64) go through `Targets.players(level, center, r)` or the index, never an entity AABB of 200–1000 | Light Authority, Twilight Manifestation, Sailor tick |
| Visible-trait sync coalesced per entity per tick, to trackers only | fewer packets on mass grants |
| `/lotm profile` counters (per ability: tick µs, strikes/s, rule evals) behind a flag | developers see the budget instead of guessing |

The biggest real win is not the framework itself but retiring the 124 `NewEventLoop` layers and the ~169 per-tick persistent-data reads into traits, casts and toggles that tick only when scheduled.

## 9. Customisation contract

Every building block has a declarative form and a hook, and the hook still runs inside the system:

| Block | Declarative | Hook |
|---|---|---|
| Curve | `Curve.of(a, b)`, presets | `Curve.custom(s -> …)` |
| Trait | family member (`is(...)`) | `.custom(onGrant, onTick, onEnd)` |
| Gate | trait `blocks(...)` | `Gates.register(gate, id, check)` |
| Damage | hit options, `inflicts` | `Rules.modify(...).custom(ctx -> …)` |
| AoE | built-in `Shape`s | implement `Shape` |
| Clash | outcomes | `.custom((a, b) -> …)` |
| Cast | `strike / zone / over` | `onCastTick` with typed data |
| Per-entity data | registered ledger type (E1) | its own codec and sync scope |
| World data | registered world store (E2) | sources and readers |
| Zone | registered zone type (E3) | its own strikes, gates, strips |
| Allies | relation provider (E4) | any verdict logic |
| Reactions to moments | framework event listener (E5) | any listener body |

A hook can change *what* happens, never *whether the pipeline runs*: no raw `hurt`, no direct tag write, no level entity scan.

## 10. Build order

Each phase leaves the game playable.

1. **Vocabulary core.** No gameplay change. Builds:
   - bitmask `AspectSet`;
   - the trait registry, with `Body` (saved) and `Derived` (transient: bitset, lazy innate and conditional checks);
   - the per-level `SnapshotTable`;
   - the `Gate` enum;
   - `Curve` + `SequenceBands` (with digestion);
   - the `Seq` view with wrappers over `getSequence`, after every direct writer of its inputs (e.g. `Purification`'s override) moves onto `beyonder/Pathways` (§15);
   - the `ActiveSet` and the `TickWheel`;
   - the extension-point registries E1 (ledger types), E2 (world stores, with its first real user, §18.2), E3 (zone types) and E6 (snapshot inputs);
   - the `data/` attachments package (`BeyonderHolder`/`MoneyHolder` first);
   - the native `network/` package (payload registration by domain, `StreamCodec` helpers, client handlers in `client/packet`). Every new payload uses it.
2. **Gates.** `Gates.check` plus registered checks. `C2SGuard` lands here, on top of `Gates`, and the cast, wheel and loadout packets move onto it and off the networking shim.
   - Stun, seal and the other afflictions are still MobEffects at this point, so the old checks (`hasStun`, `hasAbilitySeal`, `Binding.sealsAbilities`, ...) are registered as *temporary* gate checks.
   - The old helpers become wrappers over `Gates`, and the 169 call sites migrate to it.
   - The temporary checks are deleted in Phase 3, once traits declare `blocks(...)`.
3. **Trait store.** Granted traits, the HUD row and the ~20 behaviour traits. Then re-express the 135 states as pathway traits, pathway by pathway (mechanical: each maps to a behaviour family plus flavour). `States.apply` stays a wrapper over `Traits.grant` until this phase ends, and the temporary gate checks from Phase 2 are deleted.
4. **Resolver + indexed rules.** The Strike API (Hit/AoE/DoT/Zone). Delete the legacy hurt handlers and `getDamage`, and convert the 187 raw `hurt` calls.
5. **Interactables.** The component, clash rules and `InteractableIndex`; convert the 4 non-base projectile classes and the 5 direct implementers.
6. **Cast runtime.** Mutable typed casts; move the `NewEventLoop` layers into traits, casts and toggles.
7. **Curves pass.** Replace per-ability arithmetic with presets and endpoints, then balance from `SequenceBands`.
8. **Profile** a scripted 20-player fight against a7, then playtest.
9. **Shim removal checkpoint.** Each Forge-emulation shim (§R9) must be gone by its named phase:
   - `DistExecutor`: with the client track (C);
   - the emulated `LivingHurtEvent`: Phase 4;
   - the emulated `LivingTickEvent` and `capabilities/compat`: Phase 6;
   - `networking/compat`: the final sweep after Phase 6.

   A shim with a stray user blocks its phase from being called done.

**This list is the single source for what lands when.** The system migrations (§17), extension points (§18) and Part R rows must agree with it. The code-layout work (Part R) runs alongside these phases in three tracks; see §R7 for which moves ride on which phase.

## 11. Decisions

| Topic | Decision |
|---|---|
| Carrier | Traits leave MobEffect for our own store and HUD row (§3.1) |
| Traits vs states | One trait model with innate, granted and conditional sources (§2.2) |
| Sequence scaling | Banded tier jumps from one `SequenceBands` table (§2.4) |
| Lingering areas | Non-entity zones; entities only when visible as a model or collidable (§5.3) |
| Default clash | The weaker is destroyed (§7.2) |
| Damage types | One per hit (§5.1) |
| Characteristics | Mobs use the ledger too; Conservation stays lore only (§13) |
| Digestion | Feeds every curve through `DIGEST_SHARE` (§14) |
| Sequence storage | A cached `Seq` view (§15) |
| Code layout | Pathway-first packages, god classes split, one data package, native networking (§R10) |
| Scope | Every system that would need its own rework later moves in this pass, per the move / adapt / leave verdicts in §17 |
| Extension points | E1–E14 are built in this pass, in the phases listed in §18.2; future features (Fate Ledger, dual+ Beyonders, new pathways, the faction and divination overhauls) plug in without core edits |

## 12. What v2 changes in each pathway

Read-only audit of the a7 code (paths under `src/main/java/net/swimmingtuna/lotm/`).
Kinds:
- **lag:** server cost removed.
- **merge:** near-duplicates become one.
- **helper:** a new shared helper.
- **gate:** a hardcoded special case becomes a gate or rule.
- **damage:** a raw hurt moves into the Resolver.
- **projectile**, **zone**, **curve**.

### Sailor
| Spot | Kind | v2 change | Impact |
|---|---|---|---|
| `SailorTickLayer.java:100`: Seq 0 / Rain Eyes scans `Entity` radius 110 every 2 ticks to push projectiles and trim beams by hand | lag, projectile | A deflect field in the `InteractableIndex` + `Rules.clash(...).deflect()` (§7) | High |
| `LightningBallEntity.java:224`: every tick scans radius 100 for bolts, discards them and respawns them with a hardcoded 30 dmg | lag, projectile | `Rules.clash(LIGHTNING, LIGHTNING).merge()` (§7.2) | High |
| `TornadoEntity.java:474`, `StormSealEntity.java:148`: manual scan + `canAffect` + `applyStun` | zone | `zone(cylinder).every(40, inflicts(STUNNED))` (§5.3) | Med |

### Monster
| Spot | Kind | v2 change | Impact |
|---|---|---|---|
| `MonsterTickLayer.java:449-462`: every 3 ticks at Seq ≤ 7, scans `Projectile` radius 100 to test a 6-block box | lag, projectile | Index query of the entity's section + a `DEFLECT` rule (§7.2–7.3) | High |
| `MonsterTickLayer.java:103-150` ≈ `:245-292`: 12 calamity NBT reads/rolls written twice (players, mobs) | merge, helper | One calamity table; typed grant data (§3, §8) | Med |
| `MonsterStates.java:39,56,64`: misfortune implosion/gravity tick every tick (`:39`, `:56`); the storm (`:64`, every 5 ticks) drops its own bolts | trait, zone | `PERIODIC`/`SLOWED` family members; the storm becomes a Zone | Med |

### Warrior
| Spot | Kind | v2 change | Impact |
|---|---|---|---|
| `MercuryLiquefication.hold :179-182`: every tick `teleportTo` self, re-apply Ability Weakness + Blindness, zero velocity; same shape in `TWILIGHT_FROZEN` / `TWILIGHT_STASIS` | merge, lag | `is(HELD)` / `is(SEALED)`; the position lock is written once (§3.2) | High |
| `EnableDisableLightEvasion.java:80`, `BlinkAfterimage.java:126`: `TeleportLocks.blocking(e, ItemInit.X)` | gate | `Gates.check(e, Gate.TELEPORT, ctx)` (§4) | Med |
| `GlobeOfTwilightEntity.java:157`: scans every 5 ticks to apply `TWILIGHT_FROZEN` | zone | The inflict logic moves to a Zone; the entity stays only for its model | Med |

### Spectator
| Spot | Kind | v2 change | Impact |
|---|---|---|---|
| `Alteration.java:217`, `PsychologicalInvisibility.java:252`: their own `LivingHurtEvent` handlers | damage | `Rules.react` on the trait (§5.1, §6) | Med |
| `SpectatorStates.java:65`: 10 generated `prophesied_*` states, each only `onEnd(fulfil)` | merge | One event-keyed trait with data | Low-Med |
| `SpectatorStates.java:36,43,50`: Nightmare, Manipulated, Hypnotized have no behaviour | trait | `is(MARKED)` family members | Low |

### Apprentice
| Spot | Kind | v2 change | Impact |
|---|---|---|---|
| `SpatialMaze.trapped :144`: each state tick, an NBT write + a `ClientShouldntRenderS2C` packet + invisibility | lag, merge | `is(HELD)` + visible-trait sync once on change (§3.1) | High |
| `ApprenticeTickLayer.java:148-163`: Worm of Star penalty, raw `hurt(magic, max/7)` and `kill()` | damage | A `PERIODIC` trait with a true-damage percent-of-max strike | Med |
| `ApprenticeReactions.java:17-30`: Electric Shock matched by damage-type identity; Symbolization is `cast(Aspect.values())` | gate | Indexed rule on a mask (§6) | Low-Med |

### Death (CorpseCollector)
| Spot | Kind | v2 change | Impact |
|---|---|---|---|
| `CorpseCollectorReactions.java:19`: 40 cast rules (10 fragment counts × 4), all evaluated per cast | merge, curve | One `Rules.cast()` with a computed factor | Med |
| `CorpseCollectorTickLayer.java:209`: radius-80 scan every 20 ticks re-applies `NO_ESCAPE`; `:198` re-applies a 7200 s ally mark each second | lag | A zone-scoped gate check; the ally mark becomes a trait | Med |
| `CorpseCollectorStates.java:84-130`: `DEATH_SEALED`, `CHARACTERISTICS_DEAD`, `NO_ESCAPE`, `FORGOTTEN` are no-code seal/marker states | merge | `SEALED` with an authority exemption; `MARKED` | Med |
| `PallorWorld.java:61`: scans radius 512 to find your own world | lag, zone | The cast holds the zone id; `Zones.at` | Low |

### Hanged Man (SecretsSupplicant)
| Spot | Kind | v2 change | Impact |
|---|---|---|---|
| `SeedOfFilthLayer`, `DepravityAuthorityLayer`: run on every living entity | lag | The `ActiveSet` ticks only holders (§8); both stay un-cleansable on purpose | High |
| `ShadowSpikeEntity.java:314`, `ShadowEnclosureEntity.java:113`, `SinBearing.java:263`: raw `hurt` | damage | Resolver; Sin-Bearing is the Intercept redirect (§5.1) | Med |
| `SecretsSupplicantStates`: `DARKNESS_WEAKENED` relies on `getDamage`; `DEGENERATING`, `SIN_BORNE`, `SWIFT_FLIGHT`, `MIND_BOOST` have no code | merge, damage | `WEAKENED`/`HASTENED`/`MARKED` family members; one `Rules.modify` | Med |

### Bard
| Spot | Kind | v2 change | Impact |
|---|---|---|---|
| `FlaringSunEntity.java:329,402,482,504`: raw `hurt` fallbacks beside `LOTMDamage.deal`; purify/evil branching inside the entity | damage | One strike with `.purifyMaxHealth`; `Rules.modify(PURIFICATION).target(EVIL)` | Med |
| `UnshadowedDomainEntity`, `SunlightTrailEntity`: lingering areas as entities with no model | zone | Zones (§5.3) | Med |
| `RayOfTheSun.java:110`: a 300-block AABB per cast to find the nearest sun | lag | Index or zone lookup | Med |
| `BardStates.java:78` `SPACE_LOCKED` → hardcoded `TeleportLocks` entry | gate | `TELEPORT_LOCKED` / `Gate.TELEPORT` | Med |

### Prisoner
| Spot | Kind | v2 change | Impact |
|---|---|---|---|
| `BeyonderUtil.java:8670`: `hasAbilitySeal` ORs `Binding.sealsAbilities` (core util imports a Prisoner class) | gate | `THOUGHTS_BOUND` / `CHARACTERISTIC_SEALED` declare `blocks(CAST)` | High |
| `PrisonerStates`: 21 states; 5 HELD-shaped (Restricted, Chained, Severed, SealedAway, ThornBound) and 5 SEALED-shaped (ThoughtsBound, CharacteristicSealed, Suppressed, Transfigured, Deviant) | merge | Family members of `HELD`/`SEALED` | High |
| `PrisonerStates.java:45,56`: Berserk ≈ Frenzied; `cleanse()` `:209` lists 15 `States.clear` calls plus `CurseWeaver.clear` | merge, helper | `CONTROLLED` family; `cleansedBy` / `Traits.clearIf` | Med |
| `WOVEN_CURSE :98`: `tickEvery(1)`, payload in `CurseWeaver` NBT | lag | Stays `.custom`, but wheel-scheduled with typed data | Med |

### Sleepless
| Spot | Kind | v2 change | Impact |
|---|---|---|---|
| `SleeplessNightDomain.java:59,148`: `smothers` streams a hardcoded `HashSet<Supplier<Item>>` per cast, called from 2 places | gate | `Gates.register(CAST, "night_domain")` keyed on LIGHT/LIGHTNING → `SMOTHER` | High |
| `NightDomainEntity.java:172-181`: scans (`:172`) and writes `nightDomainSequence/Owner/UUID` into every victim's NBT (`:179-181`); `canUseDomain` scans radius × 3 | lag, zone | Zone + `Zones.at` | High |
| `SleeplessReactions.castFactor`: a hand-written multiplier in `Snapshot.of` with a UUID entity lookup | gate | `Rules.cast().power(...)`; the lookup becomes `Zones.at` | Med |
| `SleeplessStates`: Hair Bound, Requiem Lulled/Faltered, Pacified | merge | `HELD`, `SLOWED`+`SEALED`, `MARKED`, `WEAKENED` | Low |

### Marauder
| Spot | Kind | v2 change | Impact |
|---|---|---|---|
| `MarauderDeceitUtil.java:130-175`: every 5 ticks per Marauder, a radius-36 scan writing 5 NBT keys on each victim to diff positions | lag, gate | `Gate.TELEPORT` check → `MISFIRE`, no polling | High |
| `MarauderDeceitUtil.tryDeceitMisfire :94`: called from 2 sites, a 36-block scan per cast | gate | One `Gates.register(CAST, "deceit")` → `MISFIRE` | High |
| `BeyonderUtil.ownsAbility :5971`: `isStolenAbility` (ListTag string compare) ‖ `TinderUtil.isStolenFrom` | gate, merge | One shared "stolen ability" gate check for Marauder and Tinder | Med |
| `MarauderStates`: Misdirected, ThoughtsStolen and ParasiteDriven are one-offs; `flee` ticks every tick | merge | `CONTROLLED` / `STUNNED` family members | Med |

### Assassin (Demoness)
| Spot | Kind | v2 change | Impact |
|---|---|---|---|
| `AssassinTickLayer.java:27`: a whole per-entity layer that only counts down `iceMagicCasterTimer` | lag, trait | An `IMMUNITY` grant on the wheel; the layer is deleted | High |
| `ShadowConcealment.java:57-133`: per-tick NBT reads/writes and a hand-rolled alpha-sync throttle | lag, trait | `CONCEALED` + typed cast data + coalesced sync | Med |
| `Instigation.java:56`: pawn pool stored as a ListTag of UUID strings | helper | `MARKED`/`CONTROLLED` on pawns, pool derived from them | Med |

### Criminal
| Spot | Kind | v2 change | Impact |
|---|---|---|---|
| `DemonicAttributeSlowness.java:64`, `LanguageOfFoulness.java:107`, `DemonicAttributePoisonousFlames.java:68`: the same "read amplifier, apply +1" stacking written 3× | merge | `SLOWED` / poison `PERIODIC` with `STACK(n)` | High |
| `LanguageOfFoulness.java:76,85`: per-word cooldowns as NBT, ticked by `CriminalTickLayer` | lag | Typed cast data on the wheel; the tags leave `AbilityTags` | Med |
| The same ally/shadow filter lambda is written 4× for sphere scans | helper | `strike(...).in(Shape.sphere(r)).inflicts(...)` | Med |

### Lawyer
| Spot | Kind | v2 change | Impact |
|---|---|---|---|
| `LawyerBribe.charmCanAffect`: special-cased in `AbilityCaster:73`, `SimpleAbilityItem:884` and `ModEvents.handleCharm` (cancels the hurt event, sends the victim an action-bar message) | gate | A relational `BE_TARGETED` gate check reading the `CONTROLLED` grant's source (the charmer), run once in the Resolver gate (§2.3) | High |
| `BribeProjectileEntity.java:22,83`: implements `LOTMInteractable` directly (`:22`) and scans every tick (`:83`) | projectile, lag | `InteractableState` + the index (§7) | High |
| `ARROGANT`, read in `SimpleAbilityItem:616`: "if arrogant and Sequence too low, fail" | gate | `SEALED` with a Sequence filter | Med |
| `LawyerBribe.land`: duration `base + 50 × (targetSeq − uSeq)` inline | curve | Band difference from `SequenceBands` (§2.4) | Low |
| `LawyerCatMob.java:217`: raw `hurt` | damage | Resolver | Med |

### Patterns
- **Hold/seal duplication appears in 9 of 14 pathways.** `HELD` and `SEALED` are the highest-value behaviour traits to build first.
- **Gate special cases in core utils come from 6 pathways** (Prisoner, Marauder, Sleepless, Lawyer, Warrior, Bard). §4 removes every pathway import from `BeyonderUtil` and `AbilityCaster`.
- **The heaviest lag** comes from three sources, all covered by the index, the `ActiveSet` and Zones:
  - radius-100/110 projectile scans (Sailor, Monster, Lightning Ball);
  - per-entity layers (Assassin, Hanged Man);
  - per-victim NBT writes (Sleepless, Marauder).
- **7 of the 13 pathway `*Reactions` files are empty.** The first v2 rules come from these gates and from elemental clashes, not from migrating old rules.

## 13. Characteristics and digestion

Canon (vault `1 Official Canon/LOTM Wiki/Terminology/Beyonder Characteristics.md`):
- **Same pathway, same or lower Sequence:** the characteristic can be eaten directly. Powers rise a little, madness is added, and digestion slows.
- **Before advancing,** the excess must be digested or expelled. It can be expelled through:
  - children;
  - Sequence 4 Unshadowed purification (highest Sequence only);
  - Error-pathway theft;
  - an Angel stripping its own;
  - dying through Symbolism.
- **Neighbouring or compatible pathways** add semi-madness, and loss of control is possible.
- **Three laws:** Indestructibility, Conservation, Convergence.

Today `BeyonderCharacteristic` only accommodates a Sequence 1 (toward apotheosis) or a Uniqueness, as a persistent-data list (`accommodatedCharacteristics`). Digestion is per Sequence in the acting capability (`ActingUtils.addDigestionPoints`). Lower-Sequence extras are not modelled.

v2 covers this with the same building blocks and no new subsystem:

| Canon rule | v2 building block |
|---|---|
| A held extra characteristic | A typed `Characteristics` ledger in `Body`: `{pathway, sequence, imprint strength, source}`. Replaces the `accommodatedCharacteristics` NBT list |
| May I eat this one? | `Gate.ACCOMMODATE` + registered checks for the pathway relation (same / neighbouring / compatible / other) and the Sequence gap |
| Powers rise a little | `Rules.cast().caster(hasExcess).power(...)`, scaled by band difference (§2.4) |
| Madness added | An `UNDIGESTED` trait (`is(PERIODIC)`) on the wheel calling `BeyonderUtil.addCorruption` / sanity loss; ticked only while excess exists |
| Digestion slows | `Rules.acting().caster(hasExcess).multiply(...)`. Acting stays in its capability; only its gain goes through rules |
| Must digest or expel before advancing | `Gate.ADVANCE`, blocked while the ledger holds undigested excess. Rituals and potions ask `Gates.check`, so future advancement rules (e.g. a dual+ Beyonder jump limit) plug in the same way |
| Ways to expel | One helper, `Characteristics.expel(entity, filter, cause)`, called by Bard Unshadowed purification, Marauder theft (a Trojan Horse-level `THEFT` aspect), revival shedding and the Angel strip |
| Indestructibility | `expel` and death always drop the characteristic as an item; nothing is deleted. The item is immune to fire, lava, explosions and despawning. A drop below the world or into the void is moved to the holder's last safe position |
| Conservation | Lore only: no server-wide count, cap or world-level ledger |
| Convergence | An optional fate pull on the wheel at a slow period (minutes), keyed on band |
| Neighbour/compatible semi-madness and loss of control | Rules keyed on the pathway relation; loss of control reuses `LossOfControlHandler` |

Beyonder mobs use the ledger too. It lives in `Body`, so it works for any `LivingEntity`, and the player-only parts get mob versions:
- **Digestion:** acting is player-only (`ActingUtils` takes a `Player`), so a mob digests its excess passively on a slow wheel timer, scaled by the Sequence gap.
- **Madness:** for a mob, `UNDIGESTED` ramps toward loss of control: a `CONTROLLED` rampage that is hostile to everyone, stronger and has no allies.
- **Eating:** only through play that hands it a characteristic: a Beyonder killed near it, a dropped one picked up, or being fed one. All of these go through `Gate.ACCOMMODATE`.
- **Death:** a mob drops its main characteristic plus every ledger entry, so a mob that has been feeding pays out more, and Convergence draws Beyonders to it.

Cost: the ledger is static data. The only per-tick cost is one wheel-scheduled trait while someone carries undigested excess, and a mob with no excess is not in the `ActiveSet`.

## 14. Digestion feeds ability numbers

Today digestion changes no ability number. It is progress toward advancing (`hasFullyDigested`), and `Snapshot.of` never reads it, so a freshly advanced and a fully digested Sequence 7 dodge the same number of times. In canon, digesting the potion gives better control of the powers. v2 makes that one input instead of per-ability code:
- **Snapshot input:** `Snapshot.of` freezes `digestion` (0–1) for the caster's current Sequence. It comes from acting for players and from the passive timer for mobs (§13).
- **Curves read it:** a value is `lerp(v[s], v[s−1], digestion × DIGEST_SHARE)` over the curve's stored `float[10]`. A fully digested Sequence reaches `DIGEST_SHARE` of the way to the next Sequence's value, for every curve: damage, radius, duration, and counts (dodges, charges, summons, chain targets).
  - Curves stay precomputed; a value costs one lerp per cast and no `pow()`.
  - On geometric curves the lerp differs slightly from the exact curve, which is acceptable at this scale.
  - At Sequence 0 there is no next Sequence, so digestion has no effect there.
- **Counts:** a `COUNT` value rounds to the nearest integer, so digestion adds a dodge or a charge partway through a Sequence.
- **Opt-out:** `Curve...ignoresDigestion()` for values that must stay fixed (costs, lore-fixed numbers).
- **Rules can read it:** `Rules.cast().caster(digestion > 0.9)...` gives a mastery bonus on a specific aspect without ability code.
- **Tuning:** `DIGEST_SHARE` starts at 0.5, so a mastered Sequence 7 sits halfway to Sequence 6.
- **Cost:** none per tick; it is read once per cast in the snapshot.

## 15. How a Sequence is stored and read

Today:
- **Recomputed on every call:** `BeyonderUtil.getSequence` (647 calls) checks a `purificationSequenceOverride` NBT key, branches on entity type (player capability, PlayerMob, LOTMob), resolves generic mobs through a server lookup, and finally guesses from max health (`sequenceFromHealth`).
- **"Not a Beyonder" is ambiguous:** it returns `9` for `null`, while a non-Beyonder player's holder reports `-1`, so "not a Beyonder" and "Sequence 9" are easy to mix up.
- **Backwards comparisons:** 520 raw comparisons like `sequence <= 7` read backwards, because lower is stronger.
- **Unclear names:** `currentPathwayAndSequenceMatches` and `...NoException` (157 calls) differ only in whether possessed (stolen) pathways count, which the names don't say.
- **No room for dual+ Beyonders:** one int cannot hold their per-pathway Sequences.

v2: a cached, read-only `Seq` view held in the transient `Derived` attachment (§2.2), never saved:
```java
Seq seq = Seq.of(entity);         // the PRIMARY pathway's Sequence; cached; never null; Seq.NONE for non-Beyonders
Seq top = Seq.strongest(entity);  // the strongest held pathway (dual+); equals Seq.of for single-pathway Beyonders
seq.isBeyonder()
seq.number()                      // 0..9, for display and tables only; throws on Seq.NONE (check isBeyonder first)
seq.atLeast(7)                    // "Sequence 7 or higher" (today: sequence <= 7)
seq.below(4)                      // "weaker than Sequence 4"
seq.band()                        // LOW / MID / DEMIGOD / ANGEL / GOD  (§2.4)
seq.gap(other)                    // signed Sequence difference; bandGap(other) for PAIR rules
seq.pathway()                     // primary pathway
seq.of(pathway)                   // that pathway's Sequence (dual+), Seq.NONE if not held
seq.is(pathway, 7)                // pathway held, at Sequence 7 or higher (own pathways only)
seq.isIncludingPossessed(pathway, 7)  // the old non-NoException behaviour, now named
seq.digestion()                   // 0..1 at the current Sequence (§14)
```
- **Cached, not computed:**
  - It is recomputed only when something changes it: advancing, a pathway wipe, a purification override, a Characteristic seal or strip (§13), or a generic mob's first read.
  - So every writer of an input that `getSequence` reads goes through `beyonder/Pathways`, which invalidates the cache. Today Bard's `Purification` (`:172`, `:199`, `:242`) writes `purificationSequenceOverride` straight into persistent data. Phase 1 moves it, and any other direct writer, onto `Pathways` before the wrappers read the cache.
  - The health guess for generic mobs runs once and sticks.
- **Reads forwards:** `atLeast` / `below` replace the inverted `<=` / `>=` math; `number()` stays for data and tooltips.
- **Dual+ ready:** each pathway has its own entry.
  - `Seq.of(entity)` and `seq.pathway()` always describe the same pathway (the primary one), so a check and the Sequence it reads never disagree.
  - Code that needs the strongest pathway asks for `Seq.strongest(entity)` by name.
- **No hidden -1:** a non-Beyonder is weaker than every Sequence. `Seq.NONE.below(n)` is true, `Seq.NONE.atLeast(n)` is false, and `number()` throws. "Only affects targets weaker than Sequence 4" still reaches villagers and plain mobs, and the old "-1 reads as Sequence 9" mix-ups cannot come back silently. A `Seq.NONE` caster (a non-Beyonder using a Sealed Artifact) reads curves at the ability's unlock Sequence (§2.4).
- **In casts:** the snapshot stores the `Seq` it was cast at, so `snap.seq().atLeast(4)` works inside abilities.
- **Migration:**
  - `getSequence`, `isBeyonder` and `currentPathwayAndSequenceMatches*` become one-line wrappers over `Seq`, so the 647 + 157 call sites keep working.
  - The `<=`/`>=` comparisons are converted file by file as each pathway is touched in phases 3–6.
  - The wrappers are deleted at the end.

## 16. What builds on the groundwork

Every system above the floor speaks the same vocabulary, so none of them re-invents plumbing:

| System | Builds on |
|---|---|
| Pathways (14 playable, 8 stubs) | Traits (families of `HELD`, `SEALED`, `PERIODIC`...), rules keyed on aspects, curves from `SequenceBands`, Strikes, zones, interactables; one `pathway/<p>` folder each |
| Factions | A faction (ally) relation feeding `areAllies` and relational gates (`BE_TARGETED`, `CAST` near members); territory as zones with gate checks scoped to their area; faction perks as granted traits; faction packets through `C2SGuard` |
| Divination | `CONCEALED`/`REVEALED` traits and `REVELATION` vs `CONCEALMENT` rules decide what a divination may learn; band gaps (`seq.bandGap`) instead of hand-written Sequence maths; a divination result can grant `MARKED` |
| Sealed Artifacts | Aspects on the artifact's hits, traits for side effects, gates for restrictions; the same rules apply as for abilities |
| Beyonder mobs | `Seq`, the characteristics ledger, traits and gates exactly as players, with AI asking `Gates.check` |
| Dual+ Beyonders | Per-pathway `Seq` entries, `Gate.ADVANCE` for jump limits, the ledger for extra characteristics |

## 17. Everything else in the mod: what moves in this pass

The rule for this pass: a system moves onto the groundwork now if it would otherwise need its own rework later. That covers any system that ticks through the deleted `NewEventLoop`, stores state in persistent tags, makes its own ally, gate or Sequence checks, or deals raw `hurt`. Systems that are pure content or UI only get a thin bridge (**adapt**). A system with no overlap stays as it is.

### 17.1 Beyonder core

| System | Today | Verdict | Becomes | Phase |
|---|---|---|---|---|
| **Corruption + loss of control** | 22 `<Pathway>CorruptionLayer`s (~1476 lines, 8 near-identical stubs), per-pathway tag, raw lightning and `hurt` in `LossOfControlHandler` | **Migrate** | One `beyonder/Corruption` system, a per-pathway *corruption definition* (rate, triggers, thresholds, consequences), wheel-ticked, consequences as Strikes and traits | 6 |
| **Luck / misfortune / calamity** (Monster) | `CorruptionAndLuckHandler` 2168 lines, ~18 prime-timer tag counters, calamity block written twice | **Migrate the storage and calamities; the Fate Ledger plugs in later** (§18.3) | Luck as a registered ledger type, misfortune as an `ILL_FATED` trait family through one chokepoint, calamities in the calamity registry | 3 (Monster) |
| **Curses** (Prisoner + users) | comma-joined strings in tags, `String.contains` checks | **Migrate** with Prisoner | Curse definitions in a registry; an active curse is a granted trait (`is(PERIODIC, CURSE)`) | 3 (Prisoner) |
| **Characteristics / apotheosis / Uniqueness** | NBT list `accommodatedCharacteristics`, hard-coded Sequence 1 / Uniqueness only | **Migrate** (§13) | Characteristics ledger, `Gate.ACCOMMODATE`, `Characteristics.expel`; apotheosis start condition reads the ledger | 3 |
| **Sequence advancement** | `AdvancingSequenceLayer` with 4 `advancing...` tags, player-only | **Migrate** | One timed trait on the wheel; asks `Gate.ADVANCE`, then the advancement outcome hook (§18.2 E8); the only place `Seq` is set | 6 |
| **Sanity** | capability int + 5 side tags, `SanityLayer` on every living entity | **Migrate storage; adapt logic** | Typed attachment, wheel regen; `SanityUtil.decreaseSanity` stays the Sin-Bearing chokepoint | 3 |
| **Age** | `lotmAge` WorldTags key, `AgeLayer` on every entity | **Migrate** | `beyonder/Age` attachment, wheel period; `age()` stays the chokepoint | 6 |
| **Acting / digestion / immersion** | capability keyed by Sequence id, `ActingClass` lambdas, player-only, its own hurt/death hooks | **Adapt** | Stays the source of truth. Gain goes through `Rules.acting()`, the mentor bonus becomes a rule, triggers are a registry (E11), it listens on framework events (E5), and it is keyed by `Seq` so mobs digest too | 1 + 4 |
| **Rituals** | `RitualClass` types, `RitualUtil` 598 lines of static deity/sacrifice maps | **Adapt** | `Gate.ADVANCE` asks the ritual state; deity and sacrifice tables become data (E11); the hand-coded Warrior rituals stay | 2 |
| **Spirituality** | capability (players) / `LOTMob` field (mobs), per-tick regen layer | **Adapt** | Same API, regen on the wheel | 6 |
| **Mental strength** | Sequence table + special cases for specific abilities inside the core | **Adapt** | Reads `Seq`; the ability-specific bonuses become `Rules.modify` on the mental stat | 4 |
| **Faith / worship** | `Faith` enum hard-codes pathway names | **Adapt** | Keyed by the pathway registry, so a new pathway edits no enum | R-track |
| **Potions, condensation chamber, potion cauldron** | block entities and recipes | **Leave** | Drinking asks `Gate.ADVANCE` | — |

### 17.2 World, social and support systems

| System | Today | Verdict | Becomes | Phase |
|---|---|---|---|---|
| **Allies** | `BeyonderUtil.areAllies` is a hard-coded chain: Marauder memory theft, Profane Twists, Fallen Persona tag, PlayerMob copies, LOTMob owner, Alteration, factions (core imports pathway classes); ~337 call sites | **Migrate** (highest value) | `Relations`: registered relation providers (E4); each special case moves to its own pathway or system; callers keep calling `areAllies` | 2 |
| **Shadow world** | tags re-read per pair, separation enforced by convention in three places (mixin, lookups, attack event), 2 tick layers | **Migrate** | A *layer id* stored on **every** entity (a small field or attachment, not a trait, since traits live only on living entities), copied onto projectiles when they spawn, and carried by zones and the interactable index (E12); checked once in the Resolver gate and the lookups; `ShadowWorld.separated` stays as a one-line wrapper | 3 |
| **Concealment / anti-divination** | three overlapping stores (`concealed_data`, `concealed_space`, `is_concealed_data`), hand-ticked timers | **Migrate** | `CONCEALED` granted trait with `{creator, sequence}` grant data; concealed spaces are a zone type | 3 |
| **Sleep / dreams** | capability + per-tick drain; `induceSleep` already a central applier | **Migrate** | A `SLEEPING` trait (`is(HELD, SEALED)`, power = depth); `induceSleep` wraps `Traits.grant` | 3 (Sleepless) |
| **Sealed Artifacts** | 6 item classes, raw `hurt`, tag timers, manual cooldowns, no framework, an interface with only `risk()` | **Migrate now**, while there are only 6 | Cast framework + Strikes; an *artifact definition* as data (pathway, aspects, risk, activation, side-effect trait, corruption) (E11); carried artifacts grant traits (E9) | 4 |
| **Beyonder mobs + AI** | `useAbilityAsMob` per tick, NBT cooldown strings, raw `hurt` in ~10+ mob classes | **Migrate** | The cast runtime accepts a mob caster (E13); mob cooldowns live in cast data; AI asks `Gates.check`; mob attacks are Strikes | 4 + 6 |
| **Summons / marionettes / copies** | ownership tags (`isFallenPersona`, `lotmIsCopy`, ...) and `LOTMob.getOwner()` | **Adapt** | `CONTROLLED` grant data carries the controller; `Relations.owner(entity)`; individual summons convert with their pathway | 2 + 3 |
| **Factions** | `FactionData` SavedData (2314 lines), 8 static protection hooks in `ModEvents`/`ServerEvents`, faction check inlined in `areAllies` | **Adapt** | A faction relation provider; protection (build, break, explosion, fire, hurt) as claim-scoped gate checks; perks as granted traits; packets behind `C2SGuard`. The SavedData, UI and commands stay | 2 + 4 |
| **Divination** | `divination/` ~5100 lines: strategies, task manager, thread cache, bubbles; raw `getAllEntities` scans; a raw `hurt`; hand Sequence-gap maths | **Adapt** | The engine stays. "What may this divination learn" goes through information providers (E7, E11) wrapped by `CONCEALED`/`REVEALED` and `REVELATION` vs `CONCEALMENT` rules with `seq.bandGap`; bubbles become zones; scans and the `hurt` are fixed | 3 + 4 |
| **Contracts (Notary)** | 1071-line event class, raw `hurt`, alliances implied | **Adapt** | A contract relation provider; punishments as Strikes or granted traits | 2 + 4 |
| **Spirit World** | a real dimension; 2 traversal tick layers; traversal C2S | **Adapt** | Traversal as a trait or cast through `C2SGuard` and `Gate.TELEPORT`; worldgen untouched | 6 |
| **Possession** | `util/Possession`, own tags | **Adapt** | `TRANSFORMED` + `CONTROLLED` grants | 3 |
| **Morph** | 1506-line engine building fake entities | **Leave the engine** | A `TRANSFORMED` grant carries its gameplay effects; delete the dead `MySecurityManager` | 3 |
| **Ability wheel / loadout / keybind casting** | C2S cast packets validate downstream | **Adapt** | Every cast packet goes through `C2SGuard`; the ability list is registry-derived | 2 |
| **HUD overlays** | ~45 overlays, each with its own sync | **Adapt** | The trait HUD row for status icons; the bars stay | 3 |
| **Commands** | 26 files, some touching tags directly | **Leave** | Add `/lotm trait`; fix call sites as helpers move | — |
| **Config** | the common config sits in `client/` | **Leave** (move the package in the R-track) | — | R-track |
| **Proximity chat** | 138 lines | **Leave** | — | — |

## 18. Extension points: future features plug in

### 18.1 The rule
A future feature should touch only its own pathway folder (`pathway/<p>`, `client/pathway/<p>`) and data. If it would need an edit in `ability/`, `beyonder/` or `event/`, the groundwork is missing an extension point. That point belongs in this pass, not in that feature.

### 18.2 The extension points

| # | Extension point | What it is | First users | Phase |
|---|---|---|---|---|
| E1 | **Ledger types** | A registered per-entity typed store: `Ledgers.register(id, codec, sync = OWNER / TRACKERS / NONE, clearOn = WIPE / DEATH / LOGOUT)`. It lives in `Body`, the cleanup runs for free, and it replaces every "add a tag key and remember to list it".<br>**Sync:** a change only marks the ledger dirty. Dirty ledgers are sent at most once per tick per entity, together with trait sync.<br>A ledger may declare a `syncView` (e.g. only the luck *band*), so a value that drifts every step sends nothing until what players see changes | characteristics ledger, luck (Fate Ledger), Reader Codex, Hunter quarry and trails, Seer marionette owner, divination Echoes, dual+ mixing madness | 1 |
| E2 | **World stores** | A registered per-dimension or global typed `SavedData` with *sources* (things that write entries) and *readers* (lenses that query them), served to clients by one request/response payload.<br>**Access control:**<br>• every request goes through `C2SGuard` with a rate limit;<br>• the store's reader decides what *this* player may see (own dimension, band gap, `CONCEALED` subjects filtered out);<br>• nothing the reader did not approve is ever sent.<br>**First user in this pass:** an existing saved-data class (`ApotheosisEventData` or `ConcealedSpaceSavedData`) moves onto it, so the API is proven before the Fate Schedule and the others use it | Fate Schedule, Astral barrier stages, Justiciar rule records, Hunter Warbands | 1 |
| E3 | **Zone types** | `ZoneType {id, shape, fx, strikes, gate checks, aspect strips, layer}` in a registry, so a zone can *impose* a gate (ban flight, ban teleport) or *strip* aspects on its inside, not only deal damage | Night Domain, anti-divination bubbles, concealed spaces, faction territory, Justiciar rule zones, Authority Deprivation | 1 (+ uses later) |
| E4 | **Relation providers** | `Relations.register(id, priority, (a, b) -> ALLY / ENEMY / ABSTAIN)`; the first non-abstain verdict wins; `Relations.owner(e)` for summons. A war or betrayal provider may return ENEMY over an ALLY from a lower priority.<br>**Direction:**<br>• providers are **symmetric by default**: the framework asks both `(a, b)` and `(b, a)` and the stronger verdict wins, so argument order never matters;<br>• a provider can opt in with `.directional()`, and is then asked only as `(actor, target)`, e.g. Profane Twists' severed servant, who is nobody's ally *to them*;<br>• `areAllies(actor, target)` documents which side is the actor | factions, contracts, copies, summon owners, Marauder memory theft, Alteration, Profane Twists, faction wars | 2 |
| E5 | **Framework events** | Typed listener lists the framework fires, for example:<br>• `HitResolved`, `HitDodged`, `CastAttempted`, `GateDenied`<br>• `TraitGranted` / `TraitEnded`, `Advanced`, `ProjectileClashed`, `Killed`<br>• re-exported vanilla moments: `Fall`, `BlockMined`, `MobAggro`, `Explosion`<br>Listeners register and are never called by hand. They use plain lists (no reflection), so they are cheap.<br>**Cost when unused:** a re-exported vanilla moment subscribes to its NeoForge event only when its first listener registers, and returns at once when its list is empty. Common events (falls, mined blocks) cost nothing while unused | acting triggers, Fate Checks, on-hit passives, Sin-Bearing, Echoes | 4 |
| E6 | **Snapshot inputs** | Registered `SnapshotInput`s each add a named factor when `Snapshot.of` freezes a cast (moonlight, weather, flame tier, faction perk). Rules can read the factor by name | Moon, Hunter flames, Sailor weather, factions | 1 |
| E7 | **Graded results** | A rule may return a *grade* (e.g. clarity: Clear / Partial / Obscured / Shifted), not only a multiplier or a yes/no | divination clarity, Fate Schedule certainty (Fixed / Likely / Shifted) | 4 |
| E8 | **Advancement outcome hook** | Beside `Gate.ADVANCE` (allow or deny): registered outcome providers run after an advance and may add madness, loss of control or rejection | dual+ jump outcomes, risky rituals, characteristic mixing | 6 |
| E9 | **Carried trait source** | A fourth trait source: held, worn or curio items grant traits while carried. <br>**Refresh:** NeoForge has no reliable event for every inventory change (hoppers, menus and commands move items silently).<br>So carried traits are re-checked **lazily**, with the same staleness rule as conditional traits.<br>They also refresh at once on `LivingEquipmentChangeEvent` and on Curios slot events | Sealed Artifacts, Mystical Items, Monster's Mystical Item aversion | 3 |
| E10 | **Form traits** | The `TRANSFORMED` family extended to *forms*: stage (Incomplete / Full), model id, attribute set, upkeep drain, gate blocks | Mythical Creature Forms, werewolf, wraith, Deviant | 3 |
| E11 | **Definitions as data** | Each of these is a registry, using a datapack where it is pure data:<br>• calamities (omen / strike / aftermath)<br>• curses<br>• per-pathway corruption<br>• ritual steps and deity/sacrifice tables<br>• artifacts<br>• acting trigger types<br>• divination information providers<br>• faction types<br>• zone types | Monster, Prisoner, all pathways, artifacts, divination, factions | as each system moves |
| E12 | **Layer ids** | Shadow world (and any later layer) as an id on every entity (living or not), zones and the interactable index. A spawned projectile, item or summon inherits its source's layer. One shared separation check | shadow world, future Spirit World overlays | 3 |
| E13 | **Mob casters** | The cast runtime accepts a `Mob`; cooldowns are cast data; AI asks `Gates.check` | every Beyonder mob | 6 |
| E14 | **`C2SGuard` everywhere** | Every C2S payload declares its guard (ability, gate, rate limit, clamps) | cast, wheel, faction, spirit-world, divination packets | 2 (on top of `Gates`) → each packet as it moves off the shim (§R9) |

Extension points that already exist in the design:
- `lotm:trait` registry;
- `Gates.register`;
- `Rules`;
- `Shape`;
- `Curve.custom`;
- `.custom` hooks;
- clash `CUSTOM`.

The customisation contract (§9) applies to all of the above.

### 18.3 Plug-in test: the Monster Fate Ledger
The Fate Ledger spec (vault `3 Unofficial/Specs/Monster Pathway Rework - Fate Ledger.md`) must be buildable as a later update that touches only `pathway/monster/`, `client/pathway/monster/` and data:

| Fate Ledger part | Built from |
|---|---|
| Luck (a saved number drifting to a set point) | Ledger type `lotm:fate` (E1), drift on the wheel |
| Ill-Fated, through `applyMisfortune(source, target, weight)` | An `ILL_FATED` trait family; `applyMisfortune` is a thin wrapper over `Traits.grant`, so Sin-Bearing, allies and the shadow world come for free |
| Fate = Luck − Ill-Fated, shown as a band | A derived read; a HUD bar plus the trait row |
| Fate Checks at hits, projectiles, falls, swings, mining, casts, aggro, explosions | Listeners on framework events (E5); repeating hits are skipped through `isRepeating` |
| The vanilla `Attributes.LUCK` route (so Error's theft works) | An attribute modifier written by the luck ledger |
| Fate Schedule per dimension, with Fixed / Likely / Shifted entries | A world store (E2) with sources (weather, moon, Crimson Moon, calamity omens, prophecies, beacons) and lens readers; certainty as a graded result (E7) |
| Calamities with Omen / Strike / Aftermath (replacing 4 copies) | Calamity definitions (E11), strikes through the Resolver |
| Other luck users (Spectator Prophecy, Warrior, Divine Hand, Tinder, Twilight Freeze, Spatial Maze) | Read the ledger through one `Fate` API instead of tags |
| Mystical Item aversion | Carried trait source (E9) |
| Snake of Mercury form | Form traits (E10) |
| Acting that digests on a lucky Fate Check | An acting trigger registered on the `FateCheck` event (E5, E11) |

What v2 itself does for Monster in Phase 3:
- moves today's luck counters into the `lotm:fate` ledger;
- moves the calamity copies into the calamity registry.

The Fate Ledger update then replaces Monster's rules and content without touching the core.

### 18.4 Plug-in tests for the other planned work
| Planned feature (vault `3 Unofficial/`) | Plugs in through |
|---|---|
| Dual+ Beyonders | Per-pathway `Seq`, `Gate.ADVANCE`, the advancement outcome hook (E8), the characteristics ledger, a mixing-madness ledger (E1) |
| Authority Dominion / Deprivation | A zone type that strips aspects (E3); the Strike builder applies zone strips |
| Hunter | Flame tier as a snapshot input (E6); quarry and trails as ledgers (E1); a Warband as a world store (E2); traits |
| Justiciar | Rule zones as a zone type with gate checks (E3); announcements as FX |
| Moon | Moonlight as a snapshot input (E6) |
| Reader | The Codex as an owner-synced ledger (E1) |
| Seer | Marionettes as `CONTROLLED` grants with controller data (E4) |
| Faction Overhaul (types, wars, codenames) | Faction types (E11), war as a higher-priority ENEMY relation (E4), territory zones (E3) |
| Divination Overhaul (clarity, Echoes, wards) | Graded results (E7), Echoes as a ledger (E1), wards as zones (E3) or carried traits (E9) |
| Cosmos / Astral World | Barrier stages as a world store (E2), Conceptual Form as a form trait (E10), travel gates |
| Sealed Artifacts (new ones) | Artifact definitions (E11) + carried traits (E9) |
| The 8 stub pathways | Their pathway folder, traits, rules, curves and a corruption definition; no core edits |

## Part R. Code layout and cleanup

Part R reorganises the code around the groundwork. It runs in three tracks alongside the build phases (§10, §R7), and each file is touched once, in the phase that already rewrites it.

## R1. Principles

1. **Move by job, never by line count.** A class is split when it does unrelated jobs, not because it is long.
2. **A move is not a change.** A commit either moves code (mechanical, behaviour identical, compiles) or changes behaviour. Never both.
3. **Touch each file once.** A file is moved or split in the v2 phase that already rewrites it (§R7). Code that v2 deletes is never moved first.
4. **Facades, not big bangs.** A god class keeps its old public methods as one-line delegates to the new homes until its callers have migrated. Then the facade is deleted.
5. **Client stays client.** Anything importing `net.minecraft.client` or `blaze3d` lives under `client/` and is reached only through the `DistExecutor` holder pattern.
6. **Delete before you move.** Dead code and duplicates go first, so nothing dead is carried into the new layout.

## R2. Target layout

The layout is pathway-first for gameplay, and type-first for shared engine code.

```
lotm/
  LOTM.java
  core/                 registries (init/* split by domain), config, network channel
  ability/              v2 framework: trait, gate, strike, rule, zone, curve, seq, cast runtime, snapshot
  beyonder/             shared Beyonder systems: acting, characteristics ledger, sanity, corruption,
                        spirituality, age, instigation, mental strength, divination/concealment
  pathway/
    <pathway>/          one folder per pathway, lowercase (sailor, monster, ...)
      <P>Pathway.java       pathway + Sequence classes (from beyonder/pathway/<p>)
      abilities/            ability items (from item/BeyonderAbilities/<P>)
      entities/             pathway-specific entities and projectiles (from flat entity/)
      <P>Traits.java        pathway traits (from ability/state/pathway/<P>States)
      <P>Rules.java         pathway rules (from ability/rules/pathway/<P>Reactions)
      <P>Items.java         its DeferredItems (from ItemInit)
      <P>Entities.java      its DeferredEntityTypes (from EntityInit)
      acting/, ritual/      acting and rituals for this pathway
      ...                   pathway utilities (from util/Marauder*Util, util/BardTrials, ...)
  entity/               shared bases (LOTMProjectile, LOTMEntity, LOTMob, InteractableState), generic mobs, goals
  item/                 non-ability items (sealed artifacts, potions, characteristics, misc)
  block/, world/, fluid/, enchantment/, menu/
  data/                 attachments + saved data (merges capabilities/, caps/, CapabilitySyncer)
  network/              payloads grouped by domain + C2SGuard
  event/                event subscribers split by domain (§R3.2)
  command/, compat/, integration/, datagen/, mixin/
  client/               everything client-only
    pathway/<pathway>/    that pathway's renderers, models, screens, FX holders
    fx/, render/, screen/, sound/, hud/, particle/, tooltip/, packet/   (client packet handlers)
  util/                 only genuinely generic helpers (math, NBT codecs, small collections)
```

Why pathway-first:
- **v2 is already organised by pathway:** per-pathway traits and rules, and "an ability's logic lives in its item class".
- **One folder per pathway.** Adding, reviewing or deleting a pathway touches one folder and its `client/pathway/<p>` twin, not seven packages.
- **Server/client separation stays physical:** the server half sits in `pathway/<p>` and the client half in `client/pathway/<p>`.

## R3. Splitting the god classes

### R3.1 `BeyonderUtil` (9782 lines)
Clusters that v2 deletes are **not moved**. Their delegates are removed when the v2 phase replaces them.

| Cluster (lines) | Callers | Fate | New home |
|---|---|---|---|
| Pathway/Sequence queries (3042–3200, 5486, 5642–5683, 6119–6217) | ~960 | Reads → `Seq` (§15); setters and wipes survive | `beyonder/Pathways` (setters, wipe), reads become `Seq` |
| Gate-ish checks: `canUseAbility` (111) and the held-off list | 111 | → `Gates` (v2 Phase 2) | deleted |
| Afflictions apply/has/remove (8379–8860) | ~190 | → traits (v2 Phase 3) | deleted |
| Legacy damage sources, `getDamage`, `applyDamageModifiers`, damage reduction (1319–1670, 3203–3510, 8935–9040) | ~110 | → Strike/Resolver (v2 Phase 4) | deleted |
| Ability dispatch, cast helpers, mob ability use, cooldown/toggle ticking (1704–2960, 6593–6940) | ~45 | → cast runtime (v2 Phase 6); the ability list becomes registry-derived | deleted |
| Entity lookup + UUID lookup + allies/classification (4287–4480, 5566–5640, 7149–7340, 7978–8000) | ~1000 | Survives | `entity/Entities` (lookup), `entity/Allies` |
| FX/sound/light/fog/packet senders (7344–7975) | ~600 | Survives | `ability/fx/FX` (server-side senders only) |
| Block placement, claims, spawn protection (619–1200, 6262–6460) | ~70 | Survives; spawn protection also registers as a gate check | `world/BlockOps`, `world/Protection` |
| Movement, flight, force-look (639–815, 8082–8230, 8414–8440) | ~70 | Survives | `entity/Movement` |
| Raycast/targeting (1199–1320) | — | Survives | `entity/Targeting` |
| Spirituality, worms, flesh (4482–4640, 5705) | ~230 | Survives | `beyonder/Spirituality` |
| Corruption, age, instigation, pallor, death helpers (4654–4769, 5033–5460, 9118–9782) | ~90 | Survives; afflictions part → traits | `beyonder/Corruption`, `beyonder/Age`, `beyonder/Instigation`, `entity/Death` |
| Mental strength, damage predicates (4055–4160, 8484–8500) | ~18 | Mental survives; predicates → Strike aspects | `beyonder/MentalStrength` |
| Divination/concealment (4160–4270, 4794–4833, 6939–6990) | ~47 | Survives | `beyonder/Concealment` |
| Copy-ability and limited slots (5725–6118) | ~5 | Survives | `ability/Possession` |
| Scale (6217–6250) | 119 | Survives | `entity/Scale` |
| Tag lists, `removeTags`, `cleanse` (225–575, 7022–7132, 8861–8892) | ~8 | Shrinks as tags retire (§R5) | `data/Cleanup` |
| Recipes/registration (3641–4055), pathway names/faith (6461–6520, 8005–8040), misc world (3596–3640, 5504–5560, 9041–9115) | — | Survives | `core/Registration`, `beyonder/Faith`, `world/WorldUtil` |

Hazards that move with their cluster:
- **Static mutable state:** `pendingAbilityCopies`, `lastSentCooldowns/Toggles`, `ENTITY_TYPE_CACHE`, `ASSASSIN_WITCH_SENT`, `GHOST_CLEANUP`, `PROFICIENCY_GLOW`, `abilityProofBlocks`, `togglesById`, `INCREASES_WITH_SEQUENCE_CACHE`, `redirectingHurt` (a bare boolean, which becomes a ThreadLocal guard like its neighbours), `PURIFICATION_DEPTH`, `AGING_DEATH_DEPTH`.
- **Mixins that call BeyonderUtil members:**
  - `AbstractArrowMixin`, `EntityMixin`, `MsgCommandMixin`, `MixinLivingEntity` (the `PALLOR_HEALTH` constant), `MinecraftHolyEyeGlowMixin`, `MixinCommandSourceStack`, `MobAttackMixin`, `VillagerMixin`.
  - Update them in the same commit as the move. A mixin is not a normal caller: a missing method fails only at runtime, so start a client and a dedicated server after each such move.
- **13 `BeyonderUtil::` method references,** which a text search for `BeyonderUtil.x(` misses.
- **The one client branch** (`leftClick`, 2913–2960, `FMLEnvironment.dist`) moves to `event/input` and calls `client/` through a holder.

End state: `BeyonderUtil` is deleted. During migration it is a facade of delegates, each tagged `@Deprecated(forRemoval = true)` and pointing at its new home.

### R3.2 `ModEvents` + `ServerEvents` → `event/`

| New class | Takes |
|---|---|
| `event/lifecycle/PlayerLifecycleEvents` | join, logout, clone, respawn and dimension change, from both files (merged; see the ordering note) |
| `event/lifecycle/WorldEvents` | server starting/stopping, level load/unload, chunk load, the TickWheel driver (`LevelTickEvent`) |
| `event/input/InteractionEvents` | left/right click (entity, block, empty, item), attack entity, interact |
| `event/combat/DamageEvents` | the sanitizers and the Resolver/adapter hook only |
| `event/combat/DeathEvents` | death, lowest-death, unpreventable death; the trait/cast death cleanup hook |
| `event/mob/MobEvents` | spawn, join world, change target, conversion, tame, trade |
| `event/world/BlockEvents` | break, place, bucket, explosions, lightning strike |
| `event/misc/ItemEvents` | craft, toss, drops, XP drop, pickup |

What does **not** move here:
- **Ability logic that v2 absorbs** goes straight into traits, rules and casts in its v2 phase:
  - the post-damage reactions;
  - the 22 death preventers;
  - the effect handlers;
  - Parasitism and Deceit;
  - the `ServerEvents` chat handler (~220 lines);
  - soul-state blocking.
- **`ability/AbilityReactionEvents`** is a temporary holder only for handlers whose v2 phase is later than their file's split.

Rules:
- **Keep every priority** (`attack` vs `hurt`, `deathEvent` paired with LOWEST `lowestDeathEvent`).
- **Merge duplicate subscriptions** (logout, dimension, clone, death, projectile impact) into one handler that calls both bodies in today's order.
- **Register each new class explicitly** with `@EventBusSubscriber` or `NeoForge.EVENT_BUS.register`. Confirm how `ModEvents` is registered today before splitting it.
- **`worldStartTimes`** is keyed by `Level` and becomes a `WeakHashMap` or a level attachment. `ServerEvents.tickCounter` becomes per-level.
- **The client branch** at `onPlayerJoinWorld:343` moves to a client handler.

### R3.3 `ClientUtil` → `client/`
`client/ClientFX`, `client/ClientWorldEffects` (kingdom borders, sunfall, new sun), `client/ClientRender` (overlays, morph, illusion), `client/ClientSound`, `client/ClientTooltips` (`addNextAbilityLine`, 101 callers), `client/packet/ClientPacketHandlers`.
- **~25 static client fields** move with their cluster. The ones holding a `ClientLevel` reference (`ENTITY_FX`, `KINGDOM_BORDERS`, `SHARED_THREADS`, `SUNFALLS`) are cleared on `ClientPlayerNetworkEvent.LoggingOut` and on level change, which fixes a stale-level leak.
- **Shaders** (`SUNFALL_SCREEN_SHADER`, `NEW_SUN_SHADER`): find the registering handler and move the fields together with it.
- **Mixins:** `LevelRendererMixin`, `EntityRenderDispatcherMixin` and the two `ZombieRise*ModelMixin` classes are updated in the same commit as the move.
- **No dependency on v2,** so this is a parallel track (§R7, track C).

### R3.4 `SimpleAbilityItem`
- **The legacy constructors** (`spirituality, cooldown`) are deleted, which removes the int-literal constructor trap.
- **The cooldown API** (`addCooldown`/`isOnCooldown`, ~77 callers) moves to `ability/Cooldowns`, inside the cast runtime. `util/AbilityCooldownManager` is dead and is deleted. The `CooldownInstanceAccessor` mixin is updated.
- **The checks** (`checkAll`, `checkIfCanUseAbility`, `abilitiesArentSealed`) become `Gates` wrappers in v2 Phase 2, then are deleted.
- **Tooltip text** moves to `client/ClientTooltips`. The server-safe parts go to `ability/AbilityText`.
- **What stays:** `use`/`useOn`/`inventoryTick`, the declaration DSL (`hit`, `value`, `cost`...) and the `cast` hook.

## R4. Delete and merge

Every deletion is confirmed by a full-tree search: imports, `::` references, strings, json, mixin configs and annotations. One commit per group.

| Item | Action |
|---|---|
| `util/EntityUtil/LOTMProjectile` | Delete (0 imports; fix the Javadoc mention in `BeamEntity:53`) |
| `events/AttributeAdder` vs `attributes/AttributeAdder` | Keep one, merge the registrations, delete the other |
| `caps/` (4 files) + `capabilities/` (152) + `CapabilityInit` + `AttachmentInit` + `util/CapabilitySyncer` | One `data/` package of NeoForge data attachments, one `data/Attachments` registry, one sync path |
| `util/AbilityCooldownManager`, `util/HelperMethods`, `util/ExplosionUtil`, `util/ReachChangeEvent`, `util/ReachModifier`, `util/StructureUtils`, `util/ModAnimationDefinitions`, `util/Morph/Util/MySecurityManager`, `util/PlayerMobs/ClientThreadsUtil`, `util/EntityUtil/Behaviour/PassiveAttackBehaviour`, `util/GlowingUtil/LOTMAutoFullbrightNoDepthLayer` | Delete after confirming |
| `attributes/NightVisionLightHandler`, `beyonder/api/BeyonderPathway`, `blocks/DimensionalSight/LOTMTileEntity`, `capabilities/assassin_pathway_data/AssassinPathwayDataCapability`, `capabilities/fatigue_data/FatigueDataCapability`, `client/ActingDebugOverlay`, `entity/EntityGoals/PlayerMobGoals`, `entity/EntityGoals/SpiritEaterRandomFloatGoal`, `init/GameRuleInit`, `init/LivingEntityInit`, `item/OtherItems/FleshCloak`, `world/worlddata/BeyonderRecipeData`, `world/worldgen/biome/surface/ModSurfaceRules`, `render/UniformModifierRegistry` | Delete after confirming |
| `entity/Model/BlackHoleEntityModel`, `PureWhiteRayModel`; `entity/Renderers/DawnRayRenderer`, `PureWhiteRayRenderer`, `TwilightLightRenderer`; `item/Renderer/DollStructureRenderer`; `particle/GravityParticle`, `SymbolizationParticle`; `screen/CorruptionInfoScreen`, `PotionRecipeScreen` | Delete after confirming that nothing registers them by id |
| Duplicate Spear renderers/models (`SpearOfDawn*`, `SpearOfLight*`, `UnshadowedSpear*`, two copies each) | Keep one copy each |
| 22 `<Pathway>CorruptionLayer`s | One `beyonder/Corruption` system driven by a per-pathway definition (rate, triggers), ticked on the TickWheel (v2 Phase 6) |
| Monster calamity block (players + mobs copies) | One table (§12) |
| `networking/compat` Forge-emulation shim | Replace with native NeoForge `CustomPacketPayload` + `StreamCodec`, grouped by domain (§R6) |

## R5. Persistent tags → typed data
- **`AbilityTags` (~560 keys):** timers, passive flags and active states. Each key retires in the v2 phase that rewrites its ability, becoming a trait grant, cast data or a toggle. `AbilityTags` is deleted at the end of v2 Phase 6.
- **`WorldTags` (~420 keys):** configuration-style values, such as left-click distances, `lotmAge` and corruption. They become typed fields in a few saved attachments:
  - `data/AbilitySettings`: per-ability player choices, such as distances and modes.
  - `beyonder/*` stats: corruption, age, instigation.
  - `WorldTags` is deleted when the last key moves.
- **`removeTags` becomes one call:** clearing those attachments. `WITHER_ABILITY_TAGS_EXEMPT` disappears with the timer tags.
- **Rule from now on:** new code writes no new `getPersistentData()` keys. The ~2350 existing calls shrink as each file is touched.

## R6. Registration and networking
- **Registration by pathway:**
  - `ItemInit` and `EntityInit` keep only shared items and entities.
  - Each pathway owns `<P>Items` and `<P>Entities` (its own `DeferredRegister` holders) in `pathway/<p>/`.
  - The ability list (`BeyonderUtil.getAbilities`, `SequenceClass.abilities()`) is derived from the ability items' constructors, so adding an ability touches its class, its `<P>Items` line, its model JSON, `en_us.json` and the pathway JSON line. There is no second list.
  - `CreativeTabInit` builds the pathway tabs from the same data.
- **Networking:**
  - Native NeoForge payloads, grouped by domain (`network/ability`, `network/beyonder`, `network/fx`, ...).
  - S2C handlers live in `client/packet`.
  - Every C2S payload goes through one `C2SGuard.check(player, ability, ...)`. It validates pathway, Sequence, that the ability is held or bound in the server's `SlotLoadout` (slot casts such as `UseAbilityBySlotC2S` hold no item), `Gates.check` and cooldown, and clamps client values, so validation is uniform and not left to downstream code.
  - The 20 packets that import client classes move their client half behind `client/packet`.

## R7. Sequencing alongside v2

Three tracks. **M** (main) rides the v2 phases. **C** (client) and **D** (delete) have no v2 dependency and run in parallel. Each step leaves the game playable.

| When | Track | Work |
|---|---|---|
| Before v2 Phase 1 | D | §R4 deletions; merge `AttributeAdder`; fix typos (`FortuneAppropriation`, `MysteryPryer`); add the `@Deprecated` facade convention |
| v2 Phase 1 (vocabulary core) | M | Create `data/` on NeoForge attachments and merge `caps`/`capabilities`/`AttachmentInit`/`CapabilityInit` into it, starting with `BeyonderHolder`/`MoneyHolder`, because `Body`/`Derived` and `Seq` live there. Create the native `network/` package (no `C2SGuard` yet). Create `beyonder/Pathways` (setters/wipe) beside `Seq`; the `BeyonderUtil` Sequence reads become delegates |
| v2 Phase 2 (gates) | M | `SimpleAbilityItem` checks → wrappers; extract `ability/Cooldowns`; add `C2SGuard` on top of `Gates` and move the cast/wheel/loadout packets onto native payloads; delete `BeyonderUtil.canUseAbility`'s held-off list |
| v2 Phase 3 (traits), **per pathway** | M | **The pathway move:** move that pathway into `pathway/<p>/` (abilities, entities, `<P>Traits`, `<P>Rules`, `<P>Items`, `<P>Entities`, its `util/` classes) and its renderers/models into `client/pathway/<p>/`, in the same pass that converts its states. Add the missing Sailor traits and rules. Delete the afflictions cluster and the `ModEvents` effect handlers |
| v2 Phase 4 (resolver) | M | Split `ModEvents`/`ServerEvents` into `event/` (§R3.2); the damage pipeline, post-damage reactions and death preventers go into the framework. Delete the legacy damage cluster from `BeyonderUtil`; re-check the damage mixins (`LivingEntityHurtEventMixin`, `PlayerHurtEventMixin`, `MobAttackMixin`, ...) |
| v2 Phase 5 (interactables) | M | `entity/` keeps only the shared bases; the remaining flat projectile/AoE entities go to their pathway |
| v2 Phase 6 (cast runtime) | M | Delete `events/NewEventLoop` (EFunctions, 124 layers, 14 passive-event classes), replacing the 22 corruption layers with one system; delete `AbilityTags`; `WorldTags` → typed attachments; delete the cast and AI clusters from `BeyonderUtil` |
| Alongside Phases 1–3 | C | Split `ClientUtil` (§R3.3); move the 132 renderers/models and other client-importing files under `client/`; clear static client state on logout |
| After Phase 6 | M | Final sweep: move any packets still on the networking shim and delete it (§R9); move the remaining `BeyonderUtil` clusters to their homes and delete the facade; update CLAUDE.md, `CodingGuidelines.txt` and `java-conventions.md` to the new layout |

Phase 3 carries the most moves, but they are mechanical and isolated per pathway, so each pathway is one reviewable batch.

## R8. Safety rules for every move
- **Compile and start both sides after each batch:** `compileJava`, then start a client and a dedicated server. Mixins and event registration only fail at runtime.
- **Registry ids never change because of a move.** Ids come from registration names, not class paths. A rename that does change an id needs a deliberate decision, even though v2 targets new worlds only.
- **Keep event priorities, mixin targets and `@EventBusSubscriber` buses exactly** as they are.
- **Moves and renames go in their own commits,** using git renames, so history follows the file.
- **Static mutable state moves with its owner,** never duplicated.
- **Never stage unrelated work:** unrelated uncommitted changes stay out of every commit.

## R9. Port debt: Forge emulation still in the code

The Forge → NeoForge port kept behaviour by *imitating* the old Forge APIs instead of moving to the NeoForge ones. Those imitations still carry most of the code:

| Shim | What it imitates | Users | Problem |
|---|---|---|---|
| `networking/compat` (`SimpleChannel`, `NetworkEvent`, `NetworkDirection`, `LOTMPayload`; 223 lines) | Forge `SimpleChannel`: message classes with a buffer constructor, `encode`, a static handler taking `Supplier<NetworkEvent.Context>` | 247 files, 231 packets | Hand-written `FriendlyByteBuf` encoding (no `StreamCodec`), all wrapped in one generic payload type; validation is left to each handler |
| `capabilities/compat` (`Capability`, `LazyOptional`, `INBTSerializable`; 187 lines) + `caps/*Attacher` | Forge capabilities | 55 files | Boilerplate providers and manual death copying, where NeoForge data attachments are one registration with a codec and a copy-on-death flag |
| `util/DistExecutor` (26 lines) | Forge `DistExecutor` | 44 files | Supplier-of-supplier side switching instead of plain client holder classes |
| `events/LivingHurtEvent` (62 lines, fired by `LivingEntityHurtEventMixin`) + `events/LivingTickEvent` | Forge's removed `LivingHurtEvent` / living tick | ~213 files | A second damage event that runs beside NeoForge's own damage pipeline. This is the "legacy handlers run first" problem from §0 |
| `// PORT:` comments | removed Forge imports | 44 files | Markers only |

**Groundwork first:**
- Every *new* v2 system is built on the native NeoForge API from Phase 1, never on a shim. That covers trait sync, ledger sync (E1), world-store requests (E2), the cast payloads behind `C2SGuard`, and the `Body`/`Derived` attachments.
- The old code then moves off each shim in the phase that already rewrites it, so nothing is converted twice.
- Each shim is deleted when its last user is gone.

| Shim | Plan | Phases |
|---|---|---|
| Networking | Phase 1 builds `network/`: payload registration by domain, `StreamCodec` helpers and client handlers in `client/packet`. New payloads use it at once. `C2SGuard` follows in Phase 2, once `Gates` exist. Old packets move per domain as their system moves: cast/wheel/loadout in Phase 2, each pathway's packets in its Phase 3 pass, divination and faction packets with their adapters, the rest in a final sweep. The shim is deleted when empty | 1 → end |
| Capabilities | Phase 1 builds `data/` on attachments; `BeyonderHolder` and `MoneyHolder` move first because `Body`/`Seq` read them. Each capability moves with its system (§17: sanity, sleep, concealment, acting storage...). `capabilities/compat` is deleted when empty | 1 → 6 |
| `DistExecutor` | Replaced by client holder classes (`client/...` called only from code that already runs on the client, or from S2C handlers) during the `ClientUtil` split | track C |
| `LivingHurtEvent` / `LivingTickEvent` | The Resolver adapter (§5.1) hooks NeoForge's `LivingIncomingDamageEvent` / `LivingDamageEvent` directly. The emulated event and its mixin go in Phase 4. Its handlers (in ~213 importing files) are re-homed, not dropped:<br>• ability handlers move into the Resolver's stages and rules;<br>• the rest (the hurt sanitizers, the faction hurt check, acting's HURT triggers, other non-ability hooks) move to NeoForge's own damage events or to framework events (E5);<br>• each handler is listed with its destination before the event is deleted. The living tick emulation goes with the `NewEventLoop` in Phase 6 | 4, 6 |
| `// PORT:` comments | Removed with the code they mark | as touched |

## R10. Decisions

| Topic | Decision |
|---|---|
| Layout | Pathway-first for gameplay, `client/pathway/<p>` mirror for client code, type-first for shared engine code (§R2) |
| Pathway names | Keep the code names (`CorpseCollector`, `SecretsSupplicant`, ...) and normalise them to lowercase packages and CamelCase classes; one mapping table to canon names lives in the docs |
| `BeyonderUtil` | Split by job behind a deprecated facade, then deleted (§R3.1) |
| Data | One `data/` package of NeoForge attachments; no new persistent tags |
| Networking | Native payloads plus one `C2SGuard`, built in Phase 1; old packets move off the shim per domain as their system moves (§R9) |
| Port shims | `networking/compat`, `capabilities/compat`, `DistExecutor` and the emulated `LivingHurtEvent`/`LivingTickEvent` are retired in the phase that touches their users and deleted when empty (§R9) |
| Stub pathways | The 8 pathways with only a class and a corruption layer (apothecary, arbiter, hunter, mysterypryer, planter, reader, savant, seer) move as they are, with no content work |

The code names are each pathway's canonical **Sequence 9 name**. The mapping table pairs them with the pathway name:
- **Playable:** Apprentice → Door · Assassin → Demoness · Bard → Sun · CorpseCollector → Death · Criminal → Abyss · Lawyer → Black Emperor · Marauder → Error · Monster → Wheel of Fortune · Prisoner → Chained · Sailor → Tyrant · SecretsSupplicant → Hanged Man · Sleepless → Darkness · Spectator → Visionary · Warrior → Twilight Giant.
- **Stubs:** Apothecary → Moon · Arbiter → Justiciar · Hunter → Red Priest · MysteryPryer → Hermit · Planter → Mother · Reader → White Tower · Savant → Paragon · Seer → Fool.
