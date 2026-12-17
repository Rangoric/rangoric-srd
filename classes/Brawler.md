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
pi-review: 2026-11-09
decks:
  - id: brawler-features
    name: "Class Features"
    cards: [hit-die-d10, bab-full, fortitude-good, reflex-good, will-poor, skill-points-4, brawler-level-point]
  - id: brawler-bonus-feat
    name: "Brawler Bonus Feat"
    capacity:
      - tag: fighter-bonus
        value: 1
cards:
  - id: brawler-level-0
    name: "Brawler"
    tags: [class-level, class-level/brawler, level-slot, abstract, unique]
    decks: [brawler-features]
  - id: brawler-level-1
    base: brawler-level-0
    name: "Brawler 1"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/brawler
        maximum: 0
        as-of: levels
    decks:
      - id: brawler-features
        cards: [fortitude-good-bonus, reflex-good-bonus, brawler-cunning, brawler-martial-flexibility, brawler-martial-training, brawler-unarmed-strike, brawler-unarmed-strike-improved-unarmed-strike, brawler-unarmed-damage-1d6]
      - id: brawler-class-skills
        name: "Class Skills"
        cards: [class-skill-acrobatics, class-skill-athletics, class-skill-dungeoneering, class-skill-escape-artist, class-skill-intimidation, class-skill-investigation, class-skill-perception, class-skill-sense-motive, class-skill-society]
      - id: proficiencies
        name: "Proficiencies"
        cards: [simple-weapon-proficiency, weapon-proficiency-handaxe, weapon-proficiency-short-sword, weapon-proficiency-close, armor-proficiency-light]
  - id: brawler-level-2
    base: brawler-level-0
    name: "Brawler 2"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/brawler
        minimum: 1
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/brawler
        maximum: 1
        as-of: levels
    decks:
      - brawler-bonus-feat
      - id: brawler-features
        cards: [brawler-flurry-1]
  - id: brawler-level-3
    base: brawler-level-0
    name: "Brawler 3"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/brawler
        minimum: 2
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/brawler
        maximum: 2
        as-of: levels
    decks:
      - id: brawler-features
        cards: [brawler-maneuver-training-1]
  - id: brawler-level-4
    base: brawler-level-0
    name: "Brawler 4"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/brawler
        minimum: 3
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/brawler
        maximum: 3
        as-of: levels
    decks:
      - id: brawler-features
        cards: [brawler-ac-bonus-1, brawler-knockout-1, brawler-unarmed-damage-1d8]
  - id: brawler-level-5
    base: brawler-level-0
    name: "Brawler 5"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/brawler
        minimum: 4
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/brawler
        maximum: 4
        as-of: levels
    decks:
      - brawler-bonus-feat
      - id: brawler-features
        cards: [brawler-strike-magic, brawler-close-weapon-mastery]
  - id: brawler-level-6
    base: brawler-level-0
    name: "Brawler 6"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/brawler
        minimum: 5
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/brawler
        maximum: 5
        as-of: levels
    decks:
      - id: brawler-features
        cards: [brawler-martial-flexibility-swift]
  - id: brawler-level-7
    base: brawler-level-0
    name: "Brawler 7"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/brawler
        minimum: 6
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/brawler
        maximum: 6
        as-of: levels
    decks:
      - id: brawler-features
        cards: [brawler-maneuver-training-2]
  - id: brawler-level-8
    base: brawler-level-0
    name: "Brawler 8"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/brawler
        minimum: 7
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/brawler
        maximum: 7
        as-of: levels
    decks:
      - brawler-bonus-feat
      - id: brawler-features
        cards: [brawler-flurry-2, brawler-unarmed-damage-1d10]
  - id: brawler-level-9
    base: brawler-level-0
    name: "Brawler 9"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/brawler
        minimum: 8
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/brawler
        maximum: 8
        as-of: levels
    decks:
      - id: brawler-features
        cards: [brawler-ac-bonus-2, brawler-strike-cold-iron-and-silver]
  - id: brawler-level-10
    base: brawler-level-0
    name: "Brawler 10"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/brawler
        minimum: 9
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/brawler
        maximum: 9
        as-of: levels
    decks:
      - id: brawler-features
        cards: [brawler-martial-flexibility-free, brawler-knockout-2]
  - id: brawler-level-11
    base: brawler-level-0
    name: "Brawler 11"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/brawler
        minimum: 10
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/brawler
        maximum: 10
        as-of: levels
    decks:
      - brawler-bonus-feat
      - id: brawler-features
        cards: [brawler-maneuver-training-3]
  - id: brawler-level-12
    base: brawler-level-0
    name: "Brawler 12"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/brawler
        minimum: 11
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/brawler
        maximum: 11
        as-of: levels
    decks:
      - id: brawler-features
        cards: [brawler-strike-alignment, brawler-martial-flexibility-immediate, brawler-unarmed-damage-2d6]
  - id: brawler-level-13
    base: brawler-level-0
    name: "Brawler 13"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/brawler
        minimum: 12
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/brawler
        maximum: 12
        as-of: levels
    decks:
      - id: brawler-features
        cards: [brawler-ac-bonus-3]
  - id: brawler-level-14
    base: brawler-level-0
    name: "Brawler 14"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/brawler
        minimum: 13
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/brawler
        maximum: 13
        as-of: levels
    decks:
      - brawler-bonus-feat
  - id: brawler-level-15
    base: brawler-level-0
    name: "Brawler 15"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/brawler
        minimum: 14
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/brawler
        maximum: 14
        as-of: levels
    decks:
      - id: brawler-features
        cards: [brawler-flurry-3, brawler-maneuver-training-4]
  - id: brawler-level-16
    base: brawler-level-0
    name: "Brawler 16"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/brawler
        minimum: 15
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/brawler
        maximum: 15
        as-of: levels
    decks:
      - id: brawler-features
        cards: [brawler-awesome-blow, brawler-knockout-3, brawler-unarmed-damage-2d8]
  - id: brawler-level-17
    base: brawler-level-0
    name: "Brawler 17"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/brawler
        minimum: 16
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/brawler
        maximum: 16
        as-of: levels
    decks:
      - brawler-bonus-feat
      - id: brawler-features
        cards: [brawler-strike-adamantine]
  - id: brawler-level-18
    base: brawler-level-0
    name: "Brawler 18"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/brawler
        minimum: 17
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/brawler
        maximum: 17
        as-of: levels
    decks:
      - id: brawler-features
        cards: [brawler-ac-bonus-4]
  - id: brawler-level-19
    base: brawler-level-0
    name: "Brawler 19"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/brawler
        minimum: 18
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/brawler
        maximum: 18
        as-of: levels
    decks:
      - id: brawler-features
        cards: [brawler-maneuver-training-5]
  - id: brawler-level-20
    base: brawler-level-0
    name: "Brawler 20"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/brawler
        minimum: 19
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/brawler
        maximum: 19
        as-of: levels
    decks:
      - brawler-bonus-feat
      - id: brawler-features
        cards: [brawler-improved-awesome-blow, brawler-martial-flexibility-any-number, brawler-unarmed-damage-2d10]
  - id: brawler-level-point
    name: "Brawler Level +1"
    effects:
      - on: Brawler Level
        type: levels
        magnitude: 1
      - on: Fighter Level for Feats # brawler levels are fighter levels for the purpose of qualifying for feats
        type: levels
        magnitude: 1
  - id: query-brawler-level
    name: "Brawler Level"
    tags: [query]
    steps:
      - add-value: Brawler Level
        sum-of: [levels]
  - id: brawler-cunning
    name: "Brawler's Cunning"
  - id: brawler-martial-flexibility
    name: "Martial Flexibility"
  - id: brawler-martial-training
    name: "Martial Training"
  - id: brawler-unarmed-strike
    name: "Unarmed Strike"
  - id: brawler-unarmed-strike-improved-unarmed-strike
    name: "Improved Unarmed Strike (Unarmed Strike)"
    effects:
      - on: Lethal Without Penalty # unarmed strikes deal lethal or nonlethal damage at no penalty
        type: base
        magnitude: 1
        for: unarmed-strike
  - id: brawler-unarmed-damage-1d6
    name: "Unarmed Damage 1d6"
    tags: [brawler-unarmed-damage/1d6]
    effects:
      - on: Base Damage
        die-count: 1
        die-sides: 6
        for: unarmed-strike
  - id: brawler-flurry-1
    name: "Brawler's Flurry (Two-Weapon Fighting)"
  - id: brawler-maneuver-training-1
    name: "Maneuver Training 1"
  - id: brawler-ac-bonus-1
    name: "AC Bonus +1"
    on: AC In Light Or No Armor Without Shield
    type: dodge
    magnitude: 1
  - id: brawler-knockout-1
    name: "Knockout 1/day"
  - id: brawler-unarmed-damage-1d8
    name: "Unarmed Damage 1d8"
    tags: [brawler-unarmed-damage/1d8]
    effects:
      - on: Base Damage
        die-count: 1
        die-sides: 8
        for: unarmed-strike
  - id: brawler-strike-magic
    name: "Brawler's Strike (Magic)"
  - id: brawler-close-weapon-mastery
    name: "Close Weapon Mastery"
    effects:
      - on: Base Damage
        die-count: 1
        die-sides: 6
        for-tags: weapon-group/close
      - on: Base Damage
        die-count: 1
        die-sides: 8
        for-tags: weapon-group/close
        conditional-when-tags: brawler-unarmed-damage/1d10
      - on: Base Damage
        die-count: 1
        die-sides: 10
        for-tags: weapon-group/close
        conditional-when-tags: brawler-unarmed-damage/2d6
      - on: Base Damage
        die-count: 2
        die-sides: 6
        for-tags: weapon-group/close
        conditional-when-tags: brawler-unarmed-damage/2d8
      - on: Base Damage
        die-count: 2
        die-sides: 8
        for-tags: weapon-group/close
        conditional-when-tags: brawler-unarmed-damage/2d10
  - id: brawler-martial-flexibility-swift
    name: "Martial Flexibility (Swift Action)"
  - id: brawler-maneuver-training-2
    name: "Maneuver Training 2"
  - id: brawler-flurry-2
    name: "Brawler's Flurry (Improved Two-Weapon Fighting)"
  - id: brawler-unarmed-damage-1d10
    name: "Unarmed Damage 1d10"
    tags: [brawler-unarmed-damage/1d10]
    effects:
      - on: Base Damage
        die-count: 1
        die-sides: 10
        for: unarmed-strike
  - id: brawler-ac-bonus-2
    name: "AC Bonus +2"
    on: AC In Light Or No Armor Without Shield
    type: dodge
    magnitude: 1
  - id: brawler-strike-cold-iron-and-silver
    name: "Brawler's Strike (Cold Iron and Silver)"
  - id: brawler-martial-flexibility-free
    name: "Martial Flexibility (Free Action)"
  - id: brawler-knockout-2
    name: "Knockout 2/day"
  - id: brawler-maneuver-training-3
    name: "Maneuver Training 3"
  - id: brawler-strike-alignment
    name: "Brawler's Strike (Alignment)"
  - id: brawler-martial-flexibility-immediate
    name: "Martial Flexibility (Immediate Action)"
  - id: brawler-unarmed-damage-2d6
    name: "Unarmed Damage 2d6"
    tags: [brawler-unarmed-damage/2d6]
    effects:
      - on: Base Damage
        die-count: 2
        die-sides: 6
        for: unarmed-strike
  - id: brawler-ac-bonus-3
    name: "AC Bonus +3"
    on: AC In Light Or No Armor Without Shield
    type: dodge
    magnitude: 1
  - id: brawler-flurry-3
    name: "Brawler's Flurry (Greater Two-Weapon Fighting)"
  - id: brawler-maneuver-training-4
    name: "Maneuver Training 4"
  - id: brawler-awesome-blow
    name: "Awesome Blow"
  - id: brawler-knockout-3
    name: "Knockout 3/day"
  - id: brawler-unarmed-damage-2d8
    name: "Unarmed Damage 2d8"
    tags: [brawler-unarmed-damage/2d8]
    effects:
      - on: Base Damage
        die-count: 2
        die-sides: 8
        for: unarmed-strike
  - id: brawler-strike-adamantine
    name: "Brawler's Strike (Adamantine)"
  - id: brawler-ac-bonus-4
    name: "AC Bonus +4"
    on: AC In Light Or No Armor Without Shield
    type: dodge
    magnitude: 1
  - id: brawler-maneuver-training-5
    name: "Maneuver Training 5"
  - id: brawler-improved-awesome-blow
    name: "Improved Awesome Blow"
  - id: brawler-martial-flexibility-any-number
    name: "Martial Flexibility (Any Number)"
  - id: brawler-unarmed-damage-2d10
    name: "Unarmed Damage 2d10"
    tags: [brawler-unarmed-damage/2d10]
    effects:
      - on: Base Damage
        die-count: 2
        die-sides: 10
        for: unarmed-strike
