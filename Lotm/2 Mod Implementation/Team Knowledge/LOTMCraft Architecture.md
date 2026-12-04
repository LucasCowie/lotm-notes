---
tags:
  - lotmcraft
  - team-knowledge
verified: 2026-10-13
branch: ability-rework @ e8c38551
---

# LOTMCraft Architecture

Verified facts. Java paths are relative to `src/main/java/net/swimmingtuna/lotm/`. Line numbers drift, so search for the symbol if one is off. Back to [[LOTMCraft Team Hub]].

## Platform and build

- NeoForge 21.1.252 (MC 1.21.1), ModDevGradle, Java 21 toolchain (`build.gradle:22`), mod id `lotm`, Photon 2.2.8.
- Gradle: `-Xmx5G`, daemon off, parallel and caching on. **Run only one gradle process at a time** in a checkout.
- Tasks:
  - `compileJava` is the cheapest real check.
  - `build`
  - `test`: JUnit 5 inside a loaded game. Exactly one test exists: `src/test/java/.../ability/SnapshotRoundTripTest.java`.
  - `runGameTestServer`: no `@GameTest` classes exist yet.
  - `runClient`, `runServer`, `runClient2`, `runClientDevi` for multiplayer.
  - `runData` writes to `run-data/`.
- Logs and crash reports are in `run*/logs/latest.log` and `run*/crash-reports/`.
- `LOTM_EXPORT_FX` is handled at `util/ClientUtil.java` (~607). It calls `FXGenerator.exportAll()`, with no prefix filter. `LOTM_FX_SHOWCASE` is not on this branch. `/lotmfx play "<id>"` previews an effect in a dev client.

## Ability architecture (cast framework, "Phase 4")

- Base classes:
  - `item/BeyonderAbilities/SimpleAbilityItem` (`extends Item implements Ability`)
  - `ability/ToggleAbility extends SimpleAbilityItem`
  - The legacy `(…, requiredSpirituality, cooldown)` constructors are marked "removed in Phase 5".
  - New constructors: `(props, Supplier<BeyonderClass>, seq[, entityReach, blockReach])`.
- **Def** (`ability/AbilityDef`): an ability's `Hit`s, named `Value`s (each a `SeqFormula` evaluated per Sequence) and item `Aspect`s. It freezes on the first `def()`.
  - Abilities declare into it in field initializers using `hit(name, formAspect, aspects…).damage(s -> …)`, `value(name, ValueKind, s -> …)`, `cost(...)`, `cooldown(...)`, `upkeep(...)` and `aspects(...)` (`SimpleAbilityItem` ~126-151).
- **Aspects** (`util/aspect/Aspect`) fall into four groups: FORM, NATURE, FUNCTION and MARKER.
  - MARKER covers `AUTHORITY`, `INERT`, `CALAMITY` and `CLONE`.
  - `aspects(AUTHORITY)` lets an ability work while the caster's characteristic is dead (`SimpleAbilityItem` ~581).
- **Cast**: an ability opts in by overriding `CastResult cast(CastContext ctx)`. The framework detects this by reflection in `usesCastFramework()`.
- `ability/AbilityCaster.cast` (server only) runs these steps in order:
  1. If the ability is a toggle that is already on, turn it off for free.
  2. Cooldown check.
  3. `checkAll` (pathway, Sequence, scribed use).
  4. `checkIfCanUseAbility`.
  5. `abilitiesArentSealed`.
  6. Target gates: spawn shield, Lawyer bribe, Degeneration betrayal.
  7. Take a `Snapshot` and check the cost can be paid.
  8. Call `ability.cast(ctx)`.
  9. **On `SUCCESS` only**, pay the cost and set the cooldown. Converted abilities never pay or set cooldowns themselves.
  10. Run the post-cast hooks (Faith, Curse, Prometheus, AbilityUse).
- `CastContext` methods:
  - Caster and target: `caster()`, `targetEntity()`, `targetBlock()`, `source()`
  - World: `level()`, `serverLevel()`, `hand()`
  - Values: `snap()`, `value(Value)`, `ticks(Value)`, `base(Hit)`
  - Cost and cooldown: `useCost` / `useCooldown` (swap in another declared value), `pay(int)` (variable costs)
- `CastResult` is `SUCCESS`, `FREE` or `FAIL`. `CastSource` is `HELD_ITEM`, `KEYBIND`, `ENTITY_INTERACT`, `BLOCK_INTERACT` or `MOB`.
- Entry points into the caster:
  - Item use and interact: `SimpleAbilityItem` ~804/843/869
  - Keybind: `BeyonderUtil` ~2407
  - Mobs: `BeyonderUtil` ~6849
  - `ModEvents` ~752, `ServerEvents` ~361/379
