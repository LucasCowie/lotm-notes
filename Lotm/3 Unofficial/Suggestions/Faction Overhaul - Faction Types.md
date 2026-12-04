---
title: Faction Overhaul - Faction Types
status: planned
date: 2026-10-14
branch: factions
tags: [lotmcraft/suggestion, lotmcraft/factions]
---
# Faction Overhaul: Faction Types

A proposal for turning LOTMCraft's single "faction" into several kinds of organization taken from the novels: **Churches, Secret Organizations, Pirate Crews, Adventurer Bands and Criminal Syndicates**, plus a formal **war** mechanic between them. Each type gets its own rules, a reason to exist, and a way to interact with the others. This is a design note, not a spec. Nothing here is implemented yet; the code currently only has `// SUGGESTION` comments on the `factions` branch.

Labels: **[C]** canon, **[A]** canon idea adapted to Minecraft, **[O]** original LOTMCraft content.

Canon sources: [[List of Secret Organizations]], [[Tarot Club]], [[Pirate Kings]], [[Pirate Admirals]], [[Beyonder Gathering]], [[Black Market]].

> [!important] Design principle: build the world, don't recreate the novel
> Faction types are built **around** the lore, not tied to it. The novel gives us *what kinds* of organization exist and *how they behave* (churches worship and contain, secret orders hide and scheme, pirates raid and earn infamy, adventurers take jobs). It does **not** fix *which* organizations exist on a server. Players found their own: a church of the Lord of Storms that favors the Demoness pathway, a church that worships a player who reached Sequence 0, a secret order of Error Beyonders called whatever they like. The rules stay lore-accurate (how worship, Sealed Artifacts, divination, acting and rituals work); the specifics are the players' to invent. Canon organizations are inspiration and presets, never a fixed list.

---

## 1. What exists today

Everything lives in `world/worlddata/Faction/FactionData.java` (saved with the world), and the balance numbers are in `serverconfig/lotm-server.toml` (`ServerConfigs`).

| System            | How it works now                                                                                                                                                                                                                      |
| ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Membership        | The leader creates the faction and invites players, who accept by typing YES in chat. Ranks are Leader > Vice-Leader > Officer > Member.                                                                                              |
| Allies            | Members of the same faction count as allies in `BeyonderUtil.areAllies`, so AoE abilities skip them.                                                                                                                                  |
| Territory         | Officers and above claim chunks. Territory has to stay connected and hole-free, and no claims are allowed near spawn. Rival land can be conquered. Crossing a border shows a title (Wilderness / Your Territory / Foreign Territory). |
| Treasury & upkeep | Members deposit coins into a shared pool. Every interval the pool pays a fixed amount of bronze per claimed chunk. If the pool runs dry, protection turns off.                                                                        |
| Protection        | Funded land blocks outsiders from breaking or placing blocks, using containers, setting fires and causing explosions. Members also take reduced damage from players and clones there.                                                 |
| Levels 1–10       | Bought from the treasury. Each level raises the member cap, chunk cap and damage reduction. Admins can set level 11, which has no upkeep and no chunk cap.                                                                            |
| Kill points       | Only kills of players from another faction count. The points are moved from the victim's faction to the killer's (never created), and there is a cooldown per killer–victim pair.                                                     |
| Extras            | Faction chest, faction chat, map screen, leaderboard, combat-logout handling.                                                                                                                                                         |

**The problem:** every faction is the same thing, a public guild racing for land. In the novels, organizations differ mainly in **how visible they are** and **what they want**. A church owns cities openly, a secret order hides in the gray fog, pirates own a ship and a reputation, and adventurers own nothing but their contracts. The current system fits only one of these playstyles. Players who don't want to run a nation have nothing to join.

---

## 2. The core idea: one `FactionType`, a few gates

Don't build five separate systems. Add a `FactionType` to `Faction` (saved as `"type"`; when the tag is missing it means `GUILD`, so old saves load unchanged). The rest of the code then asks the type questions at a few existing chokepoints:

