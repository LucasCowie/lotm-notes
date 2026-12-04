---
title: Paragon Pathway Branch Review
status: review
date: 2026-11-10
branch: pathways/paragon
commit: 09bf3f549
author_of_branch: rc29
tags: [lotmcraft/spec, lotmcraft/review, lotm/pathway/paragon]
---
# Paragon Pathway: Branch Review and Comparison

A review of `origin/pathways/paragon`: one commit, `09bf3f549`, "Paragon pathway: Seq 9-6 and the Manufacturing system". It compares what the branch builds against canon ([[Paragon Pathway]]), against the branch's own design docs (`docs/design/paragon-*.md`), against the project guidelines, and against the current `seer` branch it has to merge into. It is input for owner decisions, not a final verdict.

Labels: **[C]** canon, **[A]** canon idea adapted to Minecraft, **[O]** original LOTMCraft content.
Severity: **H** blocks merge, **M** fix before release, **L** cleanup.

## 1. What the branch is

| Piece | State | Where |
|---|---|---|
| Pathway class, 10 sequences, links 9→0 | Exists. The code id stays `savant` and `savant.json` says `"name": "Savant"` | `pathway/savant/SavantClass.java` |
| Seq 9–6 abilities, passives, acting | **Built** | `pathway/savant/`, `client/pathway/savant/` |
| Seq 5–0 | Stubs: empty acting maps, `null` rituals, empty `heldAbilities` branches | `AstronomerSequence` … `ParagonSequence` |
| Manufacturing (Seq 6 crafting minigame) | Built, very large: `ManufacturingScreen` alone is 3,638 lines; 9 stage games | `client/pathway/savant/manufacturing/`, `pathway/savant/manufacturing/` |
| Crafted-artifact engine (vessels, tiers, drawbacks, imprints, appraisal) | Built, about 8k lines, **outside the pathway folder** | `item/SealedArtifacts/crafted/` |
| Ability lending (artifacts cast abilities for their holder) | New core system | `ability/Lending.java`, `AbilityCaster`, `ActiveCasts`, `Zones` |
| Mystical Items (ring, brooch, belt), charms, Spirit Revolver, Steam Grenade, parts, blueprints, Appraiser's Loupe | Built | `pathway/savant/items/` |
| Tests | 20 unit tests, 5 GameTest classes (about 2k lines) | `src/test/...crafted`, `manufacturing`, `minigame`; `gametest/` |
| Dev playtest harness (bots, lag simulators, `/lotmtest`) | Ships in the main jar, gated at runtime | `.../manufacturing/devtest/**` |
| Design docs | Six files, partly out of date (§6) | `docs/design/paragon-*.md` |
| Registrations | Complete: en_us, models, pathway json, ability rings, `PathwayRules` line | |

Before this branch the pathway was an empty shell on both `seer` and `Stable-1.20.1`: `getItems` held only `ALLY_MAKER`, and the json listed only Cogitation. The old Forge version never had Paragon gameplay, so there is no behaviour to preserve.

## 2. Canon comparison, Sequence by Sequence

| Seq | Canon | Branch | Verdict |
|---|---|---|---|
| 9 Savant | Knowledge (mysticism, chemistry, mechanics); **Recall**, perfect memory and faster learning | Knowledge passive (hands out potion formulas), **Recall** (mark a looked-at creature, then make it glow), **Study** (facts about a creature, block or item), **Volatile Flask** (Nitro blast / Aqua Regia corrosion), Polishing, Cogitation | [A]/[O]. Recall became a tracking mark, which is a stretch of "perfect memory". The flask is an [O] attack built from canon's aqua regia and nitroglycerin lines |
| 8 Archaeologist | Body boost; ritual magic barely usable; history, survival and ruin taboos | Physique (attributes), **Ruin Lore** ring: Sense (outlines ruin chests, finds and traps), Dig, Unearth | [A]. Good fit. Canon's "barely ritual magic" has no mechanic |
| 7 Appraiser | Appraise Beyonder items' powers and problems so they can be used safely; appraise other things | **Appraisal** (a creature or an item; Concealment and anti-divination limit it; a false reading against a much higher Sequence), appraisal stored on the stack lowers the drawback, Flaw Finder, Appraiser's Loupe | [C] on the item side, which is the strongest match in the branch. Flaw Finder is [O] |
| 6 Artisan | Manufacturing: the characteristic is the core and spirituality the fuel, by forging, assembling and inlaying; crafted Sealed Artifacts are stronger with milder side effects; temporary enchanted weapons and worn Mystical Items; summoning rituals fixed into items; multi-pathway machines; fights at Seq 5 level | **Manufacturing** session, 6 vessels, Forge / Assemble / Inlay / Binding stages, rolled drawbacks, tiers Crude→Miracle, Mystical Items with a lifespan, Spirit Revolver and bullets, Steam Grenade, Maintenance, Blueprints | [C] in concept and heavily expanded. Not built: cannons, axes, bombs as vessels, Ritual Fixing (Messenger summoning), multi-core machines |
| 5 Astronomer | Astronomy, False Constellations, Star of Curses, Blessing of Stars | stub | missing (planned, close to canon) |
| 4 Alchemist | Ensouled creations, dolls, golems, Spirituality Gems, mechanical body, Tracking Disk | stub | missing |
| 3 Arcane Scholar | Knowledge Spirit, Environment Controller, Absorption, Dissociation | stub | missing |
| 2 Knowledge Magister | Manufacturing, Principles, Analysis, Mentor, Learning; Mythical Creature Form | Angel's Flight in the json only | missing |
| 1 Illuminator | Civilization, Education, Manufacturing of art | stub | missing |
| 0 Paragon | Reality Knowledge, Civilization, Principles, Education, Spirit World Mentor | stub | missing |

