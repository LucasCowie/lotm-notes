# LOTMCraft Overhaul — Build Plan

Status: **planning.** Nothing below is built yet.
Branch: `overhaul` (on origin), cut from `ability-rework` at `481aca6d` (3.0.0.a7, every pathway on the cast framework).
Design: [`ability-framework-v2.md`](ability-framework-v2.md), approved by the owner on 2026-10-15. This plan never restates the design. It says **what lands when, who does it, and how we know it is done**. Section refs (§4, §R7, E3, ...) point into that doc.
Worlds: new worlds only. Nothing is migrated (Decision 10).

## 0. How this rework is run

Same recipe as the ability rework:
- **One long-lived branch (`overhaul`).** Each phase is built in worktrees `.claude/worktrees/o<phase>-<topic>`, branched off `overhaul` and merged back when the phase is done.
- **One playtest jar per phase**, versioned `4.0.0.oN` (first jar `4.0.0.o1` after Phase D + 1), with a changelog entry in `.claude/playtest/CHANGELOG.md` and test items in `TESTPLAN.md`.
- **Playtest findings:** fix at once only what blocks playtesting or is a plain bug outside the systems being rebuilt. Everything else becomes an item under the phase that rebuilds that system (marked *playtest o1*).
- **Phase gate**, in order: merge → `runData` → `lotm-reviewer` → `lotm-debugger` (tests + client and dedicated-server start) → `knowledge-keeper` → jar → push.
- **Batch commits** by related work. Moves and renames go in their own commits (§R8).
- **Parallel worktrees** wherever the work allows it: Tracks C and D run alongside Phase 1, and Phase 3 pathway passes run side by side when their files don't overlap.
- **`ability-rework` is frozen**: hotfixes only, cherry-picked onto `overhaul`.
- **Other branches** (factions, dual+, new pathways) are frozen, or rebased onto `overhaul`, at each phase boundary (§A.5).
- **Every phase leaves the game playable.** A phase that can't be played isn't done.
- **Each phase adds its notes to the Phase 10 developer handbook** (`docs/dev-guide/`) as it lands.

Safety rules for every batch: §R8 (compile and start both sides, registry ids never change, event priorities and mixin targets stay exactly as they are, static state moves with its owner, never stage unrelated work).

## 1. Phase board

| # | Phase | Track | Depends on | Status |
|---|---|---|---|---|
| D | Dead-code deletions + typo fixes (§R4) | D | — | done, merged |
| 1 | Vocabulary core | M | D (soft) | done, merged |
| 2 | Gates + `Relations` + `C2SGuard` | M | 1 | done, merged (not playtested) |
| 3 | Trait store, then each pathway converted and moved | M | 2 | done (not playtested): shared part, all 14 pathway passes + 8 stubs, closing items |
| C | `ClientUtil` split, client files under `client/`, `DistExecutor` removed | C | — (alongside 1–3) | done, merged |
| 4 | Resolver + indexed rules | M | 3 | done (not playtested): wave 1 (core + Aspects v2) and wave 2 stages A and B merged, reviewed, fixed and pushed (2026-10-20, 218 GameTests ×3) |
| 5 | Interactables | M | 4 | done (not playtested): core, entity move and clash rows merged, reviewed, fixed and pushed (2026-10-21, 246 GameTests ×3) |
| 6 | Cast runtime; `NewEventLoop` deleted | M | 5 | stage A pushed; stage B (every layer converted, `NewEventLoop` deleted) merged locally with owner fixes (not reviewed, not pushed, not playtested); stage C (`AbilityTags`/`WorldTags`) left |
| 7 | Curves pass + balance | M | 6 | not started |
| 8 | Profile vs a7 + playtest | M | 7 | not started |
| 9 | Final sweep: shims, facade, guideline docs | M | 6 | not started |
| 10 | Developer handbook: what the overhaul added and how to build on it | M | 9 (written alongside 4–9) | not started |

Tracks: **M** = main (v2 phases), **C** = client, **D** = delete. C and D have no v2 dependency and run in parallel (§R7).

## 2. Phases

Each phase lists its work, then **Done when**: the checks that must pass before its jar is built.

### Phase D — Delete and tidy (before Phase 1)
- [x] The §R4 deletions, one commit per group, each confirmed by a full-tree search (imports, `::`, strings, json, mixin configs).
  - Kept: `item/Renderer/DollStructureRenderer` (`models/item/doll_structure.json` loads it by class name through the `lotm:class` loader).
  - Left for Phase 1 (it owns `capabilities/`): `AssassinPathwayDataCapability` and `FatigueDataCapability`, both dead.
- [x] Merge the two `AttributeAdder`s (into `attributes/AttributeAdder`).
- [x] Keep one copy of each duplicate Spear renderer/model. Only the models were duplicates: `entity/Model/<Spear>Model` is now generic and serves both renderers. The entity and item renderers draw different things (thrown entity vs held item), so both stay.
- [x] Fix typos: `FortuneAppropiation` → `FortuneAppropriation` (class only; the id `lotm:fortuneappropiation` and the `FORTUNEAPPROPIATION` holder stay). `MysteryPryer` is already the canonical spelling everywhere, so there was nothing to fix.
- [x] Add the `@Deprecated` facade convention (how a moved method stays callable from its old home). See below.

**Done when:** compile, client and server both start, no registry id changed.

#### The `@Deprecated` facade convention
When a method moves out of a god class (`BeyonderUtil`, `ModEvents`, `ClientUtil`, ...), its old home keeps a one-line delegate until the last caller has moved. For example, `BeyonderUtil.getSequence` once Phase 1 adds `Seq`:

```java
/** @deprecated Moved to {@link Seq#sequence(LivingEntity)}. */
@Deprecated(since = "4.0.0.o1", forRemoval = true)
public static int getSequence(LivingEntity living) {
    return Seq.sequence(living);
}
```

- **Body:** just the call to the new home, with the same signature and return. No logic stays behind, so the two copies can't drift apart.
- **Tag:** `@Deprecated(since = "<first jar without it>", forRemoval = true)`, plus a `@deprecated` Javadoc line naming the new home with `{@link}`.
- **Callers:** new code calls the new home. Old callers move when their file is touched anyway, or in a batch.
- **Removal:** once nothing outside the facade calls it, delete the delegate in the phase that empties it, or in Phase 9 at the latest.
- **Not for:** event handlers, mixin targets or registry holders. Those move whole in their own commit (§R8), never behind a delegate.
- **Existing example:** `SimpleEntityCapabilityStatusPacket.register(ResourceLocation, Function, SimpleChannel, int)`, an old entry point kept as a delegate to its two replacements.

