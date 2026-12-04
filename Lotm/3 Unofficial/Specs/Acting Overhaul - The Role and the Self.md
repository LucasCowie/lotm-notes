---
title: Acting Overhaul - The Role and the Self
status: proposal (not approved, no code changed)
date: 2026-10-23
branch: factions (checked), overhaul (target)
aliases: [Acting Rework, Digestion Overhaul, Acting v2]
tags: [lotmcraft/spec, lotmcraft/acting, lotmcraft/advancement]
related: ["[[Acting Method]]", "[[Accommodation]]", "[[Advancement]]", "[[Beyonder Characteristics]]", "[[Potion System]]", "[[ability-framework-v2]]", "[[Overhaul Build Plan]]", "[[Faith Overhaul - Prayers and Anchors]]", "[[Dual+ Beyonders Design]]", "[[Sailor Pathway Rework - Walking Calamity]]", "[[Apprentice Pathway Rework - The Thousand Doors]]", "[[Monster Pathway Rework - Fate Ledger]]", "[[Seer Pathway Implementation Draft]]"]
---
# Acting Overhaul: The Role and the Self

A design pass for acting and digestion across every pathway. I checked it against the `factions` branch on 2026-10-23, against the canon sheets in this vault, and against the official wiki pages Acting Method (with its List of Acting Principles tab), Advancement, Potion System, Accommodation and Beyonder Characteristics. It is design, not an implementation spec, and numbers are left out on purpose.

The per-pathway acting tables in the pathway specs (Sailor, Apprentice, Monster, Seer, Hunter, Moon, Reader, Justiciar, Devil) stay where they are. This page sets the shared rules those tables plug into.

Labels: **[C]** canon, **[A]** canon idea adapted to Minecraft, **[O]** original LOTMCraft content, **[kept]** existing LOTMCraft behavior that stays.