### Acting and rituals
- Canon gives this pathway **no acting method**, so all of the branch's acting is [O]. It fits "learn, study, appraise, craft" well:
  - Seq 9 studies something new and reads books by other authors.
  - Seq 8 discovers and excavates structures.
  - Seq 7 appraises new kinds of things and higher Beyonders.
  - Seq 6 crafts, gifts work away and refuses temptation.
- Each Sequence has a "shadow" side that loses digestion: compulsive study, plundering ruins, treating people as objects, pushing items until they break. This is a good pattern for other pathways.
- Gap: nothing rewards learning fast, which is canon's other Seq 9 trait.
- No rituals exist because Seq 5–0 aren't built. The plans adapt the canon rituals sensibly:
  - Seq 5: observe and name a sky event.
  - Seq 4: a barren-area check.
  - Seq 1: raise a village to master level.
  - Seq 0: a Chronicle plus an Apotheosis rite.

### Potions
- **No canonical potion recipe is implemented.** None of the canon ingredients exist (High Mountain Snowman, Library Shadow Spirit, Four-Armed Madman…).
- `paragon-plan.md` §7 mapped them all, but the later `paragon-pathway-implementation.md` dropped potions by owner decision.
- Side effect: the Seq 9 Knowledge passive hands out formulas for recipes that don't exist.
- Two canon supplementary items would hook straight into systems the branch already has, but are unused:
  - Seq 6 "a gear you polished yourself" → Polishing.
  - Seq 6 "a new mechanical design drawing" → Blueprints.

### Naming
- **Pathway name:** canon calls the pathway Paragon. `savant` is fine as the legacy code id, but `savant.json` `"name"` should read **Paragon**.
- **Seq 8 id:** the class and id are spelled `archeologist`. The display name is correct.
- **Volatile Flask:** a generic RPG label. Canon frames this as chemistry knowledge. Prefer "Chemistry", or the two modes named plainly (Nitroglycerin / Aqua Regia).
- **Flaw Finder:** RPG-ish. Something like "Weak Point Appraisal" fits better.
- **Study:** acceptable, but it overlaps canon "Knowledge" and Recall.
- **Ruin Lore:** acceptable, close to canon's "taboos of ruins".
- **Minigame names** (Escapement, Calm, Cracks, Tune): UI only, fine.

## 3. Manufacturing: how it plays

**Opening.** The ability costs Spirituality and refuses to open in combat. It runs as a one-hour ActiveCast. The session ends on: closing the screen, getting hurt, death, logout, changing dimension, moving more than 6 blocks, or server stop.

**1. What to make.** A Sealed Artifact (a vessel from its basic blueprint, or a drafted blueprint) or a Mystical Item.

**2. The core.** A Beyonder Characteristic, or a potion main ingredient (found by scanning the cauldron recipes). The player picks:
- lent abilities: the core pathway's abilities at or below the core's Sequence, excluding toggles and uncopyable abilities;
- imprints: passive stat bonuses.

**3. Ingredients.** Frame metal, parts on mounts, an optional symbolic material, rune-line inscriptions, and a difficulty. The suggested difficulty comes from the materials. Assisted, Hints and Practice modes exist.

**Stages.**

