# Aspects v2: the full set

Status: **approved by the owner (2026-10-19)**: all 40 aspects kept, CLONE kept, added now alongside Phase 4, form counters built with the Phase 4 rule builder (not early). Being built.
Applies to: the v2 overhaul (`overhaul` branch). Aspects become central in **Phase 4**, when the indexed rule builder (design doc §6) lands.
Canon source: the vault's `1 Official Canon/Pathways` sheets (Sequence tables and core authorities).

## 1. What aspects are for

An **aspect** says what a hit, an ability, a projectile or a zone *is made of*. A **trait** says what an *entity* is or is under. Every interaction rule reads "aspects of what happens × traits of who it happens to":

```java
Rules.react(FIRE).onTrait(FROZEN).consume().multiply(1.5f);   // fire melts any freeze, any pathway
Rules.block(VOICE).target(SILENCED);                           // a silenced target can't be reached by words
Rules.clash(LIGHT, SHADOW).loser(SHADOW);                      // light projectiles beat shadow ones
```

So the more precisely things are tagged, the more pathways meet each other "for free". That is the rich, fun part: no rule names an ability, and new content plugs into existing reactions just by carrying the right aspects.

The four axes stay:
- **FORM:** how it arrives, and so what can intercept or counter it.
- **NATURE:** what it is made of, and so what resists, amplifies or reacts to it.
- **FUNCTION:** what it does that other abilities react to.
- **MARKER:** where it came from (authority, artifact, ritual, clone...).

A hit carries one FORM, one or more NATUREs, and any FUNCTIONs and MARKERs that apply.

## 2. The current 45 and how much they're used

Measured on `origin/overhaul` (cc14b49be). "Tagged" counts item, entity and damage-type tag entries; "code" counts mentions in Java declarations and rules.

| Axis | Aspect | Tagged | Code | Notes |
|---|---|---|---|---|
| FORM | PROJECTILE | 130 | 128 | |
| | BEAM | 21 | 22 | |
| | FIELD | 186 | 190 | Also means "no knockback" in datagen |
| | BURST | 155 | 149 | |
| | BARRIER | 16 | 18 | |
| | SUMMON | 15 | 20 | |
| | CONTACT | 58 | 60 | Melee and touch |
| | DIRECT | 137 | 136 | No travel: applied straight to the target |
| | SELF | 102 | 106 | |
| NATURE | PHYSICAL | 119 | 103 | |
| | FIRE | 36 | 37 | Rule: sets Burning |
| | COLD | 20 | 33 | Rule: sets Frozen |
| | WATER | 20 | 25 | Rule: sets Soaked |
| | WIND | 52 | 54 | |
| | LIGHTNING | 93 | 103 | Rule: ×1.5 on Soaked (Sailor) |
| | LIGHT | 110 | 125 | Night Domain smothers it |
| | PURIFICATION | 92 | 106 | |
| | DARKNESS | 10 | 19 | Barely tagged |
| | SHADOW | 27 | 44 | |
| | SPACE | 27 | 47 | |
| | GRAVITY | 6 | 11 | Barely tagged |
| | TIME | 19 | 40 | |
| | MENTAL | 89 | 155 | Rules: Mental Immunity blocks it |
| | DREAM | 15 | 33 | |
| | SPIRIT | 26 | 50 | |
| | FATE | 48 | 95 | |
| | DEATH | 32 | 55 | |
| | DECAY | 34 | 54 | |
| | CURSE | 24 | 42 | |
| | CORRUPTION | 30 | 47 | |
| | FLESH | 27 | 44 | |
| | KNOWLEDGE | 11 | 17 | Barely tagged |
| FUNCTION | TELEPORT | 32 | 65 | Read by the TELEPORT gate |
| | TELEPORT_LOCK | 11 | 28 | |
| | SUBSTITUTION | 17 | 34 | |
| | CONCEALMENT | 21 | 46 | |
| | REVELATION | 18 | 34 | |
| | SEALING | 27 | 68 | |
| | CLEANSING | 22 | 40 | |
| | THEFT | 21 | 39 | |
| | REVIVAL | 5 | 13 | |
| MARKER | AUTHORITY | 80 | 149 | |
| | INERT | 0 | 1 | Declared, never used |
| | CALAMITY | 0 | 42 | Used in code, never tagged |
| | CLONE | 0 | 1 | Declared, never used |

