---
srd-type: "class"
section: "Classes"
alignment: "Any"
hit-die: "d10"
bab: full
fort: poor
ref: good
will: poor
skill-points: "4 + Int modifier"
status: draft
pi-review: 2026-11-09
kind: "Class"
image: "[[rangoric-art/pictures/class-swashbuckler.png]]"
cssclasses: [srd-card, srd-class]
decks:
  - id: swashbuckler-features
    name: "Class Features"
    cards: [hit-die-d10, bab-full, fortitude-poor, reflex-good, will-poor, skill-points-4, swashbuckler-level-point]
  - id: swashbuckler-bonus-feat
    name: "Swashbuckler Bonus Feat"
    capacity:
      - tag: bonus-feat-or-dare
        value: 1
cards:
  - id: swashbuckler-level-0
    name: "Swashbuckler"
    tags: [class-level, class-level/swashbuckler, level-slot, abstract, unique]
    decks: [swashbuckler-features]
  - id: swashbuckler-level-1
    base: swashbuckler-level-0
    name: "Swashbuckler 1"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/swashbuckler
        maximum: 0
        as-of: levels
    decks:
      - id: swashbuckler-features
        cards: [reflex-good-bonus, swashbuckler-panache, swashbuckler-finesse]
      - id: swashbuckler-deeds-1
        name: "Deeds"
        granted: true
        cards: [swashbuckler-deed-derring-do, swashbuckler-deed-dodging-panache, swashbuckler-deed-opportune-parry-and-riposte]
      - id: swashbuckler-class-skills
        name: "Class Skills"
        cards: [class-skill-acrobatics, class-skill-athletics, class-skill-deception, class-skill-escape-artist, class-skill-intimidation, class-skill-investigation, class-skill-perception, class-skill-persuasion, class-skill-sense-motive, class-skill-sleight-of-hand, class-skill-society]
      - id: proficiencies
        name: "Proficiencies"
        cards: [simple-weapon-proficiency, martial-weapon-proficiency, armor-proficiency-light, shield-proficiency-buckler]
  - id: swashbuckler-level-2
    base: swashbuckler-level-0
    name: "Swashbuckler 2"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/swashbuckler
        minimum: 1
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/swashbuckler
        maximum: 1
        as-of: levels
    decks:
      - id: swashbuckler-features
        cards: [swashbuckler-charmed-life-3]
  - id: swashbuckler-level-3
    base: swashbuckler-level-0
    name: "Swashbuckler 3"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/swashbuckler
        minimum: 2
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/swashbuckler
        maximum: 2
        as-of: levels
    decks:
      - id: swashbuckler-features
        cards: [swashbuckler-nimble-1]
      - id: swashbuckler-deeds-3
        name: "Deeds"
        granted: true
        cards: [swashbuckler-deed-kip-up, swashbuckler-deed-menacing-swordplay, swashbuckler-deed-precise-strike, swashbuckler-deed-swashbuckler-initiative]
  - id: swashbuckler-level-4
    base: swashbuckler-level-0
    name: "Swashbuckler 4"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/swashbuckler
        minimum: 3
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/swashbuckler
        maximum: 3
        as-of: levels
    decks:
      - swashbuckler-bonus-feat
  - id: swashbuckler-level-5
    base: swashbuckler-level-0
    name: "Swashbuckler 5"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/swashbuckler
        minimum: 4
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/swashbuckler
        maximum: 4
        as-of: levels
    decks:
      - id: swashbuckler-features
        cards: [swashbuckler-weapon-training-1]
  - id: swashbuckler-level-6
    base: swashbuckler-level-0
    name: "Swashbuckler 6"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/swashbuckler
        minimum: 5
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/swashbuckler
        maximum: 5
        as-of: levels
    decks:
      - id: swashbuckler-features
        cards: [swashbuckler-charmed-life-4]
  - id: swashbuckler-level-7
    base: swashbuckler-level-0
    name: "Swashbuckler 7"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/swashbuckler
        minimum: 6
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/swashbuckler
        maximum: 6
        as-of: levels
    decks:
      - id: swashbuckler-features
        cards: [swashbuckler-nimble-2]
      - id: swashbuckler-deeds-7
        name: "Deeds"
        granted: true
        cards: [swashbuckler-deed-superior-feint, swashbuckler-deed-swashbucklers-grace, swashbuckler-deed-targeted-strike]
  - id: swashbuckler-level-8
    base: swashbuckler-level-0
    name: "Swashbuckler 8"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/swashbuckler
        minimum: 7
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/swashbuckler
        maximum: 7
        as-of: levels
    decks:
      - swashbuckler-bonus-feat
  - id: swashbuckler-level-9
    base: swashbuckler-level-0
    name: "Swashbuckler 9"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/swashbuckler
        minimum: 8
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/swashbuckler
        maximum: 8
        as-of: levels
    decks:
      - id: swashbuckler-features
        cards: [swashbuckler-weapon-training-2]
  - id: swashbuckler-level-10
    base: swashbuckler-level-0
    name: "Swashbuckler 10"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/swashbuckler
        minimum: 9
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/swashbuckler
        maximum: 9
        as-of: levels
    decks:
      - id: swashbuckler-features
        cards: [swashbuckler-charmed-life-5]
  - id: swashbuckler-level-11
    base: swashbuckler-level-0
    name: "Swashbuckler 11"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/swashbuckler
        minimum: 10
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/swashbuckler
        maximum: 10
        as-of: levels
    decks:
      - id: swashbuckler-features
        cards: [swashbuckler-nimble-3]
      - id: swashbuckler-deeds-11
        name: "Deeds"
        granted: true
        cards: [swashbuckler-deed-bleeding-wound, swashbuckler-deed-evasive, swashbuckler-deed-subtle-blade]
  - id: swashbuckler-level-12
    base: swashbuckler-level-0
    name: "Swashbuckler 12"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/swashbuckler
        minimum: 11
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/swashbuckler
        maximum: 11
        as-of: levels
    decks:
      - swashbuckler-bonus-feat
  - id: swashbuckler-level-13
    base: swashbuckler-level-0
    name: "Swashbuckler 13"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/swashbuckler
        minimum: 12
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/swashbuckler
        maximum: 12
        as-of: levels
    decks:
      - id: swashbuckler-features
        cards: [swashbuckler-weapon-training-3]
  - id: swashbuckler-level-14
    base: swashbuckler-level-0
    name: "Swashbuckler 14"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/swashbuckler
        minimum: 13
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/swashbuckler
        maximum: 13
        as-of: levels
    decks:
      - id: swashbuckler-features
        cards: [swashbuckler-charmed-life-6]
  - id: swashbuckler-level-15
    base: swashbuckler-level-0
    name: "Swashbuckler 15"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/swashbuckler
        minimum: 14
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/swashbuckler
        maximum: 14
        as-of: levels
    decks:
      - id: swashbuckler-features
        cards: [swashbuckler-nimble-4]
      - id: swashbuckler-deeds-15
        name: "Deeds"
        granted: true
        cards: [swashbuckler-deed-dizzying-defense, swashbuckler-deed-perfect-thrust, swashbuckler-deed-swashbucklers-edge]
  - id: swashbuckler-level-16
    base: swashbuckler-level-0
    name: "Swashbuckler 16"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/swashbuckler
        minimum: 15
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/swashbuckler
        maximum: 15
        as-of: levels
    decks:
      - swashbuckler-bonus-feat
  - id: swashbuckler-level-17
    base: swashbuckler-level-0
    name: "Swashbuckler 17"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/swashbuckler
        minimum: 16
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/swashbuckler
        maximum: 16
        as-of: levels
    decks:
      - id: swashbuckler-features
        cards: [swashbuckler-weapon-training-4]
  - id: swashbuckler-level-18
    base: swashbuckler-level-0
    name: "Swashbuckler 18"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/swashbuckler
        minimum: 17
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/swashbuckler
        maximum: 17
        as-of: levels
    decks:
      - id: swashbuckler-features
        cards: [swashbuckler-charmed-life-7]
  - id: swashbuckler-level-19
    base: swashbuckler-level-0
    name: "Swashbuckler 19"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/swashbuckler
        minimum: 18
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/swashbuckler
        maximum: 18
        as-of: levels
    decks:
      - id: swashbuckler-features
        cards: [swashbuckler-nimble-5]
      - id: swashbuckler-deeds-19
        name: "Deeds"
        granted: true
        cards: [swashbuckler-deed-cheat-death, swashbuckler-deed-deadly-stab, swashbuckler-deed-stunning-stab]
  - id: swashbuckler-level-20
    base: swashbuckler-level-0
    name: "Swashbuckler 20"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/swashbuckler
        minimum: 19
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/swashbuckler
        maximum: 19
        as-of: levels
    decks:
      - swashbuckler-bonus-feat
      - id: swashbuckler-features
        cards: [swashbuckler-weapon-mastery]
  - id: swashbuckler-level-point
    name: "Swashbuckler Level +1"
    effects:
      - on: Swashbuckler Level
        type: levels
        magnitude: 1
      - on: Fighter Level for Feats # swashbuckler levels are fighter levels for combat feat prerequisites
        type: levels
        magnitude: 1
  - id: query-swashbuckler-level
    name: "Swashbuckler Level"
    tags: [query]
    steps:
      - add-value: Swashbuckler Level
        sum-of: [levels]
  - id: swashbuckler-panache
    name: "Panache"
  - id: query-weapon-light-or-one-handed-piercing-melee
    name: "Light or One-Handed Piercing Melee Weapon"
    tags: [query]
    steps:
      - count-subject-tags: [melee, piercing]
      - count-subject-tags: [thrown, piercing]
      - at-most: 1
      - multiply-query: query-weapon-light-or-one-handed
  - id: swashbuckler-finesse
    name: "Swashbuckler Finesse"
    counts-as: weapon-finesse # counts as having Weapon Finesse for feat prerequisites
    override: query-weapon-melee-attack-finesse
    for-query: query-weapon-light-or-one-handed-piercing-melee
  - id: swashbuckler-charmed-life-3
    name: "Charmed Life 3/day"
  - id: swashbuckler-charmed-life-4
    name: "Charmed Life 4/day"
  - id: swashbuckler-charmed-life-5
    name: "Charmed Life 5/day"
  - id: swashbuckler-charmed-life-6
    name: "Charmed Life 6/day"
  - id: swashbuckler-charmed-life-7
    name: "Charmed Life 7/day"
  - id: swashbuckler-nimble-1
    name: "Nimble +1"
    on: AC In Light Or No Armor
    type: dodge
    magnitude: 1
  - id: swashbuckler-nimble-2
    name: "Nimble +2"
    on: AC In Light Or No Armor
    type: dodge
    magnitude: 1
  - id: swashbuckler-nimble-3
    name: "Nimble +3"
    on: AC In Light Or No Armor
    type: dodge
    magnitude: 1
  - id: swashbuckler-nimble-4
    name: "Nimble +4"
    on: AC In Light Or No Armor
    type: dodge
    magnitude: 1
  - id: swashbuckler-nimble-5
    name: "Nimble +5"
    on: AC In Light Or No Armor
    type: dodge
    magnitude: 1
  - id: swashbuckler-weapon-training-1
    name: "Swashbuckler Weapon Training +1"
    effects:
      - on: Attack
        type: untyped
        magnitude: 1
        for-query: query-weapon-light-or-one-handed-piercing-melee
      - on: Damage
        type: untyped
        magnitude: 1
        for-query: query-weapon-light-or-one-handed-piercing-melee
      - on: Threat
        type: doubling
        magnitude: 1
        for-query: query-weapon-light-or-one-handed-piercing-melee
  - id: swashbuckler-weapon-training-2
    name: "Swashbuckler Weapon Training +2"
    effects:
      - on: Attack
        type: untyped
        magnitude: 1
        for-query: query-weapon-light-or-one-handed-piercing-melee
      - on: Damage
        type: untyped
        magnitude: 1
        for-query: query-weapon-light-or-one-handed-piercing-melee
  - id: swashbuckler-weapon-training-3
    name: "Swashbuckler Weapon Training +3"
    effects:
      - on: Attack
        type: untyped
        magnitude: 1
        for-query: query-weapon-light-or-one-handed-piercing-melee
      - on: Damage
        type: untyped
        magnitude: 1
        for-query: query-weapon-light-or-one-handed-piercing-melee
  - id: swashbuckler-weapon-training-4
    name: "Swashbuckler Weapon Training +4"
    effects:
      - on: Attack
        type: untyped
        magnitude: 1
        for-query: query-weapon-light-or-one-handed-piercing-melee
      - on: Damage
        type: untyped
        magnitude: 1
        for-query: query-weapon-light-or-one-handed-piercing-melee
  - id: swashbuckler-weapon-mastery
    name: "Swashbuckler Weapon Mastery"
    on: Weapon Mastery
    type: weapon-mastery
    magnitude: 1
    for-query: query-weapon-light-or-one-handed-piercing-melee
