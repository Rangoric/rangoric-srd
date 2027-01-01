---
srd-type: "class"
section: "Classes"
alignment: "Any"
hit-die: "d10"
bab: full
fort: good
ref: good
will: poor
skill-points: "4 + Int modifier"
status: draft
pi-review: 2026-11-10
kind: "Class"
image: "[[rangoric-art/pictures/class-gunslinger.png]]"
cssclasses: [srd-card, srd-class]
decks:
  - id: gunslinger-features
    name: "Class Features"
    cards: [hit-die-d10, bab-full, fortitude-good, reflex-good, will-poor, skill-points-4, gunslinger-level-point]
  - id: gunslinger-bonus-feat
    name: "Gunslinger Bonus Feat"
    capacity:
      - tag: gunslinger-bonus
        value: 1
cards:
  - id: gunslinger-level-0
    name: "Gunslinger"
    tags: [class-level, class-level/gunslinger, level-slot, abstract, unique]
    decks: [gunslinger-features]
  - id: gunslinger-level-1
    base: gunslinger-level-0
    name: "Gunslinger 1"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/gunslinger
        maximum: 0
        as-of: levels
    decks:
      - id: gunslinger-features
        cards: [fortitude-good-bonus, reflex-good-bonus, gunslinger-deed-deadeye, gunslinger-deed-gunslingers-dodge, gunslinger-deed-quick-clear, gunslinger-grit, gunslinger-gunsmith]
      - id: gunslinger-gunsmith-feat
        name: "Gunsmith"
        granted: true
        cards: [gunsmithing]
      - id: gunslinger-class-skills
        name: "Class Skills"
        cards: [class-skill-acrobatics, class-skill-athletics, class-skill-deception, class-skill-engineering, class-skill-fieldcraft, class-skill-intimidation, class-skill-investigation, class-skill-medicine, class-skill-perception, class-skill-sleight-of-hand, class-skill-society]
      - id: proficiencies
        name: "Proficiencies"
        cards: [simple-weapon-proficiency, martial-weapon-proficiency, weapon-proficiency-firearms, armor-proficiency-light]
  - id: gunslinger-level-2
    base: gunslinger-level-0
    name: "Gunslinger 2"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/gunslinger
        minimum: 1
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/gunslinger
        maximum: 1
        as-of: levels
    decks:
      - id: gunslinger-features
        cards: [gunslinger-nimble-1]
  - id: gunslinger-level-3
    base: gunslinger-level-0
    name: "Gunslinger 3"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/gunslinger
        minimum: 2
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/gunslinger
        maximum: 2
        as-of: levels
    decks:
      - id: gunslinger-features
        cards: [gunslinger-deed-gunslinger-initiative, gunslinger-deed-pistol-whip, gunslinger-deed-utility-shot]
  - id: gunslinger-level-4
    base: gunslinger-level-0
    name: "Gunslinger 4"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/gunslinger
        minimum: 3
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/gunslinger
        maximum: 3
        as-of: levels
    decks:
      - gunslinger-bonus-feat
  - id: gunslinger-level-5
    base: gunslinger-level-0
    name: "Gunslinger 5"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/gunslinger
        minimum: 4
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/gunslinger
        maximum: 4
        as-of: levels
    decks:
      - id: gunslinger-features
        cards: [gunslinger-gun-training]
  - id: gunslinger-level-6
    base: gunslinger-level-0
    name: "Gunslinger 6"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/gunslinger
        minimum: 5
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/gunslinger
        maximum: 5
        as-of: levels
    decks:
      - id: gunslinger-features
        cards: [gunslinger-nimble-2]
  - id: gunslinger-level-7
    base: gunslinger-level-0
    name: "Gunslinger 7"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/gunslinger
        minimum: 6
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/gunslinger
        maximum: 6
        as-of: levels
    decks:
      - id: gunslinger-features
        cards: [gunslinger-deed-dead-shot, gunslinger-deed-startling-shot, gunslinger-deed-targeting]
  - id: gunslinger-level-8
    base: gunslinger-level-0
    name: "Gunslinger 8"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/gunslinger
        minimum: 7
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/gunslinger
        maximum: 7
        as-of: levels
    decks:
      - gunslinger-bonus-feat
  - id: gunslinger-level-9
    base: gunslinger-level-0
    name: "Gunslinger 9"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/gunslinger
        minimum: 8
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/gunslinger
        maximum: 8
        as-of: levels
    decks:
      - id: gunslinger-features
        cards: [gunslinger-gun-training]
  - id: gunslinger-level-10
    base: gunslinger-level-0
    name: "Gunslinger 10"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/gunslinger
        minimum: 9
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/gunslinger
        maximum: 9
        as-of: levels
    decks:
      - id: gunslinger-features
        cards: [gunslinger-nimble-3]
  - id: gunslinger-level-11
    base: gunslinger-level-0
    name: "Gunslinger 11"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/gunslinger
        minimum: 10
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/gunslinger
        maximum: 10
        as-of: levels
    decks:
      - id: gunslinger-features
        cards: [gunslinger-deed-bleeding-wound, gunslinger-deed-expert-loading, gunslinger-deed-lightning-reload]
  - id: gunslinger-level-12
    base: gunslinger-level-0
    name: "Gunslinger 12"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/gunslinger
        minimum: 11
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/gunslinger
        maximum: 11
        as-of: levels
    decks:
      - gunslinger-bonus-feat
  - id: gunslinger-level-13
    base: gunslinger-level-0
    name: "Gunslinger 13"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/gunslinger
        minimum: 12
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/gunslinger
        maximum: 12
        as-of: levels
    decks:
      - id: gunslinger-features
        cards: [gunslinger-gun-training]
  - id: gunslinger-level-14
    base: gunslinger-level-0
    name: "Gunslinger 14"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/gunslinger
        minimum: 13
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/gunslinger
        maximum: 13
        as-of: levels
    decks:
      - id: gunslinger-features
        cards: [gunslinger-nimble-4]
  - id: gunslinger-level-15
    base: gunslinger-level-0
    name: "Gunslinger 15"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/gunslinger
        minimum: 14
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/gunslinger
        maximum: 14
        as-of: levels
    decks:
      - id: gunslinger-features
        cards: [gunslinger-deed-evasive, gunslinger-deed-menacing-shot, gunslinger-deed-slingers-luck]
  - id: gunslinger-level-16
    base: gunslinger-level-0
    name: "Gunslinger 16"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/gunslinger
        minimum: 15
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/gunslinger
        maximum: 15
        as-of: levels
    decks:
      - gunslinger-bonus-feat
  - id: gunslinger-level-17
    base: gunslinger-level-0
    name: "Gunslinger 17"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/gunslinger
        minimum: 16
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/gunslinger
        maximum: 16
        as-of: levels
    decks:
      - id: gunslinger-features
        cards: [gunslinger-gun-training]
  - id: gunslinger-level-18
    base: gunslinger-level-0
    name: "Gunslinger 18"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/gunslinger
        minimum: 17
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/gunslinger
        maximum: 17
        as-of: levels
    decks:
      - id: gunslinger-features
        cards: [gunslinger-nimble-5]
  - id: gunslinger-level-19
    base: gunslinger-level-0
    name: "Gunslinger 19"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/gunslinger
        minimum: 18
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/gunslinger
        maximum: 18
        as-of: levels
    decks:
      - id: gunslinger-features
        cards: [gunslinger-deed-cheat-death, gunslinger-deed-deaths-shot, gunslinger-deed-stunning-shot]
  - id: gunslinger-level-20
    base: gunslinger-level-0
    name: "Gunslinger 20"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/gunslinger
        minimum: 19
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/gunslinger
        maximum: 19
        as-of: levels
    decks:
      - gunslinger-bonus-feat
      - id: gunslinger-features
        cards: [gunslinger-true-grit]
  - id: gunslinger-level-point
    name: "Gunslinger Level +1"
    on: Gunslinger Level
    type: levels
    magnitude: 1
  - id: query-gunslinger-level
    name: "Gunslinger Level"
    tags: [query]
    steps:
      - add-value: Gunslinger Level
        sum-of: [levels]
  - id: gunslinger-grit
    name: "Grit"
  - id: gunslinger-gunsmith
    name: "Gunsmith"
  - id: gunslinger-nimble-1
    name: "Nimble +1"
    on: AC In Light Or No Armor
    type: dodge
    magnitude: 1
  - id: gunslinger-nimble-2
    name: "Nimble +2"
    on: AC In Light Or No Armor
    type: dodge
    magnitude: 1
  - id: gunslinger-nimble-3
    name: "Nimble +3"
    on: AC In Light Or No Armor
    type: dodge
    magnitude: 1
  - id: gunslinger-nimble-4
    name: "Nimble +4"
    on: AC In Light Or No Armor
    type: dodge
    magnitude: 1
  - id: gunslinger-nimble-5
    name: "Nimble +5"
    on: AC In Light Or No Armor
    type: dodge
    magnitude: 1
  - id: gunslinger-gun-training
    name: "Gun Training"
    tags: [unique]
    pick-tags: [weapon, weapon-group/firearms]
    effects:
      - override: query-weapon-no-strength-dexterity-damage
        for: pick
      - on: Misfire # a broken firearm's misfire value rises by 2 instead of 4 (equipment/Firearms)
        type: untyped
        magnitude: -2
        for: pick
        for-query: query-weapon-broken
  - id: gunslinger-true-grit
    name: "True Grit"
  - id: bonus-grit-feat
    name: "Grit Feat"
    tags: [gunslinger-bonus]
    decks:
      - id: bonus-grit-feat-feat
        name: "Grit Feat"
        capacity:
          - tag: grit
            value: 1
