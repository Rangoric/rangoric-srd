---
srd-type: "class"
section: "Classes"
alignment: "Any nonlawful"
hit-die: "d12"
bab: full
fort: good
ref: poor
will: poor
skill-points: "4 + Int modifier"
status: draft
pi-review: 2026-11-06
image: "[[rangoric-art/pictures/fighter-human-wild-hair.png]]"
kind: "Class"
cssclasses: [srd-card, srd-class]
decks:
  - id: barbarian-features
    name: "Class Features"
    cards: [hit-die-d12, bab-full, fortitude-good, reflex-poor, will-poor, skill-points-4, barbarian-level-point]
  - id: barbarian-rage-power-2
    name: "Rage Power"
    capacity:
      - tag: option-type/rage-power
        value: 1
      - tag: rage-power-level/4
        value: 0
      - tag: rage-power-level/6
        value: 0
      - tag: rage-power-level/8
        value: 0
      - tag: rage-power-level/10
        value: 0
      - tag: rage-power-level/12
        value: 0
      - tag: rage-power-level/16
        value: 0
  - id: barbarian-rage-power-4
    name: "Rage Power"
    capacity:
      - tag: option-type/rage-power
        value: 1
      - tag: rage-power-level/6
        value: 0
      - tag: rage-power-level/8
        value: 0
      - tag: rage-power-level/10
        value: 0
      - tag: rage-power-level/12
        value: 0
      - tag: rage-power-level/16
        value: 0
  - id: barbarian-rage-power-6
    name: "Rage Power"
    capacity:
      - tag: option-type/rage-power
        value: 1
      - tag: rage-power-level/8
        value: 0
      - tag: rage-power-level/10
        value: 0
      - tag: rage-power-level/12
        value: 0
      - tag: rage-power-level/16
        value: 0
  - id: barbarian-rage-power-8
    name: "Rage Power"
    capacity:
      - tag: option-type/rage-power
        value: 1
      - tag: rage-power-level/10
        value: 0
      - tag: rage-power-level/12
        value: 0
      - tag: rage-power-level/16
        value: 0
  - id: barbarian-rage-power-10
    name: "Rage Power"
    capacity:
      - tag: option-type/rage-power
        value: 1
      - tag: rage-power-level/12
        value: 0
      - tag: rage-power-level/16
        value: 0
  - id: barbarian-rage-power-12
    name: "Rage Power"
    capacity:
      - tag: option-type/rage-power
        value: 1
      - tag: rage-power-level/16
        value: 0
  - id: barbarian-rage-power-16
    name: "Rage Power"
    capacity:
      - tag: option-type/rage-power
        value: 1