### Phase 1 — Vocabulary core (no gameplay change)
- [x] `AspectSet` bitmask.
- [x] Trait registry; `Body` (saved) and `Derived` (transient).
- [x] Per-level `SnapshotTable`.
- [x] `Gate` enum.
- [x] `Curve` + `SequenceBands`, with digestion (`DIGEST_SHARE`, §14).
- [x] `beyonder/Pathways` (setters/wipe). Every direct writer of the Sequence inputs (e.g. `Purification`'s override) moves onto it, then the `Seq` view is added; the `BeyonderUtil` Sequence reads become delegates (§15).
- [x] `ActiveSet` + `TickWheel`.
- [x] Extension points E1 (ledger types), E2 (world stores, first user `ConcealedSpaceSavedData`), E3 (zone types), E6 (snapshot inputs; digestion is the first).
- [x] `data/` on NeoForge attachments; `BeyonderHolder` and `MoneyHolder` move first.
- [x] Native `network/` package (payload registration by domain, `StreamCodec` helpers, `client/packet` handlers). Every new payload uses it from now on.
- [x] Acting is keyed by `Seq` (§17.1, first half).

**Done when:** a7 behaviour unchanged in a short playtest; unit tests for `AspectSet`, `SequenceBands` and `Seq`; the E2 first user round-trips through save/load.

Deferred from Phase 1 (each to the phase that needs it): the E2 client request payload and the E1/E2 C2S side (need `C2SGuard`, Phase 2); trait grants, the grant API, typed grant data and trait sync (Phase 3); the zone runtime and shapes (Phase 4); curves wired into `value(...)` and per-`ValueKind` interpolation (Phase 7); mob digestion and acting gain through rules (Phases 3–4). The plain-mob Sequence guess from max health now runs once and sticks until a `Pathways` change (§15, owner 2026-10-15).

Attachment sync uses NeoForge's own `AttachmentType.Builder.sync` (owner 2026-10-15): `AttachmentSyncS2C` is deleted and `data/SyncedAttachments` keeps only the whole-value handler and the ledger send. Ledgers keep their own payload for per-ledger views. `neo_version_range` is now `[21.1.252,)`.

Player max-health cap (owner 2026-10-15): a common config `Player Max Health Cap` (default 1000000) caps a player's Beyonder health pool plus every bonus, through `beyonder/PlayerHealthCap` and a `getMaxHealth` injection; the server sends its cap on join (`network/beyonder/HealthCapS2C`) so the health bar matches. Vanilla already clamps current health when max health drops, so unequipping needs no resync.

### Phase 2 — Gates
- [x] `Gates.check` + registered checks.
- [x] The old checks (`hasStun`, `hasAbilitySeal`, `Binding.sealsAbilities`, ...) registered as **temporary** gate checks; the old helpers become wrappers; the 169 call sites move to `Gates`.
- [x] `SimpleAbilityItem` checks → wrappers; extract `ability/Cooldowns`; delete `canUseAbility`'s held-off list.
- [x] `C2SGuard` (E14) on top of `Gates`; the cast, wheel and loadout packets move to native payloads behind it.
- [x] `Relations` with relation providers (E4); every special case in `areAllies` moves to its owner (Marauder memory theft, Profane Twists, Fallen Persona, PlayerMob copies, LOTMob owner, Alteration, factions, contracts). Callers keep calling `areAllies`.
- [x] `Relations.owner(e)` for summons.
  - Status: Relations half done on branch `claude/overhaul-p2-relations-3a7832` (not merged). `ability/relation/Relations`; providers registered from `LOTMReactions.bootstrap`; `RelationsTest` compares the old chain. Verdicts unchanged except one owner-approved change: copies and summons now count their owner as an ally both ways round (the old chain only asked owner -> copy/summon).
- [x] Rituals: `Gate.ADVANCE` asks the ritual state.
- [x] Faction protection hooks as claim-scoped gate checks (adapt, §17.2). The faction *hurt* reduction is a damage modifier, not a gate: it moves with the Resolver in Phase 4.
- [x] *Playtest o1:* a `USE_ITEM` gate: hold states (Stun, Awe, Paralysis, Sealed) block drawing a bow or crossbow and readying a trident, for players and mobs (skeletons). Today nothing stops it.
- [x] Block changes by abilities go through one gate (config, claims, spawn protection, faction territory) (owner 2026-10-15). The shared temporary blocks (`TemporaryBlockData`: Ice Wall, Ice Manipulation, Poltergeist; temporary water) place through it too and clear their own blocks without asking; Misfortune tornadoes lift blocks only where the gate allows (outside claims).
- [x] Phase 2 review fixes (owner 2026-10-15): a cast refuses plain holds first, then checks ownership and cost, and rolls what spends something (misfortune, falter, Deceit, smother) only on a cast that could go off; non-cast actions ask `Gate.ACT` (holds and seals only, nothing spent, old messages); `BE_TARGETED` reads the target's traits; the ally-list and faction relation providers are asked one way; Monster Domain crop ageing skips the destruction config (`GROWTH`).

**Done when:** no pathway class is imported by `BeyonderUtil`'s gate/ally code or by `AbilityCaster`; a forged cast packet is rejected; ally / shadow-world / faction checks unchanged in playtest.

### Phase 3 — Trait store, then the pathways one by one
First, the shared part:
- [x] Granted traits, our own store (off MobEffect), the HUD row.
- [x] The ~20 behaviour traits. `HELD` and `SEALED` first (9 of 14 pathways duplicate them, §12 Patterns).
- [x] `States.apply` stays a wrapper over `Traits.grant` until this phase ends (it shares `Traits.receiver`, the entry step; the MobEffect states are stored as before until their pathway pass).
- [x] E9 (carried traits), E10 (form traits).
- [x] E12 (layer ids: the shadow world moves here).
  - [x] E12 layer ids: `ability/layer/Layers`, a saved `lotm:layer` attachment on any entity (absent = its owner's layer, one hop); projectiles, dropped items and LOTM entities are stamped with their maker's layer when they join a level; checked once in `Layers.separated` (the tracking mixin, the shared lookups, `LOTMDamage`'s hit gate, the attack event, item pickup) and in the block gate. `ShadowWorld.separated`/`isInside` are one-line wrappers. Both shadow-world tick layers deleted: the crossing cooldown is a game-time attachment, the weight runs on the `TickWheel`. Zones and the interactable index read `Layers.of` when they are built (Phases 4–5).
- [x] Afflictions cluster and `ModEvents` effect handlers deleted; Sin-Bearing still redirects through `Traits.grant`.
- [x] Concealment (`CONCEALED` + concealed-space zones), possession, morph's `TRANSFORMED` grant (§17).
- [x] Sanity storage (§17).
  - [x] Sanity storage: `data/SanityData` (id `lotm:sanity_data` kept) holds the value, maximum and the three timer tags; `SanityLayer` deleted, players and player mobs tick sanity and passive acting on their level's wheel (`ability/schedule/EntityTasks`). Values and behaviour unchanged.

Then **one pass per pathway**, each a worktree and a reviewable batch: re-express its states as traits (each maps to a behaviour family plus flavour), apply its §12 rows that belong to traits/gates, and move it into `pathway/<p>/` and `client/pathway/<p>/` in the same pass (§R7).

All 14 pathway passes and the 8 stubs are done and merged (2026-10-19); the closing items below stay open.

| Pathway | Extra work in its pass | Status |
|---|---|---|
| Prisoner | Curses into a registry; `THOUGHTS_BOUND`/`CHARACTERISTIC_SEALED` declare `blocks(CAST)` | done, merged (not playtested) |
| Warrior | Hold/seal duplicates; `TeleportLocks` → `Gate.TELEPORT` | done, merged (not playtested) |
| Sleepless | `SLEEPING` trait; Night Domain as a zone and a CAST gate check | done, merged (not playtested) |
| Marauder | Deceit as gate checks; shared "stolen ability" check with Tinder | done, merged (not playtested) |
| Lawyer | Charm as a relational `BE_TARGETED` check; `ARROGANT` as `SEALED` with a Sequence filter | done, merged (not playtested) |
| Monster | Luck into the `lotm:fate` ledger; one calamity table | done, merged (not playtested) |
| Sailor | Add the missing Sailor traits and rules | done, merged (not playtested) |
| Spectator | `prophesied_*` → one event-keyed trait | done, merged (not playtested) |
| Apprentice | Spatial Maze → `HELD` + sync on change | done, merged (not playtested) |
| CorpseCollector | Seal/marker states → `SEALED`/`MARKED`; ally mark as a trait | done, merged (not playtested) |
| SecretsSupplicant | Layers onto the `ActiveSet` | done, merged (not playtested) |
| Bard | `SPACE_LOCKED` → `Gate.TELEPORT` | done, merged (not playtested) |
| Assassin | `AssassinTickLayer` deleted; `CONCEALED` for Shadow Concealment | done, merged (not playtested) |
| Criminal | Stacking slow/poison → `STACK(n)` | done, merged (not playtested) |
| 8 stub pathways | Moved as they are, no content work (§R10) | done, merged (moved as they are) |

Code name → canon pathway name (§R10). The code name is the Sequence 9 name; the package is `pathway/<package>/`.

| Code name | Package | Canon pathway | Status |
|---|---|---|---|
| Apprentice | `apprentice` | Door | playable |
| Assassin | `assassin` | Demoness | playable |
| Bard | `bard` | Sun | playable |
| CorpseCollector | `corpsecollector` | Death | playable |
| Criminal | `criminal` | Abyss | playable |
| Lawyer | `lawyer` | Black Emperor | playable |
| Marauder | `marauder` | Error | playable |
| Monster | `monster` | Wheel of Fortune | playable |
| Prisoner | `prisoner` | Chained | playable |
| Sailor | `sailor` | Tyrant | playable |
| SecretsSupplicant | `secretssupplicant` | Hanged Man | playable |
| Sleepless | `sleepless` | Darkness | playable |
| Spectator | `spectator` | Visionary | playable |
| Warrior | `warrior` | Twilight Giant | playable |
| Apothecary | `apothecary` | Moon | stub |
| Arbiter | `arbiter` | Justiciar | stub |
| Hunter | `hunter` | Red Priest | stub |
| MysteryPryer | `mysterypryer` | Hermit | stub |
| Planter | `planter` | Mother | stub |
| Reader | `reader` | White Tower | stub |
| Savant | `savant` | Paragon | stub |
| Seer | `seer` | Fool | stub |

The order above puts the highest-value gate cleanups first (owner-approved, Q2).

- [x] Characteristics ledger + `Gate.ACCOMMODATE` (§13).
  - `beyonder/Characteristics`: the `lotm:characteristics` E1 ledger (owner-synced, copied across respawn, cleared only by a pathway wipe; a death without the Sequence penalty keeps it unless `Should Drop Characteristic` drops it as items, owner 2026-10-15) replaces the three `accommodated*` tags; the accommodation rules are four checks on `Gate.ACCOMMODATE`; apotheosis readiness reads the ledger; `Characteristics.expel` drops entries as items, and a dying mob pays out its ledger. Lower-Sequence extras (digestion, `UNDIGESTED`, power rules) come with the rules in Phase 4.
  - Status: the three items above built on branch `claude/overhaul-p3-data-e8c3f2` (not merged).
- [x] Temporary gate checks from Phase 2 deleted. The affliction checks (stun, ability seal, awe, paralysis, the SEALED teleport lock) are gone; the rest are pathway rows and go in each pathway's pass.
  - Close-out (`claude/phase3-closeout-aef3d1`): `TemporaryGateChecks` is deleted. Its last rows are registered by their owners with the same ids, priorities, verdicts and messages: `spawn_protection`, `in_spawn_protection`, `copy_creator_in_spawn`, `spawn_shield` in `ability/gate/SpawnChecks`; `cogitating` in `SanityUtil`; `tinder` in `TinderUtil`; `sealed_abilities` (the Sealing capability's ALL/LIST/SEQUENCE seals) in `SealedUtils`; the `teleport_lock` cast row in `TeleportLocks`; `unable_to_use`, `lock/chained`, `lock/anchored` in `PrisonerRules`; `lock/confined` in `MonsterRules`. `TeleportLocks` keeps only the shared lock helpers: its `Lock` enum is gone, and its item constants are item tags (`teleport_lock_exempt/not_a_way_out` gains Fate Reincarnation and Envision Kingdom; new `teleport_lock_exempt/placement` holds Cycle of Fate). The Degenerate target swap is a hook on `AbilityCaster`. No core gate or trait file imports a pathway class.
- [x] `States.apply` wrapper retired: `ability/state` (`States`, `LOTMState`, `LOTMStates`, `StateInstance`, `StateSources`) and the `state_sources` attachment are deleted. The last four MobEffect states (`soaked`, `frozen`, `burning`, `marked`) are the behaviour traits of the same ids; state combos fire from `Traits.grant`, rules grant traits (`RuleBuilder.grant`). runData unchanged.
- [x] GameTests keep every entity they spawn inside the 3×3 `gametest_empty` footprint (rel x,z 0..2) and clear the traits they grant.
  - Prisoner's rows are gone (`binding_sealed`, `transfigured`, `deviant`, `binding_cut_off`, `suppressed_deviant`, PASSIVES `characteristic_sealed`). Its teleport locks (TeleportLocks `CHAINED`, `ANCHORED`) stay until the Warrior pass moves TeleportLocks onto `Gate.TELEPORT`.
  - Bard's rows are gone (CAST and PASSIVES `bard_trials`, TeleportLocks `SPACE_LOCKED`): `BardRules` registers them, Space Locked as a filtered `TELEPORT_LOCKED` trait read by `lock/space_locked`.
- [x] *Playtest o1:* the held traits replace the client movement lock (`ClientShouldntMovePacketS2C`/`ClientShouldntMoveData`) with trait sync: jump and air steering are blocked while held, and the respawn lock-clear (`KeyClientEvents.onRespawn`) is deleted.
- [x] *Playtest o1:* placeholder art for the trait HUD row (real art is still wanted, as art work, same file names): 18 of the 19 `textures/mob_effect/*.png` are blank 16×16 placeholders (only `werewolf_kin` has art). Owner 2026-10-15: simple 16×16 placeholder pixel icons for every trait the row shows, in `textures/trait/` (stunned, sealed, awe, paralysis, frenzy, bleeding, battle hypnotism, no regeneration), generated by `java tools/trait/TraitIcons.java src/main/resources/assets/lotm/textures/trait`; real art still wanted, same file names.
- *Playtest note (owner 2026-10-15), behaviour changes kept on purpose:* No Regeneration now blocks all healing (potions and golden apples too, through `Gate.HEAL`), and creative or spawn-protected players are not held by `forceStopMoving` holds (they go through `Traits.grant`'s refusal). A pathway wipe ends every form, control and self-imposed hold.
- [x] *Playtest o1:* Storm Seal (Sailor pass): a player killed inside the seal was soft-locked on respawn. Cause: the death handler set a Storm-Sealed entity's health to 5 without cancelling the death, and vanilla refuses a respawn while health is above 0. Removed; Storm Seal is a STUNNED trait whose release runs on death. GameTest `stormSealLetsGoOnDeath` (Sailor pass, `claude/sailor-pass`).

**Done when:** no named state list in any gate; every pathway lives under `pathway/<p>/`; each pathway's pass playtested before the next merges.

### Track C — Client (alongside Phases 1–3)
- [x] Split `ClientUtil` (§R3.3).
- [x] Move the 132 renderers/models and other client-importing files under `client/`.
- [x] Clear static client state on logout.
- [x] `DistExecutor` replaced by client holder classes and deleted.

**Done when:** dedicated server starts with no client class loaded; `DistExecutor` has no users.

### Phase 4 — Resolver + indexed rules

Two waves. Wave 1 builds the damage and rule core; wave 2 re-homes everything still outside it. The precise wave 2 list,
file by file, is [`phase4-wave2.md`](phase4-wave2.md).

**Wave 1 (done: merged, reviewed, fixed and pushed; not playtested):**
- [x] Strike API: `Strike.of(snap, hit)` `.at(target)` / `.in(Shape)` / `.over(target, periodicTrait, ticks, power)`, zone strikes with `.level(...).layer(...)`; `Shape` box/sphere/cylinder/ring/cone/line. One `Resolver` path; `LOTMDamage.deal/area/mirror` are thin wrappers (allies, shadow world, spawn shield, the unloaded-caster ally fallback, interactables hit by area strikes, hit rate, `trueDamage`, `bypassArmor`, `purifyMaxHealth`, `nonLethal`, `hitsCaster` unchanged). Strike nesting stops at depth 4.
- [x] Resolver adapter `event/ResolverEvents` on the native events: INTERCEPT on `LivingIncomingDamageEvent` (LOW), the non-lethal cap on `LivingDamageEvent.Pre` (LOWEST), HitResolved on `.Post`, Killed on `LivingDeathEvent`. While the emulated `LivingHurtEvent` exists, REACT and the amount stages run on it at LOW, exactly where `HitPipeline` ran (after every legacy hurt handler): each stage runs once per hurt, so nothing is applied twice (the Resolver's class comment has the full ordering).
- [x] Indexed rule book `Rules.modify / react / block / cast / acting / clash / grade / gate`: per stage a `RuleIndex` bucketed by key aspect, merged back into registration order, `.when` lambdas after the masks and traits match, an O(1) `inert` exit, a pooled `HitContext` per nesting depth (no allocation on the hit path but the damage source and the returned `Delivery`). Trait shapes: `target/targetScoped`, `caster/casterScoped` (the hook for aspect-scoped empowerment: Aspects v2's separate `ASPECT_EMPOWERED` family, wired in wave 2), `consume`, `clearAll(aspect)`, `block(...).targetImmune()` (IMMUNE by aspect), grant rules for two traits meeting (`react(onGrant(a)).onTrait(b)`), aspect-filtered gate checks.
- [x] Every existing rule ported with identical results (elements, mental parity, purification ×3, soaked lightning, Bard Notarized, Corpse Collector undead spirit and split soul, Symbolized, Prisoner strengthening, Darkness Weakened, Depravity shadow, Trick: Electric Shock, dev steam), plus Prisoner Performance and the Sleepless cast factor as cast rules (`Snapshot` imports no pathway now). `Reactions`, `RuleBuilder`, `ComboBuilder`, `HitPipeline` deleted.
- [x] Song Ward wards off every harmful `MENTAL` trait (`immune_by_aspect`, owner 2026-10-19).
- [x] EMPOWERED/WARDED double counting: no family-wide rule is registered; every member keeps its own effect (PROXY, GUARDED, MERCURY_ARMOR, the oaths, Wrath; Notarized stays MARKED + its rule). A family rule comes only together with removing a member's own effect (wave 2, §7 of the wave 2 list).
- [x] E5 `FrameworkEvents`: HitResolved, HitDodged (Monster dodges, Light Evasion), CastAttempted, GateDenied, TraitGranted/TraitEnded, Advanced, ProjectileClashed, Killed; Fall, BlockMined, MobAggro, Explosion subscribe lazily. E7 `GradeRule` (Clarity, Certainty).
- [x] Zone runtime (`ability/zone`): `Zones.place/at/overlapping/get`, a per-level saved `ZoneManager` with a chunk index, zone ticks on the TickWheel, pausing, owner-bound zones ending 1200 ticks after their owner goes offline, layer ids, type-imposed gates; Night Domain runs as a `lotm:night_domain` zone (its entity is visual only).
- [x] Damage comparison GameTest (`DamageComparisonGameTests`, 19 rows: elements, soaked lightning, mental by mob and player, purify on undead and not, true damage and armor bypass on diamond armor, area falloff, bleeding over time, non-lethal, vanilla): identical to `origin/overhaul`.
- [x] Aspects v2 ([aspects-v2.md](aspects-v2.md), approved 2026-10-19): `AspectSet` is 128 bits; 84 aspects (40 new, INERT deleted, CLONE kept); traits SILENCED, DEAFENED, BLINDED, EVIL, HOLY, NIGHT/DAY and `ASPECT_EMPOWERED` (`ability/trait/AspectTraits`, read through `util.aspect.Trait`); every converted pathway, the Sealed Artifacts and the shared traits tagged. VOICE, GAZE and AURA hits take no knockback, like FIELD. Built on `claude/aspects-v2`; not merged.

**Wave 2** (details in [`phase4-wave2.md`](phase4-wave2.md)):
- [ ] The 168 raw `hurt` calls in 80 production files (§1), the 3 damaging vanilla explosions and 8 damaging lightning bolts made visual + a strike; `applyMentalDamage` (18 callers) and `applyPurificationDamage` (20) onto strikes, then `MentalDamageSource`, `getDamage` and `applyDamageModifiers` deleted (§6).
- [ ] Every emulated `LivingHurtEvent` handler (71 methods, 6 subscribers; `ModEvents.hurtEvent` branch by branch) re-homed to its listed destination (§2); then the amount stages move into `Resolver.incoming`, Strike sources are marked resolved, and the event and both mixins are deleted. Repeating hits skip i-frames (§5.1) once `CoreTraits.throughFrames` goes.
- [ ] The pathway area entities and areas to zones (§3): Unshadowed Domain, Sunlight Trail, Storm Seal, Dark Cloud, Area Purification sphere, Sacrifice Barrier, Darkness Domain's wave; AreaRing and ExpandingSphere become position FX; `MISFORTUNE_STORM`, No Escape (bound to the Consul), Aura of Chaos/Decay/Glory/Twilight, Cursing Aura, Area Purification, Acidic Rain, the storms and rains. Globe of Twilight and Tornado stay entities (Geo models).
- [ ] Adapters (§4): Sealed Artifacts onto the cast framework with an artifact snapshot (E11); mental strength contributors as a `Derived` stat; acting gain through E5 + `Rules.acting()`; divination backlash as a strike and anti-divination bubbles as a zone type; faction territory reduction as a rule or zone type; contract punishments as strikes with a notary snapshot.
- [ ] Split `ModEvents` (116 subscribers) and `ServerEvents` (24) into `event/` (§5, with the 12 duplicate subscriptions merged in order); re-check the damage mixins.
- [ ] The aspect interaction rules (§7): the Aspects v2 rows, form counters as normal rules (VOICE vs Silenced, GAZE vs Blinded, THREAD vs blades), DARKNESS_WEAKENED as a modify rule once `getDamage` is gone, the unkeyed cast rules (owner).
- [ ] Monster leftovers: calamity strikes and misfortune events through the Resolver. CorpseCollector leftovers: the permanent-death `hurt(generic, MAX)` and the `kill()`s through the Resolver; `substitutionAllowed` reading `NO_ESCAPE` by name.
- [ ] Accommodating any Sequence (owner 2026-10-19), as new `Gate.ACCOMMODATE` checks in `Characteristics` (replacing the Sequence 1/0-only `characteristics:pathway`): a Beyonder may take in a characteristic of its own pathway at or below its Sequence (each extra one adds corruption/madness and a little power; numbers in Phase 7), or of the next Sequence up, which advances it, with a ritual required from Sequence 5 up (raw advancement without it almost always fails). No jumping: nothing above the next Sequence. A non-Beyonder may take in only a Sequence 9, which makes it that Sequence 9. Switching: the next-Sequence characteristic of a neighbouring pathway also advances, from a dev-editable neighbour list (data, canon by default: the Above-the-Sequence groups); old abilities are kept beside the new ones (fusing them is the dual+ Beyonders work). The Seq 1 apotheosis and Uniqueness rules stay. Corruption via `BeyonderUtil.addCorruption`/sanity loss; update the Phase 3 GameTest that asserts non-Beyonders can't accommodate.
- [ ] The rules that read the Aspects v2 traits: HOLY/EVIL (granted since the wave 1 review: innate HOLY to Sun and Twilight Giants from Sequence 6, EVIL at half the corruption limit), SILENCED, DEAFENED, BLINDED, NIGHT/DAY and ASPECT_EMPOWERED (nothing grants the last four yet).
- [ ] Aspect interaction rules (spec §5/§5b) on the indexed rule builder, the form counters (VOICE vs SILENCED/DEAFENED, GAZE vs BLINDED, THREAD vs blades and fire, TRAP vs REVELATION/CLEANSING) included as ordinary rules.
- [ ] The Resolver reads `AspectTraits.empowered(entity, aspect)` for EMPOWERED(aspect). An EMPOWERED member's own aspects say what it is made of, not what it boosts.
- [x] Nature resistance averages only the natures the target resists (1.0 when it resists none), so a theme nature nobody resists never dilutes an existing resistance (owner 2026-10-19; damage comparison row 12).
- [ ] Stage B: the remaining incoming interceptors in `attackEvent` become rules. Assessed in the stage B cleanup: none moves without a behaviour change, so none was moved. The INTERCEPT stage runs at LOW, after everything left in `attackEvent` and after `silverKnightBlessingIncoming` (NORMAL), so a cancel moved into a rule lets the helpers before it run on hits it cancels: Cogitation breaking, Sin-Bearing and Shadow Substitute redirects, the substitution abilities (Door Mirage, Escape Trick, Blink Afterimage read `isCanceled`), the Monster dodge (`hitDodged` FX keys on `wasCanceled`), Fate's ignore-damage stacks, the Silver Knight blessing's hurt-by memory. The checks above the `ignoreAttackEvent` return also run for /kill and death authority, which the Resolver skips. `ShadowWorld.attackEvent` (a two-line layer check) and `GrazedUtils.releasedSoulAttackEvent` are pure cancels but sit above those helpers, so they have the same problem. The way through: turn those side-effect helpers into REACT/INTERCEPT rules first (or run the INTERCEPT stage ahead of them), then move the cancels in their current order.
- [ ] Stage B: drop the temporary `event/AbilityReactionEvents` holder, and clean up the stale "ModEvents" comments.
- [ ] Stage B: Acidic Rain becomes a timed bound zone. Each zone conversion picks bound vs placed by whether it reads the caster's position every tick (check Lightning Storm, Rain Eyes and the storms); the anti-divination bubble becomes a bound zone (owner).
- [x] Stage B (2026-10-19, local, not pushed): shared, group 1 and group 2 merged; ownerless things strike (`Snapshot.ownerless(Entity, SimpleAbilityItem)`, `Snapshot.ofOwnerOr`: uncast lightning balls, geysers, suns, shadow spikes, silver light, Prisoner TNT, holy water); `getDamage`, `applyDamageModifiers`, `applyMentalDamage`, `applyPurificationDamage` and `MentalDamageSource` deleted, with the `abilityMultiplier` methods only they called; DARKNESS_WEAKENED and the Depravity shadow weaken ability damage no cast rule reached as hit rules (a cast is weakened by its cast rule only); the Sun King of Angels' light bonus is a cast rule; `SunlightTrailEntity` and the dead `unshadowedDomain*` tags deleted; Psyche Storm declares its glyph damage; Holy Contract suns strike as the notary at the contract's Sequence (purify max(4, 12 − Sequence)% of max health, a sixth floor, the notary's allies spared); Aura of Chaos pulses as it is switched on.
- [ ] Stage B FX: the zones have no `.fx` yet (group 1's storms and auras apart from Decay and Cursing, the Sacrifice walls, a `darkness_shell` for the Darkness Domain wave, which still spawns `ExpandingSphereEntity`); `AreaRingEntity`/`ExpandingSphereEntity` become position FX (spawned from GrazingAuthorityAllConsuming, EnableOrDisableProtection, DarknessDomain, DegenerateAndDeprave).
- [ ] Stage B follow-ups (later): a shared aura-zone lifecycle helper (`WarriorAuraZones` and `PrisonerAuraZones` duplicate it); source registrations (silver light, blessings, TNT, the Lawyer cat) moved to snapshot sources; the old Storm Seal entity, renderer and registry deleted once old worlds don't matter; the Silver Knight blessing aura still scans; `DollUtils.kill()` and `BeyonderResetPotion` still kill outside the Resolver; the attackEvent interceptors above.
- [ ] Test risk: `Pathways.setPathwayAndSequence` is a no-op for plain mobs (a zombie's Sequence reads from its health), so a GameTest that needs a Sequence uses a player mob or a fake player.
- [ ] Stage B changelog note, when they land: "purification and mental hits that move onto Strikes in stage B gain the aspect bonuses (e.g. holy vs evil, daylight)".

**Done when:** no raw `hurt` outside the Resolver; emulated `LivingHurtEvent` deleted; damage breakdowns match a7 within balance tolerance.

### Phase 5 — Interactables
- [ ] The interactable component, clash rules (default: weaker is destroyed), `InteractableIndex` (§7).
- [ ] Convert the 4 non-base projectile classes and the 5 direct implementers.
- [ ] The §12 projectile rows (Sailor Rain Eyes, Lightning Ball, Monster deflect, Bribe projectile).
- [ ] *Playtest o1:* Projectile Control's targeting is "a little weird" (details still needed from the tester).
- [ ] `entity/` keeps only shared bases; the remaining flat entities go to their pathway.
- [ ] `InteractableState` FIELD/BARRIER (from stage B): the Glory/Twilight projectile clash and the Sacrifice Barrier.
- [ ] Known, not on the index yet (Phase 5 merge): `MonsterReboot.saveArea`/restore and `GrazingAuthorityAllConsuming`'s feast scan every entity in their area (living things, items, LOTM entities), not only interactables, so the interactable index cannot answer them; and the Lightning Ball's vanilla-bolt scan (100 blocks) looks for `LightningBolt`s, which are not projectiles and are never indexed. Each needs an entity lookup of its own or a narrower reach.

**Done when:** no radius-100 projectile scans remain; clash test matrix passes.

### Phase 6 — Cast runtime
- [x] Mutable typed casts; `NewEventLoop` layers → traits, casts and toggles; `NewEventLoop` deleted (EFunctions, 124 layers, 14 passive-event classes). Stage B (2026-10-21): shared, group 1 and group 2 merged, the loop deleted (see `docs/dev-guide/layers-to-framework.md` §7).
- [x] The three raw `hurt` calls left in the corruption layers (`SailorCorruptionLayer.java:86`, `SecretsSupplicantCorruptionLayer.java:103`, `WarriorCorruptionLayer.java:48`, older than the overhaul) become strikes as those layers become traits. `TraitGrant.java:175`'s `holder.hurt` is a trait's own damage and stays for now (Phase 4 closing review).
- [x] One `beyonder/Corruption` system replaces the 22 corruption layers.
- [x] Sequence advancement as one timed trait + E8; Age; spirituality regen on the wheel; Spirit World traversal (stage A: `beyonder/Advancement`, the wheel).
- [x] E13 mob casters; mob cooldowns in cast data (stage A: `MobCasting`, `MobCooldowns`; owner fixes: cooldowns run their declared length for every mob, the AI weighs the declared cost, run-out cooldowns are pruned).
- [ ] `AbilityTags` deleted; `WorldTags` → typed attachments (§R5).
- [x] Emulated `LivingTickEvent` and `capabilities/compat` deleted (stage A).

- [x] Stage B: the remaining layers, from the 100-row list in [`docs/dev-guide/layers-to-framework.md`](../dev-guide/layers-to-framework.md) (and the notes folder's `phase6-layer-list.md`). Before it splits, build the shared tick hook the layers keep reinventing (water breathing, food lock, removal on a pathway change).
- [x] Stage B: the Key of Stars seal is never cleared (latent, found in stage A): fixed in the stage B prep (a game-time deadline the death gaze compares).
- [ ] 18 abilities still keep their cast state in the deprecated `CastInstance.data()` tag; move each to typed cast state (left after stage B).
- [x] Stage B owner fixes: trait time pauses under tick holds (`Traits.whileHeld`, with `Trait.countsWhileHeld` for the freeze, the transfiguration and sleep); Reboot Self (and Cycle of Fate) rewind the cleansable traits; Fate Reincarnation's climb survives death; cleanse resets the Underworld's decay again; an NPC Secrets Supplicant makes its kill offering.
- [ ] o6 playtest checks (Phase 6 stage B review): (1) Fate Reincarnation with two players: after a respawn mid-climb the climber is still off the other player's tab list (the trait's new onJoin re-runs the hide; only a second client shows it). (2) A player frozen in time while a MOVE-locking or maze trait runs: when the freeze ends the lock lasts its full remaining time on the client too, with no rubber-banding (the view is sent again once the hold ends).
- [ ] Leftovers from stage B: fold the local bound-summon traits (`UNDERWORLD_HELPER`, `SHADOW_LIFESPAN`, `MUTATION_MONSTER`, group 1's zombie and Vengeful Spirit) into one shared bound-summon trait; `SailorPassive.rainEyes` may duplicate `RainEyes.ZONE`; core `LuckHandler`'s Sequence 0 ally loop runs every tick; `SpiritWorldTick` imports two pathway classes; the early `sleepHoldsSealsAndEndsOnTime` flake is unexplained; a held entity's trait HUD (TraitView) is not re-sent as its grants are pushed back.
- [ ] Stage C: the dead corruption entries left in the tag lists (`AbilityTags`, `removeTags`) once old saves no longer carry them.
- Monster corruption keeps its chat message to those nearby (owner, Phase 6 stage A): a deliberate exception to the no-messages rule.

**Done when:** `AbilityTags` and `NewEventLoop` gone; no new `getPersistentData()` keys; both shims have no users.

### Phase 7 — Curves pass
- [ ] Per-ability arithmetic → curve presets and endpoints.
- [ ] Balance from `SequenceBands`, folding in the open owner questions (§4 below).
- [x] Night Domain aspect tags (owner 2026-10-16; reviewed in Aspects v2, 2026-10-19: only Exile changed, its Calamity Peaks bolt hit dropping LIGHTNING; Hurricane, Raging Blows, Misfortune Manipulation, Silver Rapier and the Sun light abilities really are lightning or light; Aura of Glory and the Twilight time/decay abilities are not light. Raging Blows is smothered at Sequence 8 too, before its lightning exists): the smother now keys on LIGHT/LIGHTNING tags. Review the abilities newly smothered (Misfortune Manipulation, Hurricane, Exile, Raging Blows, Silver Rapier, the Sun abilities) and no longer smothered (Aura of Glory, the five Twilight abilities), and fix the tags where they're wrong.
- [ ] Mobs taking in characteristics (the accommodation ledger works for any entity, but only the player item route is wired): a later feature, for when mob AI exists (owner 2026-10-19).
- [ ] *Playtest o1:* Trick Freezing's paralysis is `70 − 8 × Sequence` ticks (6 at Sequence 8, 2 for the area part); it needs a sensible floor.
- [ ] With the Spirit World work: its old hurt handler stays off (owner 2026-10-19), so NoMelt golem fire immunity and the non-Beyonder Spirit World damage buff, which were never live, need a home if they are wanted.
- [ ] The Sailor chat storm's 300×300 area (from stage B).
- [ ] Balance the aspect bonuses on converted legacy mental and purification hits (owner 2026-10-19: one rule set everywhere; they gain the Aspect rules like every other hit).

### Phase 8 — Profile + playtest
- [ ] Scripted 20-player fight vs a7: TPS, MSPT, GC.
- [ ] Full cross-pathway playtest.
- [ ] The unkeyed rules (`Rules.modifyAny` and the other keyless stages) removed the early exit for hits with no aspect, so every hit now runs the rule checks: profile them in a busy fight.
- [ ] `Snapshot.caster()` scans every level per call and is called once per target in area hits (`Resolver.gate`): profile it in a large area strike, and cache the caster per delivery if it shows.
- [ ] The Sacrifice Barrier sweep looks up its zone box (`getEntitiesInArea`) instead of every loaded entity (Phase 4 closing review): profile a wide barrier, since a box that size covers many entity sections.
- [ ] Large bound auras reindex as their owner moves (stage B zones): profile a big aura on a moving caster, and Aura of Glory's period of 1.
- [ ] Rain over many mobs: every mob in the rain carries an endless `SOAKED` grant (a `BODY` attachment, `ActiveSet` ticking, a dirty trait view on each change). Measure a rainstorm over a few hundred mobs against a7.

**Done when:** the overhaul is no slower than a7 on every metric, and the playtest list is clear.

### Phase 9 — Final sweep
- [ ] Remaining packets off `networking/compat`; shim deleted.
- [ ] Remaining `BeyonderUtil` clusters moved; facade deleted.
- [ ] Core packages import no pathway class. Left at Phase 3 close: `ability/Cooldowns` (Apprentice, Monster, SecretsSupplicant), `ability/Snapshot` (Prisoner, Sleepless), `ability/rules/LOTMReactions` (every `<P>Rules.bootstrap`, `SecretsSupplicantClass`), `util/aspect/Trait` (Apprentice, Prisoner, Sailor, SecretsSupplicant), `data/Attachments` (`Instigation.Pool`), `data/BeyonderHolder` (`CursePresets`, `TwilightFreeze`), `capabilities/sealed_data/SealedUtils` (`SpatialMaze`, Apprentice and Prisoner Sequence classes). Shared code outside the core (events, network, entity, util) still imports pathway classes in about 250 files.
- [ ] Known (Phase 5 closing review): an `LOTMProjectile` or `LOTMEntity` does not keep its worn-down durability, nor a deflected projectile its `carried` blow, across an unload or a dimension change (it comes back at full, as its own); zones do keep theirs. Persist both with the entity.
- [ ] Known (Phase 5 closing review): a vanilla projectile moving more than 4 blocks a tick can slip past the index's lazy lookup (it is found near where it is, not along the whole path it swept). Widen the lookup by its motion if it shows in play.
- [ ] Known (Phase 6 stage A review, left by the owner): `Corruption.joined` can start a second task for an entity whose corruption was set before it joined its level. Fix with a generation token on the task.
- [ ] Known (Phase 6 stage A review, left by the owner): the `MobCooldowns` codec fails the whole decode when a saved item id no longer resolves (a removed ability). Skip unresolved keys instead.
- Saves from before Phase 6 are not carried over (owner: a deliberate break, fresh worlds only): old cast `data`, the `advancingSystem*` tags, and a `lotmAge` with no AGING trait are not read.
- [ ] `entity/common` entities that still import pathway classes after the Phase 5 move: `BeamEntity`, `BlackEntity`, `LightningEntity`, `MeteorEntity`, `TornadoEntity`, `WaterColumnEntity`. Each moves the pathway part out (a hook or a rule) or moves to its pathway.
- [ ] Rewrite `CLAUDE.md`, `CodingGuidelines.txt` and `java-conventions.md` for the new layout. Several current guideline lines (`getAbilityTags`/`getWorldTags`, `WITHER_ABILITY_TAGS_EXEMPT`, `removeTags`, `getDamage`) stop being true as their systems go, so each phase updates the lines it obsoletes rather than waiting for this step.

### Phase 10 — Developer handbook (owner 2026-10-19)
Once every phase is done, each dev takes over their own pathway and changes its balance, aspects and abilities, so the overhaul ends with a handbook they can work from without reading the design docs. It lives in `docs/dev-guide/`, with one page per topic and a `README.md` index, and is mirrored to the vault. Each phase adds notes to it as it lands, so this phase only finishes and checks it.
- [ ] **What changed:** a short tour of what the overhaul added and what it replaced, from the old system to the new. Covers casts, Strike/Resolver, rules, traits, aspects, gates, zones, Relations, characteristics, curves, the pathway folder layout, and ClientFX.
- [ ] **Your pathway's folder:** what lives in `pathway/<p>/` and `client/pathway/<p>/` (`<P>Items`, `<P>Entities`, `<P>Traits`, `<P>Rules`) and what each file is for.
- [ ] **How-to recipes**, each with a worked example from a real pathway:
  - add an ability: cast, toggle and active cast;
  - add a hit or an area, damage over time or a zone;
  - tag an ability or hit with aspects;
  - add or reuse a trait (the families first);
  - write an interaction rule (modify/react/block/cast/clash/grade/gate);
  - add a gate check;
  - add a projectile or entity;
  - add acting, a ritual or an advancement;
  - add a characteristic rule;
  - add a Sealed Artifact;
  - add an effect (FX).
- [ ] **Balancing:** where the numbers live (curves, `value`/`hit` formulas, cost/cooldown/upkeep, `Rules.modify`), how Sequence scaling works, how to tune one pathway without touching shared code, and how to check a change (the damage-comparison GameTest, the balance tolerance).
- [ ] **Aspects and traits reference:** every aspect and trait family with its meaning, which pathways use it, and the interactions already defined. Ideally this is generated from the registries so it can't drift.
- [ ] **Rules of the road:** what a pathway dev may change freely (their own pathway folder, its rules, tags and numbers), what needs a shared-code review (core, aspects, trait families, gates, the Resolver), and the checks to run before merging (tests, runData, GameTests, a client start).
- [ ] **Check:** a dev who wasn't part of the overhaul follows two recipes on a test branch without help, and whatever they got stuck on is fixed in the guide.

## 3. Shim checkpoints (§R9)

A shim with a stray user blocks its phase from being called done.

| Shim | Users at a7 | Gone by |
|---|---|---|
| `DistExecutor` | 0 (deleted) | Track C |
| emulated `LivingHurtEvent` | ~213 importers (with tick) | Phase 4 |
| emulated `LivingTickEvent`, `capabilities/compat` | 55 (caps) | Phase 6 |
| `networking/compat` | 247 files | Phase 9 |

## 4. Open questions

For the owner. Answers go into §5 with a date.


None open for the overhaul itself (Q1–Q5 answered 2026-10-15, see §5).

Later ideas (owner 2026-10-19, no code yet):
- A placed anti-divination veil as a future Sealed Artifact or ritual, a `ZoneType` that divination queries also check with `Zones.at`.

Carried over from the ability rework (fold into Phase 7 unless answered earlier):
- Conjured-weapon melee vs i-frames; Twilight Accelerate; Twilight Freeze/Globe sealing players; Symbolization weakness; the Luck Gifting mob formula; the Mercury Cage flat cost.
- Marauder: Ability Theft's 150 on launch; the 1000-block Avatar clamp; Deceit messages to victims; Instigation meter as a trait; Mighty Blow scaling.
- Sleepless: Dream Invasion pulling allies; Hair Entanglement slam damage; Pacify ×0.5–0.9; daytime ×0.9 scope; Calm/Requiem's spiritual-ability list.

## 5. Decisions log

| Date | Decision |
|---|---|
| 2026-10-15 | v2 design approved, including §17, §18 and Part R (see the design doc §11, §R10) |
| 2026-10-15 | New worlds only; no migration |
| 2026-10-15 | `overhaul` branch cut from `ability-rework` 481aca6d |
| 2026-10-15 | Q1: overhaul jars are `4.0.0.oN`, starting at `4.0.0.o1` |
| 2026-10-15 | Q2: Phase 3 pathway order as listed in the table |
| 2026-10-15 | Q3: run work in parallel wherever it can |
| 2026-10-15 | Q4: `ability-rework` frozen; hotfixes cherry-picked onto `overhaul` |
| 2026-10-15 | Q5: keep the full pathway-first move and native networking in scope |
| 2026-10-15 | `MysteryPryer` stays as is |
| 2026-10-15 | Plain-mob health guess runs once and sticks |
| 2026-10-15 | Player max-health cap is a config number; the Beyonder pool is the base and bonuses add up to the cap |
| 2026-10-15 | Attachments use NeoForge's native sync |
| 2026-10-15 | Guidelines: `event/` is a valid subscriber home; payload handler lambdas may call into `client/packet` |
| 2026-10-15 | Block changes by abilities go through one gate, `Gate.ALTER_BLOCKS`. With "Abilities Should Break Blocks" off, an ability may not remove or replace a non-air, non-replaceable block; placing into air is allowed, and abilities clear their own temporary blocks through the IgnoreConfig helpers. `setAirBE`/`setBlockBE` respect spawn protection |
| 2026-10-16 | Night Domain smothers by the cast's LIGHT/LIGHTNING aspects, not an item list; wrong tags are fixed in Phase 7 |
| 2026-10-16 | Requiem Lulled remembers the strongest singer on a target: a weaker singer only extends it |
| 2026-10-15 | Temporary-block systems place through the block gate; their own clean-up skips it. Misfortune tornadoes lift blocks only outside claims (the reversed claim check fixed) |
| 2026-10-15 | Curse definitions are a code registry (`lotm:curse`, `lotm:curse_reaction`), not datapack JSON; behaviour stays in Java keyed by entry, ids unchanged |
| 2026-10-16 | Prisoner pass: Berserk stays outside `CONTROLLED` and is not harmful, so Sin-Bearing never carries it (the forced Prisoner Frenzied stays `CONTROLLED`) |
| 2026-10-16 | Prisoner pass: Severed and Thorn Bound are filtered teleport locks only, not `HELD` |
| 2026-10-16 | Prisoner pass: Deviant and Suppressed are unfiltered `SEALED`, so they block non-cast ability actions (`Gate.ACT`) as well as casts |
| 2026-10-16 | Warrior pass: Light Concealment stays a unique Warrior trait (no family; the shared CONCEALED would also hide from divination and the tab list) |
| 2026-10-16 | Warrior pass: Mercury's trap holds a target in the air. The shared HELD family gains `SUSPENDED` (HELD plus no gravity and no vertical drift) for any pathway; no per-tick self-teleport |
| 2026-10-16 | Warrior pass: the EMPOWERED/WARDED double-counting risk is a Phase 4 item |
| 2026-10-16 | Marauder pass: Thoughts Stolen is `STUNNED` (no casting, moving, bows or pearls) and still holds the victim's view, as before |
| 2026-10-16 | Marauder pass: Deceit misfires every teleport the TELEPORT gate sees (TELEPORT-tagged abilities, pearls, chorus fruit, endermen, traversal) at any distance; untagged moves and `/tp` no longer count |
| 2026-10-16 | Marauder pass: Ability Theft's timers (the thief's borrow, the victim's lock) count only while that player is online, as before; Tinder's keep counting on game time |
| 2026-10-16 | A theft (Ability Theft, Tinder) ends when its thief dies: every theft the thief holds is released and the victim has the ability back at once (seal lifted, told as on a normal end); a victim who is offline gets it back on its next login (`ability/theft/EndedThefts`) |
| 2026-10-16 | Sailor pass (owner): Storm Seal and the Tsunami seal stun through their STUNNED trait, so they hold targets the old stun applier skipped (mentally immune, Song Ward, Cleansing Charm, Combat Theft), and creative or spawn-protected players can't be sealed |
| 2026-10-16 | Apprentice pass (owner): Conceptualized stays free to act: `MARKED` (harmful), purged and unseen, no stun |
| 2026-10-16 | Apprentice pass (owner): a maze-trapped entity is hidden by the client reading the synced `MAZE_TRAPPED` trait in the render hooks (players who join mid-trap see it hidden too); nothing is sent while it holds |
| 2026-10-16 | Apprentice pass (owner): nothing saves the worm-starved: the `WORM_STARVED` hit is true damage and bypasses totems at every tier (1/20, 1/10, 1/7 and the lethal 10× max health) |
| 2026-10-16 | Spectator pass (owner): a totem no longer wipes prophecies; a prophecy survives its target's totem |
| 2026-10-16 | A delayed effect whose caster isn't loaded (far away or logged out) still spares the caster's allies: the hit gate falls back to the saved ally list and faction by UUID. Vetoes (stolen memories, a Fallen Persona) need the caster loaded |
| 2026-10-19 | SecretsSupplicant pass (owner): a Seed of Filth survives its carrier's death like the Depravity Authority shadow (copied onto a respawned player, kept on a mob a death prevention saved); only its own cure ends it, never a cleanse, a totem or death. A planter's death still takes out a seed of transfer it planted |
| 2026-10-19 | Owner: a Seed of Filth survives death; only its own cure ends it |
| 2026-10-19 | Owner: Death Seal stays a `PERIODIC` countdown that doesn't block casting; Characteristics Dead is the Death pathway's `SEALED` member (a deliberate deviation from §12) |
| 2026-10-19 | Owner: a Totem of Undying clears only harmful traits; beneficial ones survive it (the oaths, Amplified, Song Ward, Sin-Borne, Swift Flight, Mind Boost, prophecies) |
| 2026-10-19 | Owner: Song Ward will ward off every `MENTAL` affliction once Phase 4's rules land (a Phase 4 item) |
| 2026-10-19 | Owner: No Escape binds the foe itself and is never carried by Sin-Bearing: the Consul's aura checks the ally and shadow-world rule, then imposes it on the foe once (`Traits.impose` with its source) |
| 2026-10-19 | Owner: Characteristics Dead blocks CAST and ACT but authorities keep their exemption on both; an authority acting with no ability item says so with `GateContext.authority()` (Authority of Position's chat teleport). Non-authority actions with no ability stay blocked |
| 2026-10-19 | Owner: Soaked, Frozen and Burning show in the trait HUD row with placeholder icons; this is new visibility (as mob effects they never showed). Marked stays hidden |
| 2026-10-19 | Owner: characteristics of any Sequence can be accommodated (Phase 4 wave 2): own pathway at or below one's Sequence (corruption + power), or the next Sequence up as a raw advancement (ritual from Sequence 5 up); a neighbouring pathway's next Sequence switches pathway (dev-editable neighbour list, canon default) keeping the old abilities; no jumping Sequences; non-Beyonders only a Sequence 9, as advancing |
| 2026-10-19 | Owner (Aspects v2): EVIL is also granted by corruption at 50% of its maximum or more, checked lazily |
| 2026-10-19 | Owner (Aspects v2): HOLY is innate to Sun Beyonders at every Sequence and to Twilight Giants from Sequence 6 (Dawn Paladin) on; Holy and Solar Oaths grant it |
| 2026-10-19 | Owner: after all phases, each dev takes over their own pathway (balance, aspects, abilities), so the overhaul adds Phase 10, a developer handbook (`docs/dev-guide/`) on what was added and how to change and build things. Each phase adds to it as it lands |
| 2026-10-19 | Owner: `Resolver.resist` averages resistance only over the hit's natures the target resists (differs from 1.0); none resisted means 1.0. Sun Beyonders keep their innate HOLY |
| 2026-10-19 | Owner: converted legacy mental and purification hits get the same Aspect rules as every other hit (one rule set everywhere); Phase 7 balances them |

## 6. Status log

| Date | Entry |
|---|---|
| 2026-10-15 | Plan started. `overhaul` pushed to origin. |
| 2026-10-15 | Owner answered Q1–Q5. Next: Phase D, Track C and Phase 1 in parallel worktrees. |
| 2026-10-15 | Phase D done on `claude/overhaul-d-584cc3`: compile, client and dedicated server start, no registry id changed. Waiting to merge into `overhaul`. |
| 2026-10-15 | Track C done on `claude/overhaul-c-bfa3a1`: ~410 client files under `client/` (entity renderers/models in `client/render/entity`, the pathway mirror deferred to Phase 5 when entities get their pathway), `ClientUtil` split into seven `client/Client*` classes, `DistExecutor` deleted, level-bound client state cleared on logout. Compile, dedicated server and client (title screen) start clean. |
| 2026-10-15 | Phase 1 built on `claude/overhaul-p1-6a5d95`: compile, 32 unit tests, dedicated server + client join, RCON check of set/change/wipe/death/restart; reviewer: ship. Not merged. |
| 2026-10-15 | D, C and 1 merged into `overhaul` (in that order); compile, 32 tests and a dedicated-server start pass. Health guess sticks, player health cap and native attachment sync added. Next: Phase 2. |
| 2026-10-15 | Jar `4.0.0.o1` built (`.claude/playtest/lotmcraft-4.0.0.o1.jar`), changelog "Overhaul 1", TESTPLAN items 58–64. Not playtested yet. |
| 2026-10-15 | Playtest o1 (TESTPLAN 1–12): fixed now: the client movement-lock timer counted down once per visible player, the lock now clears on respawn, damage-over-time hits (state hits and repeating hits) get no knockback. The rest is logged under Phases 2, 3, 5 and 7. |
| 2026-10-15 | Jar `4.0.0.o2` built with the playtest o1 fixes (changelog "Overhaul 1.1"). Re-test TESTPLAN items 1–3. |
| 2026-10-15 | Phase 2 Gates half done on `claude/overhaul-p2-gates-b8510a` (not merged): `Gates` + temporary checks, `Cooldowns`, `C2SGuard` and the native ability payloads, `Gate.ADVANCE` rituals, faction claims and `Gate.ALTER_BLOCKS`, the `USE_ITEMS` hold gate. Compile, 10 unit-test classes and 3 GameTests (`runGameTestServer`: forged casts refused, held skeleton can't draw, each block rule) pass; client reaches the title screen. |
| 2026-10-15 | Phase 2 merged into `overhaul` (Relations, then Gates/C2SGuard/block gate) and reviewed (no must-fix); the six review fixes are in 271010c8. Compile, 56 tests and 3 GameTests pass. Not yet in a jar or playtested. |
| 2026-10-15 | Jar `4.0.0.o3` built for Phase 2 (changelog "Overhaul 2", TESTPLAN items 65–74). Not playtested yet. |
| 2026-10-15 | Phase 3 shared trait store built on `claude/overhaul-p3-traits-e62224` (not merged): granted traits in `Body` with typed data on the wheel, `TraitView` sync and the HUD row, behaviour traits, afflictions as traits, `HELD` replaces the client lock, E9/E10, concealment/possession/morph, `/lotmtrait`. Compile, unit tests and 11 GameTests pass; client starts. |
| 2026-10-15 | Phase 3 shared part merged into `overhaul` (trait store core; characteristics ledger, sanity storage, E12 layer ids) and reviewed; the six review fixes are in. Compile, 56 tests and 16 GameTests pass. Not yet in a jar or playtested. Next: jar `4.0.0.o4`, then the pathway passes (Prisoner first). |
| 2026-10-16 | Prisoner pass on `claude/prisoner-pass` (not merged): Prisoner under `pathway/prisoner/` (+ `client/pathway/prisoner/`, `network/prisoner/`), its own `PrisonerItems`/`PrisonerEntities`/`PrisonerPathway`; the 21 states are traits in the shared families, plus `TERMINAL_WEAR`; new shared pieces: the `CURSE` family, `Trait.filtered()` and `Trait.cleansable()`/`Traits.cleanse`, `AbilityUseUtils.used`; curses in `lotm:curse`/`lotm:curse_reaction`, an active curse a `PERIODIC`+`CURSE` trait with typed data; 22 packets native. Compile, unit tests and 22 GameTests pass; client starts. |
| 2026-10-16 | Phase 3 passes Prisoner, Warrior and Sleepless merged and reviewed (no must-fix); review fixes in: Sword of Twilight packet rate-limited and ACT-gated, Transfigured blocks ACT too, a Terminal Wear curse ending in death imposes nothing, Mercury form constants off the client class. Compile, 56 tests and 33 GameTests pass. Not playtested. Next passes: Marauder, Lawyer, Monster. |
| 2026-10-16 | Lawyer pass (owner): every `CONTROLLED` trait that names a controller blocks targeting and hurting that controller (the relational `controller` check on `BE_TARGETED`), possessed hosts included |
| 2026-10-16 | Lawyer pass (owner): Charm is the shared `CoreTraits.CHARMED` (CONTROLLED, grant data names the charmer), used by the Charm Bribe and River of Fate's infatuation alike |
| 2026-10-16 | Marauder pass on `claude/marauder-pass` (not merged): Marauder under `pathway/marauder/` (+ `client/pathway/marauder/`, `network/marauder/`), its own `MarauderItems`/`MarauderEntities`; the 6 states are traits (Misdirected and Parasite Driven `CONTROLLED`, Thoughts Stolen `STUNNED`, the rest `MARKED`); Deceit is a CAST and a TELEPORT gate check (MISFIRE) over an index of Mentors, with no polling and no victim NBT; Ability Theft and Tinder share `ability/theft/StolenAbilities` (typed attachment) and `ownsAbility` asks it; new shared hook `AbilityUseUtils.cast/onCast`; 15 packets native, 3 deleted (the client reads traits). Compile, unit tests and 36 GameTests pass; runData unchanged. |
| 2026-10-16 | Monster pass (owner): the `lotm:fate` ledger stays server-only (sync NONE); players never see their own luck, and Luck Perception asks for another entity's on demand. A HUD band (the Fate Ledger update) would switch it to OWNER with a `syncView` |
| 2026-10-16 | Monster pass (owner): the Monster deity's misfortune prayer raises nearby non-allies' misfortune by 20 through `Fate.applyMisfortune` (it had set their luck to their misfortune + 20, a bug) |
| 2026-10-16 | Phase 3 passes Lawyer, Marauder and Monster merged and reviewed (no must-fix); review fixes in: a smaller later misfortune bestowal keeps the bigger one's credit, Decay Domain misfortune goes through `Fate.applyMisfortune`, a theft ends when its thief dies (owner). Compile, 56 tests and 48 GameTests pass. Not playtested. Next passes: Sailor, Spectator, Apprentice. |
| 2026-10-16 | Apprentice pass on `claude/apprentice-pass` (not merged): Apprentice under `pathway/apprentice/` (+ `client/pathway/apprentice/`, `network/apprentice/`), its own `ApprenticeItems`/`ApprenticeEntities`; the 5 states are traits (Exiled and Symbolized `MARKED`, Crushed `PERIODIC`, Maze Trapped `SUSPENDED` with its home in the grant and no per-tick NBT or packets, Conceptualized `STUNNED`), plus `WORM_STARVED` (`PERIODIC`, a true-damage percent-of-max strike) replacing the Worm of Star raw hurt/kill; the corruption CAST row and the Dimensional Sight teleport lock are checks from `ApprenticeRules`; TeleportLocks' Apprentice exemptions are item tags; `isEntityAlly` asks `Relations.owner`; 11 packets native (1 dead one deleted). Compile, unit tests and 54 GameTests pass; runData adds only the worm hit's damage type and tags; client starts. |
| 2026-10-16 | Phase 3 passes Sailor, Spectator and Apprentice merged and reviewed (no must-fix). Owner decisions: the seals hold stun-immune targets and creative or spawn-protected players can't be sealed; a totem no longer wipes prophecies; Conceptualized stays free to act; Spatial Maze hides its bearer through the client reading the trait; the Worm of Star strike bypasses totems on every tier. |
| 2026-10-17 | Batch 3 fixes: GameTests keep every entity they look up by UUID inside the 3×3 footprint, cure lingering afflictions in `finally` (Mental Plague, Sin-Borne, Berserk), and an `@AfterBatch` discards leftover non-player entities; a hit whose caster isn't loaded still spares its allies (saved ally list and faction by UUID, new GameTest); the Tsunami seal drops its dead per-tick water shell and centres its teleports; Storm Seal re-anchors only when moved more than a block and strikes every 15 ticks; the seal test checks the caught position in the grant. Compile, tests, runData unchanged, and 63 GameTests pass four runs in a row. Pushed. Next passes: CorpseCollector, SecretsSupplicant, Bard. |
| 2026-10-19 | CorpseCollector pass (owner): Death Sealed is `PERIODIC` (harmful) and casting stays free, as it always was; this departs from §12, which maps `DEATH_SEALED` to `SEALED` (it is a countdown to death, not an ability seal). Dead Characteristic is the `SEALED` member, filtered, its authority exemption a `CorpseCollectorRules` gate check |
| 2026-10-19 | CorpseCollector pass on `claude/corpsecollector-pass` (not merged): Death under `pathway/corpsecollector/` (+ `client/pathway/corpsecollector/`, `network/corpsecollector/`), its own `CorpseCollectorItems`/`CorpseCollectorEntities`; the 14 states are traits (Dead Characteristic a filtered `SEALED` with its authority exemption as a CAST/ACT gate check in `CorpseCollectorRules`; Withering, Hands of Death and Death Sealed `PERIODIC`; the rest `MARKED`; Hands of Life has no family); the 40 split-soul cast rules are one cast rule with a computed factor (`CastRuleBuilder.scaleAll`); No Escape and Allied with Death are granted once (No Escape lifts itself once a second after its bearer leaves the Consul's reach); World of Pallor's cast holds its worlds' ids instead of a radius-512 scan; six packets on native payloads. Not playtested. |
| 2026-10-19 | SecretsSupplicant pass on `claude/secretssupplicant-pass-f1346e` (not merged): Hanged Man under `pathway/secretssupplicant/` (+ `client/pathway/secretssupplicant/`, `network/secretssupplicant/`), own `SecretsSupplicantItems`/`SecretsSupplicantEntities`; its 9 states are traits (Shadow Cursed `PERIODIC`, Darkness Weakened `WEAKENED`, the rest `MARKED`); core `ability/trait/Substitution` is the Sin-Bearing redirect entry; Seed of Filth and the Depravity shadow tick on the wheel for carriers only (their every-entity layers deleted); `MISDIRECTED` moved to `CoreTraits` so Depravity Authority names no Marauder class; the Sacrifice and Profane-displacement locks, the made-monster row, the Degeneration target swap and the Profane cost surcharge are registered from `SecretsSupplicantRules`; 15 packets native. Compile, unit tests and 69 GameTests pass (twice); runData unchanged. |
| 2026-10-19 | Phase 3 batch 4 merged into `overhaul` (CorpseCollector, SecretsSupplicant, Bard), after the owner's removal of the old 4-band `Band`. Conflicts were the shared registration and each pass naming the others' old paths; `TeleportLocks` merged cleanly (SecretsSupplicant's locks in `SecretsSupplicantRules`, Space Locked a `lock/space_locked` check in `BardRules`) and `Substitution.substitute` replaced every `SinBearing.substitute`. Compile, tests, runData unchanged, and 78 GameTests pass three runs in a row. Not pushed (review first); not playtested. |
| 2026-10-19 | Batch 4 reviewed (no must-fix) and fixed: No Escape is imposed past Sin-Bearing (new GameTest), authorities act while Characteristics Dead holds (`GateContext.AUTHORITY`), stale `Band` and `SinBearing.substitute` mentions tidied. Compile, tests, runData unchanged, and 79 GameTests pass three runs in a row. Pushed. Not playtested. |
| 2026-10-19 | Assassin pass (owner): Shadow Concealment is a `CONCEALED` member whose grant carries no `Concealment(creator, sequence)` data; `isConcealed` (divination, tab list, teleport targeting) counts only grants with that data, so the toggle shares the family for sight only. Finalized Instigation pawns, and those it spreads to, get a `CONTROLLED` "instigated" trait naming the instigator (so they can't hurt or target them); the meter, victim and spread flag are its grant data and it ticks on the `TickWheel` for holders only. The pool stays a `MARKED` grant per pawn, the pool derived from them. Assassin has no charm, so no charm GameTest. |
| 2026-10-19 | Assassin pass on `claude/assassin-pass-a2f651` (not merged): Demoness under `pathway/assassin/` (+ `client/pathway/assassin/`, `network/assassin/`), own `AssassinItems`; `AssassinTickLayer` and `InstigationLayer` deleted (Ice Magic's caster ward an `IMMUNITY` grant, instigation the `CONTROLLED` trait above); Instigation's ListTag pool and BeyonderUtil's instigation block and NBT keys gone; `BehaviourTraits.Steered` lets a `CONTROLLED` member's own data name its controller; three packets native; dead `AssassinPathwayDataCapability` deleted. Compile, unit tests, 84 GameTests (twice), runData unchanged, client starts. Not playtested. |
| 2026-10-19 | Phase 3 batch 5 merged into `overhaul` (the 8 stub pathways moved as they are, Criminal, Assassin): all 14 pathway passes plus the stubs are now merged. Criminal adds STACK(n) to the trait store and the `abyssal_poison` damage type; Assassin adds `Steered` CONTROLLED data and counts only Concealment-data grants as concealed. Conflicts were the shared registration and imports only. Compile, tests, runData (only the `abyssal_poison` additions) and 89 GameTests pass three runs in a row. Not pushed (review first); not playtested. |
| 2026-10-19 | Batch 5 reviewed and fixed: the Abyss poison is a non-lethal hit (`Hit.nonLethal`, floored at 1 health in the LOWEST `LivingDamageEvent.Pre` sanitizer, after every multiplier); Instigation reads and builds on the Sin-Bearer; the Instigation pool is a saved list on the caster with a campaign id in each mark (no world scan; stale marks never count and lift themselves); a shared family modifier (SLOWED, HELD, SUSPENDED, HASTENED) carries the strongest active grant's amount; Unshadowed Domain strips every `CONCEALED`; the Mercury air-trap test keeps its control mob inside the footprint. Compile, tests, runData unchanged, and 92 GameTests pass three runs in a row. Pushed. Not playtested. |
| 2026-10-19 | Phase 3 pathway passes complete: all 14 pathway passes plus the 8 stubs are merged, reviewed and pushed. The Phase 3 closing items (temporary gate checks, trait HUD art) stay open. |
| 2026-10-19 | Phase 3 closed on `claude/phase3-closeout-aef3d1` (not merged): `TemporaryGateChecks` deleted (each row registered by its owner, ids and messages unchanged), the `States`/`LOTMState` wrapper and the last four MobEffect states retired into their behaviour traits, GameTests kept inside their footprint. Compile, unit tests, runData unchanged and GameTests green three runs in a row. Phase 3 done; not playtested. |
| 2026-10-19 | Phase 3 closed out: `TemporaryGateChecks` and the `ability/state` package deleted (their rows and last states moved to owners and traits), GameTest entities inside their footprints. Guidelines updated: traits replace states, the Sin-Bearing chokepoint is `Traits.receiver`, gate checks are registered by their owners, each pathway lives in `pathway/<p>/`; CLAUDE.md's FX section points at `client/ClientFX`. Compile, tests, runData unchanged, and 93 GameTests pass three runs in a row. Not pushed (review first); not playtested. |
| 2026-10-19 | Phase 3 closed, reviewed, fixed and pushed: Placate eases harmful traits in place again, rewinds (Cycle of Fate, Reboot Self) clear Burning, Frozen and Soaked, Soaked/Frozen/Burning show in the trait HUD (owner), the close-out's teleport-lock tag entries are tested, guidelines corrected (abilities' tabs come from registration; core imports are a rule for new code, the rest listed under Phase 9), and the rain-soak cost is a Phase 8 item. Compile, tests, runData unchanged, and 94 GameTests pass three runs in a row. Not playtested. |
| 2026-10-19 | Jar 4.0.0.o4 built for Phase 3 (changelog "Overhaul 3", TESTPLAN items 75+). Not playtested yet. |
| 2026-10-19 | Phase 4 wave 1: Aspects v2 built on `claude/aspects-v2` (not merged): 128-bit `AspectSet`, 40 new aspects, 8 new traits, every converted pathway tagged, Night Domain tag review done. Compile, unit tests and 98 GameTests pass; `runData` changes only aspect and trait tags. |
| 2026-10-19 | Phase 4 wave 1 done: core (Strike API, Resolver, indexed rules, zones, E5/E7) and Aspects v2 merged, reviewed and fixed (cast rules on every cast, Night Domain 1500, Song Ward spares sanity, HOLY/EVIL granted, Snapshot lender, zone strike guard and owner lookup, resisted-natures averaging), and pushed. Tests, runData unchanged, 123 GameTests three runs in a row, client start. Not playtested. |
| 2026-10-19 | Phase 4 wave 2 stage A merged into `overhaul` (events: hurt event deleted, `event/` split, `DeathPrevention`; rules: `AspectRules`, accommodate any Sequence, Song Ward; adapters: sources, artifacts as Strikes, MentalStrength, divination, factions, contracts, LegacyStrikes), with the ally-kill acting fix. Not pushed (review first); not playtested. |
| 2026-10-19 | Stage A review fixes: contract punishments land on the notary and the notary's allies (`Hit.hitsAllies`), contract/faction/artifact rules run after the DamageReactions cancels, the invulnerability window is recorded on every early return, the faction territory rule is prefiltered to player targets, Virtual Persona soaks after the boosts (PAIR). Not pushed (review first). |
| 2026-10-19 | Phase 4 wave 2 stage A done: events, rules and adapters merged, reviewed, fixed and pushed (`5ca9af33e`). 170 GameTests three runs in a row, client start. Not playtested. Next: stage B. |
| 2026-10-19 | Phase 4 wave 2 stage B merged into `overhaul` locally (shared, group 1, group 2) with cleanups: ownerless wiring, the legacy damage helpers deleted, dead code, Holy Contract suns and Aura of Chaos fixes, this log. The attackEvent interceptors stay (see above). Not reviewed, not pushed, not playtested. |
| 2026-10-19 | Phase 4 closing review fixes (local): Holy Contract suns land on the notary's allies and floor only the breaker (bystanders take Flaring Sun's plain burst), `Hit.purifyMaxHealth` takes a Sequence formula, an unloaded owner's things strike with the owner's id (saved allies spared), the Sacrifice Barrier sweeps its box, the uncast weakness skips mob attacks, contract punishments and divination backlash (`SnapshotSource.notAnAbility`), a zero-sanity death is unpreventable. Not pushed. |
| 2026-10-20 | Phase 4 done (not playtested): wave 1 and wave 2 stages A and B merged, reviewed (Opus for stage A, the Fable closing review for stage B), fixed and pushed. Tests, runData, 218 GameTests three runs in a row, client start. Next: Phase 5. |
| 2026-10-20 | Playtest jar 4.0.0.o5 built from overhaul (Phase 4) and placed in `.claude/playtest/` with changelog 'Overhaul 4: one damage system' and TESTPLAN items 92–110. The next jar is 4.0.0.o6. o4 and o5 have not been playtested yet. |
| 2026-10-21 | Phase 5 merged into `overhaul` locally (core, entity move, clash rows) with the owner fixes: Projectile Control restored (9 blocks, re-picks every tick, aims at the feet, keeps steering), the Sacrifice Barrier stops projectiles at its walls only and can be broken (weight 10 on the shared curve), the Bribe row kept. Not reviewed, not pushed, not playtested. |
| 2026-10-21 | Phase 5 closing review fixes (local): a projectile that has not ticked has not moved (no flight in from the origin), a following field is found by owner, type and layer (one per owner) and waits 10 s to form again after it breaks (`ZoneType.reformsAfter`), Projectile Control re-picks every 4 ticks beyond 10 blocks (still turns every tick), an exact tie with a barrier breaks it (documented). Not pushed. |
| 2026-10-21 | Phase 5 done (not playtested): core, entity move and clash rows merged, the Fable closing review, its fixes applied, and pushed. Tests, runData, 246 GameTests three runs in a row, client start. Next: Phase 6. |
| 2026-10-21 | Phase 6 corruption tested and documented (local): `gametest/CorruptionGameTests` (20 tests: storage, limits by Sequence, decay, Sequence 2 reset, EVIL at half, the 90% loss of control, a consequence of each kind per pathway, only the highest tier, clean-up on a clear, all 22 pathways defined, the wheel); the Bard purification test uses a Hunter's corruption (a Sailor's now strikes and may kill); `Corruption.defined` for the definition check; runData adds only the four corruption hits' damage types and tags; 266 GameTests three runs in a row. Both checkboxes ticked (the one system, the three raw `hurt`s); guide: `docs/dev-guide/corruption.md`. Not playtested. |
| 2026-10-21 | Phase 6 stage A merged into `overhaul` locally (cast runtime, one `Corruption`) with owner fixes: mob cooldowns follow the declared length, the mob AI weighs the declared cost, run-out mob cooldowns pruned, the Sailor corruption bolt at 20%/10% per target, the Monster corruption message kept. Not reviewed, not pushed, not playtested. |
| 2026-10-21 | Phase 6 stage A review fixes (local): a wipe ends advancement and a crossing quietly (both wipe paths), a mob pays only for a cast that goes off, corruption and player regen pause under the shared tick holds (frozen, transfigured, a tick cancel). Not pushed. |
| 2026-10-21 | Phase 6 stage A pushed (cast runtime, one Corruption, owner and review fixes): tests, runData, 281 GameTests three runs in a row, client start. Not playtested. Next: stage B (the layers). |
| 2026-10-21 | Phase 6 stage B merged into `overhaul` locally (shared, group 1, group 2), `NewEventLoop` deleted, owner fixes (holds pause traits, Reboot Self rewinds traits, Fate Reincarnation survives death, cleanse and the Underworld decay, the NPC kill offering). Not reviewed, not pushed, not playtested. |
| 2026-10-21 | Phase 6 stage B review fixes (local): held traits wait (behaviours and timers) and resync on release, Profane traits run through a transfiguration, no Prisoner food lock, the rewind keeps to timed grants, core no longer imports pathway classes (registered hooks), one passive runner (`InnatePassive.run`), Fate Reincarnation re-hides on join. Not pushed. |
| 2026-10-22 | Phase 6 stage B pushed: every layer converted, `NewEventLoop` deleted, owner and review fixes. Tests, runData, 397 GameTests three runs in a row, client start. Not playtested. Next: stage C (`AbilityTags`/`WorldTags`). |