| Difficulty | Stages |
|---|---|
| Easy | Forge, Inlay |
| Medium / Hard | Forge, Assemble, Inlay |
| Extreme | adds a second Inlay and Binding |
| Hell | Forge ×2, Assemble ×2, Inlay ×2, Binding |

Assemble and Inlay each have four games (Gears, Steam, Escapement, Tune / Engrave, Calm, Incantation, Cracks).

**Score → tier.** Slot weights are Forge 20, Assemble 25, Inlay 40, Binding 15. The score is multiplied by the difficulty factor and mapped to a tier: Crude, Sound, Fine, Masterful, Flawless, or Miracle (Hell only). The difficulty sets the ceiling. Skipping caps the tier at Fine, and skipping every stage gives Sound.

**Stakes.**
- A stage below 25 fails.
- Hard can break a part. Extreme can crack the frame and costs sanity.
- A disaster loses all parts and the frame, plus sanity and Corruption. It happens on a failed Hell stage, or on an Inlay below 15 when the core is above the crafter's cap.
- The core always comes back.

**Drawbacks.** Rolled from a seed the server never sends:
- one pathway theme (two for a core of Seq 4 or lower);
- generic drawbacks by tier, from 12 data files.

**Affixes.** Hard has a chance of one, Extreme rolls one or two, and Hell offers three to choose from.

**The finished artifact.**
- It **lends** its abilities through `ability/Lending.java`. A lent cast runs at the core's Sequence, at 50–100% power by tier, never faster than the normal cooldown.
- The holder pays Spirituality. Whatever they cannot pay doubles that cast's drawbacks.
- Casts and zones started by a lent cast last at most 5 minutes and end when the item is no longer carried.
- Sealed Artifacts never wear out. Their only meter is stability, restored by Maintenance.
- Mystical Items have a lifespan.

**Canon fit.** It is close in spirit:
- the characteristic is the core [C];
- forging, assembling and inlaying are the stages [C];
- a crafted artifact's power can itself be the downside [C], through the shortfall rule;
- appraisal makes items safer [C].

The divergence is the power ceiling (see §5, B1).

## 4. Architecture review

### Core changes (all pathway-free)

| File | Change | Purpose | Risk |
|---|---|---|---|
| `AbilityCaster` | `castLent`, `lentFor`, `payLent`, `CastSource.ARTIFACT`, `attempt(..., lent)` | Casting lent abilities | **H, merge** (§7). **M:** a lent cast skips `ownsAndCanAfford` and `canPay`, so anyone, non-Beyonders included, can always fire it, and the drawback pays the rest. `lentFor` scans equipment and curios on every cast by every entity |
| `Lending.java` (new) | `Lent` / `Lender` hook, `Origin`, 5-minute `LENT_CAST_LIMIT` | The lending framework | Low. No unit test |
| `Possession` | `getAbilitiesWithoutLending`, `possessesWithoutLending` | Lent abilities can be cast but not stolen, copied or handed on | **M:** every existing caller now sees lent abilities. The branch fixed theft, Scribe, Trinity head and Prometheus. seer's new `SleepAbilityMenu` is not covered |
| `ActiveCasts`, `CastInstance`, `CastContext`, `Snapshot` | `lentFrom` tag, `endLent`, `markLent`, `Snapshot.ofArtifact` | Lent casts end with their lender | Low |
| `Zone`, `ZoneManager`, `Zones` | Same `lentFrom` cap | Same purpose | **M:** an `UNTIL_OWNER_ENDS` zone placed by a lent cast becomes a 5-minute timed zone |
| `LOTMDamageSource`, `Resolver`, about 25 rule sites | `selfHit` source (no attacker); `ctx.attacker()` replaces `source().getEntity()` | Recoil gets past PvP-off | **M:** seer added 6 new `ctx.source().getEntity()` sites that must become `ctx.attacker()` |
| `Afflictions.ARTIFACT_DRAWBACK` | Becomes a stack-aware `Hook<DrawbackRelief>`; Warrior relief moved to `WarriorRules` | Appraisal lowers drawbacks per stack | **H, merge** (§7) |
| `PassiveInventoryUtil` | `STAT_SOURCES` hook | Imprint stats | Low |
| `ToggleAbility` / `AbilityFamily` | `endsWhenCycledAway` | Ruin Sense ends on mode switch | Low |

The lending framework is the branch's best architectural piece:
- It is a core hook; any future Sealed Artifact or other lender can use it.
- It keeps lent abilities out of theft and copying.
- It caps whatever a lent cast leaves running.