**What this shows:**
- **Tagged a lot, read very little.** Only about 19 rules key on aspects today (elements, mental, Sailor lightning, Night Domain). The rest are labels waiting for Phase 4.
- **The elements and forms are covered; the pathways' own themes aren't.** Nothing covers blood, life, plants, beasts, disease, the moon, stars, desire, filth, order, chaos, madness, mirrors, illusions, metal or earth. Nothing covers words, gaze or threads either.
- **Seven of the 22 pathways have almost nothing of their own to tag:**
  - Moon and Mother;
  - Abyss;
  - Black Emperor and Justiciar;
  - Paragon and Hermit;
  - Red Priest, which only has FIRE.
- **Three markers are dead weight.** INERT and CLONE are never used, and CALAMITY is never tagged.

## 3. Proposed new aspects (40)

Each entry gives what it means and a few of the canon pathways that use it.

### 3.1 FORM (+5)
| Aspect | Means | Used by (examples) | Natural counters |
|---|---|---|---|
| **VOICE** | Spoken or sung: words, songs, poems, verdicts, incantations | Sun (Bard songs), Darkness (Midnight Poems), Death (Language of the Dead), Hanged Man (Profane Language), Abyss (Language of Foulness, Blatherer), Justiciar (verdicts), Tyrant (Ocean Songster, Sound of Horror), Red Priest (War Song, War Cry) | SILENCED, DEAFENED, PROHIBITION |
| **GAZE** | Lands by being seen or looking | Death (Death Gaze), Demoness (Gorgon petrify), Moon (Gaze of Darkness, intimidating gaze), Hermit (Eyes of Mystery Prying), Twilight Giant (Eye of Demon Hunting), Visionary (Awe) | BLINDED, CONCEALED, MIRROR |
| **THREAD** | Strings, hair, threads, chains, vines | Fool (Spirit Body Threads, marionettes), Demoness (hair threads), Darkness (hair entanglement), Chained (chains), Mother (vines) | Cut by CONTACT blades, burned by FIRE |
| **AURA** | Emanates from the caster and moves with them (FIELD is placed and stays) | Sun (purification halo), Chained (Bane aura), Darkness (horror aura), Mother (life aura), Monster (Aura of Chaos) | Other auras (stronger wins) |
| **TRAP** | Placed now and triggered later or by contact | Red Priest (Hunter traps, delayed blasts), Demoness (mirror mazes), Door (spatial cages), Chained (silent curse brewing) | REVELATION shows it, CLEANSING disarms it |