cards:
  - id: barbarian-level-0
    name: "Barbarian"
    tags: [class-level, class-level/barbarian, level-slot, abstract, unique]
    decks: [barbarian-features]
  - id: barbarian-level-1
    base: barbarian-level-0
    name: "Barbarian 1"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/barbarian
        maximum: 0
        as-of: levels
    decks:
      - id: barbarian-features
        cards: [fortitude-good-bonus, barbarian-fast-movement, barbarian-rage]
      - id: barbarian-class-skills
        name: "Class Skills"
        cards: [class-skill-acrobatics, class-skill-athletics, class-skill-fieldcraft, class-skill-intimidation, class-skill-investigation, class-skill-nature, class-skill-perception]
      - id: proficiencies
        name: "Proficiencies"
        cards: [simple-weapon-proficiency, martial-weapon-proficiency, armor-proficiency-light, armor-proficiency-medium, shield-proficiency]
  - id: barbarian-level-2
    base: barbarian-level-0
    name: "Barbarian 2"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/barbarian
        minimum: 1
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/barbarian
        maximum: 1
        as-of: levels
    decks:
      - barbarian-rage-power-2
      - id: barbarian-features
        cards: [barbarian-uncanny-dodge]
  - id: barbarian-level-3
    base: barbarian-level-0
    name: "Barbarian 3"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/barbarian
        minimum: 2
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/barbarian
        maximum: 2
        as-of: levels
    decks:
      - id: barbarian-features
        cards: [barbarian-trap-sense-point]
  - id: barbarian-level-4
    base: barbarian-level-0
    name: "Barbarian 4"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/barbarian
        minimum: 3
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/barbarian
        maximum: 3
        as-of: levels
    decks:
      - barbarian-rage-power-4
  - id: barbarian-level-5
    base: barbarian-level-0
    name: "Barbarian 5"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/barbarian
        minimum: 4
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/barbarian
        maximum: 4
        as-of: levels
    decks:
      - id: barbarian-features
        cards: [barbarian-improved-uncanny-dodge]
  - id: barbarian-level-6
    base: barbarian-level-0
    name: "Barbarian 6"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/barbarian
        minimum: 5
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/barbarian
        maximum: 5
        as-of: levels
    decks:
      - barbarian-rage-power-6
      - id: barbarian-features
        cards: [barbarian-trap-sense-point]
  - id: barbarian-level-7
    base: barbarian-level-0
    name: "Barbarian 7"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/barbarian
        minimum: 6
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/barbarian
        maximum: 6
        as-of: levels
    decks:
      - id: barbarian-features
        cards: [barbarian-damage-reduction-1]
  - id: barbarian-level-8
    base: barbarian-level-0
    name: "Barbarian 8"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/barbarian
        minimum: 7
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/barbarian
        maximum: 7
        as-of: levels
    decks:
      - barbarian-rage-power-8
  - id: barbarian-level-9
    base: barbarian-level-0
    name: "Barbarian 9"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/barbarian
        minimum: 8
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/barbarian
        maximum: 8
        as-of: levels
    decks:
      - id: barbarian-features
        cards: [barbarian-trap-sense-point]
  - id: barbarian-level-10
    base: barbarian-level-0
    name: "Barbarian 10"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/barbarian
        minimum: 9
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/barbarian
        maximum: 9
        as-of: levels
    decks:
      - barbarian-rage-power-10
      - id: barbarian-features
        cards: [barbarian-damage-reduction-2]
  - id: barbarian-level-11
    base: barbarian-level-0
    name: "Barbarian 11"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/barbarian
        minimum: 10
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/barbarian
        maximum: 10
        as-of: levels
    decks:
      - id: barbarian-features
        cards: [barbarian-greater-rage]
  - id: barbarian-level-12
    base: barbarian-level-0
    name: "Barbarian 12"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/barbarian
        minimum: 11
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/barbarian
        maximum: 11
        as-of: levels
    decks:
      - barbarian-rage-power-12
      - id: barbarian-features
        cards: [barbarian-trap-sense-point]
  - id: barbarian-level-13
    base: barbarian-level-0
    name: "Barbarian 13"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/barbarian
        minimum: 12
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/barbarian
        maximum: 12
        as-of: levels
    decks:
      - id: barbarian-features
        cards: [barbarian-damage-reduction-3]
  - id: barbarian-level-14
    base: barbarian-level-0
    name: "Barbarian 14"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/barbarian
        minimum: 13
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/barbarian
        maximum: 13
        as-of: levels
    decks:
      - barbarian-rage-power-12
      - id: barbarian-features
        cards: [barbarian-indomitable-will]
  - id: barbarian-level-15
    base: barbarian-level-0
    name: "Barbarian 15"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/barbarian
        minimum: 14
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/barbarian
        maximum: 14
        as-of: levels
    decks:
      - id: barbarian-features
        cards: [barbarian-trap-sense-point]
  - id: barbarian-level-16
    base: barbarian-level-0
    name: "Barbarian 16"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/barbarian
        minimum: 15
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/barbarian
        maximum: 15
        as-of: levels
    decks:
      - barbarian-rage-power-16
      - id: barbarian-features
        cards: [barbarian-damage-reduction-4]
  - id: barbarian-level-17
    base: barbarian-level-0
    name: "Barbarian 17"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/barbarian
        minimum: 16
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/barbarian
        maximum: 16
        as-of: levels
    decks:
      - id: barbarian-features
        cards: [barbarian-tireless-rage]
  - id: barbarian-level-18
    base: barbarian-level-0
    name: "Barbarian 18"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/barbarian
        minimum: 17
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/barbarian
        maximum: 17
        as-of: levels
    decks:
      - barbarian-rage-power-16
      - id: barbarian-features
        cards: [barbarian-trap-sense-point]
  - id: barbarian-level-19
    base: barbarian-level-0
    name: "Barbarian 19"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/barbarian
        minimum: 18
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/barbarian
        maximum: 18
        as-of: levels
    decks:
      - id: barbarian-features
        cards: [barbarian-damage-reduction-5]
  - id: barbarian-level-20
    base: barbarian-level-0
    name: "Barbarian 20"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/barbarian
        minimum: 19
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/barbarian
        maximum: 19
        as-of: levels
    decks:
      - barbarian-rage-power-16
      - id: barbarian-features
        cards: [barbarian-mighty-rage]
  - id: barbarian-level-point
    name: "Barbarian Level +1"
    on: Barbarian Level
    type: levels
    magnitude: 1
  - id: query-barbarian-level
    name: "Barbarian Level"
    tags: [query]
    steps:
      - add-value: Barbarian Level
        sum-of: [levels]
  - id: barbarian-trap-sense-point
    name: "Trap Sense +1"
    on: Trap Sense
    type: levels
    magnitude: 1
  - id: query-trap-sense
    name: "Trap Sense"
    tags: [query]
    steps:
      - add-value: Trap Sense
        sum-of: [levels]
  - id: barbarian-fast-movement
    name: "Fast Movement"
    on: Speed Without Heavy Armor
    type: untyped
    magnitude: 10
  - id: barbarian-rage # one card however many features give it (Half-Orc Paragon, Rage Subdomain, Divine Anger: each a conditional-grant), so one pool of rounds
    name: "Rage"
    tags: [action, rage, unique]
    action-type: free
    scalars:
      - id: rounds-spent
        max: query-rage-rounds
    recoil:
      - add-card: barbarian-raging
        deck: buffs
      - spend: rounds-spent
  - id: query-rage-rounds # every source's rounds on the one rage card
    name: "Rage Rounds per Day"
    tags: [query]
    steps:
      - add-query: query-rage-rounds-barbarian
      - add-query: query-rage-rounds-half-orc-paragon
      - add-query: query-rage-rounds-rage-subdomain
      - add-query: query-rage-rounds-divine-anger
      - add-value: Rage Rounds
        sum-of: [untyped]
  - id: query-rage-rounds-barbarian # 4 + Con at 1st level, 2 more each level after; none without a barbarian level
    name: "Rage Rounds from Barbarian Levels"
    tags: [query]
    steps:
      - add-query: query-barbarian-level
      - multiply: 2
      - add: 2
      - add-query: query-rage-constitution-modifier
      - multiply-query: query-has-barbarian-level
  - id: query-has-barbarian-level # 1 with a barbarian level, else 0
    name: "Has a Barbarian Level"
    tags: [query]
    steps:
      - add-query: query-barbarian-level
      - at-most: 1
  - id: query-rage-constitution-modifier
    name: "Constitution Modifier for Rage Rounds"
    tags: [query]
    steps:
      - add-value: Constitution
        best-of: [base, enhancement]
        sum-of: [ancestry, untyped, penalty]
      - subtract-query: query-constitution-loss # as query-constitution (rules/Ability Scores)
      - at-least: 1
      - multiply-query: query-constitution-left
      - divide: 2
      - subtract: 5
      - multiply-query: query-has-constitution # monsters/Monster Types, Sybtypes, and Special Abilities
  - id: rage-state-base
    name: "Raging"
    tags: [buff, rage-state, unique, abstract]
    prerequisites:
      - query: query-fatigued
        maximum: 0
      - query: query-exhausted
        maximum: 0
      - query: query-rage-state
        maximum: 0
    scalars:
      - id: rounds
        start: 1
    effects:
      - on: Strength
        type: morale
        magnitude: 4
      - on: Constitution
        type: morale
        magnitude: 4
      - on: Will
        type: morale
        magnitude: 2
      - on: AC
        type: penalty
        magnitude: -2
  - id: query-rage-state
    name: "In a Rage"
    tags: [query]
    steps:
      - count-cards-by-tags: rage-state
  - id: query-raging
    name: "Raging"
    tags: [query]
    steps:
      - count-cards-by-tags: raging
  - id: query-rage
    name: "Rage"
    tags: [query]
    steps:
      - count-cards-by-tags: rage
  - id: barbarian-raging
    base: rage-state-base
    name: "Raging"
    tags: [raging]
    each-round:
      - spend: rounds-spent
        of: barbarian-rage
      - count-up: rounds
    ends-with: barbarian-end-rage
    decks:
      - id: actions
        name: "Actions"
        cards: [barbarian-end-rage]
  - id: barbarian-end-rage
    name: "End Rage"
    tags: [action]
    action-type: free
    recoil:
      - add-card: barbarian-rage-fatigue
        deck: penalties
        scalars:
          duration-remaining: query-rage-fatigue-rounds
        prerequisites:
          - query: query-card-by-id
            query-params:
              id: barbarian-tireless-rage
            maximum: 0
      - remove-card: barbarian-raging
  - id: barbarian-rage-fatigue
    base: fatigued
    name: "Fatigued (after rage)"
    scalars:
      - id: duration-remaining
    each-round:
      - count-down: duration-remaining
  - id: query-raging-cards
    name: "Raging Cards"
    tags: [query]
    find:
      - cards-by-tags: rage-state
  - id: query-rage-fatigue-rounds
    name: "Rounds Fatigued after Rage"
    tags: [query]
    within: query-raging-cards
    steps:
      - add-scalar: rounds
      - multiply: 2
  - id: barbarian-uncanny-dodge
    name: "Uncanny Dodge"
    on: Uncanny Dodge
    type: base
    magnitude: 1
  - id: barbarian-improved-uncanny-dodge
    name: "Improved Uncanny Dodge"
    on: Cannot Be Flanked
    type: base
    magnitude: 1
  - id: barbarian-damage-reduction-1
    name: "Damage Reduction 1/—"
  - id: barbarian-damage-reduction-2
    name: "Damage Reduction 2/—"
  - id: barbarian-damage-reduction-3
    name: "Damage Reduction 3/—"
  - id: barbarian-damage-reduction-4
    name: "Damage Reduction 4/—"
  - id: barbarian-damage-reduction-5
    name: "Damage Reduction 5/—"
  - id: barbarian-greater-rage
    name: "Greater Rage"
    effects:
      - on: Strength
        type: morale
        magnitude: 6
        conditional-when-tags: raging
      - on: Constitution
        type: morale
        magnitude: 6
        conditional-when-tags: raging
      - on: Will
        type: morale
        magnitude: 3
        conditional-when-tags: raging
  - id: barbarian-indomitable-will
    name: "Indomitable Will"
  - id: barbarian-tireless-rage
    name: "Tireless Rage"
  - id: barbarian-mighty-rage
    name: "Mighty Rage"
    effects:
      - on: Strength
        type: morale
        magnitude: 8
        conditional-when-tags: raging
      - on: Constitution
        type: morale
        magnitude: 8
        conditional-when-tags: raging
      - on: Will
        type: morale
        magnitude: 4
        conditional-when-tags: raging