| Gate            | Used by                                            | Church       | Secret Org   | Pirates        | Adventurers    | Criminals                                                          | Guild (default) |
| --------------- | -------------------------------------------------- | ------------ | ------------ | -------------- | -------------- | ------------------------------------------------------------------ | --------------- |
| `canClaim`      | claim/unclaim                                      | yes          | one hidden in-world sanctum | no             | no             | safehouse blocks, placeable inside any faction's land | yes             |
| `paysUpkeep`    | `tickProtectionUpkeep`                             | yes          | small, flat  | no             | no             | per safehouse                                                      | yes             |
| `isPublic`      | map, leaderboard, territory title, `/faction info` | yes          | **no**       | yes (infamous) | yes            | name yes; members and safehouses no                                | yes             |
| `usesCodenames` | chat, member list                                  | no           | **yes**      | optional       | no             | optional (street names)                                            | no              |
| `scoring`       | `factionKillCredit`, leaderboard                   | land + kills | influence    | **bounty**     | **contracts**  | **rackets / wealth**                                               | land + kills    |
| Max members     | `getMaxMembers`                                    | large        | small        | medium         | **tiny**       | small                                                              | by level        |
| At war (§9)     | war system                                         | yes          | funds only   | as mercenaries | as mercenaries | no                                                                 | yes             |

This keeps the faction code in one place, reuses the treasury, chest, chat and ally logic, and makes each type mostly a matter of which features it turns on and off.

**Choosing a type:** **[Decided 2026-10-15]** chosen at creation and permanent; no type changes for now.

---

## 3. Churches [C]/[A]/[O]

### Canon (inspiration, not a template to copy)
The seven orthodox churches (Evernight Goddess, Lord of Storms, Eternal Blazing Sun, God of Steam and Machinery, Earth Mother, God of Combat, God of Knowledge and Wisdom) are the visible face of the supernatural. Each one guards particular pathways, keeps Sealed Artifacts, runs official Beyonder teams (Nighthawks, Mandated Punishers, Machinery Hivemind...), and hunts heretics and evil Beyonders.

### Why a player would make one
- **To be the establishment.** You want to own a city, protect the people in it, and have the most land and the strongest defenses.
- **To specialise in a pathway.** A church built around one pathway gathers those Beyonders, and that group identity is something players enjoy.
- **To found a religion.** You name the god, write the doctrine, and decide which pathways it favors. A church can be orthodox in feel and still be entirely the server's own.
- **For the strongest territory bonuses in the game,** paid for with the highest upkeep and full public visibility.

### Gameplay
- **Patron [A]/[O]:** the founder names what the church worships. It can be anything with lore weight:
  - **A canon deity, reinterpreted.** "Church of the Evernight" is a fine name, but its favored pathways are whatever the founders pick. The novel's pairings (Evernight → Darkness, Storms → Tyrant...) are an optional preset, not a rule.
  - **An invented god.** The world isn't the novel's; a server can have its own pantheon.
  - **A player.** **[Decided 2026-10-15]** Yes, a church can take a living player as its patron. Canon gods were Beyonders who climbed to the top, and the Tarot Club worshipped one of its own members. What the deity can actually do for (or to) believers comes from a separate **faith** system: a believer has faith, and faith is what lets the deity act on them. Factions only need to leave **hooks** for church-specific behavior (e.g. "on prayer", "on believer joins/leaves", "on patron changes or dies") for that system to plug into.
- **Favored pathways [O]:** the founder picks one to three. Picking neighboring pathways (ones that can swap at high Sequence) could cost less, so the lore of pathway groups still matters without forcing a choice.
- **Doctrine [O]:** a short player-written creed shown on the church's info page. Pure flavor, but it's what makes a server's churches feel different from each other.
- **Territory:** same claim rules as today, but churches get a higher chunk cap per level. They are the land-holding type.
- **Sanctified ground [A]:** inside funded church territory, members of a favored pathway get a small acting/digestion boost. It should be modest, around a small percentage bonus to acting progress, so people join a church because it suits their pathway, not because it's mandatory.
- **Sealed Artifact vault [A]:** an upgrade to the faction chest. Sealed Artifacts stored there don't apply their negative effects to anyone. Canon churches exist to contain artifacts, so this gives them a unique job.
- **Heretic hunting [A]:** a church can mark a player or faction as a **heretic**. Killing a marked heretic pays the church from its own treasury (it posts the reward) and gives kill points. Secret orgs and pirates end up in the church's sights; that conflict drives the PvP.
- **Rituals [A]:** Sequence-advancement rituals performed in a church's territory by a favored-pathway member could get a small success bonus, tying into the existing ritual table.

