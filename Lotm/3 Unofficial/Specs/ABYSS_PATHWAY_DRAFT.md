# Abyss Pathway — Design Draft

> Status: **draft for discussion**. Nothing here is implemented unless it is listed under
> "What already exists". In code the pathway is `CriminalClass` (`criminal` ids,
> `assets/lotm/pathways/criminal.json`). Labels: **[Canon]** comes straight from LOTM,
> **[Adaptation]** is a canon idea turned into Minecraft, **[Original]** is new LOTMCraft
> material. Check every lore claim against the LOTM wiki before it ships.

---

## 1. Identity

The Abyss is where everything that falls ends up: sin, desire, filth and the people who
gave in to them. Beyonders on this pathway get stronger by doing evil, and they slowly turn
into the thing they act out. Lower Sequences are criminals and killers. Middle Sequences are
devils who smell danger and pull out other people's worst desires. High Sequences are lords
of corruption whose words rot the world.

The pathway should play like a **predator with very good instincts**. It sees danger before
it arrives, picks out the weakest prey, makes enemies lose control and finishes them. It
should not just be "the poison and fire pathway".

**Design pillars**

| Pillar | What it means in play |
|---|---|
| **Sin** | Crimes power acting. Your crimes leave marks on you that other pathways can read. |
| **Instinct** | The best danger sense in the mod. You see attacks coming. You rarely get ambushed. |
| **Desire** | Every creature wants something. You can see it, feed it and make it take over. |
| **Foulness** | Spoken words and black sulfur fire spread corruption that is hard to clean off. |
| **The Fall** | At the top, the pathway's authority is *falling*: from grace, from control, from the sky, into the pit. |

**Sequences [Canon]:** 9 Criminal · 8 Unwinged Angel · 7 Serial Killer · 6 Devil ·
5 Desire Apostle · 4 Demon · 3 Blatherer · 2 Bloody Archduke · 1 Filthy Monarch · 0 Abyss.

---

## 2. What already exists (keep it, build on it)

| System | Where | Notes |
|---|---|---|
| Sequence classes, ids, stats, attributes | `beyonder/CriminalClass.java`, `beyonder/pathway/criminal/*`, `attributes/PathwayAttributes/CriminalAttributes.java` | Very physical stat curve (armor, toughness, fire resistance from Seq 4). |
| **Demonic Attributes** (Seq 8) | `CriminalUtils.DEMONIC_ATTRIBUTES` | A random set of Slowness, Language of Foulness, Poisonous Flames, Feast of Suffering and Toxic Smoke. You get more of them as your Sequence rises, up to five. |
| **Devil Knowledge** (Seq 7) | `DevilKnowledge`, `devils_util/*` | Devils have victim preferences. Kills that match a devil's preferences give points toward contacting or summoning it, and there is a loophole summon. Only `TestDevil` exists so far. |
| **Language of Foulness** (Seq 6) | `CriminalClass.languageOfFoulness`, `FOULNESS_WORDS` | Words typed in chat. Only `slow` works; `death` and `corruption` are registered but do nothing yet. |
| Angel's Flight (Seq 2) | `criminal.json` | Wings toggle. |
| Cogitation (Seq 9) | `criminal.json` | Shared meditation passive. |

The draft keeps all of this and turns the Devil contracts and the Language of Foulness into
the pathway's two main systems.

> **Open question:** canon gives demonic traits at **Devil (6)**, but the mod hands out
> Demonic Attributes at Seq 8. Section 4 keeps the current behavior and calls them
> "budding" attributes that only fully awaken at Seq 6. The alternative is to move them.

---

## 3. Signature systems

### 3.1 Sin Mark (Original, supports acting)
Every crime an Abyss Beyonder commits leaves a faint **Sin Mark**: a decaying WorldTag value,
not a visible HUD bar. Crimes include killing villagers or iron golems, hurting someone who
didn't fight back, taking from containers someone else placed, and breaking another player's bed.

- Acting digestion reads from it ("you committed a crime that fits your Sequence").
- A **Justiciar/Arbiter** or Spectator with mind reading can *see* a high Sin Mark, which
  gives the law pathways a natural way to counter this one.
- The mark decays to 0 over time. A Serial Killer's anti-tracing passives make it decay faster.

### 3.2 Danger Intuition (Adaptation; the pathway's core passive)
The Abyss pathway's danger sense is famous in canon. It grows in three tiers:

1. **Unease (9–7):** a low heartbeat and a thin dark-red vignette when a hostile mob or
   player within a short range is *targeting* you, even from behind walls. No position given.
2. **Premonition (6–5):** incoming projectiles and LOTM projectiles aimed at you flash a
   brief warning trail, and you see a ghost outline where the attacker stands. This is
   information, not protection.
3. **Prophetic Dodge (4 and up):** once per cooldown, a hit that would take you below a
   threshold is sidestepped automatically with a short blink and a puff of sulfur smoke.
   Sequence difference matters: an attacker with a higher Sequence gets past the dodge more often.

Server: one cheap targeting check every 10 ticks, not every tick. Client: the vignette and
sound go in `ClientUtil`.

### 3.3 Desire (Adaptation; becomes central from Seq 5)
Every living entity has one **dominant desire**, rolled once and saved as a WorldTag. Players
can reroll theirs with a ritual. Each desire has a different "loss of control" behavior:

| Desire | Inflamed behavior (Minecraft form) |
|---|---|
| **Greed** | Drops its held item and grabs at nearby item entities and gold; piglins fit this naturally. |
| **Wrath** | Attacks the nearest entity, ally or not (reuse `applyFrenzy`). |
| **Hunger** | Hunger drains fast and it stops to eat anything, including rotten flesh, ignoring combat. |
| **Sloth** | Heavy slowness and mining fatigue; it wants to lie down. |
| **Pride** | Won't retreat, won't block, takes extra damage, keeps attacking whoever hit it last. |
| **Envy** | Retargets whoever near it has the most health or the best gear. |
| **Fear** | Runs from the caster, dropping its guard. |

A hidden per-target **Desire** value goes up when you feed it. If it fills, the target
*loses control* for a short while. On Beyonders this ties into the existing loss-of-control
and corruption systems through `BeyonderUtil.addCorruption`. Sequence difference and mental
strength resist it. Allies are never affected.

### 3.4 Devil Contracts (expands the existing system)
Turn `devils_util` into a real roster. Each devil has preferences, a price and a boon:

| Devil (Original) | Victim preference | Boon when contracted | Price / risk |
|---|---|---|---|
| **The Weeping Creditor** | Villagers who were trading | A short Greed aura: mobs that die near you drop extra loot | Every boon adds debt; at full debt it takes items from your inventory |
| **Ash-Tongue** | Anything killed by fire | Poisonous Flames lasts longer and spreads | You can't put out fire on yourself |
| **The Hollow Groom** | Players killed at night | Summons as a night stalker for a short time | Daylight weakens you while bound |
| **Seven Mouths** | Kills of seven different mob types | Feast of Suffering heals more | Hunger drains faster |
| **Grandmother Rot** | Undead | Your Toxic Smoke spreads Wither | Your food spoils over time |

The loophole summon (`summonDevilLoophole`) stays the clever player's reward: reading
**Devil Knowledge** shows you how to cheat the contract.

### 3.5 Language of Foulness (expands the existing system)
Words are typed in chat and spoken aloud, and nearby players see them obfuscated unless they
understand the language too. That is already implemented and it is great; keep it. New words
unlock by Sequence (the threshold already exists in `FOULNESS_WORDS`):

| Word | Effect | Unlock |
|---|---|---|
| `slow` | Slowness (exists) | 8 |
| `death` | A burst of wither that only hurts entities below the speaker's Sequence | 6 (registered) |
| `corruption` | Adds corruption through `BeyonderUtil.addCorruption` | 6 (registered) |
| `burn` | Sets targets on fire with black sulfur flame | 6 |
| `rot` | Their food and potions spoil; zombie-like nausea | 5 |
| `kneel` | A short stun on anyone below your Sequence (`applyStun`) | 4 |
| `silence` | Locks ability use for a moment (`canUseAbility` gate) | 4 |
| `fall` | Pulls flying entities and projectiles to the ground | 3 |
| `despair` | Sanity loss through `SanityUtil.decreaseSanity` | 3 |

At **Blatherer (3)**, words can be chained into one sentence ("*burn and kneel*"). That
costs more spirituality and gives one shared cooldown.

### 3.6 Black Sulfur Flame (Adaptation)
The pathway's fire is black with a sickly yellow edge and smells of sulfur (a sound cue).
It **can't be put out with water**, only by leaving it or with a purifying ability.
Sun-pathway light puts it out at once (a nice counter). Poisonous Flames from the Demonic
Attributes upgrades into this at Seq 4.

---

## 4. Sequences