---

# Gunslinger

_Class_

![[rangoric-art/pictures/class-gunslinger.png|300]]

- **Hit Die** d10
- **[[rangoric-srd/rules/Base Attack Bonus|Attack Bonus]]** Full
- **[[rangoric-srd/rules/Saving Throws|Good Saves]]** Fortitude, Reflex
- **Skill Points** 4 + Int
- **Alignment** Any

For a renegade few, battle sounds different than it does for the typical fighter. The clash of steel and the sizzle of spell energy are drowned out by the thunderous rhythm of gunfire—the pounding beat of the gunslinger.

Gunslingers are a bold and mysterious lot. While many treat the secrets of black powder with the same care and reverence that a wizard typically reserves for his spellbook, most gunslingers know that firearms are a secret that cannot remain concealed forever. While current firearms are simple, often imprecise, and even dangerous devices, they are a technology on the move, and one that will become even more powerful when it is fully fused with magic.

**Role**: Gunslingers are thunderous artillery, often found where the fighting is fiercest. Brave, clever, and frequently foolhardy, many gunslingers push to position themselves at close range, barrels blazing, to take down their foes and demoralize their enemies. Other gunslingers are masters of distant death, picking off enemies from afar with their strange and wondrous weapons.

## Class Skills

The gunslinger’s class skills (and the key ability for each skill) are [[rangoric-srd/skills/Acrobatics|Acrobatics]] (Dex), [[rangoric-srd/skills/Athletics|Athletics]] (Str), [[rangoric-srd/skills/Deception|Deception]] (Cha), [[rangoric-srd/skills/Engineering|Engineering]] (Int), [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] (Wis), [[rangoric-srd/skills/Intimidation|Intimidation]] (Cha), [[rangoric-srd/skills/Investigation|Investigation]] (Int), [[rangoric-srd/skills/Medicine|Medicine]] (Int), [[rangoric-srd/skills/Perception|Perception]] (Wis), [[rangoric-srd/skills/Sleight of Hand|Sleight of Hand]] (Dex), and [[rangoric-srd/skills/Society|Society]] (Int).

