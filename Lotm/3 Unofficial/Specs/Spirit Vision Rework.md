---
title: Spirit Vision Rework
date: 2026-10-15
status: design spec, all decisions settled
target: ability-rework (hidden ToggleAbility, V keybind only)
source: https://claude.ai/code/artifact/eb3062c2-a6c0-46e3-96e9-41d2f10c9b08
---
# Spirit Vision Rework

Condensed mirror of the Claude Doc above; the doc is the full version (edge cases, test plan and risks in detail).

## Summary
Spirit Vision becomes a layered sense: pathway aptitude and Sequence decide range and what you see. It moves onto the cast framework as a hidden `ToggleAbility`. It keeps ability-rework's ramping drain and perception corruption, and adds Sequence range, layers, concealment and shadow-world checks, and one server-side `perceive` gate everything reads. Canon: [[Spirit Vision]], [[Cogitation]].

## Player experience
1. **Open:** V. No item. Refused (lockout, stun, seal, no spirituality) costs nothing. A one-shot cue, then "On".
2. **Look:** outlines through walls in range; deeper layers by Sequence/aptitude.
3. **Pay:** a ramping drain; free from Seq 5.
4. **Risk:** staring at someone far above you corrupts you; warning, then forced off with a flash and lockout.
5. **Close:** V, always free. Also off when you can't pay, lose access, die or enter spawn protection.
The target is never told.

## Access and aptitude
| Aptitude | Opens | Means | Pathways |
| --- | --- | --- | --- |
| Specialist | Seq 9 | Layers one Sequence earlier; Emotion layer | Seer, Reader, Apprentice, Monster, Moon |
| Standard | Seq 7 | Baseline | All others |
| Dull | Seq 5 | Aura + Beyonder only, pale, half range | Darkness |

The 500 max-spirituality fallback stays: it grants the aptitude's opening layers early.
**Decided:** `canDivinate` = `canUseSpiritVision` + divination level, so wider access widens divination. Accepted; phase 3 reviews Standard pathways' divination levels.

## Progression
| Seq | Range | Specialist | Standard | Dull | Upkeep |
| --- | --- | --- | --- | --- | --- |
| 9 | 12 | Opens: Aura | – | – | Ramp |
| 8 | 16 | Beyonder, Emotion | – | – | Ramp |
| 7 | 20 | Pathway | Opens: Aura, Beyonder | – | Ramp |
| 6 | 24 | Condition | Pathway | – | Ramp |
| 5 | 32 | Soul | Condition | Opens: Aura, Beyonder (pale) | Free |
| 4 | 40 | – | Soul | – | Free |
| 3 | 48 | – | – | – | Free |
| 2 | 56 | – | – | – | Free |
| 1–0 | 64 | – | – | – | Free |
Dull gets half range. Moon has Condition from Seq 9 (Health Sight). These are playtest values.

## Layers
Only Aura goes through walls; the rest need line of sight. Layers stack.
- **Aura:** outlines of living things and spirits in range, coloured by health (existing silhouette and sheen).
- **Beyonder:** brighter aura, in 3 brightness steps for weaker / level / stronger.
- **Pathway:** the sheen takes the pathway colour (`getColorFormatting`) and health moves to brightness; none for targets 2+ Sequences up.
- **Condition:** up to 4 HUD marks (bleeding, poison/wither, curses, high corruption, harmful `LOTMState`).
- **Emotion (Specialists):** a pulse for hostile, afraid or calm.
- **Soul:** the exact Sequence on a direct look ("??" if stronger), all Dual+ pathways, and plug-in reveals.

## Cost and corruption (DivinationConfig, unchanged)
Base 1/s, +1/s per 3 s on, building up for at most 50 s (about 18/s cap). Build-up drops 2 s per second off. Free from Seq 5 or divination above 7.
Perception corruption: source Seq 4 or stronger and 2+ Sequences above, not an ally, same shadow-world side. Rate goes with the gap squared and falls off past 16 blocks. Warning at 25%; forced off at 50% with a flash, 30 s lockout and divination stopped; the cutoff recharges in 6 min.
**Changes:** paid through the toggle's upkeep path; the stare check uses the Spirit Vision range and the gate (no corruption from what you can't see); threads keep their 96-block radius; the lockout makes the cast FAIL.

## Visibility gate `perceive(viewer, target)`
1. Valid target (not self, alive, not spectator; spirits count)
2. `ShadowWorld.separated` → hidden
3. Outside range → hidden
4. `ConcealedUtils.isConcealed` → hidden unless the viewer is stronger than the concealment's Sequence
5. Inside a stronger owner's anti-divination bubble → hidden
6. Ceiling = the viewer's unlocked layers
7. Target 2+ Sequences up → Aura-only smear (allies exempt)
8. Target anti-divination > viewer divination → capped at Beyonder
9. No line of sight → capped at Aura
10. Result
Invisibility doesn't hide anyone from Aura.

