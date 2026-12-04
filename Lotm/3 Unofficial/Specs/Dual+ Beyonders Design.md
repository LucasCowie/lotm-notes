---
title: Dual+ Beyonders Design
status: proposal (owner answered 3 of 5 starting questions, no code changed)
date: 2026-10-15
branch: ability-rework (build target, after the ability rework merges)
tags: [lotmcraft/spec, lotmcraft/pathways, lotmcraft/advancement]
---
# Dual+ Beyonders: Pathway Switching and Accommodation

How a Beyonder comes to hold more than one pathway. Canon has **two different mechanisms**, and this design keeps them apart:

1. **Pathway Switching** (jumping): advancing one rank into a *neighbouring* pathway instead of your own. Your progression continues in the new pathway; the old one stays where you left it, its powers kept.
2. **Pathway Accommodation**: taking in a characteristic of *another* pathway without advancing. You gain that pathway's powers on top of yours, and pay for it in madness.

Both end with a Beyonder holding several pathways, each at its own Sequence. Version 1 exposes them only through admin commands, with two server-side hooks (a jump-limit hook and an on-jump outcome hook) so survival sources plug in later. No numbers here; they are set during implementation and stay out of player-facing text.

Labels: **[C]** canon, **[A]** canon idea adapted to Minecraft, **[O]** original LOTMCraft content.