- **Timed abilities**: `ActiveCasts.put(caster, ability, snap, ticks[, CompoundTag])` and override `onCastTick(LivingEntity, ActiveCast)`. Ticking is driven by `ModEvents` (`ActiveCasts.tick`, ~1117).
- **Toggles**: override `onEnable(ctx)`, `onTick(caster, snap)` and `onDisable(caster)`. `ToggleAbility.cast` stores the toggle as an `ActiveCasts` entry with `Integer.MAX_VALUE` ticks.
  - `onTick` runs every tick.
  - Only at the once-a-second `upkeepDue` boundary does `ToggleAbility.tick` re-check `canUseAbility`, charge `upkeep`, and `turnOff` if either fails. So a refused toggle can run for up to 1 s. A scribed toggle checks only `abilitiesHeldOff`.
  - Switching a toggle off is handled before every gate: `AbilityCaster` returns `FREE`, and `SimpleAbilityItem.use` also has its own shortcut. The cooldown is set only on enable.
- **Cleanup of casts and toggles** (verified 2026-10-12):
  - The `lotm:active_casts` attachment (`init/AttachmentInit` ~95) is saved with the entity, so casts survive logout. It is **never copied on death**, so death silently drops every cast **without calling `onDisable`**. Any state a toggle puts on the caster (tags, effects, attributes) must therefore also be cleared on death, or it leaks.
  - Pathway wipe (`BeyonderHolder.removePathway`, `BeyonderUtil.removeTags` ~7168) calls `ActiveCasts.clear`, which runs `silence`, then `turnOff` for each toggle.
  - **Fixed 2026-10-13 (057f1b55):** `ModEvents.deathEvent` (LivingDeathEvent, after the morph-shell early return) calls `ActiveCasts.silence(livingEntity)`: every toggle goes off through its own off path (free, no cooldown), so `onDisable` runs on death. Timed casts are still dropped silently.
- `BeyonderUtil.canUseAbility(LivingEntity, Item)` is true only when all of these hold:
  - the code is running server side;
  - `!abilitiesHeldOff` (spawn protection, Bard trials, twilight freeze);
  - `ownsAbility`.
- **Damage in converted code**: `ability/damage/LOTMDamage.deal(snap, hit, direct, target[, base])` and `LOTMDamage.area(snap, hit, direct, AABB[, AreaOptions])`.
  - Built-in gates: shadow world, spawn shields, self, `areAllies`, allied `LOTMInteractable`s.
  - Converted Sailor and Spectator code never calls `BeyonderUtil.getDamage`. See [[LOTMCraft Known Issues]].
- **Conversion status** (2026-10-12):

  | Status | Pathways |
  |---|---|
  | Converted (14, all) | Apprentice, Sailor, Spectator, Monster, Warrior, CorpseCollector (Death), SecretsSupplicant (Hanged Man), Bard, Prisoner (`dad2a5f3`), Marauder, Assassin, Sleepless (2026-10-14, `9cf97038`), Criminal, Lawyer (2026-10-15, `1c7c053b`) |
  | Not converted | none |

  The `p4-*` and `p5-*` batch branches are merged into `ability-rework` (`git branch --merged`); their worktrees under `.claude/worktrees/` remain on disk. Corpse Collector and Secrets Supplicant landed in `60cbebb6..e8c38551`: see "Death and Hanged Man conversions" below. "Converted" still leaves named legacy systems per pathway.

## States, afflictions and damage interceptors (verified 2026-10-13, `ability-rework` @ 1e7fd6ce)

The cross-pathway readiness round (commits after 4d648293). Paths under `src/main/java/net/swimmingtuna/lotm/`.

