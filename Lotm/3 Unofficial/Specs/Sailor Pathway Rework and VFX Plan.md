title: Sailor Pathway Rework and VFX Plan
status: proposal (not approved, no code changed)
date: 2026-10-14
branch: sailor Rework
related: [[Tyrant Pathway]]
---
# Sailor Pathway Rework and VFX Plan

A review of the Sailor (Tyrant) pathway as it stands on `factions`, with proposed gameplay changes and a full visual-effect plan. Everything here is a suggestion for the maintainer to accept, cut or reorder.

## 1. Current state (verified in code)

| Area | Finding | Evidence |
|---|---|---|
| Size | 42 ability items across 10 Sequences. | `item/BeyonderAbilities/Sailor/` |
| Visuals | **No Sailor ability uses Photon.** Only Earthquake, Raging Blows, Siren Song, Sonic Boom, Star of Lightning and Light Transformation spawn vanilla particles. Every other ability relies on its entity's renderer, or shows nothing (Tyranny, Wrath, Acidic Rain, Extreme Coldness, Tsunami, Siren buffs, Matter Control, Rain Eyes). | grep for `playFX/sustainFX/sendParticles` per file |
| FX ids | `LOTMFX.LIGHTNING_PILLAR = sailor/lightning_pillar` is registered as entity FX, but `assets/lotm/fx/sailor/` does not exist, so it plays nothing (the pillar still draws through `LightningPillarRenderer`). | `LOTMFX.java:82, 511` |
| Style refs | `docs/fx/SAILOR_STYLE.md` points at `docs/fx_refs/` images, which are not in the repo. | `ls docs` |
| Acting | **All 10 Sequences have empty `digestionActing` and `immersionActing` maps.** Sailors cannot digest by acting. | `beyonder/pathway/sailor/*Sequence.java` |
| Rituals | **No advancement rituals.** CodingGuidelines require them past Sequence 5. Bard has them; Sailor only has the deity smite ritual in `RitualUtil`. | `RitualUtil.java:62-591` |
| Descriptions | `pathways/sailor.json` breaks the "no numbers" rule in many lines: 30% Anger, 3 seconds, 1% spirituality, 30 seconds, 1/10th HP capped at 50, 250 blocks, 3 minutes, 10 blocks, 10 points, 10 seconds, 40 blocks, potion levels (Speed 2, Strength 2...). | `assets/lotm/pathways/sailor.json` |
| Canon gaps | Missing: illusory scales (Seq 9), Navigation (Seq 7), Downpour (Seq 4), Wrath of the Sea and sea-creature transformation (Seq 3), Sound of Horror and Magnetism (Seq 2), Heavenly Punishment's anti-concept role (Seq 1), Lightning's paralysis and Purification (Seq 5+). | canon sheet vs `sailor.json` |
| "Bigger numbers" | Tyranny is a flat 500-block stun scaled by Sequence. It is the pathway's namesake authority but plays as a large Stun, not "King of Kings". | `Tyranny.java` |
| Style conflict | Earthquake launches `StoneEntity` upward; the Sailor style notes say earth abilities shake in place and never launch blocks up. Canon Earthquake splits the ground and brings up lava. | `Earthquake.java:98-104` |
| Bundling | Rain Eyes carries two unrelated powers (Beyonder detection + Sea Monster command). Matter is spread over 5 items (Control, Acceleration Blocks/Self/Entities, Projectile Control). | `sailor.json` Seq 3, 1, 0 |

## 2. Design direction

The pathway's identity in canon is **"at sea, a walking calamity"** and its essence is **tyranny/savagery**, not raw damage (that is Red Priest). Three threads should run through every Sequence:

1. **Home turf.** Water, rain and storms make a Sailor stronger. This already exists as Natural Environment; make it the backbone. From Sequence 4 the Sailor can *create* home turf (Downpour), and from Sequence 3 home turf becomes perception (Rain Eyes).
2. **Temper.** Anger is a resource at Seq 8, Wrath a tool at Seq 2, fear a weapon at Seq 2 and an authority at Seq 0.
3. **Lightning as judgement.** Lightning paralyses and purifies from Seq 5, branches at Seq 4, becomes a storm at Seq 3, and from Seq 1 strikes things that should not be hittable (concepts, symbols, light forms).

High Sequences should change *rules* (who may move, what the sea does, what lightning can hit), not raise radius and damage.