Each entry: concept → passives → abilities → acting → ritual (for Sequences 4 and up).

### Sequence 9 — Criminal
*Someone who has crossed the line once and found out they liked it.*

**Passives**
- **Criminal's Body:** stronger, faster and tougher than a normal person (existing attributes).
- **Unease:** tier 1 Danger Intuition.
- **Light Fingers [Original]:** opening a container someone else placed is silent (no chest
  sound, no lid animation for other players).

**Abilities**
- **Shank [Original]:** a quick strike that deals extra damage to a target that isn't looking
  at you. Short cooldown. Uses `getDamage`.

**Acting**
- Digestion: kill a villager or iron golem · take items from a container you didn't place · land a hit on a target that never saw you.
- Immersion (the shadow): commit crimes *in plain sight* of villagers (getting caught is the
  point now) · steal things you don't need · keep attacking a fleeing target.

### Sequence 8 — Unwinged Angel
*Strong, violent and graceful, an angel who fell and kept the body but lost the wings.*

**Passives**
- **The Fall [Original, foreshadows Seq 0]:** you take no fall damage. Landing from a high
  enough fall sends out a small shockwave that knocks back non-allies.
- **Budding Demonic Attributes:** existing random attribute set.

**Abilities**
- **Plummet [Original]:** leap up, then slam down at a target point. Hits LOTM projectiles
  in the landing radius too.
- **Grapple [Original]:** grab the entity in front of you and hold it for a moment. Throw it
  on release; aim downward and it gets slammed into the ground.

**Acting**
- Digestion: win a fight without armor on · kill something after a fall of at least a set height · beat someone with a lower Sequence by brute force.
- Immersion: start fights with things that didn't threaten you · beat a defeated foe long after it's over.

### Sequence 7 — Serial Killer
*Patient, methodical and impossible to trace. Every kill is a signature.*

**Passives**
- **No Trace [Adaptation]:** after a kill your anti-divination briefly spikes and your
  Sin Mark decays faster. Divining you right after a kill gives blurred results.
- **Killer's Eye:** weak spots glow faintly on enemies at low health.

**Abilities**
- **Mark the Prey [Original]:** pick one target as your prey. While you hunt it you see
  its footprints (faint particles on the client only) and deal more damage to it. Killing the
  marked prey gives a **Trophy** (a small item that remembers the victim's name and can be
  used in Devil contracts as a stronger offering).
- **Stalk [Adaptation]:** while crouching and unseen by your prey, you are hidden from its
  nameplate and mob targeting. The first strike out of Stalk breaks it with heavy damage.
- **Devil Knowledge** (existing).

**Acting**
- Digestion: kill a marked prey · kill without being seen by any other player or villager · collect trophies of different mob types.
- Immersion: keep trophies you have no use for · kill a target you weren't hunting just
  because it was in reach · return to the same place to kill again (a pattern forms).

### Sequence 6 — Devil
*Not a monster from the Abyss but a person who has become one: cunning, cruel and nearly
impossible to catch off guard.*

**Passives**
- **Premonition:** tier 2 Danger Intuition.
- **Demonic Attributes, awakened:** the Seq 8 attributes reach full strength.
- **Devil's Constitution [Adaptation]:** resistance to poison, wither and most curses.

**Abilities**
- **Language of Foulness** (existing, expanded per 3.5).
- **Evil Sense [Adaptation]:** reveals nearby entities with a high Sin Mark or a strongly
  inflamed desire. The Devil finds other sinners the way a shark finds blood.
- **Devil Contract** (3.4): the Devil can finally *speak* to the devils it has studied.

**Acting**
- Digestion: tempt someone into a crime (a player who trades with you then commits a crime) · fulfil a devil's victim preference · use foul words on someone stronger and survive.
- Immersion: hurt people for fun without gaining anything · break a contract you agreed to.

### Sequence 5 — Desire Apostle
*A preacher of appetite. It doesn't create desire; it just stops you from holding it back.*

**Passives**
- **Desire Sight:** look at any entity to see its dominant desire as an icon over its head
  (client only, while sneaking).

**Abilities**
- **Inflame Desire:** fill the target's Desire meter; inflamed targets show their desire's
  behavior (3.3). Single target, mid range.
- **Whisper of Want:** a small cone that inflames the *same* desire in everything it hits.
  Two Greed-inflamed mobs will fight over the same dropped item.
- **Shadow of Desire [Adaptation]:** turn into a flat shadow that slides along the ground.
  You can't be hurt by physical damage, but you also can't attack. Ends early in bright light.
  Uses `beginFX`/`stopFX` for the sustained look.
