---
srd-type: "class"
section: "Classes"
alignment: "Any"
hit-die: "d8"
bab: medium
fort: poor
ref: good
will: poor
skill-points: "8 + Int modifier"
status: draft
pi-review: 2026-11-06
kind: "Class"
image: "[[rangoric-art/pictures/class-rogue.png]]"
cssclasses: [srd-card, srd-class]
decks:
  - id: rogue-features
    name: "Class Features"
    cards: [hit-die-d8, bab-medium, fortitude-poor, reflex-good, will-poor, skill-points-8, rogue-level-point]
  - id: rogue-talent
    name: "Rogue Talent"
    capacity:
      - tag: option-type/rogue-talent
        value: 1
      - tag: advanced-rogue-talent
        value: 0
  - id: rogue-advanced-talent
    name: "Rogue Talent"
    capacity:
      - tag: option-type/rogue-talent
        value: 1
  - id: rogue-edge
    name: "Rogue’s Edge"
    capacity:
      - tag: skill-unlocks
        value: 1
cards:
  - id: rogue-level-0
    name: "Rogue"
    tags: [class-level, class-level/rogue, level-slot, abstract, unique]
    decks: [rogue-features]
  - id: rogue-level-1
    base: rogue-level-0
    name: "Rogue 1"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/rogue
        maximum: 0
        as-of: levels
    decks:
      - id: rogue-features
        cards: [reflex-good-bonus, rogue-sneak-attack-die, rogue-trapfinding]
      - id: rogue-finesse-training-feat
        name: "Finesse Training"
        granted: true # its cards need no prerequisites; its starting cards come even when already held
        cards: [weapon-finesse]
      - id: rogue-class-skills
        name: "Class Skills"
        cards: [class-skill-acrobatics, class-skill-athletics, class-skill-deception, class-skill-dungeoneering, class-skill-emulation, class-skill-engineering, class-skill-escape-artist, class-skill-fieldcraft, class-skill-imitation, class-skill-intimidation, class-skill-investigation, class-skill-perception, class-skill-persuasion, class-skill-sense-motive, class-skill-sleight-of-hand, class-skill-society, class-skill-stealth]
      - id: proficiencies
        name: "Proficiencies"
        cards: [simple-weapon-proficiency, weapon-proficiency-hand-crossbow, weapon-proficiency-rapier, weapon-proficiency-sap, weapon-proficiency-shortbow, weapon-proficiency-short-sword, armor-proficiency-light]
  - id: rogue-level-2
    base: rogue-level-0
    name: "Rogue 2"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/rogue
        minimum: 1
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/rogue
        maximum: 1
        as-of: levels
    decks:
      - rogue-talent
      - id: rogue-features
        cards: [rogue-evasion]
  - id: rogue-level-3
    base: rogue-level-0
    name: "Rogue 3"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/rogue
        minimum: 2
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/rogue
        maximum: 2
        as-of: levels
    decks:
      - id: rogue-features
        cards: [rogue-sneak-attack-die, rogue-danger-sense-point, rogue-finesse-training]
  - id: rogue-level-4
    base: rogue-level-0
    name: "Rogue 4"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/rogue
        minimum: 3
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/rogue
        maximum: 3
        as-of: levels
    decks:
      - rogue-talent
      - id: rogue-features
        cards: [rogue-debilitating-injury, rogue-uncanny-dodge]
  - id: rogue-level-5
    base: rogue-level-0
    name: "Rogue 5"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/rogue
        minimum: 4
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/rogue
        maximum: 4
        as-of: levels
    decks:
      - id: rogue-features
        cards: [rogue-sneak-attack-die, rogue-edge-1]
  - id: rogue-level-6
    base: rogue-level-0
    name: "Rogue 6"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/rogue
        minimum: 5
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/rogue
        maximum: 5
        as-of: levels
    decks:
      - rogue-talent
      - id: rogue-features
        cards: [rogue-danger-sense-point]
  - id: rogue-level-7
    base: rogue-level-0
    name: "Rogue 7"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/rogue
        minimum: 6
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/rogue
        maximum: 6
        as-of: levels
    decks:
      - id: rogue-features
        cards: [rogue-sneak-attack-die]
  - id: rogue-level-8
    base: rogue-level-0
    name: "Rogue 8"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/rogue
        minimum: 7
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/rogue
        maximum: 7
        as-of: levels
    decks:
      - rogue-talent
      - id: rogue-features
        cards: [rogue-improved-uncanny-dodge]
  - id: rogue-level-9
    base: rogue-level-0
    name: "Rogue 9"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/rogue
        minimum: 8
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/rogue
        maximum: 8
        as-of: levels
    decks:
      - id: rogue-features
        cards: [rogue-sneak-attack-die, rogue-danger-sense-point]
  - id: rogue-level-10
    base: rogue-level-0
    name: "Rogue 10"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/rogue
        minimum: 9
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/rogue
        maximum: 9
        as-of: levels
    decks:
      - rogue-advanced-talent
      - id: rogue-features
        cards: [rogue-edge-2]
  - id: rogue-level-11
    base: rogue-level-0
    name: "Rogue 11"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/rogue
        minimum: 10
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/rogue
        maximum: 10
        as-of: levels
    decks:
      - id: rogue-features
        cards: [rogue-sneak-attack-die, rogue-finesse-training]
  - id: rogue-level-12
    base: rogue-level-0
    name: "Rogue 12"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/rogue
        minimum: 11
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/rogue
        maximum: 11
        as-of: levels
    decks:
      - rogue-advanced-talent
      - id: rogue-features
        cards: [rogue-danger-sense-point]
  - id: rogue-level-13
    base: rogue-level-0
    name: "Rogue 13"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/rogue
        minimum: 12
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/rogue
        maximum: 12
        as-of: levels
    decks:
      - id: rogue-features
        cards: [rogue-sneak-attack-die]
  - id: rogue-level-14
    base: rogue-level-0
    name: "Rogue 14"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/rogue
        minimum: 13
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/rogue
        maximum: 13
        as-of: levels
    decks:
      - rogue-advanced-talent
  - id: rogue-level-15
    base: rogue-level-0
    name: "Rogue 15"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/rogue
        minimum: 14
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/rogue
        maximum: 14
        as-of: levels
    decks:
      - id: rogue-features
        cards: [rogue-sneak-attack-die, rogue-danger-sense-point, rogue-edge-3]
  - id: rogue-level-16
    base: rogue-level-0
    name: "Rogue 16"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/rogue
        minimum: 15
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/rogue
        maximum: 15
        as-of: levels
    decks:
      - rogue-advanced-talent
  - id: rogue-level-17
    base: rogue-level-0
    name: "Rogue 17"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/rogue
        minimum: 16
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/rogue
        maximum: 16
        as-of: levels
    decks:
      - id: rogue-features
        cards: [rogue-sneak-attack-die]
  - id: rogue-level-18
    base: rogue-level-0
    name: "Rogue 18"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/rogue
        minimum: 17
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/rogue
        maximum: 17
        as-of: levels
    decks:
      - rogue-advanced-talent
      - id: rogue-features
        cards: [rogue-danger-sense-point]
  - id: rogue-level-19
    base: rogue-level-0
    name: "Rogue 19"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/rogue
        minimum: 18
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/rogue
        maximum: 18
        as-of: levels
    decks:
      - id: rogue-features
        cards: [rogue-sneak-attack-die, rogue-finesse-training]
  - id: rogue-level-20
    base: rogue-level-0
    name: "Rogue 20"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/rogue
        minimum: 19
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/rogue
        maximum: 19
        as-of: levels
    decks:
      - rogue-advanced-talent
      - id: rogue-features
        cards: [rogue-master-strike, rogue-edge-4]
  - id: rogue-level-point
    name: "Rogue Level +1"
    on: Rogue Level
    type: levels
    magnitude: 1
  - id: query-rogue-level
    name: "Rogue Level"
    tags: [query]
    steps:
      - add-value: Rogue Level
        sum-of: [levels]
  - id: rogue-sneak-attack-die
    name: "Sneak Attack +1d6"
    on: Sneak Attack Dice
    type: levels
    magnitude: 1
  - id: query-sneak-attack-dice
    name: "Sneak Attack Dice"
    tags: [query]
    steps:
      - add-value: Sneak Attack Dice
        sum-of: [levels]
  - id: rogue-danger-sense-point
    name: "Danger Sense +1"
    on: Trap Sense
    type: levels
    magnitude: 1
  - id: rogue-trapfinding
    name: "Trapfinding"
    effects:
      - on: Trapfinding
        type: base
        magnitude: 1
      - on: Investigation to find traps
        type: trapfinding
        magnitude: 1
        conditional-when-query: query-rogue-level
        conditional-minimum: 1
      - on: Investigation to find traps
        type: trapfinding
        magnitude: 2
        conditional-when-query: query-rogue-level
        conditional-minimum: 4
      - on: Investigation to find traps
        type: trapfinding
        magnitude: 3
        conditional-when-query: query-rogue-level
        conditional-minimum: 6
      - on: Investigation to find traps
        type: trapfinding
        magnitude: 4
        conditional-when-query: query-rogue-level
        conditional-minimum: 8
      - on: Investigation to find traps
        type: trapfinding
        magnitude: 5
        conditional-when-query: query-rogue-level
        conditional-minimum: 10
      - on: Investigation to find traps
        type: trapfinding
        magnitude: 6
        conditional-when-query: query-rogue-level
        conditional-minimum: 12
      - on: Investigation to find traps
        type: trapfinding
        magnitude: 7
        conditional-when-query: query-rogue-level
        conditional-minimum: 14
      - on: Investigation to find traps
        type: trapfinding
        magnitude: 8
        conditional-when-query: query-rogue-level
        conditional-minimum: 16
      - on: Investigation to find traps
        type: trapfinding
        magnitude: 9
        conditional-when-query: query-rogue-level
        conditional-minimum: 18
      - on: Investigation to find traps
        type: trapfinding
        magnitude: 10
        conditional-when-query: query-rogue-level
        conditional-minimum: 20
      - on: Engineering to disarm traps
        type: trapfinding
        magnitude: 1
        conditional-when-query: query-rogue-level
        conditional-minimum: 1
      - on: Engineering to disarm traps
        type: trapfinding
        magnitude: 2
        conditional-when-query: query-rogue-level
        conditional-minimum: 4
      - on: Engineering to disarm traps
        type: trapfinding
        magnitude: 3
        conditional-when-query: query-rogue-level
        conditional-minimum: 6
      - on: Engineering to disarm traps
        type: trapfinding
        magnitude: 4
        conditional-when-query: query-rogue-level
        conditional-minimum: 8
      - on: Engineering to disarm traps
        type: trapfinding
        magnitude: 5
        conditional-when-query: query-rogue-level
        conditional-minimum: 10
      - on: Engineering to disarm traps
        type: trapfinding
        magnitude: 6
        conditional-when-query: query-rogue-level
        conditional-minimum: 12
      - on: Engineering to disarm traps
        type: trapfinding
        magnitude: 7
        conditional-when-query: query-rogue-level
        conditional-minimum: 14
      - on: Engineering to disarm traps
        type: trapfinding
        magnitude: 8
        conditional-when-query: query-rogue-level
        conditional-minimum: 16
      - on: Engineering to disarm traps
        type: trapfinding
        magnitude: 9
        conditional-when-query: query-rogue-level
        conditional-minimum: 18
      - on: Engineering to disarm traps
        type: trapfinding
        magnitude: 10
        conditional-when-query: query-rogue-level
        conditional-minimum: 20
  - id: query-trapfinding
    name: "Trapfinding"
    tags: [query]
    steps:
      - add-value: Trapfinding
        best-of: [base]
  - id: rogue-finesse-training
    name: "Finesse Training"
    tags: [unique]
    pick-tags: [weapon]
    prerequisites:
      - query: query-weapon-finesse-usable
        about: pick
        minimum: 1
    override: query-weapon-dexterity-damage
    for: pick
    for-tags: [melee]
  - id: rogue-evasion
    name: "Evasion"
    on: Evasion
    type: base
    magnitude: 1
    conditional-when-query: query-light-or-no-armor
  - id: rogue-debilitating-injury
    name: "Debilitating Injury"
  - id: rogue-uncanny-dodge
    name: "Uncanny Dodge"
    on: Uncanny Dodge
    type: base
    magnitude: 1
  - id: rogue-improved-uncanny-dodge
    name: "Improved Uncanny Dodge"
    on: Cannot Be Flanked
    type: base
    magnitude: 1
  - id: rogue-edge-1
    name: "Rogue’s Edge 1"
    decks: [rogue-edge]
  - id: rogue-edge-2
    name: "Rogue’s Edge 2"
    decks: [rogue-edge]
  - id: rogue-edge-3
    name: "Rogue’s Edge 3"
    decks: [rogue-edge]
  - id: rogue-edge-4
    name: "Rogue’s Edge 4"
    decks: [rogue-edge]
  - id: rogue-master-strike
    name: "Master Strike"