## 3. Rework by Sequence

Keep every existing ability unless a line says otherwise. "New" means new item or passive.

### Sequence 9 - Sailor
- **New passive: Illusory Scales.** A small flat damage reduction that grows each Sequence, larger in water. Also makes the Sailor harder to grab: shortens pull/drag effects on them. Canon's signature for the whole pathway.
- **Fear resistance**: shorter Awe and Frenzy on the Sailor (read through the central `applyAwe`/`applyFrenzy` so Sin-Bearing still works).
- Natural Environment: describe the effect ("stronger and faster in water and rain") and drop the potion levels from the json.

### Sequence 8 - Folk of Rage
- **Anger rework**: fill it from *hits landed and taken*, not only from low health. Canon says drinking helps: if the mod has a liquor item, drinking it fills Anger.
- Raging Blows: unchanged mechanics; description loses "30%".
- **Move Sailor Projectile Control to Seq 7** (canon: Seafarers judge distance well enough to throw blind and hit). Seq 8 stays pure melee temper.

### Sequence 7 - Seafarer
- **New passive: Navigation.** Never lost at sea: a compass-like sense toward the last bed/spawn and the nearest ocean structure (shipwreck, monument, buried treasure), weather foresight (a short warning before a thunderstorm). Cheap, one-time checks, not per-tick scans.
- Water Manipulation: add canon **cleaning light** (removes Poison/Wither, extinguishes fire) as a fourth weak mode.
- Projectile Control arrives here (see above).

### Sequence 6 - Wind-blessed
- Fine as is. Optional canon add: **Wind Eavesdrop**, fold it into Wind Sense (hear chat/sounds of players the Sense reveals). Low priority.

### Sequence 5 - Ocean Songster
- **Lightning (Target) gains canon traits**: brief paralysis on hit (central paralysis helper), extra damage to undead and Evil Spirits (Purification), and it jumps to a nearby conductor (water, iron block, armoured mob) when it misses. Swap "explosive" for "paralysing".
- Siren Song: keep 4 modes. Canon option: rename Harm to **Song of Fury** and make it apply Frenzy instead of plain mental damage, so it plays like the novel.
- Acidic Rain: canon "corrosive rain" upgrade; keep.

### Sequence 4 - Cataclysmic Interrer
- **Earthquake rework**: the ground splits along lines from the Sailor (cracked blocks, temporary fissures), blocks shake in place, lava wells up in the cracks at higher Sequences. No stones launched upward.
- **New: Downpour.** A large rainstorm centred on the Sailor that turns the area into home turf (Natural Environment applies to the Sailor and allies), dims fire abilities, and blocks divination/perception into it. Hurricane's "also change weather to rain" toggle can then be removed in favour of Downpour.
- Hurricane, Tornado, Tsunami, Roar: keep; descriptions lose "30 seconds".

### Sequence 3 - Sea King
- **Split Rain Eyes**: Rain Eyes keeps detection, now tied to Downpour ("every raindrop is an eye"). Sea Monster command becomes **Sea Master**, its own item: command nearby sea creatures, and at higher Sequences briefly take a sea-creature form (fast swim, bite).
- **New: Wrath of the Sea.** Mark a target: while they are in or near water, the water rejects them — currents drag them, they cannot swim up, and sea creatures attack them. Authority, not damage.
- Destructive Water Drops: canon "splits water at the atomic level"; keep, use the teardrop visual from the style notes.

### Sequence 2 - Calamity
- **New: Sound of Horror.** A roar that applies Awe to weaker beings over a wide area and makes them flee; equal or stronger beings only hear it. Replaces nothing, fills the canon gap.
- **Magnetism**: move Matter Acceleration (Entities)'s pull here as **Magnetic Pole Pull** (pull, push or spin a target), since canon gives magnetism at Seq 2. At Seq 0 the Matter version upgrades it.
- Wrath: keep (canon Source of Wrath).

### Sequence 1 - Thunder God
- **Lightning Pillar = Heavenly Punishment.** Give it the canon role: hits targets in Conceptualization, Symbolization or light forms and stops them escaping into another domain for a moment. Ocean of Lightning already strips these; the pillar is the single-target version.
- Divine-Wrath (name mention) is excellent flavour; keep.
- Matter Control: keep.