Contents: [[#1. What exists today]] · [[#2. The core idea]] · [[#3. Digestion]] · [[#4. Grasping the principle]] · [[#5. Immersion]] · [[#6. Taboos]] · [[#7. Advancement]] · [[#8. High Sequences]] · [[#9. The universal baseline]] · [[#10. Authoring a pathway's acting]] · [[#11. Feedback]] · [[#12. Interactions]] · [[#13. Fixes carried along]] · [[#14. Build order]] · [[#15. Owner questions]] · [[#16. Risks]]

> [!important] The rules we keep from canon
> - Digestion is how the Beyonder masters the characteristic. Acting fools the mental imprints inside it (the Original Creator's and the previous holders') into accepting you. [C]
> - Potions digest on their own, but very slowly, and more slowly at each higher Sequence. Acting is the fast way. [C]
> - Surface imitation barely counts. Acting out the principle is what digests. [C]
> - Once you reach a Sequence, you already have every power its acting needs. [C]
> - Acting toward a higher-Sequence target digests faster. [C]
> - Lose yourself in the role and you go mad. "Remember that you're only acting." [C]
> - Undigested power leaves lingering effects and raises the risk of losing control at the next potion. [C]
> - From Sequence 3–2, acting can't hold off godhood; that needs Anchors. A Sequence 0 should not fully digest. [C]

---

## 1. What exists today

| Area | Today (`factions`) |
| --- | --- |
| Switch | `Acting and Rituals Enabled` defaults to **off**. When it is off, every potion succeeds and nothing is tracked. |
| Storage | Per player, keyed by Sequence: digestion points, immersion 0–100, and the unlocked Upright/Reversed descriptions. Per-entry counters sit in persistent data under hand-listed prefixes. |
| Triggers | `ActingType` is KILL, HURT or CUSTOM. Factories in `ActingClass` cover craft, use, social, explore, ability, timed state and environment. Resolutions are repeatable, once, capped, fractional and Overflow. |
| Authored | Warrior, Bard and Prisoner are fully authored. Apprentice is partial (Sequences 9–5). The other 18 pathways have **empty maps**. |
| Advancing | Success chance is digestion %, with a 1% minimum. Failure means death and a hostile Fallen persona. Rituals gate Sequence 5 and up. |
| Immersion | Gained silently with every digestion gain, plus from Reversed acts. It multiplies gain on a bell curve (best around 75) and drains sanity above 75. Low sanity rolls loss of control. |
| Power | Digestion changes no ability number on `factions`. On `overhaul`, §14 of [[ability-framework-v2]] feeds it into every curve. |
| Feedback | A green chat line on **every** gain, including fractional payouts. There is an Acting tab in the Sequence screen and a debug overlay. |

**The problem in one line:** on 18 pathways digestion is stuck at 0, so turning acting on makes advancement a 99% death roll. That is why the switch is off, which in turn means acting does nothing in a normal game.

---

## 2. The core idea

Acting is a **conversation between the Role and the Self**. Every Sequence has a role, its principle. Playing the role well digests the potion. Playing it too hard, or playing its dark side, pulls the Self under.

Three meters per Sequence, all already stored or derivable:

| Meter | What it means | Rises from | Falls from |
| --- | --- | --- | --- |
| **Digestion** [kept] | How much of the potion you've mastered | Passive trickle, Upright acts, grasping the principle | Taboos, accommodating extra characteristics |
| **Immersion** [kept, reworked] | How far the role has taken you over | Reversed acts, overacting, taboos, the high-Sequence pull | Rest, Cogitation, your Anchors, time |
| **Remnant** [new, A] | Undigested power carried over from a rushed advance | Advancing before full digestion | Digesting it first, before new digestion counts |

The player's choices:
- **Advance early** and live with a Remnant.
- **Wait and digest.**
- **Lean into the role** for speed, and pay in Self.

---

## 3. Digestion

### 3.1 Passive trickle [C]
- Every Beyonder digests slowly just by living with the potion.
- **It does not count while you're over-immersed** (above the danger line in §5). A mind that is drowning doesn't digest.
- Speed:
  - It slows at each higher Sequence. Alone, it should take **many in-game days at Sequence 9 and much longer by Sequence 5**, never quick.
  - It is a config value, so servers can set their own pace.
- This is the floor that makes an unauthored pathway playable (§9). It also matches what `ActingGuide.txt` already promises but never built.
- Mobs already digest on a passive wheel timer on `overhaul` (§13 of the framework). Players get the same trickle.

### 3.2 Acting [kept]
- Upright entries (`digestionActing`) stay the main source. Every factory and resolution stays.
- **One change: every repeatable entry gets diminishing returns** (§4.2). Today only Overflow entries have them.

### 3.3 Stakes [C]
One shared multiplier, read from the act's target where the act has one:
- **Higher Sequence than you:** large bonus. This generalises the canon rule "act toward a higher-Sequence target".
- **Same Sequence:** normal.
- **Far weaker, or harmless (villagers, passive mobs):** heavily reduced. Most pathways also list attacking the harmless as a Reversed act.
- **Mob-farm mobs** (from a spawner, or a mob that hasn't moved from where it was pushed): nothing.

The mentor bonus (a higher-Sequence member of your pathway nearby) is **[kept]** as a separate multiplier.

### 3.4 Pre-acting [C]
Klein started Scholar of Yore at 80% because he had already lived the role.
- Once you hold the **formula of your next Sequence** (the recipe item, or a successful divination of it), the next Sequence's principle line shows in the Acting tab. Its descriptions stay `???` until each act is triggered.
- **Acting the next Sequence's Upright entries before you drink is banked**, up to a share of that Sequence's digestion. The bank pays in the moment you advance.
- Only Upright acts bank. Reversed and taboo acts never bank.

### 3.5 What digestion does [C]
- **Control:** on `overhaul`, digestion already moves each ability's numbers toward the next Sequence (§14). Keep that.
- **Safer advance:** see §7.
- **Spirituality leak ends** (§7.3).
- **Mythical Creature Form:** forms can draw on digestion, for example holding a form costs less sanity once digested. Each pathway spec decides this.

---

## 4. Grasping the principle

Canon: the spread between three months and two years depends on whether you grasp the core spirit.

### 4.1 Grasp [A]
- Each Sequence's acting has a **principle line**, one sentence (for example Hunter: "everyone is both prey and hunter").
- Before Grasp, the Acting tab shows the principle as `???` and each Upright description is locked until it is first triggered **[kept]**.
- **You Grasp the principle once you've triggered every Upright entry of the Sequence at least once.** On Grasp:
  - the principle line is revealed;
  - acting gain for that Sequence rises permanently;
  - a one-time moment plays (§11).
- Grasp is per Sequence and survives death. It doesn't carry over to the next Sequence, which has its own principle.

This rewards the variety canon asks for, and it turns the existing `???` reveal into a goal instead of a curiosity.

### 4.2 Literal acting fades [C]
- **Every repeatable entry loses value with each repeat inside a window.** It recovers over time.
  - This generalises the Overflow pacing to every entry.
  - Overflow stays as the explicit "healthy in moderation, compulsive in excess" pair: past the pacing, the act turns into its Reversed twin.
- The aim: hunting the same hill every day reaches nearly zero quickly, while mixing acts keeps paying.

---

## 5. Immersion

### 5.1 What changes
- **No silent immersion from Upright acts.** Today every digestion gain also adds 1–3 hidden immersion, which makes immersion a flat tax nobody can play around.
- Immersion now comes from:
  - Reversed acts **[kept]**;
  - Overflow past the healthy pacing **[kept]**;
  - **taboos** (§6);
  - **the high-Sequence pull** (§8).
- **The bell curve stays [kept].** A Beyonder deep in the role digests faster, up to a point, and then collapses. That's the canon temptation and a good gameplay dial.

### 5.2 Remember you're only acting [C → A]
Ways to bring immersion down, each one already in the mod:
- **Cogitation** (`SanityUtil`) lowers immersion while held.
- **Sleeping in your own bed:** you wake up as yourself.
- **Off-role time:** a stretch spent near allies, with no Reversed act, slowly lowers it.
- **Anchors:** from Sequence 4 (§8, and [[Faith Overhaul - Prayers and Anchors|Faith]]).
- **Natural decay** **[kept]**.

### 5.3 What high immersion does
- **Above the danger line: sanity drain [kept]** and no passive digestion (§3.1).
- **Role bleed [A]:** near the top, the role starts to act **for** you. For example, a Sequence's own passive or toggle switches itself on at a bad moment; the pathway spec decides which. This is canon's "your abilities run out of control", and it's a warning before the sanity collapse.
- **Loss of control at low sanity [kept]**, through `LossOfControlHandler`.

---

## 6. Taboos

Canon gives some roles prohibitions: a Spectator never spies and never takes the stage, a Telepathist never acts against logic, a Seer shows no arrogance, a Prisoner holds back desire.

**Taboo** is a third entry kind beside Upright and Reversed [A]:
- **Effect:** breaking it costs a little digestion and adds immersion.
- **Count:** 0–2 per Sequence, only where canon or the role clearly forbids something. Most Sequences have none.
- **Visibility:** shown in the Acting tab once broken, as `Taboo: <description>`, so the player learns the rule the hard way, once.
- **Difference from Reversed:**
  - a Reversed act is the role's shadow, played too hard;
  - a taboo is acting **against** the role.

---

## 7. Advancement

### 7.1 Drinking [kept + reworked]
- You can always drink the next potion. Rituals still gate Sequence 5 and up (`Gate.ADVANCE`).
- **Fully digested:** the advance is safe.
  - At Sequences 9–8, canon says advancing is nearly hands-free.
  - From Sequence 7–6 the body changes, and the advancing window keeps its cogitation backlash **[kept]**.
- **Not fully digested:** the outcome depends on how much is left undigested, plus your sanity, immersion and Remnant.

### 7.2 Tiered outcomes [A]
This replaces "success = digestion %, else die".

| Undigested share | Outcome |
| --- | --- |
| Small | **Backlash:** you advance; spirituality leaks and sanity takes a hit. |
| Moderate | **Remnant:** you advance, but carry the undigested remainder as a Remnant (§7.3). |
| Large | **Loss of control roll:** a real chance to die and leave a Fallen persona **[kept]**. On survival you advance with a heavy Remnant. |
| Overwhelming, or with an existing Remnant | Loss of control is very likely. |

Modifiers on the roll:
- **Lower risk:** sanctified ground **[kept]**, a Blessed status with your god ([[Faith Overhaul - Prayers and Anchors|Faith]] §9), a Grasped principle.
- **Higher risk:** high immersion, low sanity, an undigested extra characteristic.

### 7.3 Remnant [C]
Canon: undigested power leaves lingering effects, and a characteristic taken from a dead Beyonder still has to be digested.
- A Remnant is the old Sequence's undigested remainder, now carried into the new Sequence.
- **New digestion pays off the Remnant first.** While a Remnant remains:
  - **Lingering effects:** pathway-flavoured whispers, flickers and sounds, client-side only, through `ClientUtil` (canon's Nightmare example: memory and dream blur);
  - spirituality leaks a little;
  - the next advance treats you as far less digested than you are.
- The same Remnant slot holds the excess from accommodating an extra characteristic. On `overhaul`, that excess is already the `UNDIGESTED` trait in §13 of the framework, so the two share one meter instead of two systems.

### 7.4 Removing the global switch
- Once §3.1 and §9 exist, no pathway sits at 0 digestion, and the master switch can default to **on**.
- Keep the config for servers that want potions to always work.

---

## 8. High Sequences

| Sequences | What acting does there |
| --- | --- |
| 9–5 | Everything above. Acting is the main road. |
| 4 (Demigod) | **The previous holder's imprint [C].** If you drank with a characteristic taken from a slain Beyonder (the characteristic item, not a fresh potion), that holder's imprint is in it. Acting that matches **their** last role digests faster ("talent"), but every such gain also adds immersion: you're becoming them. Anchors start to count here. |
| 3–2 | **Godhood pull [C].** Immersion rises slowly on its own, all the time. Acting can't lower it; only Anchors, Cogitation and sleep can. An unanchored Saint/Angel feels the pull build. |
| 1 | Same pull, stronger. The apotheosis rite reads immersion: a deeply immersed Sequence 1 risks the godhood taking over during the rite. |
| 0 | **Never fully digest [C].** Digestion stops at a cap short of full. Past the cap, Upright acts **feed control instead**: each one lowers immersion a little (accommodating the godhood instead of becoming it). Reversed acts at Sequence 0 are especially dangerous. |

The Sequence 4 imprint needs the characteristic item to remember its last holder (name and pathway). On `overhaul`, the Characteristics ledger already stores `source`, so this fits there.

---

## 9. The universal baseline

Canon premise: once you reach a Sequence, you already have every power its acting needs. That gives a baseline every pathway gets for free, so no pathway is stuck at 0 even before it's authored [A]:

| Baseline entry | Kind | Notes |
| --- | --- | --- |
| Use one of this Sequence's own abilities in a real fight (a hostile is near, and it hits or helps) | Upright, once per ability per fight | Rewards learning the kit |
| Win a fight against a stronger or higher-Sequence foe | Upright | Stakes multiplier applies |
| Survive a dangerous situation using your powers | Upright | Low HP, then recover |
| Attack the harmless with your powers | Reversed | |

- Baseline entries pay **far less** than authored ones and are hidden once the Sequence has its own table.
- The authored table always wins.

---

## 10. Authoring a pathway's acting

Template for each Sequence in the pathway specs. The Sailor and Apprentice tables already match it, apart from the new rows.

| Field | Rule |
| --- | --- |
| **Principle** | One sentence. [C] where the wiki's List of Acting Principles has one, else [O] from the Sequence name. |
| **Upright** | Three or more acts that express the principle, not the surface. At least one should pay more against stronger targets. |
| **Reversed** | Two or more: the role played too hard (the shadow). |
| **Overflow** | Optional: a healthy act that turns compulsive past its pacing. |
| **Taboo** | 0–2, only where the role clearly forbids something. |
| **Pre-acting** | Which Upright acts can bank before drinking (default: all of them). |
| **Remnant flavour** | What lingering effects look and sound like for this Sequence. |

Canon principles to use first (wiki list): Seer, Clown, Magician, Faceless, Marionettist, Bizarro Sorcerer, Scholar of Yore, Miracle Invoker; Spectator, Telepathist, Psychiatrist, Dreamwalker; Seafarer, Wind-blessed; Hunter, Provoker, Pyromaniac; Apprentice, Trickmaster, Scribe; Secrets Suppliant; Warrior through Glory; Assassin through Catastrophe; and the Prisoner, Lawyer and Beast Tamer entries.

**Glory has two canon directions** (glorify yourself, or glorify others). This works like the Prisoner Temperance/Indulgence routes **[kept]**: a pathway may give a Sequence two routes, and the route you digest more of shapes a small buff. That stays a per-pathway option, not a shared system.

Triggers should come from framework events (E5) and the trigger registry (E11) on `overhaul`, so no pathway needs hand wiring in the event classes and nothing scans per tick.

---

## 11. Feedback

| Moment | Feedback |
| --- | --- |
| Ordinary gain | No chat line. A soft, pathway-themed sound, and a thin digestion sliver that briefly fills under the hotbar. |
| First trigger of an entry | The entry unlocks in the Acting tab, with a short action-bar line ("Something settles: <entry>"). |
| Milestones (a quarter, half, three quarters, full) | One line, a sound, and a small one-shot FX on the Beyonder. |
| Grasp | A distinct moment: a short sound, the principle line on screen, and a one-shot FX. |
| Reversed or taboo | No message (the player shouldn't be told they're slipping). Immersion shows in the Acting tab, and role bleed is the warning. |
| Remnant | The lingering effects themselves. The Acting tab shows a "Remnant" bar. |
| Potion tooltip | Holding your next potion: one line, "It would settle" / "Your body isn't ready" / "It would tear you apart", with no numbers. |

- All of this goes to the acting player only (no messages to targets).
- Every number stays out of player-facing text; the Acting tab uses bars.
- The per-gain console log goes behind a debug config.

---

## 12. Interactions

| System | Interaction |
| --- | --- |
| [[ability-framework-v2]] §13–14 | Digestion feeds `Snapshot` curves; accommodation excess shares the Remnant meter; gain goes through `Rules.acting()` |
| [[Faith Overhaul - Prayers and Anchors|Faith]] | Anchors lower immersion from Sequence 4; the Blessed get a safer advance; devotion rises with acting in the god's pathway **[kept from that spec]** |
| [[Dual+ Beyonders Design|Dual+]] | Each held pathway digests its own Sequence; mixing madness is never digested by acting (that spec's rule); the Remnant is per pathway |
| Characteristics ledger | The Sequence 4 imprint reads the entry's `source` |
| Factions | Sanctified ground and holy-war multipliers **[kept]** |
| Divination | Divining your next formula reveals its principle (§3.4) |
| Sin-Bearing | Immersion and sanity loss land through the central helpers, so Sin-Bearing can still redirect what it covers |
| Mobs | Passive digestion only; no Upright/Reversed tables |

---

## 13. Fixes carried along

These are small bugs found while checking `factions`. Fix them with the rework, not as design:
- KILL and HURT entries also fire for the **victim**. The generic `ActingClass.kill` doesn't filter for the attacker. Make the factory attacker-only by default.
- Chat spam on every fractional payout (replaced by §11).
- The `Loss of Control` config comment describes behavior the code doesn't have.
- `TrickmasterSequence`: its decay comment says 5 minutes; the value is 1 minute.
- `LossOfControlHandler` resets acting data twice.
- At 100% digestion, immersion stops rising but still drains sanity. It should keep working normally: a fully digested Beyonder can still over-act.
- Per-entry bookkeeping prefixes are hand-listed for death copying. Store them with the acting data instead, so a new pathway can't forget.
- Warrior, Bard and Prisoner wiring in the event classes moves onto framework events (§10).

---

## 14. Build order

1. **Floor:** passive trickle, the universal baseline (§9), victim-side KILL fix, quiet feedback (§11). After this the switch can default on.
2. **Advancement:** tiered outcomes and the Remnant (§7). Merge the Remnant with the `UNDIGESTED` excess on `overhaul`.
3. **Principle:** Grasp, diminishing returns, the stakes multiplier, taboos (§3.3, §4, §6).
4. **Immersion rework:** remove the silent gain; add the ways down and role bleed (§5).
5. **Pre-acting and potion tooltips** (§3.4, §11).
6. **High Sequences:** the imprint, the godhood pull, the Sequence 0 cap (§8). This one waits on Faith anchors.
7. **Per-pathway tables:** each pathway spec fills §10's template as its pass lands. Canon principles go first.

---

## 15. Owner questions

1. **Default switch:** turn acting on by default once step 1 lands?
2. **Passive pace:** roughly how many in-game days should Sequence 9 take on the trickle alone? (Suggested: enough that acting is clearly worth it, but a builder who ignores it still advances eventually.)
3. **Death on failure:** keep death + Fallen persona for the "large" tier only (proposed), or keep today's die-on-any-failure?
4. **Grasp:** require every Upright entry, or most of them? (Some entries are situational, like a thunderstorm at sea.)
5. **Silent immersion:** OK to remove it (§5.1)? It makes immersion purely a consequence of choices.
6. **Sequence 4 imprint:** does a Fallen persona from a previous holder ever **revive** through a deeply immersed new holder (canon allows it), or is that too punishing?
7. **Taboo visibility:** reveal a taboo only once broken (proposed), or show it from the start as a warning?

---

## 16. Risks

- **The trickle can make acting optional.** If it's too fast, nobody acts. Tune the trickle against authored payouts in playtest.
- **The Remnant could stack into a death spiral** if players chain early advances. The "overwhelming" tier is the brake; check that it reads clearly in the tooltip.
- **Role bleed can feel like a bug.** It needs a clear tell (a sound and FX of the role "taking over") so players read it as immersion.
- **Diminishing returns on every entry** could punish pathways whose role really is repetitive (Warrior drilling). Those entries use a gentler curve, set per entry.
- **The baseline must stay weak**, or unauthored pathways out-digest authored ones.