---

# Rogue

_Class_

![[rangoric-art/pictures/class-rogue.png|300]]

- **Hit Die** d8
- **[[rangoric-srd/rules/Base Attack Bonus|Attack Bonus]]** 3/4
- **[[rangoric-srd/rules/Saving Throws|Good Saves]]** Reflex
- **Skill Points** 8 + Int
- **Alignment** Any

Life is an endless adventure for those who live by their wits. Ever just one step ahead of danger, rogues bank on their cunning, skill, and charm to bend fate to their favor. Never knowing what to expect, they prepare for everything, becoming masters of a wide variety of skills, training themselves to be adept manipulators, agile acrobats, shadowy stalkers, or masters of any of dozens of other professions or talents. Thieves and gamblers, fast talkers and diplomats, bandits and bounty hunters, and explorers and investigators all might be considered rogues, as well as countless other professions that rely upon wits, prowess, or luck. Although many rogues favor cities and the innumerable opportunities of civilization, some embrace lives on the road, journeying far, meeting exotic people, and facing fantastic danger in pursuit of equally fantastic riches. In the end, any who desire to shape their fates and live life on their own terms might come to be called rogues.

**Role**: Rogues excel at moving about unseen and catching foes unaware, and tend to avoid head-to-head combat. Their varied skills and abilities allow them to be highly versatile, with great variations in expertise existing between different rogues. Most, however, excel in overcoming hindrances of all types, from unlocking doors and disarming traps to outwitting magical hazards and conning dull-witted opponents.

