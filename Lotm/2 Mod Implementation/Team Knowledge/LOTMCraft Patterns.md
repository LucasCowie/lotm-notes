---
tags:
  - lotmcraft
  - team-knowledge
verified: 2026-10-15
branch: ability-rework @ 1c7c053b
---

# LOTMCraft Patterns

Verified implementations to copy, grouped by the shape of the ability. Read the whole file before copying it. Paths are under `src/main/java/net/swimmingtuna/lotm/item/BeyonderAbilities/`. Back to [[LOTMCraft Team Hub]]; framework details are in [[LOTMCraft Architecture]].

| Shape | Copy this | Why it is a good model |
|---|---|---|
| Toggle with upkeep and a per-tick effect | `Sailor/RainEyes.java` (~87 lines) | `ToggleAbility`, declared `cooldown` and `aspects`, `onTick` |
| Small toggle | `Apprentice/SecretKeeping.java`, `Sailor/EnableOrDisableLightning.java` (~55 lines) | Minimal enable/disable |
| Timed field or effect over time | `Sailor/ExtremeColdness.java` | `ActiveCasts.put` then `onCastTick`, damage via `LOTMDamage.deal` |
| Projectile ability | `Sailor/LightningBall.java` (~88 lines) | Declared Hits, `cost`/`cooldown`, `AUTHORITY`, spawns an entity and calls `ball.arm(ctx.snap(), …)` |
| Projectile plus block destruction | `Sailor/Roar.java` | Destruction path alongside the projectile |
| Variable cost | Apprentice abilities after commit cd842eb8 | `ctx.pay(int)` |
| Afflict a target | `BeyonderUtil.applyStun/applyAwe/applyBleeding`, or `States.apply(target, state, ticks, power, snap)` with the cast's snapshot | Immunities and Sin-Bearing handled; a snapshot source also gets the ally/shadow-world gate |
| Charge outside a cast (passive, upkeep) | `AbilityCaster.payOutsideCast` (`GuardianBoxEntity` ~251) | Surcharge and strain as a cast |
| Passive that fires once per blow | gate on `LOTMDamageSource.isDodgeable` / `isRepeating` (`ModEvents` ~1505) | Skips fields, flurries, state ticks and true damage |
| Act on the victim after a harmful state | the entity `States.apply` returns (`LanguageOfTheDead.soulLeaves`, `WorldOfShadows.take`) | Sin-Bearing may have redirected the state to an Angel |
| Kill outright | `CorpseCollectorClass.execute` with a hit `.trueDamage().bypassTotems().everyTicks(1)` | Remaining life as damage, past totems; unbearable for Sin-Bearing |
| Mob or head casts a converted ability | `AbilityCaster.cast(..., CastSource.MOB, ...)` (`TrinityBody` ~315) | Owner pays; legacy `useAbility` is not implemented by converted items |
| Weaken a caster while a state or tag holds | `Reactions.cast(Aspect.values()).when(...).power(f).register(id)` (`SecretsSupplicantReactions`) | One rule covers every converted ability |
| Count-down state (duration is the counter) | `CorpseCollectorStates.ALL_DYING`, `DEATH_SEALED` | `tickEvery(n, handler)`; re-applying lengthens it |
| Steer a caster's projectile | `BeyonderUtil.steerProjectile` (`MonsterProjectileControl`) | Single shared implementation |
| Toggle whose form flag other code reads | Bard/Prisoner form toggles (`dad2a5f3`) | Keep the flag, and have the toggle turn itself off when something else clears the flag |
| Shared helper dealing hits for two abilities | Kingdom of Light / Unshadowed Domain fix (`dad2a5f3`) | `Snapshot.power` only knows the snapshot ability's own hits, so the helper must deal each ability's own hits |
| Read or write a victim's existing tags before `States.apply` | CurseWeaver fix (`dad2a5f3`) | Resolve `SinBearing.substitute(victim)` first; the state may land on the Angel |
| Timed (non-toggle) cast that holds another entity | Parasitism fix `9ed078ef`, `MarauderStates.DRIVEN` `onEnd` | `ActiveCasts.silence` turns off only toggles, so release the held entity from the state's `onEnd` and from death/logout handlers too |
| Concealment or mark placed by a toggle | Concealment fix `b75547bc` | Make the mark timed and refresh it each tick; it then expires by itself when the toggle can no longer resolve its target |
| Cast that refuses its target | Spirit Commanding / Spirit Seizing (`b75547bc`) | Return `CastResult.FAIL` so the refused cast pays nothing |
| Per-caster, per-ability multiplier that cast rules cannot express | `Performance.multiplier`, `SleeplessReactions.castFactor` in `Snapshot.of` | Rules cannot see which ability is cast; scale power and RADIUS/DURATION/COUNT there, never COST/COOLDOWN |
| Put a target to sleep | `SleepUtils.induceSleep` / `induceSleepLevel` | Routes through Sin-Bearing and returns the receiver |
| Thrown debris that must fall | `LOTMProjectile.setFalls()` (`Earthquake`, `VolcanicEruption`) | Gravity on a hurting projectile |
| Area rewind or restore (Monster Reboot) | `CycleOfFate.restorePotionEffectsFromTag(..., keepStates)` (`e919f942`) | LOTMStates carry seals and curses with cleanup `onEnd`s; a rewind must not strip them |
| Re-create dead entities from a snapshot | `CycleOfFate` `died` set (`e919f942`) | Drop equipment and inventory NBT, and revive only entities that actually died (dupe guard) |
| Any path that writes blocks back | same claim/spawn gates as `BeyonderUtil.destroyBlock` | A restore otherwise writes into claims and spawn protection |
| "Too strong for this" Sequence check | `BeyonderUtil.isBeyonder(x) &&` before comparing sequences | A non-Beyonder's sequence defaults to -1, which passes every "stronger than" test |

## How to add an entry

- The ability must be on a converted pathway, compile, and follow the [[LOTMCraft Architecture]] invariants: tags registered, allies and the shadow world respected, central affliction appliers used.
- Prefer files the maintainer has reviewed or merged.
- Record the commit or branch you checked it on.
