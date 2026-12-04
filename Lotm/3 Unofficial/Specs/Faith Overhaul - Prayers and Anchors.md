---
title: Faith Overhaul - Prayers and Anchors
status: proposal (not approved, no code changed)
date: 2026-10-23
branch: factions
aliases: [Faith Rework, Prayer and Anchors, Faith System v2]
tags: [lotmcraft/spec, lotmcraft/faith, lotmcraft/factions]
related: ["[[Faction Overhaul - Faction Types]]", "[[Divination Overhaul - Divination Methods]]", "[[Cosmos and Astral World - Plan]]", "[[Sailor Pathway Rework - Walking Calamity]]", "[[Apprentice Pathway Rework - The Thousand Doors]]", "[[Seer Pathway Implementation Draft]]", "[[Bard Pathway (Mod)]]", "[[Anchor]]", "[[Honorific Name]]", "[[Boon System]]"]
---
# Faith Overhaul: Prayers and Anchors

A design pass for faith in LOTMCraft. It was checked against the `factions` branch on 2026-10-23, against the canon sheets in this vault, and against the official wiki pages Anchor, Honorific Name, Tarot Club/Rituals and the church pages. This is design, not an implementation spec. Numbers are left out on purpose.

Labels: **[C]** canon, **[A]** canon idea adapted to Minecraft, **[O]** original LOTMCraft content, **[kept]** existing LOTMCraft behavior that stays.

Canon sources: [[Anchor]], [[Honorific Name]], [[Ritualistic Magic]], [[Boon System]], [[Gods]], [[Divine Kingdoms]], [[Sefirah Castle]], [[Sun Pathway]], [[Fool Pathway]], [[True Creator]], [[Mother Goddess of Depravity]].