**Afflictions are LOTMStates.** `ability/state/pathway/AfflictionStates.java` registers awe, stun, paralysis, frenzy, bleeding, battlehypnotism, noregeneration, beneficial_effect_blocker, sealed and ability_sealed into `LOTMStates.STATES`. `EffectTickLayer` no longer exists.
- Entry points stay `BeyonderUtil.applyAwe/applyStun/applyBleeding/...`, `hasX`, `removeX`, `isStunned` (~8105-8530). Each applier checks immunities on the Sin-Bearing receiver (conceptualized, Cleansing Charm, creative, mental immunity, Thoughts Theft), then calls `States.apply(target, state, ticks, power, null)` with a **null source**.
- Held states (awe, stun, paralysis, sealed; `AfflictionStates.held`) carry a `MOVEMENT_SPEED` -1.0 `ADD_MULTIPLIED_TOTAL` modifier and a per-tick `hold` that zeroes horizontal motion and stops a mob's navigation.
- `isStunned` = paralysis or stun or awe. **Awe does not imply Stun**: `hasStun` reads only the stun state, and the cast/teleport gates read `hasStun`. Code that must stop on any of the three checks `hasStun || hasAwe || hasParalysis` (see `Purification`, `ServantOfFaithChannelTickLayer`) or `isStunned`.
- Bleeding is a state hit (`lotm:bleeding`, `Aspect.DIRECT`), so armor applies. `AfflictionStates.bleed` zeroes `invulnerableTime` for the hit, then restores `invulnerableTime` and `lastHurt` (via `LivingEntityInvoker`), so the bleed neither misses every other tick nor opens the bearer to the next blow.
- Seals: `BeyonderUtil.hasSeal` (SEALED: held, player keys locked by `ClientShouldntMovePacketS2C`, and the `TeleportLocks.SEALED` lock in `util/aspect/TeleportLocks.java`) and `hasAbilitySeal` (ABILITY_SEALED: cast gates refuse; movement free).
- Unrelated and easy to confuse: `capabilities/sealed_data/SealedUtils` is Sealed Artifact data, not the Sealed state.

**`States.apply` source gate.** A HARMFUL state with a non-null source is refused when `target != caster` and `LOTMDamage.canAffect(source, null, target)` fails (ally, shadow world, spawn shield). It then lands through `BeyonderUtil.applyMobEffect` on the Sin-Bearing receiver. Appliers that pass a null source (the legacy afflictions) skip this gate; their callers still filter allies.

**Death.** `ModEvents.stateSourcesDeath` (LivingDeathEvent, LOWEST) removes every LOTMState with `States.clear` (the Remove event runs `States.ended` / onEnd exactly once) and then `States.clearSources`. Death never removes effects on its own.

**Elements.** `ability/rules/LOTMReactions.bootstrap`: a fire hit applies Burning (`fire_burns`, 100 ticks), water applies Soaked (`water_soaks`), cold applies Frozen (`cold_freezes`, 60 ticks; not on targets that cannot freeze). `Hit.noElementState()` opts out (e.g. Exile hellfire, Ripple lava, Dragon Breath). Frozen (`LOTMStates.FROZEN`) is the only cold slow (-0.5 speed) and gives the vanilla frost look: `frost` keeps `ticksFrozen` just under the damage threshold (full on non-40th ticks +2, `tickCount % 40`), `MixinLivingEntity` drops powder-snow slowness while Frozen outside powder snow.

**Once-per-blow passives.** `LOTMDamageSource.repeating()` is true for a hit with `hitRate() > 0` (field, flurry, volley) or a state's own ticking hit; `isRepeating(source)` and `isDodgeable(source)` (false for true damage and repeating hits) are the gates. Used by Monster dodge (`ModEvents` ~1505, ~1887), Light Evasion (`WarriorClass` ~160), luck stacks (`luckIgnoreDamage`, ~1495; the double-damage stack ~1909), False Prophecy's boon (~1522) and Sailor (`SailorClass` ~253). `ModEvents.isMeleeBlow(source, attacker)` (direct entity is the attacker and the type is player/mob attack) gates melee-only bonuses. `BeyonderUtil.isSupernaturalDamage` (~4206) is true for any LOTM ability hit that is not strictly physical, plus magic, lightning, mental, wither, sonic boom and holy fire damage.

**Paying outside a cast.** `AbilityCaster.payOutsideCast(caster, cost, message)` charges with the depraved surcharge and strain, false with nothing spent when unaffordable. Users: chat passives (`ServerEvents` ~219, ~684), `GuardianBoxEntity` mending, `WarriorClass` Dawn armour drain (~233).

**Monster luck / misfortune attribution.** `util/CorruptionAndLuckHandler`:
- `bestowedBy(target, bestower)` stores a `Snapshot` of the bestower's `MisfortuneBestowal` under the target's `misfortuneBestower` tag for 2400 ticks (`AbilityTags`), unless `LOTMDamage.canAffect` fails (ally, shadow world), in which case the record is left as it was.
- `misfortuneSource(bearer)` returns that snapshot while unexpired, else `Snapshot.of(bearer, MisfortuneBestowal)`.
- Luck events arm entities with `MisfortuneBestowal.befalling(hit, snap, bearer)`: if the snapshot caster is the bearer it picks the hit's `<name>_own` twin (declared by the hit helper at `MisfortuneBestowal` ~112, `hitsCaster()`), else the plain hit, which spares the bestower and their allies. Damage types for the `_own` twins come from `runData`.
- `MisfortuneBestowal.bestow` refuses a target the bestower could not affect (self excepted).

