---
tags:
  - lotmcraft
  - team-knowledge
updated: 2026-10-15
---

# LOTMCraft Known Issues

Known bugs, debt, branch drift and open questions. Check this list before reporting something as new. Back to [[LOTMCraft Team Hub]].

## Open questions for the maintainer

- **`getDamage` vs the cast framework (2026-10-12, `ability-rework`).** CLAUDE.md and `CodingGuidelines.txt` say "use `BeyonderUtil.getDamage`". Converted abilities instead scale damage through def `Hit` formulas and `LOTMDamage`; they call `getDamage` zero times.
  - Until decided, agents follow the converted pathway's pattern for cast-framework abilities (CLAUDE.md: existing architecture takes priority) and use `getDamage` for legacy abilities.
  - Record the decision in `3 Unofficial/Decisions/`.

## Branch drift

- **The CLAUDE.md FX section describes `Development-Neoforge-1.21.1`.** On `ability-rework`, the following do not exist: `FXStage`, `FXMaterials`, `FXShake`, `FXShowcase`, `BardEffects`, `BardFXGenerator`, `FXToolkitEffects`, `LOTMLight`, `LOTMFog`, `tools/fx/`, `docs/fx/` and the `LOTM_FX_SHOWCASE` hook.
  - They arrive when Dev is merged (14 commits ahead of merge-base 66182dc8, including fx-toolkit 449952c6/e09fcd47 and dynamic light/fog 5e6aba0c).
  - Agents must check that an FX class exists on the current branch before using it.

## Tooling

- **No prefix filter on FX export (`ability-rework`, verified 2026-10-12).** `LOTM_EXPORT_FX` (`util/ClientUtil` ~607) and `/lotmfx export` both call `FXGenerator.exportAll()`, which overwrites every code-authored effect. Authoring new effects safely needs a prefix argument (small infrastructure in `FXGenerator`) or explicit maintainer sign-off to export everything.

- **graphify output location (fixed 2026-10-12).** `graphify update` writes to `src/main/java/graphify-out/`, while queries and the hook read the root `graphify-out/`.
  - Until 2026-10-12 the root graph was frozen at 2026-10-09 and had no `ability/` package.
  - Fix: copy the outputs to the root after each update (see the `verify-change` skill).