### 3.2 NATURE (+17)
| Aspect | Means | Used by (examples) |
|---|---|---|
| **EARTH** | Stone, soil, quakes, petrification | Tyrant (Earthquake), Mother (earth spells, golems), Demoness (petrifying hair), Chained (steel-hard zombie body) |
| **METAL** | Silver, mercury, steel, magnetism | Twilight Giant (Silver Knight, Mercury Liquefaction), Red Priest (Galvanization), Monster (Mercury Body), Tyrant (magnetism) |
| **BLOOD** | Blood magic, vampirism, blood servants | Moon (Vampire), Hanged Man (flesh-and-blood magic), Abyss (Bloody Archduke), Red Priest (Iron-blooded Knight) |
| **LIFE** | Growth, vitality, creation of life (the opposite of DEATH) | Mother (life aura, fertility), Moon (Life-Giver), Paragon (Alchemist), Fool (Miracle resurrection) |
| **PLANT** | Plants, seeds, vines, harvest | Mother (Planter, Harvest Priest), Moon (plant taming, herbal medicine) |
| **BEAST** | Animals, bestial forms, taming | Moon (Beast Tamer), Mother (Druid animal forms), Chained (Werewolf), Red Priest (Hunter) |
| **DISEASE** | Poison, toxin, plague, rot of the body | Demoness (Affliction, Despair plagues), Mother (body-made poison, toxins), Moon (Apothecary), Chained (poison claws) |
| **MOON** | Moonlight, moon phases, night-born power | Moon (Full Moon field, Moonlight Transformation) |
| **STAR** | Starlight, constellations, the astral | Door (Astrologer, starlight seals, Worms of Star), Hermit (Constellations Master), Paragon (Astronomer) |
| **DESIRE** | Lust, greed, temptation, wants | Abyss (Desire Apostle, Seed of Depravity), Demoness (Instigator, Pleasure), Error (charm) |
| **FILTH** | Defilement, corrosion of what is pure | Abyss (Filthy Monarch), Hanged Man (Filth), Black Emperor (Corrosion) |
| **MADNESS** | Frenzy, berserk, loss of control | Chained (Lunatic Berserk), Visionary (Frenzy, Loss of Control), Black Emperor (Frenzied Mage), Abyss (mental erosion) |
| **CHAOS** | Disorder, entropy, broken probability | Black Emperor (Disorder, Entropy), Monster (Disorder of fate), Demoness (Return to Chaos), Justiciar (Chaos Hunter, as its enemy) |
| **ORDER** | Law, rules, decrees, balance | Justiciar (Order, Laws, Balance), Sun (Order), Black Emperor (Definition), Twilight Giant (Holiness) |
| **FEAR** | Horror, terror, intimidation | Darkness (Horror Bishop), Tyrant (Sound of Horror), Moon (intimidating gaze), Visionary (Awe) |
| **MIRROR** | Reflections, mirror worlds, mirror selves | Demoness (Mirror World, mirror substitution), Chained (Mirror Blink) |
| **ILLUSION** | False sights, hallucinations, tricks | Fool (Magician illusions), Error (hallucinations), Demoness (illusions), Door (Trickmaster), Visionary |

### 3.3 FUNCTION (+15)
| Aspect | Means | Used by (examples) |
|---|---|---|
| **HEALING** | Restores health or body (REVIVAL stays "back from death") | Mother (Doctor), Moon (Potions Professor, Life-Giver), Hanged Man (regeneration), Sun (blessings) |
| **CONTROL** | Commands or puppets a target | Fool (Marionettist), Death (enslavement), Moon (animal control), Chained (Poltergeist), Darkness (Spirit Warlock) |
| **CHARM** | Attraction, seduction, bribery, beauty | Demoness (Charm), Moon (Beauty), Error (Swindler), Red Priest (Charm), Black Emperor (Bribes) |
| **BINDING** | Physically restrains: chains, hair, vines, cages (SEALING stays "stops powers") | Chained (Binding), Darkness (hair entanglement), Door (spatial cages), Moon (Abyss Shackles) |
| **TRANSFORMATION** | Changes shape or form | Fool (Faceless), Moon (Moonlight Transformation), Mother (animal forms), Chained (werewolf, wraith), every Mythical Creature Form |
| **DIVINATION** | Learns hidden information | Fool (Seer), Door (Astrologer), Hermit (Mystery Pryer), Monster (Robot), White Tower (Prophet) |
| **CONTRACT** | Oaths, notarisation, binding agreements | Sun (Notary, Justice Mentor), Moon (Spirit World contracts), Justiciar (Contracts) |
| **PROHIBITION** | Forbids an action outright | Justiciar (Prohibition verdicts), Sun (Justice principles), Black Emperor (Definition) |
| **MIMICRY** | Records, copies or imitates powers | Door (Scribe, Replication), White Tower (Polymath imitation), Fool (Faceless) |
| **DISTORTION** | Twists, redirects or misdirects | Black Emperor (Distortion), Error (thought misdirection), Visionary (Psychological Cue) |
| **DRAIN** | Takes life, spirituality or power for the user | Moon (Vampire Embrace), Paragon (drain life), Death (Pallor), Hanged Man (Grazing) |
| **SACRIFICE** | Pays with something to gain power | Hanged Man (Sacrifice), Red Priest (sacrifice to War), Fool (rituals) |
| **BLESSING** | Strengthens allies | Sun (Bard songs, Light Suppliant), Monster (Blessing), Red Priest (team power sharing) |
| **PROVOCATION** | Draws aggro, taunts, incites | Red Priest (Provoker, incitement), Demoness (Instigator), Lawyer-line (Commanding Presence) |
| **MUTATION** | Warps living bodies | Chained (Deviants, Abomination), Mother (Ancient Alchemist), Hanged Man (Mutation, Degenerate Nature) |