**Projectile control.** `BeyonderUtil.steerProjectile(caster, range, targetRange, speed)` (~1295) is the single implementation (Sailor, Monster, Sleepless callers): re-picks the nearest non-ally every 4 ticks, then sets `projectileControlReleased` when it reaches the target. `LOTMProjectile.setFalls()` makes a thrown projectile pulled down each tick (Earthquake stones, Volcanic Eruption lava).

**Generated data check.** `ServerEvents.checkGeneratedData` runs on server start outside production and logs an error naming every declared hit with no damage type (a forgotten `runData`) and any aspect-tag collection failure.

**Process, how this round was built.** Parallel batches ran in `.claude/worktrees/p*` with disjoint file ownership, were merged by the main session, and `runData` was run once after merging (it regenerates damage types and aspect tags for new hits).

## Death and Hanged Man conversions (verified 2026-10-13, `ability-rework` @ e8c38551)

Range `60cbebb6..e8c38551`. Paths under `src/main/java/net/swimmingtuna/lotm/`. The pre-conversion audits are `.claude/team/audits/corpsecollector.md` and `secretssupplicant.md` (old numbers; the code wins).

**Framework facts from this round**
- **Act on what `States.apply` returned.** It returns the entity that received the state (the Angel bearing the target's sins, for a HARMFUL state) or null if refused (`ability/state/States.java` ~49-58). Anything done "to the victim" after applying a harmful state must act on that return value, and checks made beforehand on `SinBearing.substitute(victim)`. Two bugs came from ignoring this (fixed in 98d6b6e5): `WorldOfShadows.take` re-touched a borne victim every pass, and `LanguageOfTheDead.soulLeaves` did the spectator switch and body copy to the victim instead of the Angel. A state that is the physical weight on whoever stands there is NEUTRAL so it is not handed on (`WORLD_OF_SHADOWS_PUSHED`).
- **Death switches toggles off**: see "Cleanup of casts and toggles" above.
- **Execute hits** (Death): `CorpseCollectorClass.execute(snap, hit, direct, target)` deals the target's remaining life (health plus absorption) divided by `snap.power(hit)`, so it is the whole life, unscaled by the caster. Each is declared `.trueDamage().bypassTotems().everyTicks(1)` (`AbsoluteDeath`, `DeathAuthorityAllDying`, `DeathSeal`, `EnableDisableDeathGaze`, `HandsOfLifeAndDeath`, `UnderworldBattlefield`). `bypassTotems()` makes `LOTMDamageSource.is(BYPASSES_INVULNERABILITY)` true, which also gets through creative invulnerability. `ModDamageTypeTagsProvider` (~82) puts hit types in `BYPASSES_EFFECTS`, which is what makes them unbearable for Sin-Bearing.
- **Split-soul cast rules**: `ability/rules/pathway/CorpseCollectorReactions` registers, for 1..10 fragments (`corpseCollectorSplitSoulCount` on a Death-pathway caster), a `power` and `RADIUS/DURATION/COUNT` scale of `1 - 0.1 * fragments`. Legacy abilities get the same from `BeyonderUtil.applyDamageModifiers`.
- `SecretsSupplicantReactions`: cast power 0.7 while `DARKNESS_WEAKENED`, 0.5 while carrying a Depravity Authority shadow (`DepravityAuthority.Shadow::isAttached`).

**Death states** (`ability/state/pathway/CorpseCollectorStates`): `SOUL_UNBINDING` (duration = pressure), `SOUL_UNBOUND`, `WITHERING` (power = cap), `UNDERWORLD_DECAY` (power = decay, no behaviour of its own), `HANDS_OF_DEATH` (keeps id `handsofdeath`, replaces the old `ModEffects` effect, nothing cures it), `HANDS_OF_LIFE`, `DEATH_SEALED` (ticks every 10), `SOVEREIGN_HOLD`, `ALL_DYING`, `CHARACTERISTICS_DEAD`, `FORGOTTEN`. `CorpseCollectorStates.cleanse` lifts ALL_DYING, DEATH_SEALED, SOVEREIGN_HOLD, WITHERING, CHARACTERISTICS_DEAD, FORGOTTEN; Hands of Death, Soul Unbinding and Underworld Decay stay uncleansable. Ghastly Transformation, Death Gaze and Hands of Life and Death are toggles.

**Death, kept legacy on purpose** (all present in code):
- `CorpseCollectorTickLayer` passives: No Escape aura (`deathNoSubstitutions`, `DeathSubsitutionLayer`), Sequence 0 ally marking (`alliedWithDeathTimer`, `DeathAllyLayer`), shift gaze.
- `NationOfTheDeadBlockEntity` and `DivineKingdomBlockEntity` keep their own decay/kill loops (a standing block whose owner may be offline); their old `getDamage` reads are snapshots.
- `BeyonderUtil.applyPallorAffliction` (two overloads) with `AffectedByPallorLayer`; `SpiritWorldLayer.applyUnderworldEffects` (shared with Prisoner); `UnderworldHelperTickLayer`, `UnderworldBattlefieldTargetLayer`.
- All Dying on lifeless things: the count falls 1 per 10 ticks since last touched, via the key `allDyingTimerAt` (057f1b55). Pallor Authority now scans once per 5 ticks (e8c38551).

**Hanged Man**
- **Sin-Bearing** (`SinBearing`) is a `ToggleAbility` with no upkeep. Each second it marks every ally (`getAllies` plus `getAlliesNearby` 100) with the BENEFICIAL state `SIN_BORNE` for 40 ticks, source = the Angel's snapshot. A mark from another Angel is cleared first, so the last Angel to mark wins. `bearerOf` returns the source only if it is alive, not the victim, still toggled on, and `BeyonderUtil.substitutionAllowed` (No Escape blocks it). A borne blow lands on the Angel at 0.35 weight. **Unbearable** (`unbearable`): `BYPASSES_EFFECTS`, `GENERIC_KILL`, `FELL_OUT_OF_WORLD`, or `BYPASSES_INVULNERABILITY` on a non-ability source (`BeyonderUtil.isAbilityDamage`). That is why execute hits reach the ally. Vanilla harmful effects are redirected in `sinBearingEffectEvent`.
- **Trinity Body** heads cast other abilities through `AbilityCaster.cast(caster, simple, CastSource.MOB, MAIN_HAND, inReach, null)` (`TrinityBody` ~315); the owner pays. Converted items do not implement legacy `useAbility`, so any mob-side caller must go through `AbilityCaster`.
- **World of Shadows** (`DivineKingdomWorldOfShadows`): `WORLD_OF_SHADOWS_KEPT` is HARMFUL (applied with a null source, so the caller filters allies; `onApply enter`, `onEnd release`), `WORLD_OF_SHADOWS_PUSHED` is NEUTRAL (10 ticks). The keeper's UUID is written to the *receiver* under `worldOfShadowsKeptBy` (`KEPT_BY`; listed in `AbilityTags` and `WITHER_ABILITY_TAGS_EXEMPT`). `CASTS` keeps each caster's last kingdom snapshot in memory only, for spikes. A cleanse clears both states (`SecretsSupplicantStates.cleanse`).
- **Seed of Filth** stays a legacy victim layer (`SeedOfFilthLayer`) by design: a cleanse does not lift it and a totem does not clear it. The planter's `Snapshot` is stored on the victim under `seedOfFilthSnapshot` and the drain/transfer hits are dealt with it. Potency is the Sequence factor only; the hit applies the cast's power (a double count was fixed in 98d6b6e5). **Depravity Authority's shadow** also stays a victim layer (`DepravityAuthorityLayer`; `Shadow.copyOnDeath` carries it through death).
- **Flesh and Blood Cloak** is a `ToggleAbility` that puts a Curios item in the `back` slot; upkeep 80/s (x1.5 off pathway). **Flesh Creek** (`FleshAndBloodPile`) finds its host by id (lost beyond 150 blocks or across the shadow world; e8c38551).
- Other states (`SecretsSupplicantStates`): `SHADOW_CURSED`, `SHADOW_TRAPPED`, `DEGENERATING` (source = the Dark Angel), `DARKNESS_WEAKENED`, `SWIFT_FLIGHT`, `MIND_BOOST`.
- **Kept legacy**: Profane Language victim systems (`util/ProfaneLanguage`, its twists/sentence/voice layers), summon lifecycles (`ShadowSummonLifespanLayer`, Mutation Monster Creation), Darkness's level-ticked ocean.

## Bard and Prisoner conversions (verified 2026-10-14, `ability-rework` @ dad2a5f3)

Range `e0c33de9..dad2a5f3`; `origin/bard` and `origin/prisoner` are merged into `ability-rework`. Paths under `src/main/java/net/swimmingtuna/lotm/`. Per-ability results: `.claude/team/audits/bard.md` and `prisoner.md` (planning numbers; the code wins).

**Bard**
- 46 hits (per the brief; not recounted). `ability/state/pathway/BardStates` (13 states): oaths and Amplified are `ABILITY_POWER` modifiers, plus `HOLY_BURN`, `SPACE_LOCKED`, `UNSHADOWED_CHARGE`, `PURIFICATION_NOTARIZED`, `FERVENT_PRAYER`, `LIGHT_MELT`, `SONG_WARD`, `PRAISED_SUN`. `BardStates.holyBurn(snap, target, seconds, dps)` is the entry point.
- **Purification pairs**: an ability declares `<x>` (LIGHT) and `<x>_purify` (LIGHT, PURIFICATION), the latter with `.purifyMaxHealth(pct)` where it has a max-HP share (e.g. `FireOfLight`, `FlaringSun`, `HolyEye`).
- `ability/rules/pathway/BardReactions` rule `notarized_purification`: PURIFICATION hits from a caster with `PURIFICATION_NOTARIZED` land x2 (6b76d286). Cleave of Purification keeps `Amplification.purifying` because its damage rides the weapon, not a cast hit.
- Purification Halo's and Sunfall's secondary blows used to be eaten by i-frames; they now land via `everyTicks`. Unshadowed Domain's flat max-HP share and the Sunfall / Light of Holiness extra shares are separate `everyTicks` hits so `purifyMaxHealth` stays calibrated. Light Authority's retaliation keeps the `lightRetaliatedUntil` stamp as its once-a-second limiter.
- Datagen refuses an item tagged in `AuthorityAspects` and also declared in a def, so the Bard authorities declare `AUTHORITY` in the def (d19f74d3).

**Prisoner**
- `PrisonerStates` (18 `public static final` states in code; the brief said 17). Woven curses are one state `WOVEN_CURSE` ticking through `util/Curses/CurseTick` (`tickEvery(1, CurseTick::tick).onEnd(CurseTick::ended)`); the apply refuses allies and shadow-world targets through the `States.apply` gate.
- Performance's multiplier lives in `Snapshot`. Shared Pain shares land as the `shared_pain` hit; a mirror of an ability's blow goes through `LOTMDamage.mirror` (never mirrored again; No Escape forbids it).
- Old layers deleted (examples): `DEVIANT_FORM_TICK`, `THORN_PARADISE`, `OBJECT_CONTROL_HOLD`, `OBJECT_CONTROL_HOSTILE`. `PrisonerAspects` keeps only entities; item aspects come from the defs (three lost ones restored in 6ac4b20a).

**Merge facts**: Photon `FXScale` restored; `FXGenerator` merged into `BardFXGenerator`, so there is one `/lotmfx`; `SimpleAbilityItem.baseSpiritualityCost` was added and then removed again.

**Not verified**: no gradle build or test was run by the knowledge-keeper; the audits report compileJava, test (4 tests) and runData passing per batch.

## Registration and discovery

- Items are `DeferredItem`s in `init/ItemInit.java`. Each ability conventionally has `static X ability()` returning `ItemInit.X.get()`.
- `BeyonderUtil.getAbilities()` returns every registered `SimpleAbilityItem`, sorted by pathway and Sequence.
- `BeyonderUtil.getAbilities(LivingEntity)` (~1719) is a **hand-maintained** per-pathway, per-Sequence list. Every new ability must be added there.
- Creative tabs are set in `LOTM.addCreative` and `CreativeTabInit` (custom tabs only).
- Translations are in `assets/lotm/lang/en_us.json`. Item models are in `assets/lotm/models/item/<name>.json`.
- Pathway docs are in `assets/lotm/pathways/*.json` (22 files), shaped `{"name","description","image","sequences":{"9":[…]}}`. Each Sequence array has a `"§9§lSequence 9: Sailor§r"` header, `""`, a `"§lPassives§r"` / `"§lAbilities§r"` header, then one `"§x§lName§r: …"` line per entry.

## Tags (persistent data)

- `util/AbilityTags.ABILITY_TAGS` and `util/WorldTags.WORLD_TAGS` are both `List.of(...)` with a `removeAll(LivingEntity)`. Add a key as a string literal under the pathway's `// <Pathway> (Phase 4)` header block.
- `BeyonderUtil.removeTags` (~7126) calls both `removeAll`s.
- `BeyonderUtil.WITHER_ABILITY_TAGS_EXEMPT` (~217) uses the same header-block layout.

## Key helpers

All are in `util/BeyonderUtil` unless noted.

| Helper | Signature / location |
|---|---|
| `getDamage` | `(LivingEntity, Item)` → float; `(LivingEntity, int seq)` → `Map<Item, Float>` |
| `setAsBlock` | `(Entity, BlockPos, Block)` |
| `genericSource` | `(Entity attacker, Entity target)` |
| `areAllies` | `(LivingEntity, LivingEntity)` |
| `getNonAlliesNearby` | `(LivingEntity, float inflation)` |
| `getEntitiesNearby` | `(Entity source, Class<T>, inflation[, Predicate])` |
| `getEntitiesInArea` | `(source, Class<T>, [Level,] AABB[, Predicate])` |
| `getOtherEntitiesInArea` | `(source, [except,] AABB[, Predicate])` |
| `applyMobEffect` | `(LivingEntity, Holder<MobEffect>, dur, amp, ambient, visible[, showIcon])` |
| `addCorruption` | `(Entity, BeyonderClass, int)` |
| `ShadowWorld.separated` | `util/ShadowWorld`: `(@Nullable Entity, @Nullable Entity)` |
| `SinBearing.substitute` | `item/BeyonderAbilities/SecretsSupplicant/SinBearing` |

Entity base types:
- `entity/LOTMInteractable` is an interface.
- `entity/LOTMProjectile` extends `AbstractHurtingProjectile` and implements `LOTMInteractable, AspectCarrier, SnapshotCarrier`. **Do not import** the duplicate `util/EntityUtil/LOTMProjectile`.
- `entity/Mobs/MobTypes/LOTMob` extends `PathfinderMob`.

## Events, client, networking

- Event handlers are in `events/ModEvents.java` and `events/ServerEvents.java`. All client-only code goes in `util/ClientUtil.java`.
- Packets are registered in `networking/LOTMNetworkHandler.java` through a Forge-style shim (`networking/compat/SimpleChannel.java`) that forwards to NeoForge's `PayloadRegistrar`. The pattern is `INSTANCE.messageBuilder(X.class, id(), NetworkDirection.PLAY_TO_CLIENT).decoder(X::new).encoder(X::toByte).consumerMainThread(X::handle)`.

## FX on this branch

- Present:
  - `util/LOTMFX.java` and `networking/packet/PlayFXS2C.java`
  - `BeyonderUtil.playFX`, `playFXAt`, `sustainFX`, `beginFX`, `stopFX` (~7498-7573)
  - `client/fx/`: `FXKit`, `FXGenerator`, `WarriorEffects`, `WeaponProficiencyEffects`
  - `assets/lotm/fx/`: `warrior/`, `weapon_proficiency/`
- Only on `Development-Neoforge-1.21.1`: the FX toolkit (`FXStage`, `FXMaterials`, `FXShake`, `FXShowcase`, `BardEffects`/`BardFXGenerator`, `FXToolkitEffects`), `LOTMLight`/`LOTMFog` dynamic lights and fog, `tools/fx/`, `docs/fx/`. Read those docs with `git show Development-Neoforge-1.21.1:docs/fx/SAILOR_STYLE.md`.

## Code graph

- `graphify update` (no path, from the repo root) rebuilds into `src/main/java/graphify-out/`, but `graphify query/explain/path` and the PreToolUse hook read the root `graphify-out/`. After every update, copy the outputs across (see the `verify-change` skill).

## Marauder, Assassin and Sleepless conversions (verified 2026-10-14, `ability-rework` @ 9cf97038)

Range `54fadb20..9cf97038`. Paths under `src/main/java/net/swimmingtuna/lotm/`. Per-ability results: `.claude/team/audits/marauder.md`, `assassin.md`, `sleepless.md` (planning numbers; the code wins). Criminal and Lawyer were converted afterwards (see the last section).

**Merges.** `origin/error` (Marauder Seq 3 Mentor of Deceit, Seq 4 Parasite, the Avatar system) and `origin/sleepless` (Seq 4, bloodlines) were merged and ported; `origin/demoness` (Assassin) was already contained.

**Hooks that sit outside the ability**
- Deceit misfire (Marauder Mentor of Deceit): `MarauderDeceitUtil.tryDeceitMisfire` is called from `SimpleAbilityItem.checkIfCanUseAbility` (~1088), which `AbilityCaster.cast` runs (step 4), so every cast path hits it.
- Night Domain smother: `AbilityCaster.cast` asks `SleeplessNightDomain.smothers` after the cost check (~91). A smothered cast pays the declared cost and cooldown, does nothing, and returns `SUCCESS`. Toggle-off returns `FREE` before this point, so a smothered toggle can still be switched off. The legacy use path asks the same method.

**`Snapshot.of` has two per-cast multipliers** after the cast rules (`ability/Snapshot.java` ~126-145): `Performance.multiplier` (Prisoner) and `SleeplessReactions.castFactor` (night/day buff `sleeplessNightBuff`, Sleepless bloodline x1.5 on Sleepless-pathway abilities, Sailor bloodline anger bonus, Night Domain weakening of light/lightning, PACIFIED). Each multiplies the cast factor (power) and the RADIUS, DURATION and COUNT kind factors. Never COST or COOLDOWN. Why here: a `CastRule` cannot see which ability is being cast. Put a per-caster, per-ability multiplier that rules cannot express in this block.

**States**
- `ability/state/pathway/MarauderStates`: `MISDIRECTED`, `THOUGHTS_STOLEN`, `MEMORIES_STOLEN`, `PARASITIZED`, `DRIVEN` (id `parasite_driven`; `onEnd(MarauderParasiteUtil::releaseDriven)` hands the body back however the ride ends), `PARASITE_RECOVERY` (NEUTRAL; no Parasitism retakes the host while it lasts).
- `ability/state/pathway/SleeplessStates`: `PACIFIED`, `DREAM_INTERROGATED`, `DREAM_INVADED`, `REQUIEM_LULLED`, `REQUIEM_FALTERED`, `HAIR_BOUND`.
- **Sleep is an affliction with its own applier**: `capabilities/sleep_data/SleepUtils.induceSleep(target, amount)` and `induceSleepLevel(target, value)` resolve `SinBearing.substitute(target)` first and return the receiver. Callers gate allies and the shadow world before calling. Raw `addSleepPercentage`/`setSleepPercentage` bypass Sin-Bearing.

## Criminal, Lawyer, Monster and Prisoner updates (verified 2026-10-15, `ability-rework` @ 1c7c053b)

Range `7e70b660..1c7c053b`. Paths under `src/main/java/net/swimmingtuna/lotm/`. Audits (planning numbers; the code wins): `.claude/team/audits/criminal.md`, `lawyer.md`, `monster.md`, `prisoner.md`. Not play-tested; no gradle run by the knowledge-keeper.

**All 14 pathways are on the cast framework.** The legacy `SimpleAbilityItem` constructors and layers still exist where named above.
- `ability/state/pathway/LawyerStates`: `ARROGANT` (`bribe_arrogant`), `WEAKENED`, `CHARMED`, `CONNECTED`.
- `ability/state/pathway/CriminalStates` exists; Criminal also reuses `LOTMStates.BURNING` (`DemonicAttributePoisonousFlames` ~72) and vanilla effects through `applyMobEffect`.
- **Language of Foulness chat**: `item/BeyonderAbilities/Criminal/LanguageOfFoulness.speak(player, message)`, called from `ServerEvents` ~375; returns true when the message was a foul word, so it is not sent as chat. Words map in `WORDS`; only "slow" has behaviour.

**Monster and Prisoner merge** (`origin/Monster`, which contains `origin/prisoner`, merged in `53528414`)
- **Binding** (`item/BeyonderAbilities/Prisoner/Binding`): Thoughts and Seal. `PrisonerStates` adds `THOUGHTS_BOUND`, `TEMPERANCE` (`binding_temperance`), `CHARACTERISTIC_SEALED`, `SEALED_AWAY` (`ChainedSeal::sealedTick` / `unsealed`). A sealed Characteristic gives nothing:
  - `BeyonderUtil.hasAbilitySeal` (~8668) also returns `Binding.sealsAbilities`, so cast gates refuse;
  - `BeyonderUtil.abilitiesHeldOff` (~5947) treats `Binding.isCharacteristicSealed` like spawn protection, so toggles and passives stop.
- `item/OtherItems/ChainedSeal` item; Chained apotheosis (`beyonder/pathway/prisoner/ChainedApotheosis`, 800 ticks on the Temperance route, else 1200) and the `SarcophagusBlock`.
- `util/aspect/TeleportLocks.CONFINED` (from `Monster/RiverOfFate::blocksTeleport`): River of Fate confines.
- `MonsterClass.disorderRejects(caster, target)`: Disorder makes a cast on the target fail (`FalseProphecy` ~151, `ServerEvents` ~274).
- `MonsterStates.FATE_TRIBUTARY` (River of Fate); `Monster/UnweaveFate` item. Both on the cast framework.
- **Monster Reboot** (`Monster/CycleOfFate`) is a framework cast: area save and restore, a `died` set, claim/spawn gates, and `restorePotionEffectsFromTag(entity, tag, keepStates)` (~454) leaves LOTMStates alone on restore.