- **Tempt [Original]:** throw an item that only the target sees as its dearest desire. It
  walks to the item and ignores everything else for a moment.

**Acting**
- Digestion: drive a creature to lose control through its own desire · grant a player's trade request with something they really want · inflame three different desires in one fight.
- Immersion: give in to your *own* rolled desire (the matching compulsion: Greed holding gold, Wrath fighting, …) · inflame an ally.

### Sequence 4 — Demon (Demigod)
*Black flame, a demonic body and instincts that border on prophecy.*

**Passives**
- **Prophetic Dodge:** tier 3 Danger Intuition.
- **Demon's Body [Adaptation]:** heal while standing in black sulfur flame. Visible horns
  while in combat (cosmetic layer).

**Abilities**
- **Black Sulfur Flame:** the flame from 3.6. Cast it as a line or a ring around you. It
  burns LOTM projectiles that touch it.
- **Demonic Curse [Adaptation]:** curse a target so that every time it heals, part of the
  healing turns into corruption. Goes through the curse system and `SinBearing.substitute`.
- **Possess Desire [Original]:** take over an inflamed creature for a few seconds and move
  it yourself (reuse the possession utilities).

**Acting**
- Digestion: let a target burn in sulfur flame until it dies · survive a hit you sensed in advance · lead someone who lost control into ruin.
- Immersion: burn things nobody cares about (fields, villages) · relish someone's suffering by keeping them alive.

**Ritual [Original, pending lore check]:** at night, kneel in the middle of a ring of
**seven** blocks lit with black flame, each one on a different desire's offering (gold, raw
meat, a bed, a weapon, a crown or head, someone else's item, a totem). Drink the potion while
a creature you inflamed is still burning nearby. If a flame goes out, the ritual fails and the
Beyonder loses control.

### Sequence 3 — Blatherer
*Its words corrupt anyone who listens.*

**Passives**
- **Foul Tongue:** foul words can be chained into sentences (3.5).
- **Babble [Original]:** in combat, faint whispers carry to non-allies within a short range.
  Players who can't understand the Language of Foulness slowly lose sanity
  (`SanityUtil.decreaseSanity`). Can be toggled off.

**Abilities**
- **Profane Decree [Original]:** write a short sentence in chat that targets one entity.
  The sentence becomes a long-lasting curse made from the words used.
- **Corrupted Gospel [Original]:** a cone of words that leaves a **Seed of Want** in
  everything it hits. Its desire grows a little each time it takes damage until it loses control.
- **Plant a Thought [Adaptation]:** change a target's dominant desire.

**Acting**
- Digestion: corrupt someone with words alone (no damage dealt) · have a decree fully play out · make a whole group lose control at once.
- Immersion: speak foul words even with no one around · corrupt something you meant to protect.

**Ritual [Original]:** convince (inflame) a village into ruin: enough villagers must die by
another villager's hand or lose control through desire before you drink the potion in that village.

### Sequence 2 — Bloody Archduke (Angel)
*A noble of the Abyss, lord of the blood that sin spills.*

**Passives**
- **Angel's Flight** (existing).
- **Sanguine Tithe [Original]:** any kill in a large radius, by anyone, gives you health
  and spirituality.

**Abilities**
- **Court of Blood [Original]:** a large domain. Inside it, every creature that has lost
  control becomes a **Bloodbound** servant (a `LOTMob` thrall) until the domain ends.
- **Archduke's Due [Original]:** each wound you inflict marks the target. Cash the marks in
  all at once as a single burst of bleeding (`applyBleeding`).
- **Blood Pact [Adaptation of Devil Contracts]:** make contracts with *players*. Both sides
  agree to a condition; whoever breaks it gets a heavy curse.

**Acting**
- Digestion: rule over a group of bound servants · have a pact enforced on someone who broke it · spill blood in a holy place.
- Immersion: spend your servants carelessly · make pacts nobody can keep.

**Ritual [Original]:** need **Bloodbound** servants in large numbers, and drink the potion at
the bottom of a ravine or cave, the deepest place you can find (the Abyss is down).

### Sequence 1 — Filthy Monarch
*A king of filth, obeyed by devils and feared by everything that has something to lose.*

**Passives**
- **Monarch of Devils [Original]:** lower-Sequence Abyss Beyonders, devils and Bloodbound
  near you can't attack you, and their summoned devils can be turned against them.