---

# Barbarian

_Class_

![[rangoric-art/pictures/fighter-human-wild-hair.png|300]]

- **Hit Die** d12
- **[[rangoric-srd/rules/Base Attack Bonus|Attack Bonus]]** Full
- **[[rangoric-srd/rules/Saving Throws|Good Saves]]** Fortitude
- **Skill Points** 4 + Int
- **Alignment** Any nonlawful

For some, there is only rage. In the ways of their people, in the fury of their passion, in the howl of battle, conflict is all these brutal souls know. Savages, hired muscle, masters of vicious martial techniques, they are not soldiers or professional warriors—they are the battle possessed, creatures of slaughter and spirits of war. Known as barbarians, these warmongers know little of training, preparation, or the rules of warfare; for them, only the moment exists, with the foes that stand before them and the knowledge that the next moment might hold their death. They possess a sixth sense in regard to danger and the endurance to weather all that might entail. These brutal warriors might rise from all walks of life, both civilized and savage, though whole societies embracing such philosophies roam the wild places of the world. Within barbarians storms the primal spirit of battle, and woe to those who face their rage.

**Role**: Barbarians excel in combat, possessing the martial prowess and fortitude to take on foes seemingly far superior to themselves. With rage granting them boldness and daring beyond that of most other warriors, barbarians charge furiously into battle and ruin all who would stand in their way.