### 3.4 MARKER (+3, plus clean-up)
| Aspect | Means |
|---|---|
| **RITUAL** | Comes from a ritual, not a cast (rituals and backlash rules can treat it differently) |
| **ARTIFACT** | Comes from a Sealed Artifact or Mystical Item (artifact side effects key on it) |
| **MYTHICAL** | Comes from a Mythical Creature Form (stronger, harder to resist) |

Clean-up: **delete INERT**, which nothing uses. **Tag CALAMITY**: it's used in code but never tagged. **Keep CLONE** only if dual+ Beyonders or Error duplication will use it; otherwise delete it.

### 3.5 Deliberately *not* aspects
These are things an entity *is*, so they're **traits**, not aspects:
- UNDEAD, SPIRIT-BODIED, BEAST-BORN and EVIL (what purification hunts);
- the NIGHT and DAY conditions (Sleepless, Moon);
- MENTALLY_IMMUNE, SILENCED, DEAFENED, BLINDED.

They stay traits, and rules read aspects against them.

## 4. Coverage: what each pathway carries afterwards

Bold = new.

| Pathway (code name) | FORM | NATURE | FUNCTION |
|---|---|---|---|
| Fool (Seer) | **THREAD** | SPIRIT, TIME (history), **ILLUSION**, FATE | **DIVINATION**, **CONTROL**, SUBSTITUTION, **TRANSFORMATION**, REVIVAL |
| Error (Marauder) | CONTACT | TIME, FATE, **ILLUSION**, **CHAOS** | THEFT, **DISTORTION**, **CHARM**, **MIMICRY** |
| Door (Apprentice) | TRAP | SPACE, **STAR**, GRAVITY | TELEPORT, SEALING, **BINDING**, **MIMICRY**, **DIVINATION** |
| Visionary (Spectator) | **GAZE** | MENTAL, DREAM, **ILLUSION**, **MADNESS**, **FEAR** | **CONTROL**, **DISTORTION**, REVELATION |
| Sun (Bard) | **VOICE**, **AURA** | LIGHT, PURIFICATION, **ORDER** | **BLESSING**, **CONTRACT**, **PROHIBITION**, CLEANSING |
| Tyrant (Sailor) | **VOICE** | WATER, WIND, LIGHTNING, **EARTH**, **METAL**, **FEAR** | CALAMITY marker |
| White Tower (Reader) | **GAZE** | KNOWLEDGE | **MIMICRY**, **DIVINATION**, REVELATION |
| Hanged Man (SecretsSupplicant) | **VOICE** | SHADOW, FLESH, **BLOOD**, CORRUPTION, **FILTH** | **SACRIFICE**, **MUTATION**, **DRAIN**, SUBSTITUTION |
| Darkness (Sleepless) | **VOICE**, **THREAD**, **AURA** | DARKNESS, DREAM, SPIRIT, **FEAR**, FATE | CONCEALMENT, **BINDING**, **CONTROL** |
| Death (CorpseCollector) | **GAZE**, **VOICE** | DEATH, SPIRIT, DECAY | **CONTROL**, **DRAIN**, SEALING, REVIVAL |
| Twilight Giant (Warrior) | CONTACT, BARRIER | LIGHT, TIME, DECAY, **METAL**, **ORDER** | **BLESSING** (Proxy), SEALING |
| Demoness (Assassin) | **THREAD**, **GAZE**, **TRAP** | COLD, FIRE, **MIRROR**, **DISEASE**, **DESIRE**, **ILLUSION**, **CHAOS**, CURSE | **CHARM**, **PROVOCATION**, SUBSTITUTION |
| Red Priest (Hunter) | **TRAP**, **VOICE** | FIRE, **METAL**, WIND (weather) | **PROVOCATION**, **SACRIFICE**, **BLESSING**, **CHARM** |
| Hermit (MysteryPryer) | **GAZE** | KNOWLEDGE, **STAR** | **DIVINATION**, REVELATION, CONCEALMENT; RITUAL marker |
| Paragon (Savant) | BEAM | KNOWLEDGE, **STAR**, GRAVITY, **LIFE** | **DRAIN**; ARTIFACT marker (crafting) |
| Wheel of Fortune (Monster) | **AURA** | FATE, **METAL** (mercury), **CHAOS** | **BLESSING**, REVIVAL (cycle) |
| Mother (Planter) | **THREAD** (vines), **AURA** | **LIFE**, **PLANT**, **EARTH**, **BEAST**, **DISEASE**, DEATH | **HEALING**, **MUTATION**, **TRANSFORMATION** |
| Moon (Apothecary) | **GAZE** | **MOON**, **BLOOD**, **LIFE**, **BEAST**, **DISEASE** | **HEALING**, **DRAIN**, **CHARM**, **CONTRACT**, **TRANSFORMATION**, **CONTROL** |
| Abyss (Criminal) | **VOICE** | **DESIRE**, **FILTH**, CORRUPTION, CURSE, FIRE (sulfur), **MADNESS** | **CONTROL** (desire) |
| Chained (Prisoner) | **THREAD**, **AURA**, **TRAP** | CURSE, SPIRIT, COLD, DECAY, **BEAST**, **MADNESS**, **MIRROR**, **DISEASE** | **BINDING**, **MUTATION**, **TRANSFORMATION**, SEALING |
| Black Emperor (Lawyer) | **VOICE** | **ORDER**, **CHAOS**, **FILTH** (corrosion) | **DISTORTION**, **CHARM**, **PROHIBITION** |
| Justiciar (Arbiter) | **VOICE** | **ORDER**, MENTAL (psychic piercing) | **PROHIBITION**, **CONTRACT**, **BINDING**, SEALING, TELEPORT (exile) |