## Class Skills

The rogue’s class skills (and the key ability for each skill) are [[rangoric-srd/skills/Acrobatics|Acrobatics]] (Dex), [[rangoric-srd/skills/Athletics|Athletics]] (Str), [[rangoric-srd/skills/Deception|Deception]] (Cha), [[rangoric-srd/skills/Dungeoneering|Dungeoneering]] (Int), [[rangoric-srd/skills/Emulation|Emulation]] (Cha), [[rangoric-srd/skills/Engineering|Engineering]] (Int), [[rangoric-srd/skills/Escape Artist|Escape Artist]] (Dex), [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] (Wis), [[rangoric-srd/skills/Imitation|Imitation]] (Int), [[rangoric-srd/skills/Intimidation|Intimidation]] (Cha), [[rangoric-srd/skills/Investigation|Investigation]] (Int), [[rangoric-srd/skills/Perception|Perception]] (Wis), [[rangoric-srd/skills/Persuasion|Persuasion]] (Cha), [[rangoric-srd/skills/Sense Motive|Sense Motive]] (Wis), [[rangoric-srd/skills/Sleight of Hand|Sleight of Hand]] (Dex), [[rangoric-srd/skills/Society|Society]] (Int), and [[rangoric-srd/skills/Stealth|Stealth]] (Dex).