Contents: [[#1. What exists today]] · [[#2. The core idea]] · [[#3. Systems to reuse]] · [[#4. Believers]] · [[#5. Faith, the god's side]] · [[#6. Anchors]] · [[#7. Prayer]] · [[#8. Answers]] · [[#9. The Blessed]] · [[#10. Churches]] · [[#11. Evil gods and heresy]] · [[#12. Gods and their pathway]] · [[#13. Apotheosis, kingdoms and descent]] · [[#14. Counterplay]] · [[#15. Player-facing text]] · [[#16. FX]] · [[#17. Build order]] · [[#18. Owner questions]] · [[#19. Risks]]

> [!important] Build the world, not the novel
> **The rules we keep from canon:**
> - Faith is a two-way link. A believer gives the god an **anchor**, and the god can reach the believer. [C]
> - High Sequences need anchors to stay themselves. Angels need believers; Saints get by on fewer. [C]
> - You pray with an **honorific name**. The name must point at exactly one being, or the prayer goes somewhere else. [C]
> - How far a god hears depends on its Sequence. [C]
> - Evil gods answer more readily, and their answers corrupt. [C]
> - Answering costs the god something. Blessings and Boons are never free. [C]
> - Believers can be stolen, converted or killed, and that is a real way to fight a god. [C]
>
> **Everything else is ours**, as long as it follows those rules. No canon god is pre-placed as a living player-level being. The canon names are the faces of the "absent" pathway gods until a player takes the throne (§5).

---

## 1. What exists today

Verified in code on `factions`. Full survey: `util/FaithUtil.java`, `beyonder/api/Faith.java`, `FaithPatron.java`, `world/worlddata/PatronData.java`, `util/FaithHooks.java`, `RitualUtil.java`, `ChurchRite.java`, `docs/factions/CHURCH_SPECS.md`.

| Area | State |
| --- | --- |
| Who believes | Only villagers, wandering traders and non-clone player mobs. Each holds a patron string (pathway god, invented deity or player), a devotion score and a per-player likeness. **Players never hold a faith.** |
| Faith gain | Witnessed acts only: kills, trades and ability casts seen by believers within range and line of sight. Scaled by likeness, devotion and how crowded the pathway's top Sequences are. [kept] |
| Conversion | High likeness converts an NPC to the actor's god (or the actor's church patron on church land). Devoted witnesses preach to others after a kill. [kept] |
| Faith use | **None.** The accumulated number is shown only in `/faith`, a hidden pathway-menu line and `/faction info`. Nothing spends it, nothing decays it. |
| Believer use | Bard only: White Angel ritual counts Sun believers, Incarnation of Order redirects damage to them, Servant of Faith converts. Warrior Hand of God protects believers of the sworn god. |
| Prayer | Ritual Table, three candles, an offering pair. 8 of 22 pathway gods have five fixed keyword prayers each. Anyone can pray; faith is never checked. Prayers to invented or player gods are relayed as chat with no effect. |
| Anchors | Do not exist. Losing control, corruption and sanity never read faith. |
| King of Angels / Apotheosis | No faith link. Sun's Sequence 0 believer requirement is marked as a stand-in. |
| Churches | `FactionType.CHURCH` with patron, favoured pathways, doctrine, sanctified ground, Holy War, heretic marking. Church perks do not read faith. |

**Problems found while checking** (fix in phase 0 whatever the design ends up being):
1. "battle hypnosis" prayer can never match (`getAnswer` swaps spaces for `_`).
2. The SAILOR branch of `getPrayPart` is duplicated (second copy dead); Sailor "strength" reads "Blessing of Stealth".
3. Monster "misfortune" prayer calls `setLuck` with misfortune + something; almost certainly meant to be `setMisfortune`.
4. `getAnswer` would throw for any of the 14 gods with no answers.
5. Servant of Faith, Disciple of Silence and `/faith setnpc` overwrite faith directly, skipping `FaithHooks.onBelieverChanged`, adjacency and the high-Sequence immunity.
6. `IncarnationOfOrder.rescanBelievers` scans every entity in the level and only refreshes when its cache is empty, so new believers are missed.
7. `addFaith` pushes a full capability sync on every award.
8. Dead code: hostile/animal witness rows in `likenessDeltaForKill`, `getAllowedPathwaysForFaith`, `getForbiddenPathwaysFor`, `FactionData.isOnSacredGround`.
9. Docs drift: the `faithActionBase` comment describes a Sequence tier the code does not use; `bard.json` presents Eyes of Faith and Gathering Faith as Sun-only, but the code applies them to every pathway; `warrior.json` still says "faith not yet implemented".
10. `Faith.random` depends on `NONE` being the last constant; virtual personas store only the enum, so a deity or player patron would be lost.

---

## 2. The core idea [O]

Today faith is a score. The overhaul makes it a **relationship** with two sides:

```
Believer ──(devotion, prayer, offerings)──▶ God
   ▲                                          │
   └──────(answers, blessings, punishment)────┘
```

The god's side holds two different things, and the split is the heart of the design:

| | **Faith** | **Anchors** |
| --- | --- | --- |
| What it is | What believers have *given* | Who currently *believes* |
| Kind | A spendable pool [O] | A live state, never spent [C] |
| Comes from | Witnessed acts [kept], prayers, offerings, sacrifices | Living believers, weighted by devotion; the Blessed; personal anchors |
| Used for | Answering prayers, blessings, naming Blessed, projections, apotheosis rites | Holding back losing control, corruption and madness at high Sequences |
| How you lose it | Spending it | Believers die, convert, lose devotion, or pray to a stale name |

So a god with a huge old pool but no living believers is rich and unstable; a god with a young, devoted village is poor and steady. Wars between churches stop being about damage and start being about each other's anchors, which is exactly how canon fights them.

---

## 3. Systems to reuse

| Need | Existing system |
| --- | --- |
| Believer identity, devotion, likeness, conversion, preaching | `FaithUtil` [kept, extended to players] |
| Pathway, invented and player patrons, honorific index, offering pairs | `FaithPatron`, `PatronData`, `HonorificUtils` |
| Church patron, favoured pathways, doctrine, sanctified ground, heretics | `FactionData` CHURCH, `ChurchRite`, `FaithHooks` (on prayer, believer changed, patron silent) |
| Formal prayer | Ritual Table, `RitualUtil` (to become data, as ability-framework-v2 already plans) |
| Losing control, corruption, sanity | `LossOfControlHandler`, `BeyonderUtil.addCorruption`, `SanityUtil` |
| Blessings as effects | `BeyonderUtil.applyMobEffect` and the LOTM state appliers |
| Evil-god corruption | `SeedOfFilth.Seed.plant`, `ProfaneDepravity.add` for the Great Mother; `BeyonderUtil.addCorruption` for others |
| Revelations | [[Divination Overhaul - Divination Methods]] result types |
| Faith icons | `ClientFaithDataS2C` / Eyes of Faith [kept] |
| One-shot and sustained visuals | `BeyonderUtil.playFX` / `playFXAt` / `sustainFX` / `stopFX` |

**New shared infrastructure** (flag to the maintainer):
- **Believer registry** in `PatronData`: per patron, a running tally of believers bucketed by devotion, plus the set of player believers. Updated when a faith is assigned, changed, or its holder dies or is discarded. Anchors read the tally, never scan the world. This also replaces Incarnation of Order's level scan.
- **Player faith**: a patron, devotion and "Blessed" flag stored on the player. It must survive a pathway wipe the way NPC faith keys already do (kept out of `removeTags`).
- **Prayer inbox** per god, stored server-side, so offline player gods can read prayers later [C: Sefirah Castle's "offline messages"].
- **Answer action** packet and a small Answer screen (all client code in `ClientUtil`).

---

## 4. Believers

### 4.1 NPC believers [kept]
Everything the current system does stays: assignment on join, witnessed acts, likeness, conversion by influence, preaching, the high-Sequence NPC immunity, adjacency groups. The direct overwrites are routed through the normal change path (problem 5), so every conversion updates the registry and fires the church hook.

Wandering traders believe but **do not anchor**: they despawn, so they would make anchors flicker [O].

### 4.2 Player believers [A]
Players can now hold a faith. This is the biggest missing piece: a church's members do not believe in anything mechanically today.

- **How you start believing:** joining a consecrated church makes you a believer of its patron; or you **profess** at a Ritual Table by praying with the god's honorific name and a declaration instead of a request. No church needed for a canon pathway god.
- **One god at a time** [C: "no other gods before me"; recommended]. Professing a new god drops the old one. Apostasy is visible to the old god (§8 Smite) and strips any Blessed status.
- **Devotion** works as for NPCs and rises with prayer, offerings, church services and acting in the god's pathway. It falls with apostate acts against your own church (killing its believers, desecrating its ground).
- **Players weigh more than NPCs** as anchors. A god's single devoted Beyonder follower anchors like a village.
- **What a believer gets:** prayers that can actually be answered, church perks, and a god who can find them. **What it costs:** that same god can find them, read their prayers, and punish them.

### 4.3 Believing in a pathway god you belong to [C]
A Beyonder of a pathway does **not** automatically believe in its god. Canon Beyonders are often hunted by their own pathway's god. Faith is chosen; pathway is inherited (§12 covers what a god can do to its own pathway regardless of faith).

---

## 5. Faith, the god's side

### 5.1 Who receives faith [kept, renamed]
Every faith points at a patron. For the 22 pathway faiths the patron is **the throne of that pathway** [O]:

- While no player holds the pathway's Sequence 0, the throne is held by the **absent god** under its canon face where one exists (Sleepless → Evernight Goddess, Sailor → Lord of Storms, Bard → Eternal Blazing Sun, Savant → God of Steam and Machinery, Reader → God of Knowledge and Wisdom, Warrior → God of Combat, Planter → Earth Mother, Corpse Collector → Death, Seer → the Fool, Secrets Supplicant → True Creator, Assassin → Primordial Demoness). Pathways with no canon god show a pathway title instead. Absent gods hold believers and anchors but answer only by fixed rules (§8.3).
- The **player who reaches Sequence 0** takes the throne: the pathway's believers, anchors and future faith become theirs. Angels (Sequence 2–1) of the pathway take a small share, as today, only while the throne is empty or they are the god's Blessed [kept, current occupancy tier].
- **Invented deities** and **player patrons** from `ChurchRite` work as today: the church is how they get believers.

### 5.2 Gaining faith
- Witnessed acts [kept].
- **Prayers received** with a sacrifice [C: the sacrificial ritual]. The offering is consumed; better offerings give more. Beyonder Characteristics and Beyonder-ingredient offerings are worth the most [C: sacrifice quality ranking]. Living human sacrifice is evil-faith only (§11).
- **Church services** [O]: believers gathered on sanctified ground at a set time give a little faith each, once per day per believer.

### 5.3 Limits [O]
- **Per-believer daily ceiling**: each NPC or player can only feed a god so much faith per day. This kills villager farms (the risk the Sailor spec flagged).
- **Pool ceiling scales with anchors**: you cannot bank more faith than your living believers can justify. A god whose believers are wiped out keeps its pool but stops filling it.
- No passive decay of the pool. Decay lives in anchors, where it means something.

---

## 6. Anchors

### 6.1 What counts [C]/[A]
| Source | Weight | Notes |
| --- | --- | --- |
| NPC believers | Low each, by devotion | Traders excluded |
| Player believers | High each, by devotion | |
| The Blessed (§9) | Very high | |
| Own marionettes / avatars as believers | Highest [C] | Fool and Error Angels and above only |
| Personal anchors | Moderate, fixed | Faction members and allies who are online; strong ties, not faith [C: "stable relationships"]. They cannot be passed down and do not count at Sequence 0 |
| Believers praying to a stale honorific name | **Zero** | See §7.3 |

Anchor strength is read off the believer registry, so it costs nothing to check.

### 6.2 Anchor states [A]
Shown in the pathway menu as a word, never a number:

| State | Meaning |
| --- | --- |
| **Unanchored** | No meaningful believers or ties |
| **Thin** | A few |
| **Steady** | Enough for your Sequence |
| **Deep** | Far more than your Sequence needs |

"Enough" rises with Sequence: Saints (4–3) need very little, Angels (2–1) need real believers, a god needs a lot.

### 6.3 What anchors do
- **Sequence 9–5:** nothing. Low Sequences are held together by their potion and acting, not faith. [C]
- **Sequence 4–3 (Saints):** Steady or better gives a mild reduction to acting backlash and losing-control chance. Unanchored has no penalty. [C: Saints don't strictly need followers]
- **Sequence 2–1 (Angels):** anchors matter. Unanchored or Thin Angels gain corruption faster and roll losing control more often in the existing `LossOfControlHandler` checks. Steady is neutral; Deep gives a small edge. [C]
- **Sequence 0:** as Angels, plus **drift** [C]: with no living anchors for a long time, a god's humanity sinks. Mechanically, a long Unanchored stretch slowly raises corruption toward a cap, until anchors return.
- **Fool pathway exception** [C]: Seer needs anchors from Sequence 4 because its soul body is fragmented. Seer anchors from Tarot members and Seer-faith NPCs, as the [[Seer Pathway Implementation Draft]] already proposes.

### 6.4 Unhealthy anchors [C]→[A]
Canon gods moved from statues to emblems so that believers could not form one fixed image that rewrites them. Adaptation:
- A church may place an **idol** (a statue of the god) on its ground. Believers near an idol anchor more strongly.
- The cost: an idol-heavy god's anchors are **distorting**. While most of the god's anchors come from idol churches, they behave more like the church's doctrine than themselves. Mechanically, acting that contradicts the church's doctrine is digested more slowly, and acting that matches it more quickly. [O]
- A **sacred emblem** gives no bonus and no distortion. Most gods should pick emblems; idols are for the reckless.

This is optional (owner question 7). Without it, everything else in this spec still works.

---

## 7. Prayer

### 7.1 Two ways to pray [C]
| | Formal | Impromptu |
| --- | --- | --- |
| How | Ritual Table: god candle, self candle, offering, paper with the honorific name and the request [kept, reworked] | Recite the honorific name (chat or a prayer keybind with a saved name) [C: the Tarot Club's impromptu prayers] |
| Offering | Yes, consumed, feeds faith | None |
| Reaches | Any god whose name you know | Only gods who **allow** impromptu prayer (a toggle for player gods; absent gods never do) |
| Strength | Answers can be strong | Whispers and small favours only |

The current `PRAYER` animation plays for both.

### 7.2 Range [C]
A god hears prayers within a range set by the god's Sequence:

| God's Sequence | Hears |
| --- | --- |
| 3 | A region around them (wider for Tyrant, as in canon) |
| 2 | Their whole dimension |
| 1–0 | Every dimension |

Absent gods hear everywhere. Divine Kingdoms and church ground extend a god's range to include them [A].

### 7.3 Precision [C]
- The paper must match a god's honorific name **exactly enough to point at one being**. Today `HonorificUtils` already indexes names; the overhaul makes partial matches matter.
- **No match** → nothing answers.
- **A match that fits several beings, or a name a god has abandoned** → "**something unknown**" may answer: a random bad outcome from a small table (a curse, a shove into the Spirit World, corruption, a hostile Spirit World creature). [C: inaccurate names reach unknown targets]
- **When a god changes its honorific name**, believers keep praying the old one. Their prayers are lost and they stop counting as anchors until they are re-taught: by a church service, preaching, or the god answering one of them. [C: the god loses that anchor]
- Line counts follow canon [C]: three lines for gods (Sequence 0, or a "half-god" holding the Uniqueness), five for Sequence 3–1. A non-god using a three-line name is risky to pray to: it sometimes routes to "something unknown".

### 7.4 What a prayer carries
Request text, the praying player or NPC, location, the offering, and the believer's devotion. NPC believers also pray [O]: when a believer NPC is attacked near a church, or its village is raided, it sends a short prayer for help to its god's inbox. This gives gods a reason to protect their flock.

### 7.5 The inbox [C]→[A]
- Every player god (and every invented deity's church clergy) has a **prayer inbox**. Prayers wait there while the god is offline [C: Sefirah Castle storing prayers].
- Online gods get a soft cue, not a chat flood: a quiet sound and a counter on the Answer screen.
- Old prayers expire. A prayer answered late still counts as answered.

---

## 8. Answers

### 8.1 What a player god can do with a prayer [A]
Every answer costs **faith** and the god's own **Spirituality**. Strong answers need the god to be higher than the believer.

| Answer | Effect | Canon root |
| --- | --- | --- |
| **Whisper** | A private message to the believer | Murmurs, revelations [C] |
| **Revelation** | Answer a divination-style question for the believer (a location, a name, a warning), through the Divination Overhaul result types | Oracles [C] |
| **Blessing** | A short pathway-themed buff on the believer | Grace [C] |
| **Bestowal** | Send an item from the god to the believer's altar | Bestowment ritual [C] |
| **Projection** | Appear as a brief, untouchable image at the altar or beside a Blessed; speak, point, cast one non-damaging ability | Avatars and divine interventions [A] |
| **Smite** | Punish a believer (apostate, heretic, or simply a bad prayer): a pathway-themed affliction through the central appliers | Gods punishing their own [C] |
| **Ignore** | Free | |

Answering a believer raises their devotion. Ignoring repeatedly lowers it.

### 8.2 Invented deities [kept]→[A]
An invented deity has no player behind it, so its **church clergy** (leader and vice-leaders) answer from the deity's faith pool, limited to Whisper, Revelation and Blessing. This makes priesthood a real role.

### 8.3 Absent gods [kept, reworked]
The existing keyword prayers become the absent gods' fixed answers, extended to all 22 thrones (data, not code). Rules:
- Only believers are answered. Non-believers get nothing.
- The chance rises with devotion and offerings; it is always low [C: ordinary people rarely get a real answer].
- Absent orthodox gods are **always safe**: no corruption, no "something unknown".
- When a player takes the throne, the absent god's fixed answers stop and that player's inbox starts filling.

---

## 9. The Blessed [C]

The Blessed are a god's chosen. In canon, Derrick became the Fool's Blessed as a reward, and it carried him to Sequence 2.

- A god names a believer as Blessed at an altar or by Projection. It costs faith. A god can only hold a few Blessed at once, more at higher Sequence.
- **The Blessed get:** every prayer heard regardless of range; a faster, safer advancement within the god's pathway or an adjacent one (lower acting digestion requirement, softer advancement backlash, reusing the hooks sanctified ground already uses); the god can always locate them.
- **The god gets:** a very heavy anchor, and a host for Projection.
- **The cost** [C: Boons pull you toward the Bestower]: a Blessed slowly drifts toward the god. While the god is losing control or Unanchored, its Blessed take a share of the corruption. Revoking Blessed status is free and instant for the god; leaving the faith strips it.
- Full Boons (power without a potion) are **out of scope**. They belong to the Discord "Boon Pathways" idea and the Outer Deity work.

---

## 10. Churches (faction hooks)

The [[Faction Overhaul - Faction Types]] already left the hooks this spec needs ("on prayer", "on believer joins/leaves", "on patron changes or dies"). The overhaul fills them:

- **Members believe.** Joining a consecrated church professes its patron; leaving is apostasy unless you leave by the church's own release.
- **Church ground anchors.** Believers living on sanctified ground count with a bonus; this is what makes a church's town matter.
- **Church services** (§5.2) are the steady faith income.
- **Holy books** [C]→[A]: a signed book naming the patron's honorific name accurately and consecrated at the altar. A church that holds one re-teaches stale believers after a name change and preaches more effectively from its ground.
- **Heresy** [kept]: heretic marking now also lets the patron Smite a marked heretic who is in range, without a prayer.
- **Holy War** [kept, extended]: during a Holy War, converting or killing the enemy church's believers on their ground hits the enemy god's anchors directly. That is the canon way to fight a god [C: Combat trying to destabilise Evernight's anchors].
- **Patron dies or goes silent** [kept]: the church keeps its believers, but answers stop, and after a while believers' devotion falls. A church can rededicate to a new patron with the existing REDEDICATE rite.

---

## 11. Evil gods and heresy [C]

Evil faiths are the True Creator, the Primordial Demoness, the Mother Goddess of Depravity (the "Great Mother"), and any player god or church that declares itself one (a doctrine flag) [O].

- **They answer more often and more strongly.** Absent evil gods answer believers at a much higher rate than orthodox ones, and sometimes answer non-believers.
- **Every answer corrupts.** True Creator answers add corruption and a **taint** that lets the god track you [C]. Great Mother answers plant a Seed of Filth or add depravity through the existing chokepoints [C]. Demoness answers lean toward calamity.
- **Sacrifice.** Evil faiths accept living sacrifices for far more faith [C]. Orthodox churches can sense a nearby human sacrifice and are told where it happened; heretic marking of the sacrificer is one click.
- **Recruitment.** Evil faith believers are visible to Sequence 3+ orthodox priests as tainted (Eyes of Faith shows a mark).
- This is the risk/reward axis the world needs: an evil cult grows faster and dies harder.

---

## 12. Gods and their pathway [C]

Canon gods can reach every Beyonder of their pathway, believer or not. The Discord thread "High sequences messing with their pathway" asked for this.

A Sequence 0 player god gets **Pathway Sovereignty**:
- **Sense** every Beyonder of the pathway in the god's prayer range (a list, not a map).
- **Murmur**: whisper to one of them.
- **Press**: raise one target's losing-control chance for a while. Costs faith; cannot target someone of Sequence 2–1 who is the Blessed of another god.
- **Lift**: the reverse, for an ally or Blessed.

Gods of a pathway are both patron and threat, so this is deliberately not limited to believers. Counterplay is in §14.

---

## 13. Apotheosis, kingdoms and descent

- **Apotheosis rite** [A]: the Sequence 0 rite now reads anchors. Steady or better is safe as today; Thin raises the failure chance; Unanchored makes failure likely. The Sun's "sincere praise of a multitude" ritual reads faith from its believers, replacing the stand-in. [C: Sun Sequence 1 needs mass praise]
- **King of Angels** [kept]: no change.
- **Divine Kingdoms** [A]: a kingdom extends its owner's prayer range over itself, and believers who die there may become kingdom spirits (follow-up for [[Cosmos and Astral World - Plan]]). A kingdom whose god has been Unanchored for a long time starts to decay, as the Cosmos plan already proposes.
- **Descent** is **out of scope** here. Projection (§8.1) is the small version. Full descent belongs to the Astral World work.

---

## 14. Counterplay

| Threat | Answer |
| --- | --- |
| A god Smiting or Pressing you | Leave the faith (Smite needs you to believe or be a marked heretic). Be the Blessed of another god. Stand in another god's Divine Kingdom. Concealment and anti-divination hide you from Sense and Revelation. |
| A church farming villagers | Per-believer daily ceiling and pool ceiling (§5.3). |
| An enemy god's growing power | Convert or kill its believers, destroy its idols, steal its holy book, change the honorific name it uses into a stale one through Fool's Grafting (Seer spec) |
| Evil cults | Eyes of Faith reveals taint, sacrifices are reported, heretic marking enables Smite |
| A god who never logs in | Silent-patron hook [kept]: believers' devotion falls; the church can rededicate |
| Griefers killing a god's believers | That is intended counterplay, but church ground protection already applies, and NPC prayers (§7.4) tell the god |

---

## 15. Player-facing text (number-free)

Pathway menu: "Anchors: Steady" (replaces the hidden faith line; faith shown only as a word: "Faith: Scant / Ample / Abundant").

Hover text (one line each, per the guidelines):
- Prayer keybind: "Recite a saved honorific name to pray without a ritual."
- Answer screen header: "Prayers waiting."
- Professing: "You now believe in [name]."
- Becoming Blessed: "You are Blessed by [name]."

Pathway JSON lines to update: Bard "§x§lGathering Faith§r: believers who see you act start believing in you." (fixes the Sun-only wording); Warrior "Proxy" drops "(faith not yet implemented)".

---

## 16. FX (one-shot vs sustained)

| Event or state | Kind | Look |
| --- | --- | --- |
| Prayer heard (formal) | One-shot at the altar | God candle flares in the god's colour |
| Prayer answered | One-shot on the believer | A brief ring of the god's emblem colour |
| Blessing | One-shot | Soft light settling on the believer; reuse Sun "Faith Appraisal" motes for Bard |
| "Something unknown" answers | One-shot | Candles gutter black, a short warp |
| Projection | Sustained while it lasts | A faint, translucent figure; `sustainFX` + `stopFX` |
| Blessed | None persistent | Keep it invisible: canon Blessed are not marked |
| Smite | One-shot | Pathway-themed (Sailor lightning, Sleepless shadow) |

God colours from canon: Evernight black and crimson, Storms dark blue, Sun gold and white, Steam bronze, Earth Mother brown and green, Knowledge brass, Combat iron red, Fool grey and silver.

---

## 17. Build order

0. **Fixes** from §1, no design change. Data-drive `RitualUtil` (already planned in ability-framework-v2).
1. **Believer registry, player believers, anchors.** Professing, church membership as belief, anchor states in the menu, anchor effects on losing control and corruption. Incarnation of Order switches to the registry.
2. **Prayer rework.** Precision, range, impromptu prayer, the inbox, absent-god answers for all 22 thrones, offerings feeding faith, faith ceilings.
3. **Answers.** The Answer screen and Whisper, Revelation, Blessing, Bestowal, Smite, Ignore. Clergy answering for invented deities.
4. **Blessed and churches.** Blessed, church services, holy books, Holy War anchor damage.
5. **Evil faiths.** Taint, Seed of Filth answers, sacrifice reporting.
6. **Sovereignty and apotheosis.** Pathway Sovereignty, apotheosis reading anchors, Projection.
7. **Later, with other specs:** idols and distortion, Divine Kingdom ties, descent (Astral World), Boons.

Each phase ships on its own; phase 1 is the one that turns faith from a score into a system.

---

## 18. Owner questions

1. **One god at a time** for players? (Recommended: yes.)
2. **How hard should being Unanchored hit Angels?** A nudge, or a real threat that forces high-Sequence players into churches?
3. **Personal anchors** (online faction members): include, or keep anchors purely about believers?
4. **Should absent gods answer at all**, or only player gods?
5. **Can non-Beyonder players pray** and profess? (Recommended: yes; it is the most canon way in for a new player.)
6. **Pathway Sovereignty**: is pressing a same-pathway player's losing-control chance acceptable in PvP, or Blessed/ally-only?
7. **Idols and distortion** (§6.4): build, or skip?
8. **Canon era:** Book 1 names (seven churches plus the Fool) for the absent gods, as written here, or Book 2?
9. **Faith pool reset** on pathway change [kept today]: keep, or let a god keep its pool when it switches as a Dual+ Beyonder ([[Dual+ Beyonders Design]])?

---

## 19. Risks

- **Scope.** This touches prayer, factions, losing control, corruption and the pathway menu. The phases are cut so phase 1 alone is useful.
- **Offline gods.** A server where gods rarely log in will have churches with no answers. The clergy and absent-god fallbacks soften it; the silent-patron hook already exists.
- **Faith farming.** Covered by the ceilings in §5.3, but they need tuning on a live server.
- **Performance.** Anchors must come from the registry, never from scanning. The registry must stay correct when chunks unload (unloaded believers still count) and when entities are discarded rather than killed.
- **Persistence.** Player faith must survive pathway wipes, death and respawn. Virtual personas need the full patron string, not just the enum.
- **Text.** All current faith chat is hard-coded English; the overhaul should move it to `en_us.json`.

## Related
[[Faction Overhaul - Faction Types]] · [[Divination Overhaul - Divination Methods]] · [[Cosmos and Astral World - Plan]] · [[Seer Pathway Implementation Draft]] · [[Sailor Pathway Rework - Walking Calamity]] · [[Apprentice Pathway Rework - The Thousand Doors]] · [[Bard Pathway (Mod)]] · [[Dual+ Beyonders Design]] · [[Anchor]] · [[Honorific Name]] · [[Boon System]]