Every pathway ends up with at least 3 aspects of its own theme, and every new aspect is used by at least 2 pathways (most by 3 to 6), so the rules connect pathways rather than fencing them off.

## 5. Interaction ideas this unlocks

Each rule is written once and works for every pathway whose hits or traits match. The numbers are placeholders for the Phase 7 balance pass.

**Elements and matter**
- FIRE vs PLANT: plants burn (bonus damage, sets Burning). WATER on PLANT: growth (Mother abilities last longer).
- LIGHTNING vs METAL: metal conducts (lightning chains to anything wearing or made of metal). METAL vs BEAST and UNDEAD: silver bites (bonus damage).
- EARTH beats LIGHTNING (grounded: an earth barrier absorbs lightning); WIND scatters DISEASE clouds.
- COLD vs WATER: freezes the water into a platform or a hold. FIRE vs COLD stays: it melts the freeze.

**Light, dark, life, death**
- LIGHT and PURIFICATION vs SHADOW, DARKNESS, FILTH and CORRUPTION: purified (bonus damage, and strips their traits). DARKNESS smothers LIGHT (Night Domain, now a general rule).
- LIFE vs DEATH: they cancel. A HEALING hit on an UNDEAD target hurts it, and a DEATH hit can't kill a target under a LIFE aura while the aura holds.
- DRAIN vs PURIFICATION: drained life turns to ash (holy targets can't be drained).
- MOON is stronger at night (a snapshot input, design E6); STAR is stronger in the open sky.

**Mind and soul**
- FEAR vs MADNESS: the frenzied don't fear (immune). FEAR vs ORDER: the lawful steady themselves (resist).
- ILLUSION vs REVELATION: revealed (the illusion breaks). ILLUSION vs GAZE-blocked targets: no effect, since what isn't seen can't fool.
- DESIRE vs CHARM: amplifies (desire makes charm land harder). PURIFICATION cleanses DESIRE seeds.

**Forms and counters**
- VOICE vs SILENCED or DEAFENED: blocked. PROHIBITION ("no speaking") makes targets SILENCED, so Justiciar counters Bard, Abyss and Hanged Man word-based abilities.
- GAZE vs BLINDED or CONCEALED: blocked. GAZE vs MIRROR: reflected back at the caster (Demoness turns Death Gaze back).
- THREAD vs CONTACT blades: cut (ends the hold). THREAD vs FIRE: burned.
- TRAP vs REVELATION: shown. TRAP vs CLEANSING: disarmed.
- AURA vs AURA: the stronger aura suppresses the weaker inside its radius.

**Order and chaos**
- ORDER vs CHAOS: they fight. Whichever is stronger by Sequence band wins, and the loser's effect fails. That puts Justiciar against Black Emperor and Monster's disorder.
- CHAOS vs FATE: blurs prophecy (Fate checks become less certain).
- CONTRACT broken: the breaker is punished (Notary and Justiciar contracts). This replaces hand-written contract events.
- MIMICRY vs AUTHORITY: can't copy an authority (Scribe, Polymath and Faceless can't record Sequence 2+ authority hits).