It deserves its own unit tests and a short doc of its own.

### Guideline issues

| Sev | Where | Issue |
|---|---|---|
| M | `CraftedArtifactItem:54,61`, `CraftedBladeItem:48`, `MysticalItem:39` → `CraftedArtifacts.carriedTick:592`, `CharmEffect.pulse:84` | Every carried stack runs its own inventory or curio tick every 20 ticks. That is a per-entity tick of its own, not a trait, ActiveCast or Zone |
| M | `item/SealedArtifacts/crafted/` | About 8k lines of the pathway's engine live outside `pathway/savant/`. It imports no pathway class, so it is defensible as a shared lender. But then Mystical Items (`pathway/savant/items/MysticalItem`) are the opposite case: canon Mystical Items are pathway-agnostic, so they belong in core |
| M | `item/SealedArtifacts/SealedArtifact.java:107` | Shared item code casts to `pathway.savant.AppraiserSequence`. The Weapon Master cast was already there. It should be a `Hook` (`item/` isn't covered by `CoreImportsTest`, so the build won't catch it) |
| L | `networking/packet/ReadBookActingC2S` | A packet casts `SequenceInit.SAVANT` to `SavantSequence`. Should be a hook |
| L | `Appraisal.java:156`, `SavantRules.appraisedRelief` | Hard-coded formulas (`0.35f + 0.15f*(gap-3)`, `0.9f - 0.025f*(7-seq)`) instead of `value()` from the snapshot |
| L | `ArtifactDrawbacks:310`, `DrawbackPrimitive:144` | A raw `Spirituality.useSpirituality` drain that skips the central appliers, so Sin-Bearing can't redirect it |
| L | `DrawbackPrimitive:305` | A raw `teleportTo` |
| L | `SavantClass.java:98` | `ALLY_MAKER` placeholder still in `getItems` |
| L | `SavantZones.register()`, `heldAbilities` Seq ≤5 | Empty scaffolding |
| L | `savant.json` Cogitation line | Numbers in a description (an older line) |

Checked and clean:
- no new core import of a pathway class;
- no `getPersistentData`;
- no raw `hurt`;
- all damage through Strike or `arm()`;
- C2S payloads through `C2SGuard`, every value clamped;
- client code only under `client/`.

### Code health
- **`ManufacturingScreen` (3,638 lines)** already has 13 marked sections. Split them mechanically into Step pages, Practice, Result, Drafting, Maintenance and Overlay. The stage games are already separate classes.
- **`ManufacturingSessions` (1,515 lines)** mixes the lifecycle, action dispatch and view building. `workbenchView` (about 260 lines) belongs in its own class.
- **Devtest harness (about 8k lines)** ships in the main jar. It is gated by `!FMLEnvironment.production` plus an environment variable, and `/lotmtest` needs op level 2. It is safe, but it adds weight; `ServerLag` can sleep the server thread. Better in its own source set.
- **Server-built strings** (Workbench problems and warnings, the "lost" lines) are hard-coded English. The screen itself is translated.
- **Performance** is fine: views rebuild only on change, the session check is cheap, and recipe scans are cached.

## 5. Multiplayer and balance

**Server authority is sound.**
- The client sends only raw inputs.
- The server regenerates each stage from its seed and re-scores it.
- Every time is bounded by real elapsed time plus 2.5 s.
- Lent abilities and imprints are re-checked at craft time.

**Duplication and loss are handled well.**
- Bench items exist only on the server.
- Everything is mirrored to a `SESSION_ITEMS` attachment and returned after a crash.
- Logout and death are handled first, at HIGHEST priority.
- Any inventory change mid-run aborts the craft.

