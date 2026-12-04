---
title: Divination Overhaul - The Art of Asking
status: idea
date: 2026-10-14
branch: factions
tags: [lotmcraft/suggestion, lotmcraft/divination, lotmcraft/factions]
---
# Divination Overhaul: The Art of Asking

A proposal for divination as **one system** instead of one Locate feature plus a pile of separate items. Nothing here is implemented.

> [!important] Design principle: build the world, don't recreate the novel
> The novel is our **rulebook**, not our **script**. We keep how the mysticism *works*, and we're free to invent everything that grows from those rules: new tools, new rituals, new places, new uses, and new reasons for players to need each other.
>
> **The rules we never break** (these are what make it feel like Lord of the Mysteries):
> - Divination reaches into the spirit world, and the answer comes back as a **symbol** that has to be interpreted. It is never a plain fact on a screen.
> - It is **never free and never all-powerful**. It costs spirituality and sanity, and it fails against powers far above you.
> - **Asking is noticed.** Strong beings can feel it, follow it back and punish it.
> - **Where the answer comes from decides the risk.** Your own spirituality is safe but limited, calculation is slow but steady, and asking someone else is powerful but has a price.
>
> **Everything else is ours to invent.** If an idea follows those rules and makes the world richer, it belongs here even if the novel never had it: per-world symbols, thin places, echoes, the Diviner's Journal, divination contracts. If an idea breaks a rule, it doesn't belong, however canon its name. Canon characters, organizations and artifacts are **inspiration and presets**, never a fixed list, and every server should end up with its own diviners, oracles and secrets. Same principle as [[Faction Overhaul - Faction Types]].

Labels: **[C]** canon, **[A]** canon idea adapted to Minecraft, **[O]** original LOTMCraft content.

Sources: [[Divination Art]], [[Divination (Mod)]], [[Seer Pathway Implementation Draft]], `divination/readme_divination_rework.md` in the repo.

---

## 1. The idea in one picture

Today, divination is one question ("where is X?") asked one way. In this proposal **every divination is the same act** built from five parts. Every tool, ritual, pathway power and faction upgrade just changes one of them.

```mermaid
flowchart LR
  Q[Question<br>what you ask] --> M[Method<br>how you reach the spirit world]
  M --> L[Link<br>what ties you to the subject]
  L --> S[Setting<br>when and where]
  S --> G{The Gate<br>your Divination vs their wards}
  G --> R[Revelation<br>a symbol to interpret]
  G --> E[Echo<br>the mark your asking leaves]
```

- **Question:** one of six categories (§2). *Locate* is one category among them, not the whole system.
- **Method:** the tool or practice: rods, pendulum, cards, crystal, astrolabe, mirror, dream (§3). A method is good at some categories and poor at others. Methods are not separate features.
- **Link:** what connects you to the subject: sight, a name, a belonging, their blood (§4).
- **Setting:** moon, hour, place, ritual, your own state (§5).
- **The Gate:** the existing Divination vs Anti-Divination check. It stays the one judge of every reading (§6).
- **Revelation:** always symbolic, with a **clarity** you learn to read (§6).
- **Echo:** every reading leaves a trace on the subject, and the subject can follow it back (§7). This makes divination a **conversation**, not a free scan.

What already exists (unlock, channeling, focus, upkeep, the gate, backlash, bubbles, threads, Spirit Vision, cutting threads, perception corruption) stays and becomes the shared core.

---

## 2. Questions: six categories

The divination menu gets **one tab per category**. Inside a tab you pick a subject; the method you're holding decides how well it goes.