### Costs and limits
- Highest upkeep per chunk, on top of what a normal guild pays.
- Always public: name, members and land show everywhere.
- **Founding [A]:** **[Decided 2026-10-15]** a church is founded by performing a **ritual that declares an entity as the church's deity** (a canon deity, an invented one, or a player). No ritual, no church. There is a **server-wide cap on the number of churches**, configurable in the server config.

### Counterplay
Secret orgs infiltrate (see §4), pirates raid church coastlines, and rival churches can go to war (see §9). Doctrinal rivalries are whatever the players make of them: two churches favoring opposing pathways, or one church declaring another's god false.

---

## 4. Secret Organizations [C]/[A]

### Canon (inspiration)
The Tarot Club, Aurora Order, Twilight Hermit Order, Rose School of Thought, Psychology Alchemists, Demoness Sect and others. The defining traits:
- **They're hidden.** Even most Beyonders don't know who belongs to them.
- **Members are anonymous to each other.** In the Tarot Club everyone uses an arcana codename and meets in Sefirah Castle above the gray fog, without seeing faces.
- **Membership overlaps.** Tarot Club members also belonged to churches, the military, nobility and pirate crews.
- **They play long-term games:** gathering formulas, ingredients, information and artifacts rather than land.

### Why a player would make one
- **For intrigue.** It's the most LOTM-feeling way to play: you can be a respected church member in public and a member of a secret order in private.
- **To avoid the land war.** A small group that wants power through information, trade and secrets rather than chunk claims.
- **Anonymity:** it's fun to know someone only as "Justice" and not find out who they are.
- **Recruiting:** a place to gather like-minded players across factions.

### Gameplay
- **Multiple memberships [A]:** **[Decided 2026-10-15]** a secret-org member can also belong to any public group (church, guild, pirate crew, adventurer band) and/or a criminal syndicate, up to three memberships total. Secret orgs and criminal syndicates are the only types that add a membership on top of a public one; full rule in §12, decision 2.
  - Allies: secret-org members count as allies to each other only while the org is "active" (see the meeting place). Otherwise a hidden membership would leak through AoE abilities that conspicuously avoid certain players.
- **Hidden [C]:** outsiders never see the name on the map, leaderboard, territory title or `/faction info`. Invites go privately, not as a chat broadcast.
- **Codenames [C]:** the leader gives each member a codename ("The Fool", "Justice", "The Hanged Man"; any name, since tarot is just the example). Secret chat and the member list show codenames, not player names. **[Decided 2026-10-15]** Whether the **leader** can see members' real names is a setting chosen **at creation**: a fully anonymous org hides real names even from its leader.
- **Meeting place [A]:** **[Decided 2026-10-15]** the org has one hidden **sanctum** that stays **in the normal world**: no extra dimension just for secret orgs. Mechanically it's a single hidden claim that never appears on the map, territory titles or `/faction info` for outsiders. Inside it, secret chat, the org chest and member trading work as usual.
- **Gatherings [C]:** the leader can schedule a **gathering**. Members get a quiet prompt and can enter the sanctum. Canon Beyonder gatherings exist to trade formulas, ingredients and information, so the org chest and Notary contracts (already in the mod) carry the trading.
- **Scoring by influence [O]:** secret orgs don't rank on the public leaderboard. They earn **influence** from things like completed Notary contracts between members, artifacts held, and members advancing Sequences. Influence could buy org upgrades (sanctum size, member cap). It is never shown publicly.