- **Filth Field [Adaptation]:** corruption around you grows faster; purification near you
  is weaker.

**Abilities**
- **Kingdom of Filth [Original]:** turn an area of terrain into **Abyssal Filth**
  (custom blocks: soot-stone, tar grass, black flame vents). Non-allies standing in it slowly
  gain corruption and their desire grows. Spreads slowly and can be cleaned up by purifying
  abilities and Sun light. Uses `setAsBlock`. Despawns after a while to protect worlds.
- **Crown of Sin [Original]:** pull all corruption from non-allies in a radius into yourself
  and fire it back as one huge wave of filth.
- **Royal Decree [Original]:** foul words spoken at this level reach every non-ally in a
  large radius.

**Acting**
- Digestion: keep a Kingdom of Filth standing despite purification · command another Abyss Beyonder · make a high-Sequence Beyonder lose control.
- Immersion: let filth spread with no goal · rule by fear alone until even your servants rebel.

**Ritual [Original]:** throne building: a throne built from the materials of a Kingdom of
Filth, on which you sit while servants bring a Trophy from each of the seven desires.

### Sequence 0 — Abyss (True God)
*The bottomless pit itself. Not a lord of evil but the place every fall ends.*

**Authority: The Fall [Original take on a canon concept].** Higher authorities should be
*conceptual*. The Abyss doesn't need more damage; it owns everything that *falls*.

**Passives**
- **All Desires Answer:** every dominant desire in a huge radius shows to you, and
  Inflame Desire has no line-of-sight limit.
- **Bottomless:** projectiles and LOTM interactables aimed at you can *fall into the Abyss*
  (vanish into a black opening), with a chance depending on Sequence difference.

**Abilities**
- **The Abyss Opens [Original]:** a huge black pit opens under the target point. Anything
  that falls in (flying entities are pulled down) is dragged into a dark void, sinks and
  takes damage until it fights its way out. It also counts as a "fall" for every other
  Abyss ability.
- **Fallen from Grace [Original]:** a target that has lost control, is near max corruption
  or recently fell a long way is **claimed**: for a while its abilities cost more, it can't
  fly, and its desire is always inflamed.
- **Sea of Desire [Adaptation]:** a world-scale field of desire. All non-allies in a very
  large radius get their desire pushed toward loss of control. One use, long cooldown.

**Ritual:** canon rituals for True Gods are story events. Suggest a story/world event (for
example, a Sea of Filth spreading across a large share of loaded chunks) rather than a
crafting recipe. Discuss with the maintainer first.

---

## 5. Mythical Creature Form (Adaptation)
**The Abyssal Demon:** a tall, horned silhouette of black flame with folded, burnt wings and
glowing yellow eyes. The body flickers into shadow as it moves.

- Seq 4: horns and flame around the arms only.
- Seq 2: full silhouette and wings.
- Seq 0: the body is a gap in reality and the ground below seems to fall away.

Stays readable in Minecraft: a solid dark silhouette with a few bright yellow accents, not
a particle storm.

---

## 6. Uniqueness, Characteristics and Sealed Artifacts

**Beyonder Characteristic [Canon idea]:** Abyss characteristics are tainted. Holding one
slowly raises your Sin Mark and inflames your own desire. Can be offered in Devil contracts.

**Uniqueness of the Abyss [Original]:** a cracked black gem that smells of sulfur. While
carried, every desire around the bearer grows slowly, *including the bearer's*.

**Sealed Artifacts (Original)**

| Name | Ability | Activation | Side effect / risk |
|---|---|---|---|
| **Sulfur Lighter** | Lights black sulfur flame that water can't put out | Use on a block | Every use, the holder's hands burn briefly |
| **Contract of the Weeping Creditor** | One-use loan of a big spirituality burst | Sign (use) | Must "repay" with items within a day; on failure the Creditor takes them |
| **Blatherer's Tongue** | Lets a non-Abyss Beyonder speak a single foul word | Hold and type a word | Each use raises the holder's corruption; whispers in the dark |
| **Archduke's Goblet** | Drinking from it heals based on nearby recent kills | Use | Holder's dominant desire becomes Hunger while held |
| **Trophy Case** | Shows the direction of everything you've ever claimed a trophy from | Use | The trophies' victims' relatives (other villagers) attack on sight |

---

## 7. Relationships with other pathways

- **Chained (Prisoner):** neighbor pathway [Canon]. Prisoners fight their own desires;
  Abyss Beyonders give in to them. Inflame Desire works *better* on Chained Beyonders but
  can also give them a burst of strength, which makes it a risky play.