| Category                    | The question             | Subjects (examples)                                                                                                                                                                                         | Revelation                                              |
| --------------------------- | ------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------- |
| **Locate** [kept, expanded] | *Where is it?*           | blocks, biomes, structures, POI, entities, players (all exist) **+ new:** a lost item, a named belonging, Beyonder characteristics, potion ingredientI , Sealed Artifacts, a death spot, the nearest danger | the thread                                              |
| **Reveal** [new]            | *What is it? Who is it?* | a person (their pathway symbol, rough strength, a disguise or false name), an item (cursed? who made it? a Sealed Artifact's drawback), an ingredient (genuine or spoiled), a place (warded? whose?)        | symbols: cards, sigils, an omen                         |
| **Trace** [new]             | *What happened here?*    | a place (who passed, who fought, who broke in), a corpse or death spot (who killed them), an item (where it came from, who held it), a ritual's remains                                                     | a vision of the past, fading with time                  |
| **Foresee** [new]           | *What is coming?*        | yourself (danger tonight, a **potion's risk before you drink it**), a person (pending fortune or misfortune), a place (an ambush, a world event), the weather and moon                                      | an omen                                                 |
| **Counsel** [new]           | *Should I? Is it true?*  | a yes/no choice from templates: "is this person lying to me?", "is this deal safe?", "is this path dangerous?", "will this ritual work?"                                                                    | a feeling: yes, no, or unclear                          |
| **Ward** [kept, expanded]   | *Keep them from asking.* | yourself (the bubble, exists), an item, a place, your faction's land, a **trap** for whoever asks, a **false answer** you author                                                                            | none: this is anti-divination as part of the same craft |

Why these six: each is a different relationship to time and truth (where now, what now, what before, what next, is it so, keep it hidden). Every canon method and every power on the [[Divination Art]] list fits into one or more of them, and so does every faction need in §9.

**Ward belongs in the menu** because canon diviners are also the best at hiding [C], and because it puts the counterplay to every category in one place.

---

## 3. Methods: how you reach the spirit world

A method is the **channel**. Each one is an item or station (or a state, for dreams). Every method works for several categories, at different strengths. Holding no method is "bare hands" (exists): it works for everything, badly.

| Method                            | Locate | Reveal | Trace | Foresee | Counsel | Character                                                                                            |
| --------------------------------- | ------ | ------ | ----- | ------- | ------- | ---------------------------------------------------------------------------------------------------- |
| **Dowsing Rods** [C]              | ★★★    | ·      | ★     | ·       | ·       | Direction only. Cheap, honest, nothing else.                                                         |
| **Spirit Pendulum** [C]           | ★★     | ·      | ·     | ★       | ★★★     | Yes/no and direction. Clockwise is yes [C].                                                          |
| **Cards** (tarot or any deck) [C] | ·      | ★★★    | ★★    | ★★      | ★       | Symbols. Fixed meanings, so even weak diviners get something [C].                                    |
| **Crystal / Scrying Bowl** [A]    | ★★     | ★      | ★★★   | ★       | ·       | Images. Best at showing what happened somewhere.                                                     |
| **Astrolabe** [C, exists]         | ★★     | ·      | ·     | ★★★     | ★       | Calculation, not spirituality: slow, safe, works at range, ignores bubbles but not true concealment. |
| **Mirror** [C]                    | ★★     | ★★     | ★★    | ★★      | ★★      | Someone else answers. Strong, ignores your skill, and has a price (§3.2).                            |
| **Dream** [C, reworked]           | ★      | ★★     | ★★    | ★★      | ·       | Not an item: a state you enter. Several questions in one session (§3.1).                             |

Better materials make a better tool (a gold pendulum vs an amethyst one, a hand-painted deck vs a cheap one) [O]: they raise clarity, not raw power. Tools **wear**: each reading has a small chance to dull the tool, and a night under the moon restores it. That keeps tool crafting relevant without new numbers to grind.

### 3.1 Dreams: the method that needed the most work
A dream is a **session in the spirit world**, not a single question.

- Sleep in a bed or enter **Cogitation** (exists) with a question set. Your body stays behind, asleep and **vulnerable**. You wake as a projection in a muted, foggy version of where you are [A], built on the existing Spirit World layer and traversal.
- In the dream you can ask **several questions** back to back, cheaper than awake. Answers come as things you see: a Locate is a path of footprints; a Trace replays faint figures where something happened; a Foresee shows an omen in the sky.
- **Questioning the dead** [C] happens here: spirits linger at death spots in the dream, and you can ask one *who killed you* or *where is your body*.
- The dream ends when the night ends, when your spirituality runs out, or when **your body is hurt** (you wake with a jolt and lose the rest).
- Risk: other dreamers and strong Beyonders with Spirit Vision can **see you** in the spirit world, and meeting something far stronger corrupts you (readme §9). Dreams are the stealthiest method to the outside world and the most exposed inside.

### 3.2 Mirrors: asking a third party
The answer comes from someone else, so your own skill barely matters and the **price** does [C].
- **Ask a named power:** speak a player's **honorific name** (the mod already has honorific names) into a mirror. That player gets the question and can answer, ignore it, or **reach through**: whisper, curse, corrupt, or briefly look out of your mirror. Strong players and church patrons become real oracles.
- **Ask whatever answers:** a true, strong answer, plus a rolled price that grows with how dangerous the question was: corruption, sanity loss, a curse state, or something that climbs out of the mirror [C].
- **Ask a canon or absent god:** always safe, almost never answered. Flavor, and the reason churches allow it.
- Prices go through the central helpers (`BeyonderUtil.addCorruption`, `SanityUtil.decreaseSanity`, `States.apply`), so Sin-Bearing still works.

---

## 4. Links: what ties you to the subject

The stronger your link to the subject, the better the gate goes for you. This replaces "type a name and hope" with something players **gather** [C: diviners use hair, blood and belongings].

| Link (weakest → strongest) | Example                                                                     |
| -------------------------- | --------------------------------------------------------------------------- |
| **None**                   | "the nearest diamond ore", "any danger nearby"                              |
| **Name**                   | a player's name, an item's name                                             |
| **Place**                  | standing where they were, their bed, their death spot                       |
| **Belonging**              | an item they crafted, held or wore                                          |
| **Body**                   | their blood (a vial filled by hitting them), hair, a dropped characteristic |
| **Sight**                  | they're in front of you                                                     |
| **True name** [O]          | their honorific name, if they have one: powerful, and they always feel it   |

- A good link can **beat a ward that would stop a name**. The defender's counterplay is to leave nothing behind: burn belongings, clean up blood, avoid being seen.
- Items remember their **last few holders** (a small data component) [O]. That one rule powers Belonging links, Trace on items and Reveal "who made this".

---

## 5. Setting: when and where

The setting nudges clarity and cost. None of it is required; all of it is worth learning.

- **Moon** (moonlight already boosts Divination): full moon helps, new moon hurts.
- **Hour:** night helps every spirituality method. The Astrolabe needs open sky.
- **Ritual** [C]: casting at the **ritual table** (exists) with candles and offerings is slower and costs materials, but raises clarity and lowers backlash. Big questions (a Foresee about a whole region, a Trace far back in time) need a ritual.
- **Thin places** [O]: spots closer to the spirit world: old battlefields (many deaths in one area), Divine Kingdoms, a faction patron's shrine, the deep ocean, ancient structures. Divination there is clearer and dreams go deeper. Thin places come from **what players do** (deaths, worship) as well as from worldgen, so the map grows its own lore.
- **Your state:** low sanity muddies every reading; acting in line with your pathway sharpens it.

---

## 6. The Gate and the Revelation

### One judge for everything [kept]
The existing gate (Divination ÷ Anti-Divination, five bands, Sequence gap scaling the backlash) judges every category and method. Method, link and setting only **move your effective Divination** before the check. Canon's rule of thumb ("divination fails against powers two or three Sequences above you") is already what the gate does.

### Clarity: four levels instead of pass/fail [C]/[O]
Canon readings are symbols and can be misread. Every revelation comes at one of four clarity levels, set by how well you passed the gate:

| Clarity   | What you get                                                                                                                         |
| --------- | ------------------------------------------------------------------------------------------------------------------------------------ |
| **Murky** | Something, possibly false, and it **looks the same as a true answer**. The only tell is how it feels (a weak swing, a blurred card). |
| **Vague** | True but partial: the right direction but not the place, the right card but reversed.                                                |
| **Clear** | True and complete.                                                                                                                   |
| **Lucid** | True, complete, and one extra detail you didn't ask for.                                                                             |

The player sees the **feel** (how strongly the pendulum swings, how sharp the image is), never the word "Murky". Experienced diviners learn to distrust weak signs. This one rule replaces many separate pass/fail checks.

### The Diviner's Journal [O]
Revelations are symbols: a card, a sigil, an omen. A **journal** item records every symbol you receive. When a symbol is **proven** (you followed the reading and it was right), the journal writes down what it meant. New diviners get raw symbols; veterans read fluently. Symbol meanings can be **rolled per world** (which card means which pathway, which omen means which danger), so knowledge is earned on each server and can be **sold**.

---

## 7. Echoes: divination as a conversation [O]

The part that ties the whole system together. Today the defender is told about some failures, and strong watchers can cut threads. This makes that general:

- **Every reading leaves an echo** on its subject (a player, an item, a place) for a while. The bigger the question, the louder the echo.
- **Sensing:** the subject may feel it: a chill, "someone is asking about you" (Spiritual Intuition [C], scaling with *their* Divination). A strong ward tells them more.
- **Following it back:** anyone who has the echo in front of them (the subject, or a diviner standing on a divined place) can ask **"Who asked?"** as a Trace question, with the echo as the link. A good result names the diviner, or gives a thread back to them.
- **Ward traps** answer echoes automatically: backlash, a false answer, or a thread back to the asker.

Every divination now has a cost beyond spirituality (asking can get you found), the defender has something to *do* besides having stats, and the canon feeling of "I felt someone spying on me" is built in. It folds the existing thread cutting, defender messages and perception corruption into one idea.

---

## 8. Ward: hiding as a craft [kept, expanded]

Anti-divination stops being only a passive stat and a bubble:

- **Personal ward:** the bubble (exists): on, off, hidden.
- **Warded items** [O]: a pouch or box whose contents can't be Located or Traced. Smuggling, hidden Sealed Artifacts, a pirate's treasure.
- **Warded places** [O]: a ward stone, or a faction upgrade over claimed chunks (§9). Divination into the area is muddied; Trace there returns nothing.
- **Traps** [O]: a ward that answers the asker (backlash, a thread back, an alarm for the owner).
- **False answers** [C]/[O]: authoring the revelation someone else gets. Low level: a decoy thread. High-level pathway powers do it properly: Seer **Fog of History** (they find where you *were*), Seer **"I am not here"**, Monster **False Prophecy**, Door **Concealment Authority**, Secrets Supplicant **Shadow of Concealment**. They all plug into **one step after the gate** that may swap the answer, instead of each being special-cased.

---

## 9. Factions: divination builds the world

Divination becomes the **information economy** between factions (see [[Faction Overhaul - Faction Types]]):

| Faction type            | Uses divination to                                                                                                                                                    | Defends against it with                                                                                    |
| ----------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------- |
| **Church**              | Run an **oracle**: a shrine where members ask the patron (a player) through a mirror, and the patron answers. Can forbid mirror divination of other gods on its land. | Sanctified land (a ward over claimed chunks); the patron's honorific name is only heard from the faithful. |
| **Secret Organization** | Spy: Reveal codenames, Trace meetings, Foresee raids.                                                                                                                 | A **ward network** progression track; an echo on any member alerts the whole org; false answers.           |
| **Pirate Crew**         | Locate wrecks, treasure and rich ships; Foresee storms at sea.                                                                                                        | Warded chests and ships, so stolen loot can't be Traced.                                                   |
| **Adventurer Band**     | Take **divination contracts**: find a person, an item, a killer. The result goes to the client.                                                                       | —                                                                                                          |

Factions also get:
- **Diviners as a profession** [O]: any reading can be done *for* another player, who receives the revelation. This is also the Seer's acting [C: help others read revelations].
- **Faction augury** [O]: an upgrade that pools members' journals, so proven symbols are shared inside the faction.
- **Exposure rules for secret orgs** (answers the faction doc's open question 7): Counsel can tell *whether* someone is in a hidden org; Reveal at Clear tells *which symbol* the org uses; only Lucid, or a Trace of a meeting place, gives a name. No single reading ever reveals a member list.

---

## 10. The world it touches (without breaking it)

Divination should reach every system the mod has, so it is *useful*, not a side menu:

- **Potions and advancement:** Foresee "will I lose control if I drink this?" gives an honest but symbolic read of your digestion and corruption. Reveal checks whether an ingredient is genuine. Locate finds ingredients and characteristics. **This is what makes every Beyonder care about divination.**
- **Sealed Artifacts:** Reveal their drawback before you touch them; Locate the ones in the world.
- **Death and loss:** Trace who killed you; Locate your own death spot; question the dead in dreams.
- **The Monster luck system:** Foresee reads pending fortune and misfortune events, which already exist.

Lines it must not cross:
- **No exact coordinates of players** except at Lucid against a weaker target (today's Divination 20 plus breach rule).
- **No free information:** every reading costs something (spirituality, sanity, tool wear, an echo).
- **No reading through** true concealment, Psychological Invisibility at Seq 1–0, or a Wanderer+ Apprentice (kept).
- **Shadow World and allies** are respected by every subject list and every echo.

---

## 11. Who is good at what

Everyone who can divine can use every method. Pathways have **affinities** that lower cost and raise clarity, and some get powers no tool can give.

| Pathway (mod)        | Affinity                               | Unique to them                                                                      |
| -------------------- | -------------------------------------- | ----------------------------------------------------------------------------------- |
| **Seer**             | all methods, best clarity              | reading for others costs less; at high Sequence, authors false answers about itself |
| **Apprentice**       | Astrolabe, Locate                      | longest range; Door ignores wards (exists)                                          |
| **Mystery Pryer**    | all methods, a little weaker than Seer | Trace reaches further back in time                                                  |
| **Monster**          | Pendulum, Foresee                      | always senses echoes; reads luck events                                             |
| **Reader**           | Cards, Reveal                          | at Seq 4 (Prophet), Foresee without a tool                                          |
| **Assassin**         | Mirror                                 | the mirror's price is lower                                                         |
| **Corpse Collector** | Dreams, Trace on the dead              | questions the dead while awake                                                      |
| **Others**           | none                                   | —                                                                                   |

---

## 12. Build order

Each step is playable on its own and builds on the last.

1. **The frame:** the six tabs, Question × Method × Link through the existing gate, the four clarity levels. Move Locate into its tab, and bring the disabled information questions back as **Reveal** and **Counsel**.
2. **Methods:** Pendulum, Cards, Rods as focus items with their category strengths (the focus check is already one helper, `BeyonderUtil.hasDivinationFocus`).
3. **Links:** item holder memory, blood vials, honorific names as true names.
4. **Echoes:** the trace on subjects, the "someone is asking" cue, "Who asked?" as a Trace question.
5. **Trace and Foresee:** recent-event memory for places and items; potion risk; luck reading.
6. **Ward expansion:** warded items and places, traps, the false-answer step.
7. **Dreams** on the Spirit World layer, then **Mirrors** on the ritual table and honorific names.
8. **Journal, thin places, factions** (oracle, contracts, augury, ward networks).

Code rules: entity lookups through `BeyonderUtil.getEntitiesNearby` and friends; afflictions through the central helpers; new persistent tags into `WorldTags` + `BeyonderUtil.removeTags`; client screens through `ClientUtil`; player-facing text short and without numbers.

---

## 13. Open questions for the owner

1. **Murky answers:** OK that a weak reading can be false and look true, with only its feel as a warning?
2. **Per-world symbols:** roll card and omen meanings per world, or fixed meanings everyone learns once?
3. **Echoes:** how loud by default? Should a failed reading always be felt, and a successful one only by strong defenders?
4. **Mirrors and players:** can anyone ask a player through their honorific name, or only that player's faithful?
5. **Item memory:** remember holders on every item (simple, touches everything) or only on crafted and special items?
6. **Dreams:** should your projection be attackable in the dream, or only seen?
7. **Thin places:** created by players' actions only, by worldgen only, or both?
8. **Potion Foresee:** how honest should it be? It could make advancement much safer.