**Body**
- MUTATION vs HEALING: healing undoes a mutation's progress. DISEASE vs LIFE aura: suppressed.
- TRANSFORMATION vs SEALING: a sealed target is forced out of its form.
- BLOOD vs LIFE: blood magic heals the caster when it drains a living target.

## 5b. How aspects and traits work together

Aspects describe the **action** (a hit, an ability, a projectile, a zone). Traits describe the **entity** (what it is, what was done to it, where it is). Every rule reads "an action made of these aspects meets an entity with these traits", so no rule names an ability or a pathway. There are six ways they meet:

| # | Shape | Example | Status |
|---|---|---|---|
| 1 | **Hit aspects × target traits** | LIGHTNING hits SOAKED: ×1.5 and chains. METAL hits UNDEAD or BEAST: silver bites. VOICE hits SILENCED: blocked. | Exists today (`Reactions.hit(...).against(...)`); widened in Phase 4 |
| 2 | **Traits are made of aspects, so aspects act on traits** | CLEANSING ends traits made of CURSE, DISEASE or FILTH. PURIFICATION ends traits made of CORRUPTION, DESIRE or FILTH. FIRE ends THREAD-made holds (hair, spirit threads). | Traits already declare aspects (~93 declarations); the rules come in Phase 4 |
| 3 | **Immunity and ward traits keyed by aspect** | Song Ward ignores MENTAL. A life aura blocks DISEASE. An ORDER ward blocks CHAOS. Silver Armor halves CURSE. | `Traits.immune(entity, aspect)` exists (Bard pass); Song Ward widens to all MENTAL in Phase 4 |
| 4 | **Caster traits change the caster's own hits** | EMPOWERED(PURIFICATION) boosts only purification (Notarized). NIGHT makes DARKNESS and MOON hits stronger. WRATH adds to PHYSICAL. | Needs aspect-scoped EMPOWERED; Phase 4 |
| 5 | **Trait meets trait, when a grant lands** | BURNING lands on SOAKED: steam. CHARMED meets PROVOKED: attacks the provoker's enemy. ILL_FATED meets a CALAMITY hit: lands harder. | Phase 4 (`Rules.react(onGrant(trait))`) |
| 6 | **Traits gate actions by aspect** | PROHIBITION blocks CAST only for VOICE hits, so songs and verdicts stop but fists don't. A SPACE + AUTHORITY hit can break a lower TELEPORT_LOCKED. | Gates exist (Phase 2); aspect filters come in Phase 4 |