| Sev | Issue | Detail | Suggested fix |
|---|---|---|---|
| **H** | **B1: a Seq 6 can bind any core, and Auto-craft makes it risk-free** | A core above the cap only produces a warning (`Workbench.java:115-117`, `SAFE_CORE_STEPS = 2`). The disaster check only looks at Inlays that were actually played, and "skipping never costs anything" (`ManufacturingResults.java:98-115`). So an Auto-crafted Seq 1–2 core gives a Sound artifact lending that pathway's top abilities at about 65% strength, to anyone. Canon: Seq 6 makes are "individually not very powerful". The branch's own doc says Seq 6 safely handles Seq 9–4 | Refuse cores more than N steps above the cap, or make Auto-craft unavailable above the cap. Consider scaling the lent Sequence toward the crafter's |
| **H** | **B2: the stakes can always be dodged** | The client learns a stage `failed` immediately. Then Abandon, or closing the screen, returns everything with no part loss, frame crack or disaster. Hell becomes free retries toward a Miracle | Once any stage has failed, abandon or close applies the stakes earned so far |
| M | Bots can play perfectly | The seed goes to the client, so a modded client can compute ideal inputs. The devtest `StageBot`s already do exactly this. It is inherent to the design. Combined with B1 it gives a riskless Miracle | Accept it, or add server-side reaction-time plausibility checks. Fixing B1 and B2 removes most of the payoff |
| M | 8 of 13 affixes do nothing | `echoing`, `bound`, `hidden`, `kindred`, `steam_driven`, `remembering`, `reshaping`, `miracle_touched` are never read. Hell's "choose 3" often offers dead picks | Implement them, or remove them from the roll until they do something |
| M | Lending bypasses the holder entirely | No Sequence or Beyonder requirement on the holder. Lore-wise artifacts are usable by ordinary people, so this may be intended | Owner decision Q2 |
| L | The duplicate-binding guard only checks what the player carries | | |
| L | The master-imprint result leaks in step 2 | Reopening (30 Spirituality) rerolls it | Roll it at Begin |

What the lending caps actually limit: power (≤1.0×), cooldown (≥1.0×), how long lasting effects run (5 minutes), and whether the item is still carried. They do **not** limit the core's Sequence against the crafter or the holder, or which abilities are chosen; the strongest three can always be picked.

## 6. Branch docs vs build

| Doc | Gap |
|---|---|
| `paragon-artifact-making.md` | The header still says "design, not started". The §7.0.3 stage table is outdated: the code plays Easy as Forge and Inlay, and Hell doubles every slot. §7.7 affix effects are missing. §7.8 mastery techniques (Double Fold…) and the Manufacturing journal are absent; only mastery ranks exist. §7.5 promises both "Abandon returns everything" and Hell disasters, which is B2 |
| `paragon-plan.md` | §2 says "design, not started". §7 potion mapping was superseded |
| `paragon-launch-plan.md` | Phase 2 calls the Appraiser "Sequence 8" (it is 7) |
| `paragon-drawback-rolls.md` | Implemented as written |
| `paragon-usability-pass.md` | Mostly done: glossary, confirm overlays, Practice, how-to-play cards. Server-side strings are still untranslated |

Built but not in the docs: the nine game variants, Practice mode, the clock protocol, Mystical Items scored by Forge, the crash mirror, the devtest bots.

## 7. Merge state

- **Into `Stable-1.20.1`:** a fast-forward.
- **Into `seer`** (115 commits ahead of the merge base): **19 conflicting files**.
  - Seven are generated (`.cache/*`, aspect tag JSONs). Re-run `runData`.
  - The rest: `LOTM`, `AbilityCaster`, `Afflictions`, `BaseAttributes`, `TrinityHeadAbilityMenu`, `BardFXGenerator`, `DataComponentInit`, `EntityInit`, `ItemInit`, `SealedArtifact`, `EnvisionBarrier`, `LOTMFX`.

Semantic overlaps that can compile and still be wrong, so merge them by hand:
1. **`Afflictions.ARTIFACT_DRAWBACK`** is declared by both branches with different types. seer has `ToDoubleFunction<LivingEntity>` with Dark Angel doubling and keeps Warrior relief inline; paragon has a stack-aware relief hook. Keep the stack-aware form, apply Dark Angel as a factor, and register Warrior **once**.
2. **`SealedArtifact`:** seer adds a `USED(user, artifact, hit)` hook; paragon makes risk and use stack-aware. The hook signature needs the stack. Fold the Appraiser and Weapon Master casts into that hook at the same time (§4).
3. **`AbilityCaster.attempt`:** seer's redirect, `ignoresCooldown` and FatigueForcing have to sit alongside the `lent` parameter. Decide whether a lent cast can be redirected (Q5).
4. **`EnvisionBarrier`** was rewritten on seer (+308 lines). Re-apply paragon's "dome ends when its cast is capped or loses its lender" there, or drop it.
5. **`SleepAbilityMenu`** (seer) must use `getAbilitiesWithoutLending`.
6. **Six seer `ctx.source().getEntity()` sites** must become `ctx.attacker()`: SecretsSupplicantRules, MythicalCreatureForm, Premonition, SpectatorRules, FantasyIntoReality, MindNightmares.

seer's "playable possession" (`entity/theatre/TheatrePossession`) is unrelated to `ability/Possession.java`, so there is no clash there.