---

# Swashbuckler

_Class_

![[rangoric-art/pictures/class-swashbuckler.png|300]]

- **Hit Die** d10
- **[[rangoric-srd/rules/Base Attack Bonus|Attack Bonus]]** Full
- **[[rangoric-srd/rules/Saving Throws|Good Saves]]** Reflex
- **Skill Points** 4 + Int
- **Alignment** Any

Whereas many warriors brave battle encased in suits of armor and wielding large and powerful weapons, swashbucklers rely on speed, agility, and panache. Swashbucklers dart in and out of the fray, wearing down opponents with lunges and feints, all while foiling the powerful attacks against them with a flick of the wrist and a flash of the blade. Their deft parries and fatal ripostes are carnage elevated to an art form. Some may be arrogant and devil-may-care, but behind this veneer lie people deeply dedicated to their craft. Those of smaller ancestries are particularly driven to prove that the right mix of discipline and daring is the perfect counter to size and strength, and enjoy nothing more than taking down lumbering brutes and bullies.

**Role**: Combining fancy footwork with quick and precise lunges, swashbucklers dart in and out of battle, harassing and thwarting their opponents. These fast and agile combatants serve as protectors for spellcasters and flank mates for [[rangoric-srd/classes/Rogue|rogues]] and [[rangoric-srd/classes/Slayer|slayers]], while waiting for the opportunity to show panache and score the killing blow on some lumbering hulk. Swashbucklers often face death with wry humor, mocking it with jabbing wit.