- **Justiciar/Arbiter:** natural counter. They can read the Sin Mark and Abyss abilities
  that "break rules" (Silence, contracts) should be weaker inside their domains.
- **Sun:** purifies Abyssal Filth and puts out black sulfur flame.
- **Secrets Supplicant:** already owns Seed of Filth, Depravity Authority and Sin-Bearing.
  The Abyss's filth is *desire and fire*, not secret knowledge. Reuse `ProfaneDepravity`
  and `SinBearing.substitute` as plumbing, but keep the abilities visually and thematically separate.

---

## 8. Visual and audio direction
- **Palette:** soot black, dried-blood red, sulfur yellow as an accent only.
- **Sounds:** heartbeat (danger), a low crackle (sulfur flame), wet whispers (foulness).
- One-shot effects: Plummet impact, Prophetic Dodge blink, foul word cast.
- Sustained effects: Shadow of Desire, Court of Blood, Kingdom of Filth (`beginFX` /
  `sustainFX` / `stopFX`). Never replay an activation effect every tick.
- Add a `docs/fx/ABYSS_STYLE.md` before writing the effects, like the Sailor and Monster ones.

---

## 9. Implementation notes and checklist
- Every new tag goes in `AbilityTags` (timers, toggles) or `WorldTags` (Sin Mark, dominant
  desire, desire meter, devil debt) so `BeyonderUtil.removeTags` cleans them up. Decrementing
  affliction tags also go in `WITHER_ABILITY_TAGS_EXEMPT`.
- Area lookups only through `BeyonderUtil.getNonAlliesNearby` / `getEntitiesInArea`;
  respect the shadow world. Raycasts check `ShadowWorld.separated`.
- Every affliction goes through the central helpers (`applyFrenzy`, `applyStun`,
  `applyBleeding`, `addCorruption`, `SanityUtil.decreaseSanity`) so Sin-Bearing still works.
- Damage through `getDamage`. Timers count down to 0. Toggles check `canUseAbility`.
- Events go in `ModEvents` / `ServerEvents`; the danger vignette and Desire Sight icons go in `ClientUtil`.
- Acting follows `ActingGuide.txt`: at least three digestion and three immersion entries per Sequence.
- Items checklist: class, `ItemInit`, `LOTM.addCreative`, `CreativeTabInit`, `getItems`,
  model JSON, `en_us.json`, `criminal.json`.
- Projectile and AoE abilities (Plummet, sulfur flame, The Abyss Opens) must also affect LOTM
  interactables.
- Abyssal Filth blocks and the pit must despawn or be reverted so they don't wreck servers.

### Suggested phases
1. **Foundations:** Danger Intuition, the Sin Mark, the Seq 9–7 acting, Shank, The Fall, Plummet, Mark the Prey.
2. **Finish what exists:** the `death`/`corruption` words, three or more real devils, contract boons and prices.
3. **Desire:** the desire system, Desire Sight, Inflame Desire, Whisper of Want, Shadow of Desire.
4. **Demigod:** black sulfur flame, Prophetic Dodge, chained words, Blatherer abilities, rituals.
5. **Angels and up:** Court of Blood, Kingdom of Filth, The Abyss Opens, Mythical Creature Form.

---

## 10. Sample `criminal.json` lines (style check)
Number-free and one line each, as the guidelines ask:

```
"§4§lShank§r: A quick strike that hits much harder on a target that isn't looking at you."
"§4§lThe Fall§r: You take no fall damage, and hard landings send out a shockwave."
"§4§lMark the Prey§r: Choose a target to hunt, see its footprints and claim a trophy when it dies."
"§4§lInflame Desire§r: Feed a creature's strongest desire until it loses control."
"§4§lBlack Sulfur Flame§r: Black fire that water can't put out and that burns projectiles."
"§4§lThe Abyss Opens§r: A bottomless pit opens and swallows everything that falls in."
```

---

## 11. Open questions for the maintainer
1. Keep Demonic Attributes at Seq 8 or move them to Seq 6 (canon)?
2. Is a pocket dimension for **The Abyss Opens** wanted, or should it stay an in-world pit
   (cheaper, no new dimension)?
3. How visible should the Sin Mark be to *other players*? Only by ability, or also by a faint aura?
4. Should Seq 0 have a story/world-event ritual, or a more normal one?
5. Do the devil names fit, or should devils stay unnamed and described only by their preferences?