### Exposure: the counterplay
Hiddenness needs a way to be broken, or the type is just "faction with no downside":
- **Divination [C]:** **[Decided 2026-10-15]** leave **hooks** only (e.g. "is this player in a secret org / which one", "notify the org it was divined"). Divination is getting its own rework to support this, so what it reveals and at which Sequence is decided there, not here.
- **Spectator mind-reading [C]:** high-Sequence Spectators can learn memberships through their mind abilities.
- **Captured members [A]:** killing a secret-org member while they're carrying the org's token/insignia item drops it, and the item names the org. Members choose whether to carry it (it's needed to enter the sanctum quickly).
- **Exposed status [O]:** once exposed, an org's name shows publicly for a while and churches can mark it as heretic. That is the main way churches and secret orgs clash.

### Costs and limits
- No land, so no territory damage reduction and no block protection outside the sanctum.
- A small member cap: secret orgs are elite circles, not armies.
- A small flat upkeep to keep the sanctum hidden. If it lapses, the sanctum shows up like normal land and the org loses its hidden status.

---

## 5. Pirate Crews [C]/[A]

### Canon (inspiration)
Pirates in the Five Seas range from small crews to Admirals and the six Pirate Kings, often high-Sequence Beyonders captaining **Beyonder ships** (the Future, the Black Death, the Dawn). Navies and churches post bounties on them, and their reputation and bounty are a measure of how strong they are. Many Admirals are fronts for secret organizations (Admiral Hell for the Numinous Episcopate, Admiral of Blood for the Rose School).

### Why a player would make one
- **To be the villain or rogue** without having to defend a base. Pirates are mobile and live by raiding.
- **Notoriety is the score.** A huge bounty is a trophy and is visible to everyone.
- **To avoid upkeep and land politics,** with high risk and high reward.

### Gameplay
- **No land, no upkeep [A]:** pirates can't claim chunks. Their home is their **ship**: an optional "flagship" anchor (a block or item) acting as a mobile faction chest and respawn point. Moving it costs something (cooldown or coins), so it isn't a free teleport.
- **Bounty instead of kill points [C]:** every pirate has a personal **bounty**. This replaces the crew's kill points with something more personal. **[Decided 2026-10-15]** A bounty has up to three sources:
  - **Natural growth (minted, small):** it rises on its own when the pirate kills players from other factions, raids protected territory or breaks contracts. This part is created from nothing, so it's kept small and capped in the server config. It should never be the bulk of a bounty.
  - **Church bounties (moved):** when a church posts a bounty on a pirate, the reward comes out of the church's treasury. Churches are what make a bounty big.
  - **Crew backing (moved, optional):** a crew can stake its own treasury behind a member's bounty for prestige. A bigger bounty means a higher title, but the crew loses that money if the pirate is killed.
  - **Anyone** can collect it: killing a pirate pays out their bounty to the killer, even factionless players and adventurers.
  - This reuses `factionKillCredit` almost entirely. The amount comes from the bounty instead of a fixed points table, and the "victim must be in a faction" check is relaxed so bounty hunting works.
- **Titles [C]:** crew rank reflects total bounty: Pirate → Vice Admiral → Admiral → Pirate King. They're shown as public titles, and there's a cap of a few Kings per server, as in canon.
- **Raiding [A]:** pirates get a **raid window**. Spending a raid charter (coins) lets them ignore *one* protection type (e.g. container access) on an unfunded or weakly funded chunk for a short time. They can't raid fully funded high-level church land, which forces them to pick targets.
- **Front for a secret org [C]:** a pirate crew can be the public face of a secret organization (dual membership, §4), matching the Admirals in canon.

### Costs and limits
- No damage reduction anywhere and no territory protection.
- The bounty makes members targets for every player on the server.
- Losing the flagship (if it is destroyed or captured) loses whatever is stored in it.

---

## 6. Adventurer Bands [C]/[A]

### Canon (inspiration)
"Adventurer" is the Sonia Sea's word for freelance Beyonders who take bounty jobs, escort ships, hunt monsters and explore ruins. Gehrman Sparrow posed as one. Adventurer bars handle the bounty notices.

### Why a player would make one
- **To play with friends without running a nation:** no upkeep, no land, no politics.
- **Bounty hunting:** chasing pirate bounties and church heretic rewards gives a PvE/PvP income loop that doesn't need land.
- **A home for solo and duo players:** a small, cheap way to get shared chat, allies and a stash.

### Gameplay
- **Small, cheap and portable [O]:** a very low member cap, no upkeep, no claims. Shared chat, ally status and a small band chest (portable item or block).
- **Contracts [A]:** the main mechanic. A **contract board** (a block that any faction can place in its territory) lets churches, guilds and players post jobs: "kill this pirate", "bring 10 of this ingredient", "escort me to X". Rewards are paid into escrow up front. The mod already has **Notary contracts**, which could be the escrow and enforcement layer: a contract that defaults punishes the defaulter.
- **Reputation [O]:** completing contracts raises the band's reputation, which is its leaderboard score. High reputation unlocks bigger contracts and lets the band carry a **license** that waives some territory restrictions (e.g. adventurers can pass through church land without being treated as hostile).
- **Neutral by default [A]:** adventurers aren't heretics or enemies unless they attack someone. Churches can still revoke a band's license, which is the counterplay if they misbehave.

### Costs and limits
- No territory, protection or damage reduction.
- They earn only by doing work for others, so their income depends on the server's other factions posting contracts.

---

## 7. Criminal Syndicates [C]/[A]/[O]

### Canon (inspiration)
Backlund's East Borough gangs, smugglers, the underground [[Black Market]] where Beyonder ingredients, formulas and illegal Sealed Artifacts change hands, assassins for hire, and Beyonders who rob or kill for formulas. In the novels, the underworld lives **inside** the cities the churches and governments control, and survives by not being found.

### How it differs from the other "outlaw" types
| | Pirates | Secret Org | Criminals |
|---|---|---|---|
| Where they live | at sea / on the move | a hidden in-world sanctum | **hidden inside other factions' cities** |
| What they want | infamy and plunder | ideology, secrets, power | **money and control of the streets** |
| Name known? | yes, and that's the point | no | **the gang name is known; who's in it and where it operates is not** |
| How they're hunted | bounty | divination / exposure | **heat and raids on safehouses** |

### Why a player would make one
- **To be the underworld of someone else's city.** You don't need to defend land; you live in the cracks of the big factions' land and profit from it.
- **For a sneaky, economic playstyle:** rackets, smuggling and black-market trading instead of open PvP.
- **It's the most "Backlund" playstyle in the game:** street-level, dangerous, profitable, and part of a living city.
- **It gives big factions a reason to police their land,** which is gameplay for church and guild members too.

### Gameplay
- **Founding [A]:** **[Decided 2026-10-15]** a syndicate is formed **the moment a member places its first safehouse block**. The founder **doesn't need to belong to any other faction**: anyone can start a gang. A gang member may also hold a church or guild membership and/or a secret org (three total), but **not** a pirate crew or adventurer band (§12, decision 2).
- **Safehouses [A]:** **[Decided 2026-10-15]** any syndicate member can place a **safehouse** block **inside any faction's territory**, protected or not. The safehouse **ignores that land's protection**, and every member of the gang can build, break and use containers **within a radius** around it, bypassing the owner's permissions there. It is a hidden gang chest and respawn point and never shows on the map. The host faction doesn't know it's there until they find it.
- **Rackets [O]:** while a safehouse sits undiscovered in a faction's land, the syndicate quietly takes a cut of that faction's money. Example: the host's members deposit 100 coins into their treasury, 95 arrive and 5 go to the syndicate's treasury. Nothing is created; it comes out of the host. The cut **starts small and grows the longer the safehouse stays hidden**, up to a cap (start, growth and cap in server config), so an old, unfound safehouse becomes a real drain. **[Decided 2026-10-15]** The host is never told *who* is taking it. Their faction info just shows a line that **money has gone missing**, which is their cue to go looking.
- **Black market [C]/[A]:** members can set up a **black market stall** in a safehouse. Things the law-abiding factions restrict (Sealed Artifacts, potion formulas, Beyonder characteristics, a church's banned items) can be sold there. Trades aren't protected by a Notary, so dealers can scam each other; that's part of the fun.
- **Heat [O]:** a personal wanted level. It rises when a member commits crimes on protected land (breaking in, stealing during a raid, killing a host faction's members on their land, being caught at a racket). With low heat you're invisible. With high heat the territory owner gets a rough warning ("a wanted criminal is in your territory"), and with very high heat the owner's members can track you. Heat only falls while laying low: time spent in a safehouse or away from that faction's land.
- **Finding a safehouse:** **[Decided 2026-10-15]** the host finds out about a syndicate by **finding the safehouse** (searching their land), plus the "money missing" line above. Leave a **divination hook** for revealing a syndicate member, to be filled in by the divination rework. Destroying a found safehouse drops part of its stash and ends the racket.
- **Turf wars [O]:** two syndicates in the same host city compete. Each district (a group of chunks) supports only one racket, so gangs fight over who skims it.
- **Shady contracts:** a syndicate can take the jobs from the contract board (§6) that adventurers won't: assassinations, theft, smuggling.

### Costs and limits
- No territory, protection or damage reduction of its own; a found safehouse is lost.
- Members with high heat are hunted in every city they've worked.
- A small member cap. Gangs are crews, not armies.
- Can't be formally declared on in a war (§9), since it has no land. Fighting them happens through heat, raids and bounties.

---

## 8. Interactions between types

Relations are the glue. Today, allies means "same faction" only. Proposal: each faction holds a relation toward each other faction (**allied / neutral / hostile / at war**), and `BeyonderUtil.areAllies` gets one more lookup for allied factions. "At war" is only set by the war system (§9).

| | Church | Secret Org | Pirates | Adventurers | Criminals | Guild |
|---|---|---|---|---|---|---|
| **Church** | holy war between rival gods | hunts them once exposed | posts bounties on them | hires them through contracts | polices its cities, raids safehouses | war, or allied by treaty |
| **Secret Org** | infiltrates and recruits members | can ally secretly (hidden relation) | uses them as a public front | hires them anonymously | buys from their black market | infiltrates, funds its wars |
| **Pirates** | raids weak coastlines | can be a front | rivalry for bounty and titles | hunted by them | sells plunder through them | raids; mercenaries in wars |
| **Adventurers** | contractor | contractor (anonymous jobs) | bounty hunters | competition for contracts | hired to find safehouses | contractor; mercenaries in wars |
| **Criminals** | runs rackets in its cities | supplies contraband | fences their plunder | takes the jobs they refuse | turf wars | runs rackets in its cities |

**The economy loop this creates:** churches and guilds earn from land and pay upkeep, pirates take from them, churches post bounties, adventurers collect them, secret orgs trade information and artifacts between all of them, and criminals skim from the rich factions and fence what pirates steal, which gives the big factions a reason to police their own cities. Wars (§9) are the big occasional event where it all comes to a head: mercenaries get hired, black markets boom, and secret orgs pick sides. Every type needs the others, which is the point.

---

## 9. War

### Canon (inspiration)
The novels have wars at every scale: the world war between nations, church-backed crusades, secret organizations steering wars from behind the scenes, and Beyonders turning battlefields into ritual sites. War in LOTMCraft should be a **formal, planned event** with stakes, not just "anyone can attack anyone".

### What exists today
Conquest exists, but it's passive. Once a faction's upkeep lapses, its exposed border chunks can be claimed by others, and claiming its headquarters takes all of its land. A faction that keeps paying upkeep can never lose land. War adds an **active** way to contest funded territory, with rules that keep it fair.

### Why a faction would go to war
- **Expansion:** take land from a rival that's in the way.
- **Tribute:** force a rival to pay a share of its treasury.
- **Holy war:** a church fighting a church with a rival god, or the public backers of an exposed secret org.
- **Revenge and prestige:** settle a rivalry and climb the leaderboard.

### Declaring war
- Only **public, land-holding factions** (Church, Guild) can declare or be declared on. Pirates, criminals and adventurers fight through bounties, heat and contracts instead, and can join wars as **mercenaries**. Secret orgs can't declare openly, but they can **fund** a war: pay mercenaries or bankroll a public ally.
- **War chest:** the declarer stakes coins from its treasury. The winner takes it. This stops frivolous wars.
- **War goal,** chosen at declaration: **Conquest** (named border chunks), **Tribute** (a share of the treasury), or **Humiliation** (war score only, for prestige). A church can declare a **Holy War**, which works like Conquest and also gives its favored-pathway members a small acting bonus for fighting in it.
- **Preparation period and siege rules:** **[Decided 2026-10-15]** the **declaring faction chooses** the preparation length (and whether sieges need defenders online or use a fixed war window) from the options the **server config allows**. Both sides are told when the war starts, and either side can call **allies** in through faction relations (§8) during preparation.

### During war
- **Siege objectives, not free claiming:** the attacker plants a **war banner** in a contested enemy border chunk. Holding the area uncontested for a set time (a capture zone, king-of-the-hill style) flips the chunk. The defender can break the banner or contest the zone. This builds on the existing claim rules: banners only go on the defender's border, and the headquarters can only be sieged once the chunks around it are taken.
- **Battle windows:** sieges only progress while at least one defender is online, or during a server-configured war window. No offline raiding.
- **Protection between belligerents:** in contested chunks, block protection is lowered for the two sides only; everyone else is still protected. Territory damage reduction stays on, so defending at home still matters.
- **War score:** earned from enemy kills (kill-point cooldowns still apply, so no farming), chunks captured and banners broken. Both sides can see it.
- **War weariness:** both sides pay higher upkeep while the war lasts, so wars can't drag on forever.

### Ending a war
- **Victory:** the war goal is reached (all target chunks taken, or a war-score threshold). The war chest pays out and the goal resolves.
- **Surrender:** either leader can surrender early and accept the terms.
- **Peace treaty:** the leaders sign it as a **Notary contract**, a system that already exists. Terms can include tribute, returned land or a non-aggression period, and breaking the treaty triggers the contract's punishment. A canon-fitting reuse.
- **White peace:** if the time limit runs out, nobody wins and both war chests are partly lost.
- **Afterwards:** a truce cooldown before the same two factions can fight again.

### Costs and limits
- Wars cost the war chest plus higher upkeep, so they're decisions, not reflexes.
- A cap on simultaneous wars per faction.
- **[Decided 2026-10-15]** Protection for weak factions (level-gap limits, a bigger required war chest, or none) is a **server config** choice.

---

## 10. Progression per type (replaces the single level track)

Keep levels 1–10, but have each type's levels raise different things:

| Type | What a level raises |
|---|---|
| Church | chunk cap, damage reduction, sanctified-ground bonus, artifact vault size |
| Secret Org | member cap, sanctum size, divination resistance |
| Pirates | crew cap, flagship storage, number of raid charters |
| Adventurers | member cap (stays small), contract slots, license tier |
| Criminals | safehouse count, racket skim rate, heat decay speed |
| Guild | today's caps, unchanged |

Upgrades still cost treasury coins. `upgradeCostForLevel` gets a per-type multiplier in config.

---

## 11. Implementation sketch (for when this is picked up)

Ordered so each step ships on its own:

1. **`FactionType` field + save tag + creation argument** (`/faction create <name> <type>`). Missing tag → `GUILD`. No behavior change yet.
2. **Type gates:** `canClaim`, `paysUpkeep`, `isPublic`, max members. Wire them into the claim methods, `tickProtectionUpkeep`, `getMaxMembers`, map/leaderboard packets and `factionTerritoryTick`.
3. **Adventurers** (the easiest type: the guild minus land).
4. **Pirates:** a bounty per member with its three sources (small capped natural growth, church-posted rewards from their treasury, optional crew backing), and a modified `factionKillCredit` that allows factionless killers.
5. **Secret orgs:** membership slots (public / secret / criminal), with the max count and allowed type pairs in server config (default: max three; gangs don't pair with pirates or adventurers), codenames with the creation-time "leader sees real names" setting, hidden display, private invites. Then the in-world sanctum (a hidden claim), then divination hooks.
6. **Churches:** the founding ritual that declares the deity (canon, invented or a player), the configurable church cap, favored pathways, doctrine text, sanctified ground, heretic marking, artifact vault. Leave faith-system hooks for church-specific deity behavior.
7. **Faction relations** (allied / neutral / hostile) in `areAllies`.
8. **Contract board** on top of Notary contracts.
9. **Criminals:** the safehouse block (placing the first one forms the syndicate; it bypasses protection for gang members in a radius), heat as a per-player value, the racket cut in `addFactionCoins` plus the "money missing" line in faction info, then the black market stall. Divination hook for exposing members.
10. **War:** declaration, war chest and preparation timer; the war banner capture zone (built on the existing border and connectivity checks); war score; ending through Notary treaties. Needs faction relations (step 7) first.

Where it touches code: `FactionData` (most of it), `FactionCommand`, `BeyonderUtil.areAllies`, `OpenFactionMenuC2S` / `FactionInfoScreen` / `FactionMapScreen` / `FactionLeaderboardScreen`, `ServerConfigs`, and the divination ability for exposure. Client display goes through `ClientUtil` per the rules. Any new persistent tag on players goes into `WorldTags` + `BeyonderUtil.removeTags`.

---

## 12. Owner decisions (2026-10-15)

1. **Founding a church:** a ritual that declares an entity as the church's deity. Server-wide church cap, configurable.
2. **Multiple memberships:** A player has up to **three membership slots**, at most one of each:
   - **public**: a church, guild, pirate crew or adventurer band;
   - **secret org**: pairs with anything;
   - **criminal syndicate**: pairs with a church, guild or secret org, but **not** with a pirate crew or adventurer band.
   Every slot is optional; a criminal or secret-org member doesn't need any other membership. Example: church + secret org + gang is allowed; pirate crew + gang is not.
   **Pairing is server config** (this may change later): the maximum number of memberships and which types may pair with which (e.g. a list of allowed pairs such as `CRIMINAL:CHURCH`, `CRIMINAL:GUILD`, `CRIMINAL:SECRET_ORG`, `SECRET_ORG:*`) live in `ServerConfigs`. The rule above is only the default.
3. **Codenames:** whether the leader can see real names is a setting chosen at creation.
4. **Pirate bounties:** a small, capped minted part from natural growth; church-posted rewards are moved from the church's treasury; crews can optionally back a bounty from their treasury.
5. **Sanctum:** stays in the normal world, a hidden claim. No extra dimension.
6. **Changing type:** not possible for now.
7. **Divination:** hooks only; divination gets its own rework to accommodate this.
8. **Player as deity:** allowed. A separate faith system decides what the deity can do to believers; factions leave hooks for church-specific behavior.
9. **Racket cut:** a percentage of the host's deposits that **grows the longer the safehouse stays hidden**. The starting percentage, growth rate and cap are server config. The host is never told who is taking the money, only that money is missing (see 12).
10. **War timing:** the declarer chooses the preparation length and siege rules from options the server config allows.
11. **Wars on weak factions:** server config.
12. **Finding criminals:** by finding the safehouse, plus a "money missing" line in faction info. Divination hook left open.
13. **Criminal safehouses:** any gang member can place one inside any faction's land; it ignores protection and lets gang members bypass permissions in a radius around it. Placing the first one forms the syndicate. The founder doesn't need any other membership.
14. **Safehouse limits:** how many a syndicate can have and the bypass radius are server config.

## 13. Still open

Nothing at the moment; all questions from the 2026-10-15 rounds are decided.