**Parent Classes**: [[rangoric-srd/classes/Fighter|Fighter]] and [[rangoric-srd/classes/Gunslinger|gunslinger]].

## Class Skills

The swashbuckler’s class skills (and the key ability for each skill) are [[rangoric-srd/skills/Acrobatics|Acrobatics]] (Dex), [[rangoric-srd/skills/Athletics|Athletics]] (Str), [[rangoric-srd/skills/Deception|Deception]] (Cha), [[rangoric-srd/skills/Escape Artist|Escape Artist]] (Dex), [[rangoric-srd/skills/Intimidation|Intimidation]] (Cha), [[rangoric-srd/skills/Investigation|Investigation]] (Int), [[rangoric-srd/skills/Perception|Perception]] (Wis), [[rangoric-srd/skills/Persuasion|Persuasion]] (Cha), [[rangoric-srd/skills/Sense Motive|Sense Motive]] (Wis), [[rangoric-srd/skills/Sleight of Hand|Sleight of Hand]] (Dex), and [[rangoric-srd/skills/Society|Society]] (Int).

**Table: The Swashbuckler** ^table-the-swashbuckler

| Level | Special                                 |
| ----- | --------------------------------------- |
| 1st   | Deeds, panache, swashbuckler finesse    |
| 2nd   | Charmed life 3/day                      |
| 3rd   | Deeds, nimble +1                        |
| 4th   | Bonus feat                              |
| 5th   | Swashbuckler weapon training +1         |
| 6th   | Charmed life 4/day                      |
| 7th   | Deeds, nimble +2                        |
| 8th   | Bonus feat                              |
| 9th   | Swashbuckler weapon training +2         |
| 10th  | Charmed life 5/day                      |
| 11th  | Deeds, nimble +3                        |
| 12th  | Bonus feat                              |
| 13th  | Swashbuckler weapon training +3         |
| 14th  | Charmed life 6/day                      |
| 15th  | Deeds, nimble +4                        |
| 16th  | Bonus feat                              |
| 17th  | Swashbuckler weapon training +4         |
| 18th  | Charmed life 7/day                      |
| 19th  | Deeds, nimble +5                        |
| 20th  | Bonus feat, swashbuckler weapon mastery |