---

## Character Classes

### Brawler

Deadly even with nothing in her hands, a brawler eschews using the [[rangoric-srd/classes/Fighter|fighter]]'s heavy armor and the [[rangoric-srd/classes/Monk|monk]]'s mysticism, focusing instead on perfecting many styles of brutal unarmed combat. Versatile, agile, and able to adapt to most enemy attacks, a brawler's body is a powerful weapon.

**Role**: Brawlers are maneuverable and well suited for creating flanking situations or dealing with lightly armored enemies, as well as quickly adapting to a rapidly changing battlefield.

**Parent Classes**: [[rangoric-srd/classes/Fighter|Fighter]] and [[rangoric-srd/classes/Monk|monk]].

**Alignment**: Any.

**Hit Die**: d10.

**[[rangoric-srd/rules/Base Attack Bonus|Base Attack Bonus]]**: Full (1 per level).

**[[rangoric-srd/rules/Saving Throws|Saving Throws]]**: Good Fortitude and Reflex, poor Will.

###### Class Skills

The brawler’s class skills (and the key ability for each skill) are [[rangoric-srd/skills/Acrobatics|Acrobatics]] (Dex), [[rangoric-srd/skills/Athletics|Athletics]] (Str), [[rangoric-srd/skills/Dungeoneering|Dungeoneering]] (Int), [[rangoric-srd/skills/Escape Artist|Escape Artist]] (Dex), [[rangoric-srd/skills/Intimidation|Intimidation]] (Cha), [[rangoric-srd/skills/Investigation|Investigation]] (Int), [[rangoric-srd/skills/Perception|Perception]] (Wis), [[rangoric-srd/skills/Sense Motive|Sense Motive]] (Wis), and [[rangoric-srd/skills/Society|Society]] (Int).