**Table: The Rogue** ^table-the-rogue

| Level | Special                                              |
| ----- | ---------------------------------------------------- |
| 1st   | Finesse training, sneak attack +1d6, trapfinding     |
| 2nd   | Evasion, rogue talent                                |
| 3rd   | Danger sense +1, finesse training, sneak attack +2d6 |
| 4th   | Debilitating injury, rogue talent, uncanny dodge     |
| 5th   | Rogue’s edge, sneak attack +3d6                      |
| 6th   | Danger sense +2, rogue talent                        |
| 7th   | Sneak attack +4d6                                    |
| 8th   | Improved uncanny dodge, rogue talent                 |
| 9th   | Danger sense +3, sneak attack +5d6                   |
| 10th  | Advanced talents, rogue talent, rogue’s edge         |
| 11th  | Finesse training, sneak attack +6d6                  |
| 12th  | Danger sense +4, rogue talent                        |
| 13th  | Sneak attack +7d6                                    |
| 14th  | Rogue talent                                         |
| 15th  | Danger sense +5, rogue’s edge, sneak attack +8d6     |
| 16th  | Rogue talent                                         |
| 17th  | Sneak attack +9d6                                    |
| 18th  | Danger sense +6, rogue talent                        |
| 19th  | Finesse training, sneak attack +10d6                 |
| 20th  | Master strike, rogue talent, rogue’s edge            |

## Class Features

All of the following are class features of the rogue.

**Weapon and Armor Proficiency**: Rogues are proficient with all simple weapons, plus the hand crossbow, rapier, sap, shortbow, and short sword. Rogues are proficient with light armor, but not with shields.

**Sneak Attack**: If a rogue can catch an opponent when he is unable to defend himself effectively from her attack, she can strike a vital spot for extra damage. The rogue’s attack deals extra damage any time her target would be denied a Dexterity bonus to AC (whether the target actually has a Dexterity bonus or not), or when the rogue flanks her target. This extra damage is 1d6 at 1st level, and it increases by 1d6 every two rogue levels thereafter. Should the rogue score a critical hit with a sneak attack, this extra damage is not multiplied. ^rogue-sneak-attack