- **Generated vault notes are stale.** The `graphify/` notes in this vault are still from 2026-10-09. To refresh them, run `graphify export obsidian ...` (see the maintainer's memory notes).

## Code debt

- A duplicate, unused `util/EntityUtil/LOTMProjectile.java` exists next to the real `entity/LOTMProjectile`.
- Legacy `SimpleAbilityItem` constructors are scheduled for removal in Phase 5.
- All 14 pathways are on the cast framework (Criminal and Lawyer converted 2026-10-15; see [[LOTMCraft Architecture]]).
- There is almost no automated test coverage: one JUnit test and no GameTests.

## Found by the team (2026-10-12, `ability-rework`, not fixed)

- **Blink State drains about 20 sanity/s at low spirituality** (confirmed regression from cd842eb8, reviewer finding).
  - The chain: `Apprentice/BlinkState` (~148) calls `payWhileOn` on every tick the caster moves, which calls `AbilityCaster.pay`, which calls `SanityUtil.onAbilityStrain`, which takes at least 1 sanity per call once spirituality is under 30%. The sanity bar can empty in seconds and kill the player.
  - Before the commit this path used `useSpirituality` and never strained sanity.
  - Fix direction: bank the per-block cost in the cast `data` and pay it on the once-a-second upkeep schedule, or give `payWhileOn` a no-strain variant.
- **Death drops toggles without `onDisable`: FIXED 2026-10-13 (057f1b55).** `ModEvents.deathEvent` now calls `ActiveCasts.silence`. Still unverified: whether a dead `ServerPlayer` keeps ticking casts until respawn (`ModEvents.handleLivingTick` has no `isAlive` gate), and whether every `ToggleAbility.onDisable` is safe on a dead caster.
- **`SailorClass.rainEyesReveal` checks the wrong entity for invisibility** (confirmed, ~398). It calls `!BeyonderUtil.isInvisible(living)` on the caster where the target `pLiving` was meant.
- **Rain Eyes reveal may never fire for a real Sailor** (plausible, needs an in-game check). `rainEyesReveal` is skipped when `currentPathwayAndSequenceMatchesNoException(living, SAILOR, 7)` is true, which seems to hold for every Sailor at Seq ≤ 7.
- **Performance** (plausible). `SailorTickLayer` scans `getEntitiesNearby` at radius 110 every 2 ticks while Rain Eyes is on.

## After the cross-pathway readiness round (2026-10-13, `ability-rework` @ 1e7fd6ce)

Details of what changed are in [[LOTMCraft Architecture]] (States, afflictions and damage interceptors).

- **Re-checked and still open (death-toggle item since fixed, see above):** `SailorClass` ~397 still tests `isInvisible(living)`; `BlinkState` ~148 still pays through `payWhileOn` per move. `stateSourcesDeath` ends LOTMStates on death but does not touch casts.
- **Null-source afflictions skip the ally/shadow gate.** `BeyonderUtil.applyAwe/applyStun/...` call `States.apply(..., null)`, so the `canAffect` check in `States.apply` does not run for them; each ability that applies one must still filter with `areAllies` / `getNonAlliesNearby` itself.
- **Wording drift (maintainer to decide):** `CodingGuidelines.txt` and `.claude/rules/java-conventions.md` describe afflictions as "central helpers writing tags"; most are now LOTMStates. See the suggested wording in the knowledge-keeper report of 2026-10-13; `java-conventions.md` now carries the corrected rule.
- **Worktrees left on disk:** `.claude/worktrees/p4-*`, `p5-*` and two `agent-*` worktrees are all merged into `ability-rework`; remove with `git worktree remove` when no longer needed.
- (Resolved 2026-10-15: all 14 pathways are converted; see Architecture.)

## Death and Hanged Man conversions (2026-10-13, `ability-rework` @ e8c38551)

Behaviour decisions the conversions made or left open. Details: [[LOTMCraft Architecture]] (Death and Hanged Man conversions). Source: the two audits in `.claude/team/audits/`, checked against the code only where Architecture says so.

**Death, open owner questions**
- Death Gaze and Sovereign of Souls now spare allies (framework gate); the old tooltips say they hit allies too. Pick one and fix the text.
- Disguise advertised a 10/s upkeep that was never charged; kept free.
- Graveyard of the Forgotten is an unimplemented stub (commented out of the class list) that used to charge 15000. Implement or remove.
- Should No Escape and Sequence 0 ally marking become states? They stay in `CorpseCollectorTickLayer`.
- Should Nation of the Dead and Divine Kingdom block-entity decay become states? They stay legacy loops.
- Withering Wind's 6-tick grace before decay ebbs was dropped (decay starts on leaving the cone).

**Hanged Man, open owner questions**
- Flesh and Blood Mend: its diminishing return (+10 per use, -1 per tick) fades in 2.5 s, shorter than the 4 s cooldown, so it never applies. Numbers kept.
- Shadow Substitute: a dodge now needs the spirituality (5 x amount) or the blow lands.
- Shadow Armor and Trinity Body switch off free (they used to charge 400).
- Sacrifice now applies its 30 s cooldown (the legacy code never set it).
- Shadow Manipulation's spikes never damage (audit: "damage getDamage/3"; the audit text is ambiguous, re-check before relying on it).
- World of Shadows ends on a totem or cleanse (it is a state), unlike Seed of Filth and the Depravity shadow which survive both by design.

**Not verified**
- Loading an old player save that still has deleted layers' tags or `ModEffects.HANDS_OF_DEATH` instances: not tested in game.
- Whether the Depravity Authority shadow's hits use a stored snapshot (the Seed of Filth ones do).
- In-game behaviour of the converted pathways: this round recorded code, not play-tests, and no gradle build or test was run by the knowledge-keeper.

## Bard and Prisoner conversions (2026-10-14, `ability-rework` @ dad2a5f3)

Details: [[LOTMCraft Architecture]] (Bard and Prisoner conversions). Source: `.claude/team/audits/bard.md`, `prisoner.md` and the reviewer's report; not play-tested.

**Bard, owner decisions (2026-10-14)**
- Notarized purification doubles every Bard purification: decided.
- Purification Halo and Sunfall extra blows now land: keep.
- Incarnation of Order's world-wide believer scan (every 3 s in combat) stays.
- Kingdom of Light purify share (~9%) is OK.
- **Open:** should the purify share scale with Sequence? (`purifyMaxHealth` is a fixed % per hit at the ability's own Sequence.)

**Prisoner, owner answers (2026-10-14, supersede the open list below where they overlap)**
- Q1 fine. Q2 free toggle-off and first-second upkeep are fine (framework norm). Q3 curse explosion 36 kept. Q4 curses on allies do nothing (intended). Q5 Transfiguration 120 per victim kept. Q6 Deviant Form cannot revert while stunned: OK. Q7 Thorn Paradise stage messages restored (`54fadb20`).

**Prisoner, original open list (see answers above)**
- The owner questions in `.claude/team/audits/prisoner.md` ("Owner questions"; the brief counts 7, the file lists 6 bullets): Berserk dropping legacy `abilityStrengthened`; Dwelling Space and Werewolf/Partial off-switch now free; curse explosion damage (36 at centre) high at Sequence 3?; woven curses refuse allies and shadow-world targets; toggles pay their first second on switch-on; a stunned or sealed Deviant Form caster cannot revert manually.
- Reviewer items: Indulgence cooldown x0.9 is not implemented; curse detonation now spares the weaver; unarmed Notary-contract holy burn has no attacker credit.

**Closed by the conversions**: Bard and Prisoner leave the unconverted list; Object Control's chat-marked target reachable across the shadow world (fixed); Bard secondary blows eaten by i-frames (now land). Nothing else in this note was about Bard or Prisoner.

## Marauder, Assassin and Sleepless conversions (2026-10-14, `ability-rework` @ 9cf97038)

Details: [[LOTMCraft Architecture]] (Marauder, Assassin and Sleepless conversions). Source: `.claude/team/audits/marauder.md`, `assassin.md`, `sleepless.md`; the code facts below were not all re-read, and nothing was play-tested.

**Known bugs and risks**
- Mind Theft's camera lock is not re-sent on relog.
- Midnight Poem's particle burst (51^3 block reads) and Decryption's block search (up to r=87) are heavy one-tick costs (pre-existing).
- `OwnershipUtils.addSpirit` with full storage still pays Spirit Seizing's cooldown.
- A smothered cast pays the declared default cost even for abilities that pick another cost with `ctx.useCost`.
- Untested risk paths: Parasitism across a relog; Nightmare State when the caster is far from the body on relog.

**Marauder, open owner questions**
- Ability Theft pays 150 on launch. Avatar travel has a 1000-block clamp. Deceit victim messages are kept. Should the Instigation meter become a state? Mighty Blow scales with ability power.

**Sleepless, open owner questions**
- Dream Invasion pulls allies. Hair Entanglement no longer binds allies, and its slam damage is a guess. Pacify scales x0.5-0.9. Daytime x0.9 now also scales radius, duration and count. Midnight Poem's Calm and Requiem's spiritual list do nothing.

## Criminal, Lawyer, Monster and Prisoner (2026-10-15, `ability-rework` @ 1c7c053b)

Details: [[LOTMCraft Architecture]] (Criminal, Lawyer, Monster and Prisoner updates). Source: `.claude/team/audits/{criminal,lawyer,monster,prisoner}.md`; not play-tested.

**Known bugs and risks**
- Non-toggle casts that never check `canUseAbility` (Mercury Liquefication, Manipulate Movement, Sleepless hair, Marauder parasitism) keep running under a Characteristic seal; there is no generic interrupt hook.
- A Reboot-recreated mob's loot and XP can still double.
- Language of Foulness words "death" and "corruption" do nothing (`LanguageOfFoulness.speak` only acts on "slow"; verified in code).

**Criminal and Lawyer, open owner questions**
- Foulness "death" and "corruption": implement or remove. Feast status line numbers. Criminal Sequence 8-6 pathway JSON lines.
- Connection bribe does nothing. Weaken only gives Weakness II. A thrown bribe is reusable and the lucky coin drops plain. Bribe duration steps 50 per Sequence.

**Monster and Prisoner, open owner questions (updates)**
- Chained apotheosis now spares allies. Disorder-rejected casts still cost. Confinement blocks ability teleports. The Characteristic seal lasts 1200 ticks regardless of rank. Reboot's save cost is 500.

## Bug reports

- `bugs-2026-09-26.txt` (repo root) lists 16 open GitHub issues as of 2026-09-26. Examples: #55 beam crash, #11 Position authority broken, #6 Monster NPC cooldowns.