Canon sources: [[Lotm/1 Official Canon/Index/Pathways]], [[Beyonder Characteristics]], [[Accommodation]], [[Potion System]], [[Uniquenesses]], [[Fourth Pillar]], [[Roselle's Diary]]. Earlier draft (out of date, superseded by this note): [Dual+ Beyonders Design doc](https://claude.ai/code/artifact/a3ba4447-8b67-43ac-b983-a5fa0c0ba6df).

> [!important] Design principle: canon is the rulebook
> **The rules we never break:**
> - Switching only goes **up**, one rank at a time, and only cleanly between **neighbouring** pathways at high Sequence. [C]
> - Taking in an extra characteristic **without** advancing always costs madness, and more the further the pathways are apart. [C]
> - Madness from mixing pathways **cannot be digested by acting**. It only leaves when the clashing characteristic is expelled. [C]
> - Old powers are **kept** after a switch and sit beside the new ones. [C]
> - One true god per pathway; a true god can become a dual-pathway god only by taking a neighbouring Uniqueness. [C]
>
> **Everything else is ours:** the command surface, the hook shapes, how madness is shown, how resources pool.

---

## 1. What exists today

A Beyonder holds exactly one pathway and one Sequence. Facts below are from `ability-rework` (NeoForge 1.21.1); the `dual-plus-beyonders` worktree is the old Forge 1.20.1 code and is not the base.

| System | How it works now |
| --- | --- |
| Storage | `BeyonderHolder` capability: `currentClass` + `currentSequence`, plus one spirituality pool, faith, mental strength. Saved as plain NBT keys. |
| Sync | `SyncPathwaySequencePacketS2C` sends one pathway + one Sequence to `ClientSequenceData` (137 reads in 40 client files). |
| Changing pathway | `BeyonderHolder.setPathwayAndSequence` treats any pathway change as a **full reset**: `removeTags`, faith zeroed, acting data reset, attributes cleaned and reapplied, healed to full. `removePathway` wipes everything. |
| Advancing | `AdvancingSequenceLayer.isValidSequence` allows only Sequence 9 from nothing, or the next Sequence of your own pathway. |
| Admin | `/beyonder <pathway> <seq> [target]` (sets, with the full reset), `remove`, `fix`, `check`, `kit`, `characteristic`, `abilityadd`. |
| Readers | ~135 reads of the pathway, ~650 of the Sequence; `ownsAbility`, `getAbilities(living)`, `canUseAbility` (~110 sites), `getDamage`, spirituality (~326), sanity (~74), faith (~29). |
| Already per-pathway | Corruption is stored per pathway (`<seq9id>lotmCorruption`). Acting/digestion is keyed per Sequence id (`ActingDataCapability`). Sequence 0 claims (`Sequence0Data`) are per player + pathway + Sequence. |
| Precedent | `getPathwaysInPossession` (borrowed pathways) and `DeviantForm.borrowedSequence` already let a player use a pathway that isn't theirs. |
| Neighbours | `BeyonderClassInit.FAITH_ADJACENCY_GROUPS` maps all 22 pathways into the 9 canon groups; used today only for faith. |

**The gap:** there is no way to hold a second pathway, and the only pathway change is a wipe.

---

## 2. The canon rules [C]

### Pathway relations

| Relation | Who | Switching | Extra characteristic |
| --- | --- | --- | --- |
| Same pathway | — | Normal advancement | Same/lower: small boost, extra madness, slower digestion |
| **Neighbouring** | Same Above-the-Sequence group, or Eternal Darkness + Calamity of Destruction (Fourth Pillar) | Clean, usually from Sequence 4 (Lord of Mysteries group from 3); can hop back and forth | Same Sequence: semi-madness, can trigger loss of control. Lower: madness |
| Compatible | Different groups with overlap, bridged by Outer-Deity pathways | Some madness | Smaller conflict |
| Hidden neighbour | Non-adjacent but more convergence (list below) | Still non-adjacent, slightly less bad | More madness than neighbours |
| **Non-adjacent** | Every other pair | Half-mad at best; "ends further advancement" (Roselle) | Heavy madness |

Low-Sequence neighbour hops (Darkness 7 → Twilight Giant 6) are possible but very risky. Valid high chains: Fool 4 → Error 3 → Fool 2 → Error 1 → Fool 0.

### Neighbour groups in mod names

| Group | Pathways (mod id = canon name) |
| --- | --- |
| Lord of Mysteries | seer = Fool, marauder = Error, apprentice = Door |
| God Almighty | spectator = Visionary, bard = Sun, sailor = Tyrant, reader = White Tower, secrets_supplicant = Hanged Man |
| Eternal Darkness | sleepless = Darkness, corpse_collector = Death, warrior = Twilight Giant |
| Calamity of Destruction | assassin = Demoness, hunter = Red Priest |
| Demon of Knowledge | mystery_pryer = Hermit, savant = Paragon |
| Key of Light | monster = Wheel of Fortune (**no neighbour at all**) |
| Goddess of Origin | planter = Mother, apothecary = Moon |
| Father of Devils | criminal = Abyss, prisoner = Chained |
| The Anarchy | lawyer = Black Emperor, arbiter = Justiciar |

Fourth Pillar: Eternal Darkness and Calamity of Destruction count as neighbours to each other. Hidden neighbours: assassin with planter/apothecary; reader with mystery_pryer/savant (but Reader and Mystery Pryer explicitly **cannot** switch); secrets_supplicant with criminal; marauder with warrior; arbiter with seer/marauder/apprentice.

The mod has no Outer-Deity pathways, so **compatible switches don't exist here**: every cross-group pair is non-adjacent or hidden neighbour.

### Mixing madness and removal

- Mixing madness can't be digested by acting. [C]
- It only goes when the clashing characteristic is expelled: having children, Purification by a Sun Sequence 4 (highest Sequence only), Error's Sequence 2 Theft, a Fool wish, an Angel stripping its own lower characteristics, "dying" once, or the vessel's destruction. [C]
- Switching into another group also blocks later accommodation of your own Sefirah until the foreign characteristic is expelled. [C]

### Sequence 0

- A Sequence 1 may take only its own Uniqueness; a neighbouring Sequence 0 potion is off-limits until one is god of one's own pathway. [C]
- A true god may take a neighbouring Uniqueness (with a ritual) and become a **dual-pathway god**, at the cost of more godhood and a harder road to Great Old One. [C]

---

## 3. Terms used in this design

| Term | Meaning |
| --- | --- |
| **Held pathway** | A pathway the Beyonder holds a characteristic of, with its own Sequence. Owner decision: every held pathway tracks its own Sequence. |
| **Active pathway** | The pathway you last advanced in. It is the current `currentClass`/`currentSequence`, so every existing single-pathway reader keeps working against it. In survival play it is always your highest. |
| **Rank** | Your best (lowest-numbered) Sequence across all held pathways. Advancement and Sequence-gap checks read rank. [C] |
| **Switched pathway** | A held pathway you left by switching. Frozen at the Sequence where you left it; you can switch back into it. |
| **Accommodated pathway** | A held pathway gained without advancing. Never above rank. |
| **Mixing madness** | One lasting value per Beyonder, raised by bad switches and accommodation, never lowered by acting. [C] value, [A] representation. |

Owner decision: **no cap** on held pathways.

---

## 4. Pathway Switching (jumping)

### What happens [C]→[A]

A Beyonder at rank N drinks a Sequence N−1 potion of a neighbouring pathway.

1. The new pathway becomes **active** at N−1.
2. The old active pathway becomes a **switched pathway**, frozen at N. Its abilities stay available at that Sequence. [C: "old powers are kept"]
3. No reset: tags, faith, corruption and acting data of the old pathway are kept. (Today's `setPathwayAndSequence` wipe must not run.)
4. Later, the Beyonder may switch back, drinking the old pathway's Sequence N−2 potion. Skipping the frozen Sequences is allowed (Fool 4 → Error 3 → Fool 2).

### When it's clean, risky or denied

| Situation | Result |
| --- | --- |
| Neighbour, target Sequence 4 or better (3 or better in Lord of Mysteries) | Clean switch [C] |
| Fourth Pillar pair (Eternal Darkness ↔ Calamity of Destruction) | Clean switch; flags the Beyonder as mixed-Pillar (blocks a future Great Old One rise until expelled) [C] |
| Neighbour, low Sequence | Risky: sanity hit and a chance of loss of control [C]→[A] |
| Hidden neighbour | Risky: lasting mixing madness and sanity hit [C]→[A] |
| Non-adjacent | Very risky: likely loss of control or death; survivors keep heavy mixing madness [C]. Roselle's "ends further advancement" becomes an owner choice (open question). |
| Reader ↔ Mystery Pryer | Treated as non-adjacent [C] |
| Monster (Wheel of Fortune) to anything | Always non-adjacent: the pathway has no neighbour [C] |
| Target not exactly rank − 1 | Rejected: no gain, damage, sanity hit [C]→[A] |
| Undigested current Sequence or missing ritual | Adds the normal advancement risk on top [A] |
| Target Sequence 0 slot taken | Rejected, existing message |

### Sequence 0 switching

A Sequence 1 cannot switch into a neighbouring Sequence 0. Only after becoming god of a held pathway can a Beyonder take a neighbouring Uniqueness, and that is **accommodation**, not a switch (§5).

---

## 5. Pathway Accommodation (gaining another pathway)

### What happens [C]→[A]

The Beyonder takes in a characteristic of another pathway (in survival: eating a raw characteristic or drinking a potion that isn't an advancement). The pathway is added as an **accommodated pathway** at that Sequence. Rank doesn't change; the active pathway doesn't change.

### Cost by situation

| Characteristic taken | Result |
| --- | --- |
| Own pathway, same or lower Sequence | Small boost to existing powers, mixing madness, slower digestion; must be digested or expelled before the next advancement [C] |
| Neighbour, lower Sequence | Pathway added; light mixing madness [C] |
| Neighbour, same Sequence as rank | Pathway added; semi-madness, may trigger loss of control [C] |
| Hidden neighbour | Pathway added; heavy mixing madness [C]→[A] |
| Non-adjacent | Pathway added; very heavy mixing madness, likely loss of control [C]→[A] |
| Higher than rank | Not accommodation: it is either a switch (§4) or rejected [C] |
| Neighbouring Uniqueness, as a true god | **Dual-pathway god**: needs a ritual and a free Sequence 0 slot in that pathway; mixed-Pillar style flag against Great Old One [C] |

### Expelling

Each held pathway (other than the last one) can be removed by an expel effect. Removing it drops its abilities, attribute bonus, corruption, digestion and Sequence 0 slot, and lowers mixing madness by what that pathway added. Canon expel routes that already have a mod counterpart:

| Route [C] | Mod counterpart |
| --- | --- |
| Purification (Sun Sequence 4, highest characteristic only) | Bard purification |
| Theft (Error Sequence 2) | Marauder theft |
| Angel stripping its own lower characteristics | A Sequence 1–2 self-ability, later |
| "Dying" once / revival | Death and revival effects, later |

v1 only removes through the admin command; these routes are future hooks.

---

## 6. Living with several pathways

Owner decisions: each pathway tracks its own Sequence; resources and ability handling are **still open**. Recommendations below; canon support noted.

| Area | Recommended | Alternatives | Why |
| --- | --- | --- | --- |
| Abilities | Every held pathway's abilities, each scaled by **its own** Sequence | Scale all by rank; or toggle one pathway at a time | [C] old powers are kept, and whether higher status boosts old abilities varies. Rank scaling would let a Sequence 9 pathway cast at Sequence 4 power. |
| Spirituality | One pool; max = the highest among held pathways | Sum; or a pool per pathway | One soul [A]. A sum makes switchers overpowered; separate pools need heavy UI. |
| Sanity | One pool; mixing madness lowers its maximum or slows recovery | One pool, untouched | Gives the canon cost a visible form [A]. |
| Corruption | Keep the existing per-pathway values; loss-of-control checks read the highest | One summed value | Already built; matches "the old god still influences you". |
| Base attributes | Per attribute, the highest among held pathways | Sum | A sum stacks health and armour. |
| Acting and digestion | Each held pathway digests its own current Sequence | Only the active pathway digests | Already stored per Sequence; frozen pathways can still finish digesting. Mixing madness is never digested. |
| Loss of control | Drops a Sequence from the active pathway | From the pathway that caused it | The active pathway is the highest and the one being pushed. |
| Faith | Read from the active pathway | All held pathways | Fits the current single-faith model. |
| Spirit Vision / divination | Shows the active pathway; Sequence 4+ observers also see the others | Active only | [C] strong Spirit Vision sees the pathway in the Ether Body. |

**Main cost:** ~650 places scale off a single `getSequence(living)`. The rework's cast snapshot is where an ability's own pathway's Sequence gets read once, so most abilities never see the change.

---

## 7. Version 1: admin commands and hooks

Owner decision: **admin command only** for now.

### Commands (new `/beyonder` subcommands, permission 2)

| Command | Effect |
| --- | --- |
| `switch <pathway> [target]` | Performs a switch (§4) into `pathway` at rank − 1. The old active pathway becomes switched. |
| `accommodate <pathway> <sequence> [target]` | Adds or sets an accommodated pathway (§5). Re-granting a held pathway sets its Sequence; never a duplicate entry. |
| `expel <pathway> [target]` | Removes one held pathway and its state. Refuses to remove the last pathway (the existing `remove` covers that). |
| `pathways [target]` | Lists every held pathway, its Sequence, its role (active / switched / accommodated), rank and mixing madness. |

By default the commands **skip** both hooks (admin fiat; no madness). An optional `checked` flag runs them, which doubles as the test harness for the survival rules. The existing `/beyonder <pathway> <seq>` keeps its full-reset meaning.

### Jump-limit hook

One server-side method: may this Beyonder take this characteristic?

- **Inputs:** held pathways and Sequences, rank, active pathway, target pathway and Sequence, the relation of the target to each held pathway (same / neighbour / Fourth Pillar / hidden neighbour / non-adjacent), the source (admin, potion, raw characteristic, Uniqueness), digestion and ritual state, whether the Sequence 0 slot is free, mixed-Pillar flag.
- **Output:** `ALLOW`, `ALLOW_RISKY` or `DENY(reason)`, plus whether it is a **switch** or an **accommodation**.
- **Defaults:** the tables in §4 and §5. A later config or datapack can replace the rule set.

### On-jump outcome hook

One server-side method: given an allowed switch or accommodation, what happens?

- **Inputs:** everything the limit hook saw, plus its verdict.
- **Outputs:** any of: clean; sanity loss (through `SanityUtil.decreaseSanity`); mixing madness added; corruption (through `BeyonderUtil.addCorruption`); loss of control roll; rejection with damage (normal hurt path); death. All go through the existing chokepoints so Sin-Bearing and future rules see them.
- **Defaults:** severities in §4 and §5 (none / light / moderate / heavy / lethal).

---

## 8. Edge cases

| Case | Behaviour |
| --- | --- |
| Accommodating a pathway already held | Sets that pathway's Sequence; never a duplicate |
| Admin accommodation above rank | Allowed (fiat). That pathway becomes active; the old active becomes switched |
| Switching back into a switched pathway | Its frozen entry is updated, not duplicated |
| Expelling the active pathway | The highest remaining held pathway becomes active |
| Expelling the last pathway | Refused; use `remove` |
| Full reset (`remove`, reset potion) | Wipes every held pathway, slots and mixing madness |
| Death | Existing death behaviour applies to every held pathway (to confirm against current death code) |
| Sequence 0 | Each held pathway claims its own slot in `Sequence0Data`; a taken slot blocks it in any role |
| Ability and Sequence seals | Cover every held pathway |
| Characteristic sealing (Prisoner) | Seals one held pathway at a time |
| Relog, respawn, dimension change | All held pathways persist and resync |
| Pathways with no ability code | Can be held (for lore and future content) but grant nothing yet |

---

## 9. Interactions

| System | How it connects |
| --- | --- |
| Only One God | Slots become one per held pathway, not one per player |
| Faith | `isPathwayAllowedForFaith` must check the target against every held pathway; faith itself reads the active pathway |
| Corruption | Already per pathway; expelling clears that pathway's key |
| Acting | Per-Sequence storage already fits; `ActingUtils.getCurrentSequence` keeps meaning the active pathway |
| Sin-Bearing | All outcome-hook afflictions use the central appliers, so Sin-Bearing redirects them |
| Bard purification / Marauder theft | Future expel routes (§5) |
| Monster | No neighbour: every switch is non-adjacent. Matches the Fate Ledger note in [[Monster Pathway Rework - Fate Ledger]] |
| Shadow world, allies | Nothing new: holding pathways is personal |
| Client HUD | Overlays keep reading the active pathway; a new list sync carries the others |

---

## 10. Implementation sketch

Starts once the ability rework is merged, on a fresh branch from `ability-rework`.

1. **Storage and commands.** A held-pathways map on `BeyonderHolder` (pathway → Sequence + role), saved under a new NBT key; `currentClass`/`currentSequence` stay the active pathway. Helpers `getHeldPathways`, `getSequence(living, pathway)`, `getRank`. A non-wiping `switchTo` and `accommodate`, and a per-pathway `expel`. A held-pathways sync packet. The four subcommands. Done when held pathways survive relog, respawn and dimension change.
2. **Abilities and slots.** `ownsAbility` / `getAbilities(living)` / the ability wheel accept every held pathway, checked against that pathway's own Sequence; the cast snapshot reads the ability's pathway Sequence; attributes and tick layers apply per held pathway (highest per attribute); `Sequence0Data` per held pathway. Done when two pathways' abilities cast at their own strength.
3. **Resources and acting.** The chosen spirituality, sanity, corruption and digestion options; mixing madness stored in `WorldTags` and cleared in `removeTags`; loss of control on the active pathway.
4. **Hooks.** The jump-limit and outcome hooks with the §4/§5 defaults, the Fourth Pillar pair (a pair relation, not a merged group, so faith is unchanged), the hidden-neighbour list, the Reader ↔ Mystery Pryer exception. Run by `checked` only.
5. **Survival sources (later).** `AdvancingSequenceLayer` routes a neighbouring-pathway potion through the hooks as a switch; raw characteristics and same/lower potions as accommodation; expel routes on Bard purification and Marauder theft.

Each phase follows the usual recipe: worktree, review, dedicated-server check, playtest jar.

---

## 11. Open questions for the owner

1. **Abilities:** all held pathways, each at its own Sequence (recommended), or a toggle between them?
2. **Spirituality:** one pool at the highest maximum (recommended), summed, or separate?
3. **Sanity:** should mixing madness lower max sanity or slow recovery?
4. **Corruption:** keep per-pathway values, loss-of-control reading the highest (recommended)?
5. **Acting:** each held pathway digests its own Sequence (recommended)?
6. **Non-adjacent switch:** canon says it "ends further advancement". Block all later advancement, or only make it very costly?
7. **Low-Sequence neighbour switch:** allow it as risky (canon), or deny below Sequence 4 entirely?
8. **Mixing madness display:** a visible meter, or only felt through sanity?
9. **Player NPCs (PlayerMobEntity):** dual pathways in v1, or later?
10. **Spirit Vision:** do Sequence 4+ observers see all held pathways?

---

## 12. Risks

- **Scaling reach:** the single-Sequence assumption is in ~650 places; abilities that bypass the cast snapshot will scale off the active pathway instead of their own.
- **The wipe:** any code path that still calls `setPathwayAndSequence` with a new pathway will wipe a switcher's tags, faith and acting.
- **Slots:** `claimLimitedSequenceSlot` assumes one slot per player; a missed caller could let two players share a Sequence 0.
- **Sync:** client screens that read only `ClientSequenceData` will look correct but miss held pathways; ability lists must use the new sync.
- **Balance:** no cap plus admin fiat makes it easy to stack abilities; the hooks and madness are what hold survival play back.
