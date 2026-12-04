---
title: "Config"
source: "https://lord-of-the-mysteries-craft.fandom.com/wiki/Config"
tags: [lotm-mod-wiki]
---
# Config

### Config Options

You can change some aspects of the mod to fit your world best using config options with the command /config showfile lotm common, server or client (depending on the config)

All of them are below.
| Config Name | Purpose |
|---|---|
| Damage Multiplier | Default 1, Max of 10, Min of 1 The amount that damage should be multiplied by in the mod, damage doesn't mean damage dealt, but just how much stronger the ability will be in one way or another.  The ability can either be made to have a larger range, longer effect duration, more damage, or something else. Very case by case |
| Health Multiplier | Default 1, Max of 10, Min of 1 The amount of additional health provided to someone by being a beyonder, being used via multiplication.  Let's say you set this value to four, and being a Sequence 8 gives you 25 Max HP regularly, it would be changed to 40 |
| Abilities should break blocks | Defaulted true, If false, most abilities that don't rely on block breaking/altering to work properly won't destroy/alter blocks |
| Proximity chat | Defaulted false, If true, your chat messages will only be shown to players within 30 blocks of you |
| Mobs destroy blocks | Defaulted false., if true, mobs will be allowed to destroy blocks with abilities. |
| Only One God | Defaulted false, if true, only one sequence 0 will be allowed per world |
| NPC should spawn | Defaulted fale, if true, PCs will spawn throughout your world with some being able to use beyonder abilities |
| Should drop Characteristic | Defaulted false, if true, when killed by a player, you will drop a beyonder characteristic which can be used to make potions, substituting main ingredients. |
| Should Reset Sequence | Defaulted false, if you have the config option to drop characteristics on death, this will control whether you reset a sequence (if true) or simply go down a sequence (if false) |
| should Have Pathway Safety Net | Defaulted false, If you have the config option to drop characteristics on death, this will control if at sequences 8 and 4, you don't decrement a sequence or drop characteristics. |
| Mobs Should Activate Calamities | Defaulted false, If true, mobs from Monster Sequence 6 or higher will have calamities activate passively |
| Mobs Should Only Use Abilities On Players | Defaulted true, if false, mobs will only use abilities on players and not other mobs |
| Should have factions | Defaulted false, if true, you can use commands to make factions and play with them as you would with a plugin. |
| Should have Beyonder Suppression | Defaulted true, if enabled, beyonders of higher sequences will deal less damage to beyonders of lower sequences, for example, a Sequence 5 will only deal 15% of their original damage to a Sequence 3. This effect is amplified by those of the same pathway |
| Safe Sequences | List of sequence numbers (0-9) where players won't drop characteristics or decrement sequence on death.  Example: [8, 4] means sequences 8 and 4 are protected.  Leave empty [] to disable this feature.  |
| Weak Mobs Corruption And Luck | Defaulted true, if enabled, weak mobs will also be able to be under the effects of corruption/luck/misfortune, but at the cost of a bit of lag. Disable if your server is laggy |
| Required To Know Recipes | Defaulted true, If enabled, you will need to naturally find potion recipes before you can successfully craft them in a potion cauldron. |
| Immunity Timer | Defaulted true, the amount of time (in seconds) you have as a immunity time to having your sequence regress after dying, if the others config options are enabled.  Let's say you set this value to 60, for one minute, you won't be able to have your sequence regressed.  Range: 1 ~ 10000  Immunity Timer = 1   |

---
Source: [Config on the LOTMCraft Wiki](https://lord-of-the-mysteries-craft.fandom.com/wiki/Config). Back to [[Mod Wiki Index]].