### Sequence 0 - Tyrant
- **Tyranny rework (authority, not radius)**: "Sole Obedience". Weaker beings in range are forced to kneel (Awe + no flight/teleport); Angels are slowed and cannot fly; invisible or possessing beings are revealed and the possession ends. Equal Sequence 0s only feel pressure. Scales by *who* is affected, not by distance.
- **Consolidate Matter**: one Matter Acceleration item with left-click modes (Blocks / Self / Magnetism), plus the Barrier passive. Fewer hotbar slots, same powers.
- **Divine Kingdom (later)**: "Chasm of Storms". Out of scope now; note for the apotheosis work.

## 4. Acting (none exists today)

Canon only gives Seq 7 and 6; the rest are original and should be checked with the maintainer. All are one-shot triggers (event-driven), no per-tick scans.

| Seq | Acting |
|---|---|
| 9 | Swim or sail long distances in the ocean; survive a storm at sea. |
| 8 | Win fights after taking heavy damage; land many hits in a row; drink liquor. |
| 7 | Discover ocean structures and new ocean biomes; sail into unexplored chunks. (canon) |
| 6 | Glide or fly long distances; act on impulse: short cooldown chains of wind abilities. (canon: behave like the wind) |
| 5 | Sing to sea creatures; win a fight with Siren Song active. |
| 4 | Fight inside your own storm; cause disasters at sea. |
| 3 | Subdue Guardians/Elder Guardians and other sea monsters; protect a sea region. |
| 2 | Make many beings flee in fear; strike during a thunderstorm. |
| 1 | Hit beings in concept/symbol forms with lightning. |
| 0 | Command followers who obey out of fear (ties into factions). |

## 5. Rituals (Sequence 5 and above, from canon)

| Seq | Canon | Minecraft version |
|---|---|---|
| 5 | Drink inside the belly of an Obninsk to muffle the sea's voices. | Drink deep underwater, enclosed (no sky access), during a thunderstorm. |
| 4 | Cause an earthquake and tsunami and drink in the middle of it. | Cast Earthquake and Tsunami, then drink while both are still active. |
| 3 | Build a stone tower from seabed to surface by your own power, subdue every powerful creature within 300 nautical miles. | Raise a stone pillar from ocean floor to sea level (placed blocks), then kill every Elder Guardian / sea monster in a radius around it. |
| 2 | Cause a disaster striking a million people, appear at peak despair, stop it alone. | Strike a village with a Calamity ability, let fear peak (villagers panicking), then end it yourself before villagers die. |
| 1 | Disrupt the Sequence 1 rituals of three Sequence 2 Angels with lightning. | Interrupt three advancement rituals (players or Beyonder NPCs) with lightning. Needs a fallback for singleplayer. |
| 0 | 100,000 fearful followers, survive a True God, drink before them. | Faction with enough members who joined under fear/tyranny, survive a Sequence 0 fight, drink with followers present. Ties into the factions branch; design together with it. |

## 6. Visual effect documentation

Follows `docs/fx/SAILOR_STYLE.md` (electric-blue lightning with white core, toon-pixel water, layered funnels) and `.claude/rules/fx-pipeline.md` (events = one-shot `playFX`/`playFXAt`; states = `beginFX`/`sustainFX` + `stopFX`; entity visuals via `LOTMFX.entityFX()`).

**Authoring home:** `client/fx/SailorEffects.java` built with `FXKit` / `FXStage` / `FXMaterials` / `FXShake`, exported with the prefix `sailor` so no other pathway's files are rewritten. All ids live under `assets/lotm/fx/sailor/`.

### 6.1 Shared kits (build these first)
Most abilities reuse a few entities, so a handful of kits cover the pathway.