Ranged attacks can count as sneak attacks only if the target is within 30 feet.

With a sap (blackjack) or an unarmed strike, a rogue can make a sneak attack that deals nonlethal damage instead of lethal damage. She cannot use a weapon that deals lethal damage to deal nonlethal damage in a sneak attack, not even with the usual –4 penalty.

Any creature that is immune to critical hits (such as an [[rangoric-srd/rules/conditions/Incorporeal (Condition)|incorporeal]] creature) is not vulnerable to sneak attacks. The rogue must be able to see the target well enough to pick out a vital spot and must be able to reach such a spot. A rogue cannot sneak attack while striking a creature with concealment or striking the limbs of a creature whose vitals are beyond reach.

**Finesse Training (Ex)**: At 1st level, a rogue gains [[rangoric-srd/feats/Weapon Finesse|Weapon Finesse]] as a bonus feat. In addition, starting at 3rd level, she can select any one type of weapon that can be used with Weapon Finesse (such as rapiers or daggers). Once this choice is made, it cannot be changed. Whenever she makes a successful melee attack with the selected weapon, she adds her Dexterity modifier instead of her Strength modifier to the damage roll. If any effect would prevent the rogue from adding her Strength modifier to the damage roll, she does not add her Dexterity modifier. The rogue can select a second weapon at 11th level and a third at 19th level. ^rogue-finesse-training

**Trapfinding**: Characters with trapfinding, such as rogues, can use the Investigation skill to locate magic traps. Finding a magic trap has a DC of 25 + the level of the spell used to create it. ^rogue-trapfinding

Characters with trapfinding can use the Engineering skill to disarm magic traps. A magic trap generally has a DC of 25 + the level of the spell used to create it.

A character with trapfinding who beats a trap’s DC by 10 or more with an Engineering check can study a trap, figure out how it works, and bypass it (with her party) without disarming it.

A rogue also adds 1/2 her level (minimum +1) to [[rangoric-srd/skills/Investigation|Investigation]] checks made to locate traps and to [[rangoric-srd/skills/Engineering|Engineering]] checks made to disarm them. If more than one class gives a character the rogue’s trapfinding with this bonus, the levels of those classes add together for it: a 6th-level rogue who is also a 4th-level slayer with the trapfinding talent adds +5.

**Evasion (Ex)**: At 2nd level and higher, a rogue can avoid even magical and unusual attacks with great agility. If an attack against her Reflex Defense that normally deals half damage on a miss misses her, she instead takes no damage. Evasion can be used only if the rogue is wearing light armor or no armor. A [[rangoric-srd/rules/conditions/Helpless (Condition)|helpless]] rogue does not gain the benefit of evasion. ^rogue-evasion

**Rogue Talents**: As a rogue gains experience, she learns a number of talents that aid her and confound her foes. Starting at 2nd level, a rogue gains one rogue talent. She gains an additional rogue talent for every 2 levels of rogue attained after 2nd level. A rogue cannot select an individual talent more than once. ^rogue-talents

Talents that add effects to a rogue's sneak attack (their notes say so, and have `sneak-attack: true`). Only one of these talents can be applied to an individual attack and the decision must be made before the attack roll is made.

The talents are listed in [[rangoric-srd/class-options/rogue-talents/Rogue Talents|Rogue Talents]], one note each: rogue talents, advanced talents, and talents only catfolk can take. A rogue can take a feat she qualifies for in place of a rogue talent.

**Danger Sense (Ex)**: At 3rd level, a rogue gains a +1 bonus on Reflex Defense against traps and a +1 dodge bonus to AC against attacks made by traps. In addition, she gains a +1 bonus on [[rangoric-srd/skills/Perception|Perception]] checks to avoid being surprised by a foe. These bonuses increase by 1 every 3 rogue levels thereafter (to a maximum of +6 at 18th level). This ability counts as trap sense for the purpose of any feat or class prerequisite, and can be replaced by any archetype class feature that replaces trap sense. The bonuses gained from this ability stack with those gained from trap sense (from another class). ^rogue-trap-sense

**Debilitating Injury (Ex)**: At 4th level, whenever a rogue deals sneak attack damage to a foe, she can also debilitate the target of her attack, causing it to take a penalty for 1 round (this is in addition to any penalty caused by a rogue talent or other special ability). The rogue can choose to apply any one of the following penalties when the damage is dealt. ^rogue-debilitating-injury