**Where traits come from**, and why every rule covers all three sources the same way:
- **Innate:** what the entity is: UNDEAD (zombies, raised dead), BEAST (wolves, werewolf form), SPIRIT (wraiths). A vanilla zombie takes holy-light and silver bonuses with no special code.
- **Granted:** what was done to it: STUNNED, SOAKED, CHARMED, a curse.
- **Conditional:** where it is: SOAKED in rain, the NIGHT condition, inside a Night Domain. A cow in the rain is already SOAKED when lightning lands.

### New traits the aspects need
These are added in the same pass as the new aspects, so the aspects have something to react against.

| Trait | Kind | Source | Counters / used by |
|---|---|---|---|
| **SILENCED** | Granted (harmful) | Justiciar Prohibition, Language of Foulness, Bane | Blocks VOICE hits *from* the bearer, and makes VOICE hits *on* them miss |
| **DEAFENED** | Granted (harmful) | Sound of Horror, Thunder God | VOICE hits on the bearer miss |
| **BLINDED** | Granted (harmful), plus vanilla Blindness | Flash tricks, Darkness domains | GAZE hits from and on the bearer miss |
| **EVIL** | Innate (devils, demons, undead, Abyss Beyonders) or granted (corruption) | Pathway/entity tags, high corruption | What PURIFICATION and LIGHT hunt |
| **HOLY** | Innate (Sun, Twilight Giant Holiness) or granted (blessings) | Pathway, oaths | Resists FILTH and CORRUPTION; holy fire burns EVIL |
| **NIGHT / DAY** | Conditional | World time and sky access | Strengthen DARKNESS/MOON or LIGHT hits; Sleepless and Moon read the same trait |
| **EMPOWERED(aspect)** | Granted (beneficial) | Notarized, oaths, Wrath, night bonuses | Boosts only hits carrying that aspect |
| **IMMUNE(aspect)** | Granted or innate | Song Ward, life aura, Silver Armor, Mental Immunity | Blocks or reduces hits and grants carrying that aspect |

Holy and Evil were also suggested by the Bard pass, and a movement/flight aspect and a sanity aspect by the SecretsSupplicant pass. Flight and sanity are left out here: Swift Flight is a trait, and sanity loss already has its own chokepoint (`SanityUtil.decreaseSanity`), which a MENTAL rule can read.

## 6. How it would be built

1. **Widen `AspectSet` from one `long` to two (128 bits).** With 84 or 85 aspects (45 − INERT + 40, ± CLONE), the set no longer fits in 64. The hit path stays allocation-free: two `long` masks, two ANDs per rule match.
2. **Add the 40 constants to the `Aspect` enum** with their axis. Tags follow the existing `lotm:aspect/<axis>/<id>` pattern for items, entity types and damage types. Datagen generates the damage-type tags, so run `runData`.
3. **Delete INERT and tag CALAMITY.** Decide on CLONE.
4. **Tagging pass:** each pathway's abilities and entities get their new aspects. This is mechanical and per pathway. The batch 4 and 5 pathway passes can do their own while they're open; the other pathways need one extra pass.
5. **Rules:** sections 5's rules land with **Phase 4**'s indexed rule builder (`Rules.react/modify/block/clash`). FORM counters like VOICE vs SILENCED can land earlier as gate checks if wanted.
6. **The new traits from section 5b** (SILENCED, DEAFENED, BLINDED, EVIL, HOLY, NIGHT/DAY, EMPOWERED(aspect), IMMUNE(aspect)) are added as behaviour, innate or conditional traits in the same pass.
7. **Night Domain:** it already smothers by LIGHT/LIGHTNING. The Phase 7 aspect-tag review folds in here.

## 7. Questions for the owner

1. **The set:** keep all 40, or trim? The most optional are AURA, PROVOCATION, BLESSING, ILLUSION and FEAR.
2. **When:** add the aspects now, so batch 4 and 5 can tag with them and the rest get a tagging pass, or wait and do everything with Phase 4?
3. **CLONE:** keep it for dual+ Beyonders and Error duplication, or delete it?
4. **Early rules:** should the FORM counters (VOICE vs Silenced, GAZE vs Blinded, THREAD vs blades) land before Phase 4 as gate checks? They're the cheapest fun wins.