| Kit id | Used by | Layers | Timing |
|---|---|---|---|
| `sailor/bolt` (entity FX on `LightningEntity`) | Lightning (Target), Lightning Storm, Star of Lightning, Hurricane, Calamity Storm, Matter Acceleration Self, Enable Lightning procs | Stepped pixel trunk strip (white core, #2F6BFF glow), 2-4 tapering branches, navy haze, ground scorch ring | Flicker on 2 / off 2 ×3 with path jitter, cyan flash frame, thick hold, dim afterimage, pixel scatter. Under 12 ticks. |
| `sailor/bolt_impact` | Every bolt landing | Cube-spark burst, short cyan flash light (`flashLightAt`), small shake within 16 blocks | One-shot |
| `sailor/charge_orb` | Lightning Ball, Lightning Ball Absorb, Star of Lightning charge | White-hot point, angular crack lines, thin rotating blue ring; Absorb adds inward-streaking bolts | Sustained while charging, `stopFX` on launch |
| `sailor/water_body` material | Water sphere, Tsunami, Water Manipulation bubbles, Destructive Water Drops | Scrolling diagonal swirl bands (15-20 fps steps), dark blue body, light-blue/white foam fringe, oval highlights | Shared material, not an effect |
| `sailor/funnel` (entity FX on `TornadoEntity`) | Tornado, Hurricane, Calamity Tornado | Stepped streak mesh, glow rim, ground shard burst; flared top, narrow base | Sustained with the entity |
| `sailor/sound_rings` | Siren Songs, Roar, Sonic Boom, Sound of Horror | Concentric flat rings, colour per song | One-shot per pulse |

### 6.2 Per ability

| Ability | Type | Effect id(s) | Description |
|---|---|---|---|
| Natural Environment | passive | `sailor/scales_shimmer` | One-shot faint blue scale shimmer on the skin when entering water/rain. Never per tick. |
| Cogitation | state | `sailor/cogitation` | Sustained slow water ripple ring at the feet. |
| Raging Blows | event | `sailor/rage_hit`, `sailor/rage_finisher` | Ember-orange cube sparks per hit; finisher adds a heat-white shockwave and short shake. |
| Anger | state | `sailor/anger_aura` | Sustained ember haze that thickens with the meter; only sent when the meter crosses a step. |
| Projectile Control | toggle | `sailor/target_lock` | One-shot on enable; a thin cyan trail on curved projectiles. |
| Enable Lightning | toggle | `sailor/static_on` | One-shot arc crawl on enable; procs use `sailor/bolt`. |
| Water Manipulation Push/Pull/Drown | event + state | `sailor/water_bubble`, `sailor/water_splash`, `sailor/drown_film` | Bubble uses water_body; splash of cube droplets on hit; Drown is a sustained clinging film on the head, stopped when it ends. |
| Water Sphere | state | `sailor/water_sphere`, `sailor/water_sphere_burst` | Sustained toon sphere; burst of droplets on end. |
| Wind Blade | event | `sailor/wind_blade` | Nearly colourless low-alpha crescent with a white edge glint; block-cut chips. |
| Wind Glide / Flight | state | `sailor/wind_wisps` | Sustained thin wisps trailing the body; one-shot gust ring on each Flight push. |
| Wind Sense | toggle | `sailor/wind_sense_pulse` | One-shot outward wind ring on enable. |
| Sharp Wind | event | reuses `sailor/funnel` at small scale | Mini tornado. |
| Acidic Rain | state | `sailor/acid_rain` | Sustained sickly green-teal pixel drops over the area, hiss sparks on armour. |
| Siren Song (4) | state + event | `sailor/sound_rings` per pulse, `sailor/siren_notes` | Rings in a colour per song (harm/fury red, weaken grey, strengthen teal, stun white); sustained notes around the singer. Starting a new song `stopFX`es the old one. |
| Tsunami | event | `sailor/tsunami_wall`, `sailor/tsunami_crest` | Blocky curling wall with water_body, foam crest, droplet sparkle and base mist. Seal mode adds a navy seal glyph on the sealed target. |
| Tornado / Hurricane | entity + state | `sailor/funnel`, `sailor/hurricane_sky` | Funnels via the kit; Hurricane adds a sky blackout (see 6.3). |
| Roar | event | `sailor/roar_cone` | Sound rings compressed into a cone, block-dust along the path. |
| Earthquake (reworked) | event | `sailor/quake_crack`, `sailor/quake_lava` | Crack lines spreading on the ground with in-place block shake (`FXShake`), lava glow in cracks at high Sequences. |
| Downpour (new) | state | `sailor/downpour` | Sustained heavier rain sheet and low cloud ceiling over the area, sky dimmed. |
| Rain Eyes | toggle | `sailor/rain_eye_mark` | One-shot small eye glint above each revealed Beyonder (viewer = caster only). |
| Sea Master (new) | event | `sailor/sea_command` | Bubbling ring around commanded creatures. |
| Wrath of the Sea (new) | state | `sailor/sea_reject` | Sustained dark current swirl around the marked target while in water. |
| Sonic Boom | event | `sailor/sonic_cone`, `sailor/thunderclap` | Vapour cone behind the caster on dash; Shift clap is a white ring plus bolt_impact. |
| Lightning Storm | state | `sailor/storm_cloud`, `sailor/bolt` | Sustained cloud disc over the area, bolts from the kit, sky blackout. |
| Destructive Water Drops | entity | `sailor/water_drop` | Pointed pixel teardrop (normal alpha, 4 shades, white glint) replacing the "atom" look; implosion then white flash on trigger. |
| Volcanic Eruption | state | `sailor/eruption_vent` | Sustained glowing vent under each target, ember cubes and dark smoke. |
| Lightning Ball | entity + event | `sailor/charge_orb`, `sailor/ball_detonation` | Kit orb in flight; detonation is a large angular crack flash plus bolt rain. |
| Extreme Coldness | event | `sailor/frost_wave` | Pale cyan ground wave turning white, ice-shard cubes, brief cold fog (`playFogAt`). |
| Wrath | state | `sailor/wrath_aura` | Sustained ember-to-heat-white flicker around the target; one-shot flare on apply. |
| Calamity Incarnation (Tornado) | state | `sailor/funnel` at body scale | Funnel anchored to the caster, `stopFX` on end. |
| Calamity Incarnation (Storm) | state | `sailor/storm_body`, `sailor/bolt` | Caster wrapped in stepped cloud and crawling arcs; sky blackout. |
| Matter Control | toggle | `sailor/magnet_field` | One-shot field ripple on enable; thin arcs bending toward the look point when redirecting lightning. |
| Star of Lightning | state + event | `sailor/charge_orb` (body), `sailor/star_release` | Arcs collapse into the chest, then a star-shaped burst of bolts. |
| Lightning Pillar | entity | `sailor/lightning_pillar` (id already registered) | Thick stepped column, branching bolts around the base, ground crack ring. Fills the missing file. |
| Light Transformation | event | `sailor/light_dash` | Straight white-blue streak from start to end point, sparks along it. |
| Ocean of Lightning | state | `sailor/dark_cloud` on `DarkCloudEntity`, `sailor/bolt` | Pixel storm cloud per entity, spreading over three seconds, sky blackout. |
| Storm Seal | entity + event | `sailor/storm_seal_orb`, `sailor/storm_seal_lock` | Compressed swirling storm ball; on seal, a rotating navy storm ring around the target for the seal's length. |
| Tyranny (reworked) | event + state | `sailor/tyranny_pulse`, `sailor/kneel_pressure` | One dark-blue pressure ring outward with a deep shake; sustained downward pressure lines over each kneeling target. |
| Matter Acceleration Blocks | entity | `sailor/accel_trail` | Blocks orbit with a faint blue rim, then leave a straight light trail and impact crack. |
| Matter Acceleration Self | state + event | `sailor/time_freeze_tint`, `sailor/light_dash` | Desaturate (FXStage) while choosing points, light dashes between them. |
| Magnetism / Barrier | state | `sailor/magnet_field` | Sustained faint field shell; arcs to deflected projectiles. |

### 6.3 New infrastructure needed (flag to maintainer)
1. **Sky blackout** for Hurricane, Lightning Storm, Downpour, Ocean of Lightning, Calamity Storm. Needs a client sky/ambient dimming hook driven by a sustained server state (per viewer, shadow-world aware, ends with the ability). No such mechanism exists today. This is new infrastructure on the `PlayFXS2C`/`ClientUtil` path.
2. **Pixel lightning strip texture** and **stepped funnel mesh**: generate through `tools/fx/ToolkitTextures.java` / `ToolkitMeshes.java`.
3. **Style reference images**: add `docs/fx_refs/` (or remove the references from SAILOR_STYLE.md).

### 6.4 Priority
1. `sailor/bolt` + `bolt_impact` (covers about 10 abilities at once).
2. `sailor/funnel`, `charge_orb`, `water_body` material.
3. Abilities with **no visual at all**: Tyranny, Wrath, Acidic Rain, Extreme Coldness, Siren buffs, Rain Eyes, Matter Control, Tsunami.
4. Sky blackout and the remaining per-ability effects.

## 7. Suggested order of work
1. Fix descriptions (`sailor.json` numbers) — small, no gameplay risk.
2. Acting and rituals — needed for progression to work.
3. Shared FX kits (6.1).
4. Gameplay reworks, one Sequence at a time, low to high; Tyranny and Matter consolidation last.