**Skill Points at Each Level**: 4 + Int modifier.

**Table: The Brawler** ^table-the-brawler

| Level | Unarmed Damage | Special                                                                    |
| ----- | -------------- | -------------------------------------------------------------------------- |
| 1st   | 1d6            | Brawler's cunning, martial flexibility, martial training, unarmed strike   |
| 2nd   | 1d6            | Bonus combat feat, brawler's flurry (Two-Weapon Fighting)                  |
| 3rd   | 1d6            | Maneuver training 1                                                        |
| 4th   | 1d8            | AC bonus +1, knockout 1/day                                                |
| 5th   | 1d8            | Bonus combat feat, brawler's strike (magic), close weapon mastery          |
| 6th   | 1d8            | Martial flexibility (swift action)                                         |
| 7th   | 1d8            | Maneuver training 2                                                        |
| 8th   | 1d10           | Bonus combat feat, brawler's flurry (Improved Two-Weapon Fighting)         |
| 9th   | 1d10           | AC bonus +2, brawler's strike (cold iron and silver)                       |
| 10th  | 1d10           | Martial flexibility (free action), knockout 2/day                          |
| 11th  | 1d10           | Bonus combat feat, maneuver training 3                                     |
| 12th  | 2d6            | Brawler's strike (alignment), martial flexibility (immediate action)       |
| 13th  | 2d6            | AC bonus +3                                                                |
| 14th  | 2d6            | Bonus combat feat                                                          |
| 15th  | 2d6            | Brawler's flurry (Greater Two-Weapon Fighting), maneuver training 4        |
| 16th  | 2d8            | Awesome blow, knockout 3/day                                               |
| 17th  | 2d8            | Bonus combat feat, brawler's strike (adamantine)                           |
| 18th  | 2d8            | AC bonus +4                                                                |
| 19th  | 2d8            | Maneuver training 5                                                        |
| 20th  | 2d10           | Bonus combat feat, improved awesome blow, martial flexibility (any number) |