## Class Features

All of the following are class features of the swashbuckler.

**Weapon and Armor Proficiency**: Swashbucklers are proficient with simple and martial weapons, as well as light armor and bucklers.

**Panache (Ex)**: More than just a lightly armored warrior, a swashbuckler is a daring combatant. She fights with panache: a fluctuating measure of a swashbuckler's ability to perform amazing actions in combat. At the start of each day, a swashbuckler gains a number of panache points equal to her Charisma modifier (minimum 1). Her panache goes up or down throughout the day, but usually cannot go higher than her Charisma modifier (minimum 1), though feats and magic items can affect this maximum. A swashbuckler spends panache to accomplish deeds (see below), and regains panache in the following ways. ^swashbuckler-panache

**Critical Hit with a Light or One-Handed Piercing Melee Weapon**: Each time the swashbuckler confirms a critical hit with a light or one-handed piercing melee weapon, she regains 1 panache point. Confirming a critical hit on a helpless or unaware creature or a creature that has fewer Hit Dice than half the swashbuckler's character level doesn't restore panache.

**Killing Blow with a Light or One-Handed Piercing Melee Weapon**: When the swashbuckler reduces a creature to 0 or fewer hit points with a light or one-handed piercing melee weapon attack while in combat, she regains 1 panache point. Destroying an unattended object, reducing a helpless or unaware creature to 0 or fewer hit points, or reducing a creature that has fewer Hit Dice than half the swashbuckler's character level to 0 or fewer hit points doesn't restore any panache.