## Edge cases (summary)
- Stun or seal: can't turn it on; if already on it stays on. `abilitiesHeldOff` turns it off.
- Death: off. Relog: back on with the build-up kept; check that `ActiveCasts` persists.
- Pathway wipe or Sequence loss: off. Sequence up: applies at the next upkeep second.
- Creative: free. Spectator: off.
- Disguises don't hide; copies read as their creator; Dual+ shows the active pathway in colour and all pathways in Soul; allies are fully readable; plain mobs get Aura, Condition and Emotion.
- Spirit mobs and Ghastly/Wraith/Undead are revealed only while perceived; the list holds the nearest 64.
- Integrated host stays isolated; Sin-Bearing redirects perception corruption; the test item stays drain-free.

## Interactions
Divination threads and bubbles: unchanged (`isActive` reads the toggle); bubbles now also hide what's inside. Eye of Demon Hunting and the Hanged Man outline: unchanged. Moon Full Moon (Rise): upkeep 0. Seer threads, worm caches and grafts: reveal at Soul. Hunter traps: reveal at Aura. Moon Health Sight becomes Moon's early Condition. Dual+: Soul.
**Reveal registry:** register a position or entity, a minimum layer and a draw callback; the gate checks it like a target.

## Technical design
- `SpiritVision extends ToggleAbility`, one hidden instance. It overrides `checkAll` (uses `canUseSpiritVision`), `upkeep(caster, snap)` (ramp), `onEnable`/`onDisable` and `onTick` (scan + perception), with a small cooldown.
- **Hook:** `BeyonderUtil.ownsAbility` returns `canUseSpiritVision` for this item. This is the one shared-system change.
- Hidden from Sequence lists, creative, menus and pathway json; `validateAbilityLists` skips it.
- `SpiritVisionHelper`: `isActive` → `ActiveCasts.has`; it keeps ramp, lockout and corruption, drops its own drain and eligibility loop, and adds `perceive` and the scan.
- `SpiritVisionC2S`: casts through `AbilityCaster.cast`; the test item turns it on with zero upkeep.
- `SpiritVisionPerceivedS2C`: (id, layer, colour, condition bits, emotion, sequence), once a second.
- `ClientSpiritVisionData`: id → entry map; entries expire after 30 ticks.
- Renderers, spirit alpha and the HUD read the map.
- Data: the `spiritVision` flag is replaced by `ActiveCasts`; login migrates the old flag. Check that the counters are in `AbilityTags`.
- Budget: one area scan per viewer per second within range ≤64, line-of-sight rays only when needed, cap 64, under 1 KB/s per viewer.

## Build order
1. **Toggle:** ability, hook, hidden registration, keybind, helper on `ActiveCasts`, migration. No visible change except stun and seal now refuse turning it on.
2. **Gate + range:** gate steps 1–5 and 9, scan, packet, client map, renderers, stare uses range.
3. **Aptitude + layers:** aptitude on every class, access rule, divination review, the Beyonder/Pathway/Condition/Emotion layers, caps.
4. **Soul + reveals:** Soul layer, registry, Dual+.

## Acceptance (headline)
Test on a dedicated server with 2 clients.
- **P1:** V toggles for Seer 9 and Apprentice 7; it's in no menu; Warrior 9 below 500 is refused; drain is about 4/s at 10 s and 11/s at 30 s, free at Seq 5; stun/seal refuse on but allow off; spawn protection turns it off; overwhelm and lockout work; threads still work; relog and migration work; death and wipe turn it off; players don't cross-affect each other.
- **P2:** Seer 9 sees at 10 blocks but not 14; concealment, bubbles and shadow world hide; spirits fade outside range; no corruption beyond range; 200 mobs → 64 drawn, no tick regression.
- **P3:** the table matches for one pathway of each aptitude; deep layers need line of sight; smear vs ally; anti-divination cap; divination review.
- **P4:** Sequence shown at 4 (Standard) and 5 (Specialist), "??" for stronger; Dual+ lists pathways; a test reveal works.
- **Every phase:** `compileJava` passes; dedicated server starts; the target is never told.

## Risks
- The `ownsAbility` hook: shared by every ability; keep it a single early branch, test it, review it.
- Divination knock-on.
- The hidden item leaking into Scribe, Marauder theft or copies.
- `ActiveCasts` relog persistence.
- Server cost: covered by the caps.
- Players may feel it's weaker at low Sequences.
- Phase 4 depends on other specs.

## Decisions (2026-10-15)
| Question | Decision |
| --- | --- |
| Branch | ability-rework, `ToggleAbility` |
| Item shape | No visible item: one hidden ToggleAbility, V keybind only |
| Upkeep | Keep the ramping drain |
| 500 fallback | Keep |
| Aptitude | Specialist Seer, Reader, Apprentice, Monster, Moon; Dull Darkness; rest Standard |
| Being watched | Always silent |
| Through walls | Aura layer only |
| Emotion layer | Every Specialist |
| Divination knock-on | Accept; review Standard pathways' divination levels in phase 3 |