## Class Skills

The barbarian’s class skills (and the key ability for each skill) are [[rangoric-srd/skills/Acrobatics|Acrobatics]] (Dex), [[rangoric-srd/skills/Athletics|Athletics]] (Str), [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] (Wis), [[rangoric-srd/skills/Intimidation|Intimidation]] (Cha), [[rangoric-srd/skills/Investigation|Investigation]] (Int), [[rangoric-srd/skills/Nature|Nature]] (Int), and [[rangoric-srd/skills/Perception|Perception]] (Wis).

**Table: The Barbarian** ^table-the-barbarian

| Level | Special                          |
| ----- | -------------------------------- |
| 1st   | Fast movement, rage              |
| 2nd   | Rage power, uncanny dodge        |
| 3rd   | Trap sense +1                    |
| 4th   | Rage power                       |
| 5th   | Improved uncanny dodge           |
| 6th   | Rage power, trap sense +2        |
| 7th   | Damage reduction 1/—             |
| 8th   | Rage power                       |
| 9th   | Trap sense +3                    |
| 10th  | Damage reduction 2/—, rage power |
| 11th  | Greater rage                     |
| 12th  | Rage power, trap sense +4        |
| 13th  | Damage reduction 3/—             |
| 14th  | Indomitable will, rage power     |
| 15th  | Trap sense +5                    |
| 16th  | Damage reduction 4/—, rage power |
| 17th  | Tireless rage                    |
| 18th  | Rage power, trap sense +6        |
| 19th  | Damage reduction 5/—             |
| 20th  | Mighty rage, rage power          |