**Deeds**: Swashbucklers spend panache points to accomplish deeds. Most deeds grant the swashbuckler a momentary bonus or effect, but some provide longer-lasting effects. Some deeds remain in effect while the swashbuckler has at least 1 panache point, but do not require expending panache to be maintained. A swashbuckler can only perform deeds of her level or lower. Unless otherwise noted, a deed can be performed multiple successive times, as long as the swashbuckler has or spends the required number of panache points to perform the deed. ^swashbuckler-deeds

The deeds, by the level they're gained (one note each; see [[rangoric-srd/class-options/deeds/Deeds|Deeds]]):

**1st level**

![[rangoric-srd/class-options/deeds/Derring-Do (Deed)]]

![[rangoric-srd/class-options/deeds/Dodging Panache (Deed)]]

![[rangoric-srd/class-options/deeds/Opportune Parry and Riposte (Deed)]]

**3rd level**

![[rangoric-srd/class-options/deeds/Kip-Up (Deed)]]

![[rangoric-srd/class-options/deeds/Menacing Swordplay (Deed)]]

![[rangoric-srd/class-options/deeds/Precise Strike (Deed)]]

![[rangoric-srd/class-options/deeds/Swashbuckler Initiative (Deed)]]

**7th level**

![[rangoric-srd/class-options/deeds/Swashbuckler's Grace (Deed)]]

![[rangoric-srd/class-options/deeds/Superior Feint (Deed)]]

![[rangoric-srd/class-options/deeds/Targeted Strike (Deed)]]

**11th level**

![[rangoric-srd/class-options/deeds/Bleeding Wound (Deed)]]

![[rangoric-srd/class-options/deeds/Evasive (Deed)]]

![[rangoric-srd/class-options/deeds/Subtle Blade (Deed)]]

**15th level**

![[rangoric-srd/class-options/deeds/Dizzying Defense (Deed)]]

![[rangoric-srd/class-options/deeds/Perfect Thrust (Deed)]]

![[rangoric-srd/class-options/deeds/Swashbuckler's Edge (Deed)]]

**19th level**

![[rangoric-srd/class-options/deeds/Cheat Death (Deed)]]

![[rangoric-srd/class-options/deeds/Deadly Stab (Deed)]]

![[rangoric-srd/class-options/deeds/Stunning Stab (Deed)]]

**Swashbuckler Finesse (Ex)**: At 1st level, a swashbuckler gains the benefits of the [[rangoric-srd/feats/Weapon Finesse|Weapon Finesse]] feat with light or one-handed piercing melee weapons, and she can use her Charisma score in place of Intelligence as a prerequisite for combat feats. This ability counts as having the Weapon Finesse feat for purposes of meeting feat prerequisites. ^swashbuckler-finesse

**Charmed Life (Ex)**: At 2nd level, the swashbuckler gains a knack for getting out of trouble. Three times per day as an immediate action before an attack against one of her defenses is rolled, she can add her Charisma modifier to that defense against it. She must choose to do this before the roll is made. At 6th level and every 4 levels thereafter, the number of times she can do this per day increases by one (to a maximum of 7 times per day at 18th level). ^swashbuckler-charmed-life

**Nimble (Ex)**: At 3rd level, a swashbuckler gains a +1 dodge bonus to AC while wearing light or no armor. Anything that causes the swashbuckler to lose her Dexterity bonus to AC also causes her to lose this dodge bonus. This bonus increases by 1 for every 4 levels beyond 3rd (to a maximum of +5 at 19th level). ^swashbuckler-nimble

**Bonus Feats**: At 4th level and every 4 levels thereafter, a swashbuckler gains a bonus feat in addition to those gained from normal advancement. These bonus feats must be selected from those listed as [[rangoric-srd/feats/Feats Fighter Bonus|combat feats]]. Swashbuckler levels are considered fighter levels for the purpose of meeting combat feat prerequisites. A swashbuckler can take a [[rangoric-srd/class-options/dares/Dares|dare]] in place of one of these bonus feats. ^swashbuckler-bonus-feats

In addition, upon reaching 4th level and every 4 levels thereafter, a swashbuckler can choose to learn a new bonus feat in place of a bonus feat she has already learned. In effect, the swashbuckler loses the bonus feat in exchange for the new one. The old feat cannot be one that was used as a prerequisite for another feat, prestige class, or other ability. A swashbuckler can only change one feat at any given level, and must choose whether or not to swap the feat at the time she gains a new bonus feat for the level.

**Swashbuckler Weapon Training (Ex)**: At 5th level, a swashbuckler gains a +1 bonus on attack and damage rolls with one-handed or light piercing melee weapons. While wielding such a weapon, she gains the benefit of the [[rangoric-srd/feats/Improved Critical|Improved Critical]] feat. These attack and damage bonuses increase by 1 for every 4 levels beyond 5th level (to a maximum of +4 at 17th level). ^swashbuckler-weapon-training

**Swashbuckler Weapon Mastery (Ex)**: At 20th level, when a swashbuckler threatens a critical hit with a light or one-handed piercing melee weapon, that critical is automatically confirmed. Furthermore, the critical modifiers of such weapons increase by 1 (×2 becomes ×3, and so on). ^swashbuckler-weapon-mastery

**Archetypes**: A swashbuckler can take one or more [[rangoric-srd/class-options/archetypes/Archetypes|archetypes]], which replace some of the class features above with others. The swashbuckler’s archetypes, with what each replaces: ^swashbuckler-archetypes

![[rangoric-srd/class-options/archetypes/Archetypes Index.base#Swashbuckler]]

**Class Bonuses**: Members of some ancestries gain a [[rangoric-srd/ancestries/PC Ancestries#^class-bonuses|class bonus]] for each level they have in this class. The swashbuckler’s class bonuses, by ancestry: ^swashbuckler-class-bonuses

![[rangoric-srd/ancestries/class-bonuses/Class Bonuses.base#Swashbuckler]]