###### Class Features

All of the following are class features of the brawler.

**Weapon and Armor Proficiency**: A brawler is proficient with all simple weapons plus the handaxe, short sword, and weapons from the [[rangoric-srd/equipment/Equipment Weapons#^weapon-groups|close]] fighter weapon group. She is proficient with light armor, but not with shields.

**Brawler's Cunning (Ex)**: If the brawler's Intelligence score is less than 13, it counts as 13 for the purpose of meeting the prerequisites of [[rangoric-srd/feats/Feats Fighter Bonus|combat feats]]. ^brawler-cunning

**Martial Flexibility (Ex)**: A brawler can take a move action to gain the benefit of a [[rangoric-srd/feats/Feats Fighter Bonus|combat feat]] she doesn't possess. This effect lasts for 1 minute. The brawler must meet all the feat's prerequisites. She may use this ability a number of times per day equal to 3 + 1/2 her brawler level (minimum 1). ^brawler-martial-flexibility

The brawler can use this ability again before the duration expires in order to replace the previous combat feat with another choice.

If a combat feat has a daily use limitation (such as [[rangoric-srd/feats/Stunning Fist|Stunning Fist]]), any uses of that combat feat while using this ability count toward that feat's daily limit.

At 6th level, a brawler can use this ability to gain the benefit of two combat feats at the same time. She may select one feat as a swift action or two feats as a move action. She may use one of these feats to meet a prerequisite of the second feat; doing so means that she cannot replace a feat currently fulfilling another's prerequisite without also replacing those feats that require it. Each individual feat selected counts toward her daily uses of this ability.

At 10th level, a brawler can use this ability to gain the benefit of three combat feats at the same time. She may select one feat as a free action, two feats as a swift action, or three feats as a move action. She may use one of the feats to meet a prerequisite of the second and third feats, and use the second feat to meet a prerequisite of the third feat. Each individual feat selected counts toward her daily uses of this ability.

At 12th level, a brawler can use this ability to gain the benefit of one combat feat as an immediate action or three combat feats as a swift action. Each individual feat selected counts toward her daily uses of this ability.

At 20th level, a brawler can use this ability to gain the benefit of any number of combat feats as a swift action. Each feat selected counts toward her daily uses of this ability.

**Martial Training (Ex)**: At 1st level, a brawler counts her total brawler levels as both [[rangoric-srd/classes/Fighter|fighter]] levels and [[rangoric-srd/classes/Monk|monk]] levels for the purpose of qualifying for feats. She also counts as both a fighter and a monk for feats and magic items that have different effects based on whether the character has levels in those classes (such as [[rangoric-srd/feats/Stunning Fist|Stunning Fist]] and a _[[rangoric-srd/magic-items/wondrous-items/Monk’s Robe|monk’s robe]]_). This ability does not automatically grant feats normally granted to fighters and monks based on class level, namely Stunning Fist. ^brawler-martial-training

**Unarmed Strike**: At 1st level, a brawler gains [[rangoric-srd/feats/Improved Unarmed Strike|Improved Unarmed Strike]] as a bonus feat. A brawler may attack with fists, elbows, knees, and feet. This means that a brawler may make unarmed strikes with her hands full. A brawler applies her full Strength modifier (not half) on damage rolls for all her unarmed strikes. ^brawler-unarmed-strike

Usually, a brawler's unarmed strikes deal lethal damage, but she can choose to deal [[rangoric-srd/combat/Injury and Death#Nonlethal Damage|nonlethal damage]] instead with no penalty on her attack roll. She has the same choice to deal lethal or nonlethal damage while grappling.

A brawler's unarmed strike is treated as both a manufactured weapon and a natural weapon for the purpose of spells and effects that modify either manufactured weapons or natural weapons.

A brawler also deals more damage with her unarmed strikes than others, as shown on the table above. The unarmed damage values listed on that table are for Medium brawlers. A Small brawler deals less damage than the amount given there with her unarmed attacks, while a Large brawler deals more damage; see the following table.

**Table: Small or Large Brawler Unarmed Damage** ^table-brawler-small-large-unarmed-damage

| Level     | Damage (Small Brawler) | Damage (Large Brawler) |
| --------- | ---------------------- | ---------------------- |
| 1st–3rd   | 1d4                    | 1d8                    |
| 4th–7th   | 1d6                    | 2d6                    |
| 8th–11th  | 1d8                    | 2d8                    |
| 12th–15th | 1d10                   | 3d6                    |
| 16th–19th | 2d6                    | 3d8                    |
| 20th      | 2d8                    | 4d8                    |

**Bonus Combat Feats**: At 2nd level and every 3 levels thereafter, a brawler gains a bonus [[rangoric-srd/feats/Feats Fighter Bonus|combat feat]] in addition to those gained from normal advancement. These bonus feats must be ones that affect or improve her defenses or melee attacks. The brawler must meet the prerequisites of the selected bonus combat feat. ^brawler-bonus-feats

Upon reaching 5th level and every 3 levels thereafter, a brawler can choose to learn a new bonus combat feat in place of a bonus combat feat she has already learned. In effect, the brawler loses the bonus combat feat in exchange for the new one. The old feat cannot be one that was used as a prerequisite for another feat, prestige class, or other ability. A brawler can only change one feat at any given level, and must choose whether or not to swap the feat at the time she gains a new bonus combat feat for the level.

**Brawler's Flurry (Ex)**: Starting at 2nd level, a brawler can make a brawler's flurry as a full-attack action. When doing so, a brawler has the [[rangoric-srd/feats/Two-Weapon Fighting|Two-Weapon Fighting]] feat when attacking with any combination of unarmed strikes, weapons from the [[rangoric-srd/equipment/Equipment Weapons#^weapon-groups|close]] fighter weapon group, or weapons in the [[rangoric-srd/equipment/Equipment Weapons#^weapon-groups|monk]] weapon group. She does not need to use two different weapons to use this ability. ^brawler-flurry

A brawler applies her full Strength modifier to her damage rolls for all attacks made with brawler's flurry, whether the attacks are made with an off-hand weapon or a weapon wielded in both hands. A brawler can substitute [[rangoric-srd/combat/Combat Maneuvers#Disarm|disarm]], [[rangoric-srd/combat/Combat Maneuvers#Sunder|sunder]], and [[rangoric-srd/combat/Combat Maneuvers#Trip|trip]] combat maneuvers for unarmed attacks as part of brawler's flurry. A brawler with natural weapons can't use such weapons as part of brawler's flurry, nor can she make natural weapon attacks in addition to her brawler's flurry attacks.

At 8th level, the brawler gains use of the [[rangoric-srd/feats/Improved Two-Weapon Fighting|Improved Two-Weapon Fighting]] feat when using brawler's flurry. At 15th level, she gains use of the [[rangoric-srd/feats/Greater Two-Weapon Fighting|Greater Two-Weapon Fighting]] feat when using brawler's flurry.

**Maneuver Training (Ex)**: At 3rd level, a brawler can select one [[rangoric-srd/combat/Combat Maneuvers|combat maneuver]] to receive additional training. She gains a +1 bonus on combat maneuver checks when performing that combat maneuver and a +1 bonus to her [[rangoric-srd/combat/Combat Maneuvers#Combat Maneuver Defense|CMD]] when defending against that maneuver. ^brawler-maneuver-training

At 7th level and every 4 levels thereafter, the brawler becomes further trained in another combat maneuver, gaining the above +1 bonus combat maneuver checks and to CMD. In addition, the bonuses granted by all previous maneuver training increase by 1 each. (For example, if a brawler chooses grapple at 3rd level and sunder at 7th level, her bonuses to grapple are +2 and bonuses to sunder are +1. If she then chooses bull rush upon reaching 11th level, her bonuses to grapple are +3, to sunder are +2, and to bull rush are +1.)

**AC Bonus (Ex)**: At 4th level, when a brawler wears light or no armor, she gains a +1 dodge bonus to AC and CMD. This bonus increases by 1 at 9th, 13th, and 18th levels. ^brawler-ac-bonus

These bonuses to AC apply against touch attacks. She loses these bonuses while immobilized or [[rangoric-srd/rules/Special Abilities and Conditions#^helpless|helpless]], wearing medium or heavy armor, using a shield, or carrying a medium or heavy load.

**Knockout (Ex)**: At 4th level, once per day a brawler can unleash a devastating attack that can instantly knock a target unconscious. She must announce this intent before making her attack roll. If the brawler hits and the target takes damage from the blow, the knockout attacks the target's Fortitude, its attack bonus 1/2 the brawler's level + the higher of the brawler's Strength or Dexterity modifier, and on a hit the target falls [[rangoric-srd/rules/Special Abilities and Conditions#^unconscious|unconscious]] for 1d6 rounds. Each round on its turn, the unconscious target may spend a full action that does not provoke attacks of opportunity to have the knockout attack its Fortitude again, ending the effect on a miss. Creatures immune to critical hits or nonlethal damage are immune to this ability. At 10th level, the brawler may use this ability twice per day; at 16th level, she may use it three times per day. ^brawler-knockout

**Brawler's Strike (Ex)**: At 5th level, a brawler's unarmed strikes are treated as magic weapons for the purpose of overcoming [[rangoric-srd/rules/Special Abilities and Conditions#Damage Reduction|damage reduction]]. At 9th level, her unarmed attacks are also treated as cold iron and silver for the purpose of overcoming damage reduction. At 12th level, she chooses one alignment component: chaotic, evil, good, or lawful; her unarmed strikes also count as this alignment for the purpose of overcoming damage reduction. (This alignment component cannot be the opposite of the brawler's actual alignment, such as a good brawler choosing evil strikes.) At 17th level, her unarmed attacks are also treated as adamantine weapons for the purpose of overcoming damage reduction and bypassing hardness. ^brawler-strike

**Close Weapon Mastery (Ex)**: At 5th level, a brawler's damage with [[rangoric-srd/equipment/Equipment Weapons#^weapon-groups|close weapons]] increases. When wielding a close weapon, she uses the unarmed strike damage of a brawler 4 levels lower instead of the base damage for that weapon (for example, a 5th-level Medium brawler wielding a punching dagger deals 1d6 points of damage instead of the weapon's normal 1d4). If the weapon normally deals more damage than this, its damage is unchanged. This ability does not affect any other aspect of the weapon. The brawler can decide to use the weapon's base damage instead of her adjusted unarmed strike damage—this must be declared before the attack roll is made. ^brawler-close-weapon-mastery

**Awesome Blow (Ex)**: At 16th level, the brawler can as a standard action perform an awesome blow [[rangoric-srd/combat/Combat Maneuvers|combat maneuver]] against a corporeal creature of her size or smaller. If the combat maneuver check succeeds, the opponent takes damage as if the brawler hit it with the close weapon she is wielding or an unarmed strike, it is knocked flying 10 feet in a direction of the brawler's choice, and it falls [[rangoric-srd/rules/Special Abilities and Conditions#^prone|prone]]. The brawler can only push the opponent in a straight line, and the opponent can't move closer to the brawler than the square it started in. If an obstacle prevents the completion of the opponent's move, the opponent and the obstacle each take 1d6 points of damage, and the opponent is knocked prone in the space adjacent to the obstacle. (Unlike the [[rangoric-srd/feats/Awesome Blow|Awesome Blow]] monster feat, the brawler can be of any size to use this ability.) ^brawler-awesome-blow

**Improved Awesome Blow (Ex)**: At 20th level, the brawler can use her [[rangoric-srd/classes/Brawler#^brawler-awesome-blow|awesome blow]] ability as an attack rather than as a standard action. She may use it on creatures of any size. If the maneuver roll is a natural 20, the brawler can immediately attempt to confirm the critical by rolling another combat maneuver check with all the same modifiers as the one just rolled; if the confirmation roll is successful, the attack deals double damage, and the damage from hitting an obstacle (if any) is also doubled. ^brawler-improved-awesome-blow

**Archetypes**: A brawler can take one or more [[rangoric-srd/class-options/archetypes/Archetypes|archetypes]], which replace some of the class features above with others. The brawler’s archetypes, with what each replaces: ^brawler-archetypes

![[rangoric-srd/class-options/archetypes/Archetypes Index.base#Brawler]]

**Class Bonuses**: Members of some ancestries gain a [[rangoric-srd/ancestries/PC Ancestries#^class-bonuses|class bonus]] for each level they have in this class. The brawler’s class bonuses, by ancestry: ^brawler-class-bonuses

![[rangoric-srd/ancestries/class-bonuses/Class Bonuses.base#Brawler]]
