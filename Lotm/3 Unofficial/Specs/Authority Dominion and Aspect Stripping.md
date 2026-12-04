---
title: Authority Dominion and Aspect Stripping
status: proposal (not approved, no code changed)
date: 2026-10-14
branch: factions
related: [[Sailor Pathway Rework and VFX Plan]], [[LOTMCraft Architecture]], util/aspect/*, ability/rules/*
---
# Authority Dominion and Aspect Stripping

Two connected mechanics that make holding an authority mean something against *other* users of that authority:

1. **Dominion** (passive, Angel and up): when a weaker Beyonder uses a nature that a stronger holder governs, it weakens near the holder and cannot hurt the holder at all.
2. **Deprivation** (active, Sequence 0): the holder strips one of their natures out of an area for a while. Inside it, lightning is still a bolt that hits, but it is only force: no lightning reactions, no lightning resistances, no lightning immunity.

Source idea (maintainer chat): *"You use lightning authority but at a lower Sequence, so your lightning abilities cost more or deal less. Sequence 0 can strip all aspects of lightning from the world: lightning attacks become physical only and can now damage Sailors who had lightning immunity."*

## 0. Authority Clash formula (maintainer direction, 2026-10-15)

**Direction:** no hard immunities (stuns may be the exception). Every immunity becomes *suppression*: natural (rank) suppression plus authority suppression. Stripping a nature doesn't delete the attack. It turns into what's left under universal law: lightning without its nature is matter, and matter can't move at lightning speed, so it becomes a weak physical hit. That also gives a Seq 1 a small but real chance against a Seq 0. This section **supersedes §3 A2** (refusal = cancel) and the hard Sailor Seq ≤1 immunity in `ModEvents:1568/1950`.

**Inputs**
- `D0`: the hit's damage after the normal pipeline.
- `e(seq) = 9 − seq`, plus 1 extra at Sequence 0 (godhood is the biggest step). A non-Beyonder or natural source counts as Seq 9.
- `Δ = e(defender) − e(attacker)`: how far the defender outranks the attacker. If `Δ ≤ 0`, nothing below applies (the attacker is equal or stronger).
- `ρ = 2^(−Δ)`: the rank ratio. Each Sequence doubles pressure. It never reaches 0, so there's always a chance.
- `o`: authority overlap between the attacker's nature and what the defender governs. Different = 0, similar = 0.5, same = 1.
- `F`: the attacker's authority floor, the bit of nature an authority keeps in a clash: Seq 2 → 0.1, Seq 1 → 0.2, Seq ≥ 3 → 0 (from Seq 2, every ability is authority level).
- `p = 0.3`: physical efficiency, how much of a stripped nature survives as plain force.
- `g = 0.25`: weight of general rank pressure.

**Formula**

```
I  = max(F, ρ^o)                 nature integrity: how much stays lightning (o = 0 → 1)
G  = ρ^g                         rank pressure, every clash
D  = D0 · G · (I + (1 − I) · p)  final damage
```

Nature effects (soaked bonus, purification riders, mental rider, `stripProtections`, element states) apply weighted by `I`. For example, the soaked ×1.5 becomes `1 + 0.5·I`. At I ≈ 0 the lightning has "disappeared": no lightning behaviour is left, only the physical residue.

**The three cases**

| Case | o | Example | I | Damage vs normal |
|---|---|---|---|---|
| A. Different authorities | 0 | Seq 1 Sailor lightning vs Seq 0 Death | 1 | `G` only: Δ=2 → **0.71** |
| B. Similar authorities | 0.5 | weather vs atmosphere, Seq 1 vs Seq 0 | max(0.2, 0.5) = 0.5 | 0.71·(0.5+0.15) = **0.46** |
| C. Same authority, lower | 1 | Seq 1 lightning vs Seq 0 Tyrant | max(0.2, 0.25) = 0.25 | 0.71·(0.25+0.225) = **0.34** |
| C. Same, far lower | 1 | Seq 5 lightning vs Seq 0 Tyrant | ≈ 0.016 | 0.35·(0.016+0.295) = **0.11** |
| C. Same, demigod vs angel | 1 | Seq 4 lightning vs Seq 1 Sailor | 0.125 | 0.59·(0.125+0.26) = **0.23** |

The old immunity (0) becomes a suppressed 0.23 here: still bad for the attacker, but no longer zero.

**Deprivation** (§5) is case C forced on the whole zone: `o = 1` for the stripped nature, and `Δ` measured against the **holder**, not the target. Mortals' lightning inside is effectively gone (I ≈ 0, a pebble's worth of force); a Seq 1 keeps a quarter of their lightning through the authority clash; the holder's own hits are untouched.

**Implementation note:** `G` overlaps with the legacy sequence suppression the hurt handlers already apply (`HitPipeline` runs after "legacy sequence suppression and caps"). Check that first, and either replace it with `G` or drop `G`, so rank isn't counted twice. The calculation is a PAIR-stage rule; `I` is computed once per `HitContext`.

**Open:** the similar-authority pairs table (which natures count as similar, `o = 0.5`), and whether *opposed* natures (light vs darkness) get their own counter axis.

## 1. Canon basis

- **Rank suppression inside a pathway.** The canon sheets describe higher ranks suppressing lower ones of the same domain (Death's Enslavement: "Death Beyonders below Sequence 2 can barely resist their orders", plus bonus damage and rank suppression against all undead).
- **Prohibition** (Justiciar/Arbiter): "X is prohibited here" bans a power inside an area, fails quickly against higher levels, and does not touch things that aren't really that power. Deprivation is the same idea, owned by the god of the domain: *this element does not exist here*.
- **Authority = rules, not numbers.** The Sailor rework plan already says high Sequences "should change *rules* (who may move, what the sea does, what lightning can hit), not raise radius and damage". It also says "Equal Sequence 0s only feel pressure". Both mechanics follow that.

These are canon-*inspired*, not canon-exact: the novel never shows a Tyrant turning lightning into plain force. Treat it as an original mechanic in LOTM's spirit.

## 2. What already exists (verified in code, `factions`)

| Piece | Where | Why it matters |
|---|---|---|
| NATURE aspects (`LIGHTNING`, `WATER`, `WIND`, `LIGHT`, `DEATH`, `SPACE`, ...) | `util/aspect/Aspect.java:28-33` | The things an authority governs already have names. |
| `AspectRules.hasNature(source, nature)` | `util/aspect/AspectRules.java:22` | The one reader for legacy and vanilla sources (damage-type tag, direct entity, weapon, `AbilityContext`). |
| `HitContext.natures()` | `ability/rules/HitContext.java:~116` | The reader for **declared** ability hits. It reads `hit.aspects()` plus `extraAspects` itself and only falls back to `hasNature` for undeclared sources. **This is the second chokepoint.** |
| Sailor Seq ≤1 lightning immunity | `events/ModEvents.java:1568` (attack: heal + cancel) and `:1950` (hurt: cancel) | Both key off `AspectRules.hasNature(source, LIGHTNING)`, so stripping the nature turns the immunity off with no change at those sites. |
| Luck/calamity lightning immunities | `ModEvents.calamityAttackImmunity` (~1662) | Same: they key off `hasNature`. |
| `soaked_lightning` rule, nature resistance in RESIST | `LOTMReactions`, `HitPipeline.resist` | Both read `ctx.natures()`, so a stripped hit loses the soaked bonus and any lightning resistance. |
| Cast rules (`Reactions.cast(...).when(caster).power(f)`) | `ability/rules/Reactions.java`, read in `Snapshot.of` (~111) | Already a per-cast power multiplier keyed on the ability's aspects and a caster predicate. Dominion's weakening is one cast rule. |
| CANCEL / PAIR hit stages | `HitPipeline.Stage` | CANCEL refuses a hit before i-frames; PAIR is meant for "sequence gaps, pathway relations". |
| `Band` (LOW / DEMIGOD / ANGEL / DEITY) | `util/aspect/Band.java` | Gates by tier without new constants. |
| `AUTHORITY` marker | 77 ability files, `AuthorityAspects`, `Snapshot.offPathwayPenalty` | Means "this ability expresses an authority" (and works with a dead characteristic). It does **not** say *which* nature a pathway governs, so the map in §4 is new data. |
| Zone tracker pattern | `util/SunManifestationTracker.java` | A server-only map of {dimension, pos, radius, lastRefresh} with an `isEmpty()` early-out and lazy pruning, no persistence. Deprivation zones copy this pattern. |

## 3. Mechanic A: Dominion (passive)

**Who holds dominion:** a Beyonder whose **Band is ANGEL or DEITY** (Seq 2 to 0) and whose current pathway governs the nature (§4).

**Rule A1, weakened beneath a holder.** When a caster casts an ability whose aspects include a governed nature, and a holder of that nature with a *lower Sequence number* (stronger) is within the holder's dominion radius, the cast's power is multiplied down by the Sequence gap.
- Implemented as one cast rule per governed nature: `Reactions.cast(nature).when(caster -> Dominion.dominatedBy(caster, nature)).power(...)`. A cast rule takes one fixed factor, so to scale by the gap, either register one rule per gap band or add a factor function to `CastRule`. **Recommend:** extend `CastRuleBuilder` with `power(ToDoubleFunction<LivingEntity>)` as a small, contained change.
- Starting tunables: factor `max(0.4, 1 - 0.15 * gap)`; dominion radius 48 blocks (Seq 2), 96 (Seq 1), 160 (Seq 0).
- **Damage, not cost.** A higher spirituality cost is invisible: the player only sees their bar empty faster. Weaker lightning with a visible "fizzle" shows the cause. Option: also `scale(ValueKind.COST, ...)` later if playtests want it.
- The holder's allies are exempt (`BeyonderUtil.areAllies`). A faction's own Tyrant shouldn't nerf their crew.
- Shadow world: a holder in the shadow world doesn't dominate casters outside it, and vice versa (`ShadowWorld.separated`).

**Rule A2, refusal.** A hit carrying a nature the target governs, from a caster of a *higher Sequence number* (weaker) on the same governed nature *or* any caster at least one Band below, is cancelled at the CANCEL stage. The existing Sailor Seq ≤1 lightning immunity is the special case of this rule. **Recommend:** keep the hard-coded Sailor checks in `ModEvents` for now (they also heal on the attack event) and add A2 as a rule; fold them in once A2 is proven.
- Equal Sequence: no refusal, no weakening. Only "pressure" (a one-shot FX cue, no numbers).

**Not in scope for A:** taking control of the weaker user's lightning (redirecting it). It's a natural next upgrade ("Seq 0: your lightning is mine"), but it needs projectile re-owning (`Snapshot.reownedTo` exists) and its own design pass.

## 4. Governed natures (needs maintainer sign-off)

New data, one place: a `Map<BeyonderClass, Set<Aspect>>` (or a `governs(...)` method on `BeyonderClass`). Draft:

| Pathway (Seq 0) | Governs | Confidence |
|---|---|---|
| Sailor (Tyrant) | LIGHTNING, WATER, WIND | High (canon domains) |
| Bard (Sun) | LIGHT, PURIFICATION | High |
| Corpse Collector (Death) | DEATH | High |
| Apprentice (Door) | SPACE | High |
| Spectator (Visionary) | MENTAL, DREAM | High |
| Monster (Wheel of Fortune) | FATE | Medium |
| Sleepless (Darkness) | DARKNESS | Medium |
| Secrets Supplicant (Hanged Man) | SHADOW, CORRUPTION | Medium |
| Hunter (Red Priest) | FIRE | Medium |
| Warrior (Twilight Giant) | DECAY? TIME? | Low, owner call |
| Prisoner, Assassin, Seer, Marauder, Lawyer, Arbiter, Criminal, Savant, Mystery Pryer, Reader, Apothecary, Planter | none yet | Their authorities are functions (theft, order, contracts, luck), not natures. Leave them empty. |

A pathway with no governed natures simply doesn't get Dominion or Deprivation.

## 5. Mechanic B: Deprivation (Sequence 0 active)

**What the player sees:** the Tyrant raises a hand; the storm overhead goes silent; inside the zone, lightning still cracks, but it's grey and dull and only hits like a thrown stone. Sailors who were standing in it untouched now take the hit.

**Ability:** one item, `AuthorityDeprivation`, given at Sequence 0 to every pathway with governed natures. Left-click cycles which governed nature to strip (stored with `getWorldTags`, as for other left-click settings). Right-click opens a zone.
- One item instead of one per pathway: keeps every Seq 0 consistent and costs one hotbar slot. If the maintainer wants pathway flavour, keep the shared class and give each pathway its own registered item name ("Storm's Silence", "Sunset", ...).

**Zone:** centre = caster position at cast, radius 64 (tunable), duration 30 s (tunable), cooldown 3 min. It's a fixed area, not world-wide, so one Seq 0 can't nerf every Sailor on the server.

**What stripping does to a hit landing inside the zone** (keyed on the **target's** position: "lightning doesn't exist *here*"):
1. The stripped nature is removed from the hit's natures.
2. If the hit is left with no NATURE, it gains `PHYSICAL` (user ask: "physical only").
3. Everything downstream follows on its own: the Sailor immunity (`ModEvents:1568/1950`) doesn't trigger, `soaked_lightning` doesn't fire, RESIST uses physical resistance instead of lightning resistance, and calamity lightning immunities don't fire.

**The holder is exempt:** their own hits keep the nature. That's the authority: "only I may wield lightning here". Their allies are **not** exempt.

**Two Sequence 0s of the same pathway** (no Uniqueness lock in the mod): the stronger zone wins; an equal holder's own hits are exempt in each other's zone.

### Implementation sketch

New `util/aspect/Deprivation.java` (server-only, copies `SunManifestationTracker`):

```java
record Zone(ResourceKey<Level> dim, Vec3 centre, double radius, EnumSet<Aspect> natures, UUID holder, long expires) {}
static boolean isEmpty();                                     // fast path, every damage event reads this
static boolean strips(Level level, Vec3 at, Aspect nature, @Nullable Entity caster);
```

Hook it in at **both** chokepoints. Missing either one leaves a hole:
- `AspectRules.hasNature`: after the existing answer is `true`, return `false` if `Deprivation.strips(target position, nature, caster)`. `hasNature` doesn't know the target today, so it needs an overload `hasNature(source, nature, @Nullable LivingEntity target)`, which the immunity sites and `HitPipeline.inert` call with the target in hand.
- `HitContext.natures()`: filter the built set through `Deprivation.strips(ctx.target(), ...)`, then add PHYSICAL if empty.

Lifecycle: the zone item ticks its own countdown down to 0 (per guidelines), refreshes its entry while active, and the tracker prunes stale entries. Logging out or dying ends the zone (no orphaned zones). Nothing persisted.

### Known holes found while reading (must be handled, or accepted on purpose)

| Hole | Where | Fix |
|---|---|---|
| Lightning's mental-damage rider skips Seq ≤1 Sailors by **pathway check**, not nature | `entity/LightningEntity.java:738` | Also check `!Deprivation.strips(...)`, so stripped lightning lands its mental rider. |
| `stripProtections` (breaks conceptual/calamity forms) runs on any LightningEntity strike | `LightningEntity.java:981` | Decide: stripped lightning is "only force", so **skip** `stripProtections` inside a zone. |
| Lavos Squid checks `DamageTypes.LIGHTNING_BOLT` directly, ORed with `hasNature` | `entity/Mobs/LavosSquidMob.java:128` | Switch to `hasNature` only, or accept. |
| Snapshot freezes the caster's `power(LIGHTNING)` attribute at cast | `Snapshot.of` (~95) | Accept: a lightning-power bonus still adds damage. Or zero it inside a zone. **Recommend accept** (small, invisible). |
| Vanilla bolt side effects (fire, charged creepers, trident channeling) don't go through damage | vanilla | Out of scope; the visuals stay. |
| Sailor in-storm/water buffs (Natural Environment) | not read | Check whether WATER/WIND stripping should also turn these off. Owner call. |
| `HitPipeline.inert` calls `hasNature` for all 23 natures on every damage event in the world | `HitPipeline.java:~140` | `Deprivation.isEmpty()` early-out keeps the cost at one map check. |

## 6. Player-facing text (number-free, per CodingGuidelines)

- **appendHoverText:** "Strip one of your elements from the area, leaving it nothing but force."
- **Pathway json:** `§x§lDeprivation§r: Your element ceases to exist around you; attacks made of it strike with nothing but force, and those who were immune to it are not anymore.`
- **Dominion** (shown on the Seq 2 entry): `§x§lDominion§r: Weaker Beyonders who wield your element falter near you and cannot turn it against you.`

## 7. FX (one-shot vs sustained, per CLAUDE.md)

- Deprivation cast: one-shot "silence" burst (colour drains out). The zone edge is a **sustained** faint boundary, started once, stopped on end; never replayed per tick.
- Stripped hit: one-shot grey spark at the target instead of the normal lightning flash (a rule `fx` on the strip).
- Dominion weakening: one-shot fizzle at the weakened caster on cast. Equal-rank "pressure": one-shot.
- Route to `fx-specialist`; reuse `playFX/sustainFX/stopFX`.

## 8. Acceptance criteria

1. A Seq 1 Sailor standing in a Seq 0 Tyrant's LIGHTNING Deprivation zone takes damage from a third party's Lightning ability; outside the zone the same bolt does nothing to them.
2. Inside the zone, the Tyrant's own lightning keeps LIGHTNING (Sailor immunity still applies to it).
3. A soaked target inside the zone gets no soaked-lightning bonus.
4. `HitTrace` shows the stripped hit with natures `physical` and RESIST using physical resistance.
5. A Seq 5 Sailor casting lightning within a Seq 1 Sailor's dominion radius deals visibly less (trace shows the cast factor); an allied Seq 5 is unaffected.
6. A Seq 4 Sailor's lightning against a Seq 1 Sailor is cancelled (already true today; must stay true through A2).
7. Two equal Sequence 0s: no weakening, no refusal, only the pressure FX.
8. Shadow world: a zone/holder on one side has no effect on the other.
9. Zone ends on duration, death, logout and dimension change; nothing persists across restart.
10. Dedicated server starts; no client classes in `Deprivation` or `Dominion`.
11. With no zone active, `HitPipeline.inert` does no extra work beyond the `isEmpty()` check.

## 9. Phasing

1. **Governed-natures map** + `Deprivation` tracker + both chokepoint hooks + the LightningEntity holes. Test with a dev command before the item exists.
2. **Deprivation item** (Sailor first, LIGHTNING only), FX, text.
3. **Dominion A1** (cast rule with a gap factor) and **A2** (refusal rule).
4. Extend to the other pathways in §4 once the owner signs off on the table.
5. Later: "your lightning is mine" (re-owning weaker users' projectiles).

Routing: phases 1–3 touch the hit pipeline and shared aspect readers, so they're cross-cutting and need a `lotm-reviewer` pass. The implementer writes; the fx-specialist does §7.

## 10. Open questions for the maintainer

1. Approve the §4 table, especially Warrior, and whether WATER/WIND go in from the start or LIGHTNING ships first.
2. One shared Deprivation item, or one named item per pathway?
3. Is stripping keyed on the **target's** position (recommended) or the caster's? Target-keyed means "lightning doesn't exist here"; caster-keyed means "you can't use lightning here".
4. Should Dominion start at Seq 2 (Angel), or only Seq 1/0?
5. Should Deprivation also stop the governed nature's *states* (Burning for FIRE, Soaked for WATER) from landing in the zone? It's natural through `Reactions.stateBlock`, but it widens scope.