## 8. Overlap guard with other pathways

| Other pathway has | Risk | Keep Paragon distinct by |
|---|---|---|
| Hermit Seq 5 Constellations Master | Two star-themed Seq 5s | Hermit does astral **divination**; Paragon **steers physical sky events** (the plan already says this) |
| White Tower (Reader) | Study, Analysis and Mentor vs Polymath and Wisdom | Paragon knows **physical and mechanical** things and teaches; White Tower knows mystical, deductive things. The branch's plan doesn't name Reader in its guard; add it |
| Marauder `ResourceAppraisalAbility` | Two "appraisals" | Paragon reads what a thing **is** and its risks, not its loot value (already planned) |
| Seer marionettes; Planter "Classical Alchemist" (Seq 4) | Paragon Alchemist dolls; display-name collision | Paragon builds are metal and stone and ensouled from Spirit World remnants, never flesh, never control of a living target |
| Justiciar rules | Principles | Physics only (already planned) |

## 9. Branch plans for Seq 5–0 (v4, `paragon-pathway-implementation.md`)

**Good ideas worth keeping:**
- a sky-event calendar that Astronomy only steers;
- False Constellations as an anti-astrology Zone;
- Alchemy that needs real inputs ("nothing from nothing");
- a mechanical body that keeps the flesh brain;
- Dissociation as an anti-barrier beam through `Rules.clash`;
- Principles limited to physics;
- the Information Shredder and the Uniqueness Construct at Seq 0.

**Lore and scope risks:**
- **No Mythical Creature Form at all** (an owner decision in the plan). Canon gives one at Seq 4 (incomplete), 2 and 1, and the CLAUDE.md pathway checklist requires one. The older plan's Steam Form (Seq 2 pale fog / steam reconstruction) is a cheap canonical option.
- Large original infrastructure: a hostile Space dimension and a 7–8-block pilotable Colossus. Canon Seq 3 robots exist, but "pilotable vehicle" is [O].
- Life Drain turning terrain to sand needs `BlockOps` and claim checks (the plan notes this).
- Thin coverage of canon items: answering prayers in range (Seq 3), Analysis countering Error and Visionary (Seq 0).

## 10. Verdict

**Strengths:**
- Seq 9–6 is complete, registered, tested and canon-faithful in concept.
- Appraisal → safer artifacts, and characteristic → core → forged artifact, are true to the novel.
- The lending framework and the crash-safe session handling are solid engineering.
- The [O] acting with "shadow" penalties is a model for other pathways.

**Not ready to merge as is:**
- B1 and B2 (balance holes that hand angel-level abilities to anyone);
- the six hand-merge points against seer (§7).

**Recommended order:**
1. Fix B1 and B2. Remove or implement the dead affixes.
2. Merge into seer by hand (§7 items 1–6), run `runData`, run unit tests and GameTests.
3. Hooks instead of pathway casts in `SealedArtifact` and `ReadBookActingC2S`. Fold the per-stack ticks into a carried trait or one carried-artifact pass.
4. Rename for players: the json name to Paragon; Volatile Flask and Flaw Finder to LOTM-style names.
5. Follow-ups: split `ManufacturingScreen` and `ManufacturingSessions`; move devtest into its own source set; translate the server strings; refresh the docs (§6); add `Lending` unit tests.

## 11. Owner questions

1. **Core ceiling (B1).** How far above the crafter's Sequence may a core be? Hard refusal, or allowed with a certain disaster on Auto-craft?
2. **Who can use a crafted artifact?** Anyone (canon-like: ordinary people use Sealed Artifacts), or a minimum Beyonder Sequence for lent high-Sequence abilities?
3. **Abandon after failure (B2).** Should the earned stakes apply?
4. **Potions.** Keep potions out of scope, or wire in the canonical recipes? The Knowledge passive currently promises formulas that don't exist.
5. **Lent casts and redirect.** Can seer's redirect and Sin-Bearing move a lent cast?
6. **Mythical Creature Form.** Reverse the "none" decision and add at least the Seq 2 Steam/Fog form?
7. **Mystical Items.** Keep them a Paragon-only item family, or move them to core so other pathways and loot can use them?
8. **Merge target.** Rebase onto seer first (where the conflicts live), or merge to Stable and let seer absorb it?

## Related
- [[Paragon Pathway]]
- [[Seer Pathway Implementation Draft]]
- [[ability-framework-v2]]
- [[Dual+ Beyonders Design]]