**Table: The Gunslinger** ^table-the-gunslinger

| Level | Special               |
| ----- | --------------------- |
| 1st   | deeds, grit, gunsmith |
| 2nd   | nimble +1             |
| 3rd   | deeds                 |
| 4th   | bonus feat            |
| 5th   | gun training 1        |
| 6th   | nimble +2             |
| 7th   | deeds                 |
| 8th   | bonus feat            |
| 9th   | gun training 2        |
| 10th  | nimble +3             |
| 11th  | deeds                 |
| 12th  | bonus feat            |
| 13th  | gun training 3        |
| 14th  | nimble +4             |
| 15th  | deeds                 |
| 16th  | bonus feat            |
| 17th  | gun training 4        |
| 18th  | nimble +5             |
| 19th  | deeds                 |
| 20th  | bonus feat, true grit |

## Class Features

All of the following are class features of the gunslinger. Firearms follow their own rules: see [[rangoric-srd/equipment/Firearms|Firearms]].

**Weapon and Armor Proficiency**: Gunslingers are proficient with all simple and martial weapons, and with all [[rangoric-srd/equipment/Firearms|firearms]]. They are proficient with all light armor.

**Gunsmith**: At 1st level, a gunslinger gains one of the following firearms of her choice: [[rangoric-srd/equipment/weapons/Blunderbuss|blunderbuss]], [[rangoric-srd/equipment/weapons/Musket|musket]], or [[rangoric-srd/equipment/weapons/Pistol|pistol]]. Her starting weapon is battered, and only she knows how to use it properly. All other creatures treat her gun as if it had the [[rangoric-srd/rules/conditions/Broken (Condition)|broken]] condition. If the weapon already has the broken condition, it does not work at all for anyone else trying to use it. This starting weapon can only be sold for scrap (it's worth 4d10 gp when sold). The gunslinger also gains [[rangoric-srd/feats/Gunsmithing|Gunsmithing]] as a bonus feat. ^gunslinger-gunsmith

**Grit (Ex)**: A gunslinger makes her mark upon the world with daring deeds. Some gunslingers claim they belong to a mystical way of the gun, but it's more likely that the volatile nature of firearms simply prunes the unlucky and careless from their ranks. Whatever the reason, all gunslingers have grit. In game terms, grit is a fluctuating measure of a gunslinger's ability to perform amazing actions in combat. At the start of each day, a gunslinger gains a number of grit points equal to her Wisdom modifier (minimum 1). Her grit goes up or down throughout the day, but usually cannot go higher than her Wisdom modifier (minimum 1), though some feats and magic items may affect this maximum. A gunslinger spends grit to accomplish deeds (see below), and regains grit in the following ways. ^gunslinger-grit

**Critical Hit with a Firearm**: Each time the gunslinger confirms a critical hit with a firearm attack while in the heat of combat, she regains 1 grit point. Confirming a critical hit on a helpless or unaware creature or on a creature that has fewer Hit Dice than half the gunslinger's character level does not restore grit.

**Killing Blow with a Firearm**: When the gunslinger reduces a creature to 0 or fewer hit points with a firearm attack while in the heat of combat, she regains 1 grit point. Destroying an unattended object, reducing a helpless or unaware creature to 0 or fewer hit points, or reducing a creature that has fewer Hit Dice than half the gunslinger's character level to 0 or fewer hit points does not restore any grit.

**Optional Rule: Daring Act**: Each time a gunslinger performs a daring act, she can regain grit. As a general guideline, a daring act should be risky and dramatic. It should take a good deal of guts, and its outcome should have a low probability of success. If it is successful, the gunslinger regains 1 grit point. ^gunslinger-daring-act

Before attempting a daring act, the player should ask the GM whether the act qualifies. The GM is the final arbiter of what's considered a daring act, and can grant a regained grit point for a daring act even if the player does not ask beforehand whether the act qualifies.

**Deeds**: Gunslingers spend grit points to accomplish deeds. Most deeds grant the gunslinger some momentary bonus or effect, but there are some that provide longer-lasting effects. Some deeds stay in effect as long as the gunslinger has at least 1 grit point. The following is the list of base gunslinger deeds. A gunslinger can only perform deeds of her level or lower. Unless otherwise noted, a deed can be performed multiple successive times, as long as the appropriate amount of grit is spent to perform the deed. ^gunslinger-deeds

The deeds, by the level they're gained (one note each; see [[rangoric-srd/class-options/deeds/Deeds#Gunslinger deeds|Deeds]]):

**1st level**

![[rangoric-srd/class-options/deeds/Deadeye (Deed)]]

![[rangoric-srd/class-options/deeds/Gunslinger's Dodge (Deed)]]

![[rangoric-srd/class-options/deeds/Quick Clear (Deed)]]

**3rd level**

![[rangoric-srd/class-options/deeds/Gunslinger Initiative (Deed)]]

![[rangoric-srd/class-options/deeds/Pistol-Whip (Deed)]]

![[rangoric-srd/class-options/deeds/Utility Shot (Deed)]]

**7th level**

![[rangoric-srd/class-options/deeds/Dead Shot (Deed)]]

![[rangoric-srd/class-options/deeds/Startling Shot (Deed)]]

![[rangoric-srd/class-options/deeds/Targeting (Deed)]]

**11th level**

![[rangoric-srd/class-options/deeds/Bleeding Wound (Gunslinger Deed)]]

![[rangoric-srd/class-options/deeds/Expert Loading (Deed)]]

![[rangoric-srd/class-options/deeds/Lightning Reload (Deed)]]

**15th level**

![[rangoric-srd/class-options/deeds/Evasive (Gunslinger Deed)]]

![[rangoric-srd/class-options/deeds/Menacing Shot (Deed)]]

![[rangoric-srd/class-options/deeds/Slinger's Luck (Deed)]]

**19th level**

![[rangoric-srd/class-options/deeds/Cheat Death (Gunslinger Deed)]]

![[rangoric-srd/class-options/deeds/Death's Shot (Deed)]]

![[rangoric-srd/class-options/deeds/Stunning Shot (Deed)]]

**Nimble (Ex)**: Starting at 2nd level, a gunslinger gains a +1 dodge bonus to AC while wearing light or no armor. Anything that causes the gunslinger to lose her Dexterity bonus to AC also causes the gunslinger to lose this dodge bonus. This bonus increases by +1 for every four levels beyond 2nd level (to a maximum of +5 at 20th level). ^gunslinger-nimble

**Bonus Feats**: At 4th level, and every four levels thereafter, a gunslinger gains a bonus feat in addition to those gained by normal advancement. These bonus feats must be [[rangoric-srd/feats/Feats Fighter Bonus|combat]] or grit feats. A gunslinger can take a [[rangoric-srd/class-options/dares/Dares|dare]] in place of one of them. ^gunslinger-bonus-feats

**Gun Training (Ex)**: Starting at 5th level, a gunslinger can select one specific type of firearm (such as an axe musket, blunderbuss, musket, or pistol). She gains a bonus equal to her Dexterity modifier on damage rolls when firing that type of firearm. Furthermore, when she [[rangoric-srd/equipment/Firearms#Misfires|misfires]] with that type of firearm, the misfire value of that firearm increases by 2 instead of 4. ^gunslinger-gun-training

Every four levels thereafter (9th, 13th, and 17th), the gunslinger picks up another type of firearm, gaining these bonuses for those types as well.

**True Grit (Ex)**: At 20th level, a gunslinger picks two deeds that she has access to and that she must spend grit to perform. She can perform these deeds for 1 grit point fewer (minimum 0) than usual. If the number of grit points to perform a deed is reduced to 0, the gunslinger can perform this deed as long as she has at least 1 grit point. If a deed could already be performed as long as she had at least 1 grit point, she can now perform that deed even when she has no grit points. ^gunslinger-true-grit

**Archetypes**: A gunslinger can take one or more [[rangoric-srd/class-options/archetypes/Archetypes|archetypes]], which replace some of the class features above with others. The gunslinger’s archetypes, with what each replaces: ^gunslinger-archetypes

![[rangoric-srd/class-options/archetypes/Archetypes Index.base#Gunslinger]]

**Class Bonuses**: Members of some ancestries gain a [[rangoric-srd/ancestries/PC Ancestries#^class-bonuses|class bonus]] for each level they have in this class. The gunslinger’s class bonuses, by ancestry: ^gunslinger-class-bonuses

![[rangoric-srd/ancestries/class-bonuses/Class Bonuses.base#Gunslinger]]