_Bewildered_: The target becomes bewildered, taking a –2 penalty to AC. The target takes an additional –2 penalty to AC against all attacks made by the rogue. At 10th level and 16th level, the penalty to AC against attacks made by the rogue increases by –2 (to a total maximum of –8).

_Disoriented_: The target takes a –2 penalty on attack rolls. In addition, the target takes an additional –2 penalty on all attack rolls it makes against the rogue. At 10th level and 16th level, the penalty on attack rolls made against the rogue increases by –2 (to a total maximum of –8).

_Hampered_: All of the target's speeds are reduced by half (to a minimum of 5 feet). In addition, the target cannot take a 5-foot step.

These penalties do not stack with themselves, but additional attacks that deal sneak attack damage extend the duration by 1 round. A creature cannot suffer from more than one penalty from this ability at a time. If a new penalty is applied, the old penalty immediately ends. Any form of healing applied to a target suffering from one of these penalties also removes the penalty.

**Uncanny Dodge (Ex)**: Starting at 4th level, a rogue can react to danger before her senses would normally allow her to do so. She retains her Dexterity bonus to AC (if any) even if she is caught [[rangoric-srd/rules/conditions/Flat-Footed (Condition)|flat-footed]] or struck by an [[rangoric-srd/rules/conditions/Invisibility (Condition)|invisible]] attacker. However, she still loses her Dexterity bonus to AC if immobilized. ^rogue-uncanny-dodge

If a rogue already has uncanny dodge from a different class she automatically gains improved uncanny dodge (see below) instead.

**Rogue’s Edge (Ex)**: At 5th level, a rogue has mastered a single skill beyond that skill’s normal boundaries. She gains the skill’s [[rangoric-srd/skills/Skills Overview#^skill-unlocks|unlocks]], as appropriate for her ranks in it. At 10th, 15th and 20th level, she chooses another skill and gains its unlocks as well. Each must be a skill she doesn’t already have unlocks for, such as from [[rangoric-srd/feats/Signature Skill|Signature Skill]]. ^rogue-edge

**Improved Uncanny Dodge (Ex)**: A rogue of 8th level or higher can no longer be flanked. This defense denies another rogue the ability to sneak attack the character by flanking her, unless the attacker has at least four more rogue levels than the target does. ^rogue-improved-uncanny-dodge

If a character already has uncanny dodge (see above) from a second class, the character automatically gains improved uncanny dodge instead, and the levels from the classes that grant uncanny dodge stack to determine the minimum rogue level required to flank the character.

**Advanced Talents**: At 10th level, and every two levels thereafter, a rogue can choose one of the following advanced talents in place of a rogue talent. The advanced talents are listed with the rogue talents in [[rangoric-srd/class-options/rogue-talents/Rogue Talents|Rogue Talents]]; they include crippling strike, defensive roll, improved evasion, opportunist, skill mastery, slippery mind, and a feat. ^rogue-advanced-talents

**Master Strike (Ex)**: Upon reaching 20th level, a rogue becomes incredibly deadly when dealing sneak attack damage. Each time the rogue deals sneak attack damage, she can choose one of the following three effects: the target can be put to sleep for 1d4 hours, [[rangoric-srd/rules/conditions/Paralyzed (Condition)|paralyzed]] for 2d6 rounds, or slain. Regardless of the effect chosen, the strike attacks the target's Fortitude, its attack bonus 1/2 the rogue's level + the rogue's Intelligence modifier, and a miss negates the additional effect. Once a creature has been the target of a master strike, whether that attack hits or misses, that creature is immune to that rogue's master strike for 24 hours. Creatures that are immune to sneak attack damage are also immune to this ability. ^rogue-master-strike

**Archetypes**: A rogue can take one or more [[rangoric-srd/class-options/archetypes/Archetypes|archetypes]], which replace some of the class features above with others. The rogue’s archetypes, with what each replaces: ^rogue-archetypes

![[rangoric-srd/class-options/archetypes/Archetypes Index.base#Rogue]]

**Class Bonuses**: Members of some ancestries gain a [[rangoric-srd/ancestries/PC Ancestries#^class-bonuses|class bonus]] for each level they have in this class. The rogue’s class bonuses, by ancestry: ^rogue-class-bonuses

![[rangoric-srd/ancestries/class-bonuses/Class Bonuses.base#Rogue]]
