---
title: "Commands"
source: "https://lord-of-the-mysteries-craft.fandom.com/wiki/Commands"
tags: [lotm-mod-wiki]
---
# Commands

In this mod, there are various commands that can be used to either set your pathway and sequence, register abilities to the ability user, or register custom recipes, this page will go over all of the ones available.
|  ==== Command name ==== |  ==== **Command Example** ==== |  ==== Command Description ==== |
|---|---|---|
| /abilities | /abilities | Use in order to open a menu that displays all available abilities. You can also click on an ability in order to put it into your inventory. |
| /abilityput | /abilityput XXXXX lotm:awe /abilityput load | Use in order to register an ability to the Ability User. You can use any 5 input combination of X and O to register the ability that follows to the ability user. In addition, you can use /abilityput load in order to load preset abilities for your sequence and pathway. Be aware however, it won't include all abilities, since some are better to cycle through or use while they're in your inventory. |
| /ally | /ally add SwimmingTuna /ally remove SwimmingTuna /ally list | Used in order to add, remove, or list all your allies. If someone is an ally, then they won't take damage from many of your attacks, not all though, as some like Tornado or Earthquake wouldn't make sense to not harm allies if they're caught up in it. |
| /beyonder | /beyonder lotm:sailor 3 | Used in order to set your pathway and sequence. |
| /fatedconnection | /fatedconnection SwimmingTuna lotm:auraofchaos | Used by the monster pathway for the Fated Connection ability. |
| /playermob | /playermob spawn SwimmingTuna ~ ~ ~ lotm:spectator 8 | Used to someone in NPCs, you can also pass in a name in order for the NPC to have the texture of a specific player. You can also pass in a pathway and sequence in order to have them spawn as such. |
| /beyonderentity | /beyonderentity add minecraft:zombie lotm:spectator 7 /beyonderentity remove minecraft:zombie | On use, makes ALL entities of the type you chose that sequence/pathway. So from the previous column, it would be all zombies becoming psychiatrists. They would gain all the potion effects and passives as the pathway you chose for them and are able to use all their abilities, choosing the most important ones for each situation. Use the /remove version to remove their beyonder status. |
| /beyonderrecipe | /beyonderrecipe add lotm:spectator_9_potion ingredients 2 minecraft:wheat lotm:black_grass soulslike_weaponry:lord_soul   /beyonderrecipe remove lotm:monster_3_potion  /beyonderrecipe load | Used to add/remove recipes for a specific potion to/from the Potion Cauldron. You must pass in the potion first, very important. The ingredients part is constant, and the number after is the amount of main ingredients there are in that recipe. The main ingredients are decided by the first X, with X being the number you put, ingredients after the number. So in the case of the top example on the previous column, it would be Wheat and Black Grass. You can also use /beyonderrecipe load in order to load all recipes for the modpack. |

---
Source: [Commands on the LOTMCraft Wiki](https://lord-of-the-mysteries-craft.fandom.com/wiki/Commands). Back to [[Mod Wiki Index]].