## Class Features

All of the following are class features of the barbarian.

**Weapon and Armor Proficiency**: A barbarian is proficient with all simple and martial weapons, light armor, medium armor, and shields (except tower shields). ^barbarian-weapon-and-armor-proficiency

**Fast Movement (Ex)**: A barbarian’s land speed is faster than the norm for his ancestry by +10 feet. This benefit applies only when he is wearing no armor, light armor, or medium armor and not carrying a heavy load. Apply this bonus before modifying the barbarian’s speed because of any load carried or armor worn. This bonus stacks with any other bonuses to the barbarian’s land speed. ^barbarian-fast-movement

**Rage (Ex)**: A barbarian can call upon inner reserves of strength and ferocity, granting him additional combat prowess. Starting at 1st level, a barbarian can rage for a number of rounds per day equal to 4 + his Constitution modifier. At each level after 1st, he can rage for 2 additional rounds. Temporary increases to Constitution, such as those gained from rage and spells like _[[rangoric-srd/spells/Bear’s Endurance|bear’s endurance]]_, do not increase the total number of rounds that a barbarian can rage per day. A barbarian can enter rage as a free action. The total number of rounds of rage per day is renewed after resting for 8 hours, although these hours do not need to be consecutive. ^barbarian-rage

While in rage, a barbarian gains a +4 morale bonus to his Strength and Constitution, as well as a +2 morale bonus on Will Defense. In addition, he takes a –2 penalty to Armor Class. The increase to Constitution grants the barbarian 2 hit points per Hit Dice, but these disappear when the rage ends and are not lost first like temporary hit points. While raging, a barbarian cannot use any Charisma-, Dexterity-, or Intelligence-based skills (except for [[rangoric-srd/skills/Acrobatics|Acrobatics]], [[rangoric-srd/skills/Escape Artist|Escape Artist]], [[rangoric-srd/skills/Intimidation|Intimidation]], and [[rangoric-srd/skills/Animal Handling|Animal Handling]]), [[rangoric-srd/rules/Concentration (Check)|concentration]] or [[rangoric-srd/skills/Meditation|Meditation]] checks, or any abilities that require patience or concentration, nor can he cast spells or activate magic items that require a command word, a spell trigger (such as a wand), or spell completion (such as a scroll) to function. He can use any feat he has except [[rangoric-srd/feats/Combat Expertise|Combat Expertise]], [[rangoric-srd/feats/Feats Item Creation|item creation feats]], and [[rangoric-srd/feats/Feats Metamagic|metamagic feats]].

A barbarian can end his rage as a free action and is [[rangoric-srd/rules/conditions/Fatigued (Condition)|fatigued]] after rage for a number of rounds equal to 2 times the number of rounds spent in the rage. A barbarian cannot enter a new rage while fatigued or [[rangoric-srd/rules/conditions/Exhausted (Condition)|exhausted]] but can otherwise enter rage multiple times during a single encounter or combat. If a barbarian falls unconscious, his rage immediately ends, placing his in peril of death.

**Rage per day in older rules**: where a rule (such as an epic feat’s prerequisite) asks for rage a number of times per day, it means rage from a barbarian of the level that gave that many uses under the older rage-per-day rule: 1/day at 1st level, 2/day at 4th, 3/day at 8th, 4/day at 12th, 5/day at 16th, and 6/day at 20th. Levels from other classes that grant rage count toward this. ^barbarian-rage-per-day

**Rage Powers (Ex)**: As a barbarian gains levels, he learns to use his rage in new ways. Starting at 2nd level, a barbarian gains a rage power. He gains another rage power for every two levels of barbarian attained after 2nd level. A barbarian gains the benefits of rage powers only while raging, and some of these powers require the barbarian to take an action first. Unless otherwise noted, a barbarian cannot select an individual power more than once. Some rage powers are stances. Activating a stance rage power is a move action. A barbarian can't have more than one stance rage power active at a time. If he activates a stance rage power while another one is active, the current stance immediately ends. The stance can be intentionally ended at the beginning of the barbarian's turn as a free action; otherwise, it lasts until the rage ends. ^barbarian-rage-powers

The rage powers are listed in [[rangoric-srd/class-options/rage-powers/Rage Powers|Rage Powers]], one note each, grouped by minimum barbarian level.

**Uncanny Dodge (Ex)**: At 2nd level, a barbarian retains his Dexterity bonus to AC (if any) even if he is caught [[rangoric-srd/rules/conditions/Flat-Footed (Condition)|flat-footed]] or struck by an [[rangoric-srd/rules/conditions/Invisibility (Condition)|invisible]] attacker. However, he still loses his Dexterity bonus to AC if immobilized. If a barbarian already has uncanny dodge from a different class, he automatically gains improved uncanny dodge (see below) instead. ^barbarian-uncanny-dodge

**Trap Sense (Ex)**: Starting at 3rd level, a barbarian gains a +1 bonus on Reflex Defense against traps and a +1 dodge bonus to AC against attacks made by traps. These bonuses rise by +1 every three barbarian levels thereafter (6th, 9th, 12th, 15th, and 18th level). Trap sense bonuses gained from multiple classes stack. ^barbarian-trap-sense

**Improved Uncanny Dodge (Ex)**: At 5th level and higher, a barbarian can no longer be flanked. This defense denies a rogue the ability to sneak attack the barbarian by flanking him, unless the attacker has at least four more rogue levels than the target has barbarian levels. If a character already has uncanny dodge (see above) from a second class, the character automatically gains improved uncanny dodge instead, and the levels from the classes that grant uncanny dodge stack to determine the minimum level a rogue must be to flank the character. ^barbarian-improved-uncanny-dodge

**Damage Reduction (Ex)**: At 7th level, a barbarian gains Damage Reduction. Subtract 1 from the damage the barbarian takes each time he is dealt damage from a weapon or a natural attack. At 10th level, and every three barbarian levels thereafter (13th, 16th, and 19th level), this damage reduction rises by 1 point. Damage reduction can reduce damage to 0 but not below 0. ^barbarian-damage-reduction

**Greater Rage (Ex)**: At 11th level, a barbarian’s bonuses to Strength and Constitution during his rage each increase to +6, and his morale bonus on Will Defense increases to +3. The penalty to AC remains at –2. ^barbarian-greater-rage

**Indomitable Will (Ex)**: While in a rage, a barbarian of 14th level or higher gains a +4 bonus on Will Defense against enchantment spells. This bonus stacks with all other modifiers, including the morale bonus on Will Defense he also receives during his rage. ^barbarian-indomitable-will

**Tireless Rage (Ex)**: At 17th level and higher, a barbarian no longer becomes [[rangoric-srd/rules/conditions/Fatigued (Condition)|fatigued]] at the end of his rage. ^barbarian-tireless-rage

**Mighty Rage (Ex)**: At 20th level, a barbarian’s bonuses to Strength and Constitution during his rage each increase to +8, and his morale bonus on Will Defense increases to +4. The penalty to AC remains at –2. ^barbarian-mighty-rage

**Archetypes**: A barbarian can take one or more [[rangoric-srd/class-options/archetypes/Archetypes|archetypes]], which replace some of the class features above with others. The barbarian’s archetypes, with what each replaces: ^barbarian-archetypes

![[rangoric-srd/class-options/archetypes/Archetypes Index.base#Barbarian]]

**Class Bonuses**: Members of some ancestries gain a [[rangoric-srd/ancestries/PC Ancestries#^class-bonuses|class bonus]] for each level they have in this class. The barbarian’s class bonuses, by ancestry: ^barbarian-class-bonuses

![[rangoric-srd/ancestries/class-bonuses/Class Bonuses.base#Barbarian]]

### Ex-Barbarians

A barbarian who becomes lawful loses the ability to rage and cannot gain more levels as a barbarian. He retains all the other benefits of the class (damage reduction, fast movement, trap sense, and uncanny dodge), but not rage powers, which need rage.
