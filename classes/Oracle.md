---
srd-type: "class"
section: "Classes"
alignment: "Any"
hit-die: "d8"
bab: medium
fort: poor
ref: poor
will: good
skill-points: "4 + Int modifier"
status: draft
pi-review: 2026-11-10
kind: "Class"
image: "[[rangoric-art/pictures/class-default.png]]"
cssclasses: [srd-card, srd-class]
decks:
  - id: oracle-spellcasting-level
    name: "Spellcasting"
    capacity:
      - tag: spellcasting/oracle
        value: 1
  - id: oracle-features
    name: "Class Features"
    cards: [hit-die-d8, bab-medium, fortitude-poor, reflex-poor, will-good, skill-points-4, oracle-level-point]
  - id: oracle-mystery
    name: "Mystery"
    capacity:
      - tag: option-type/mystery
        value: 1
  - id: oracle-curse
    name: "Oracle’s Curse"
    capacity:
      - tag: option-type/curse
        value: 1
  - id: oracle-revelation-1
    name: "Revelation"
    capacity:
      - tag: option-type/revelation
        value: 1
      - tag: oracle-revelation-level/3
        value: 0
      - tag: oracle-revelation-level/5
        value: 0
      - tag: oracle-revelation-level/7
        value: 0
      - tag: oracle-revelation-level/11
        value: 0
  - id: oracle-revelation-3
    name: "Revelation"
    capacity:
      - tag: option-type/revelation
        value: 1
      - tag: oracle-revelation-level/5
        value: 0
      - tag: oracle-revelation-level/7
        value: 0
      - tag: oracle-revelation-level/11
        value: 0
  - id: oracle-revelation-7
    name: "Revelation"
    capacity:
      - tag: option-type/revelation
        value: 1
      - tag: oracle-revelation-level/11
        value: 0
  - id: oracle-revelation
    name: "Revelation"
    capacity:
      - tag: option-type/revelation
        value: 1
  - id: oracle-spell-levels
    name: "Spell Levels"
    cards: [oracle-spells-0, oracle-spells-1, oracle-spells-2, oracle-spells-3, oracle-spells-4, oracle-spells-5, oracle-spells-6, oracle-spells-7, oracle-spells-8, oracle-spells-9]
cards:
  - id: oracle-spellcasting
    name: "Oracle Spellcasting"
    tags: [spellcasting, spellcasting/oracle, spellcasting-ability/charisma, spell-type/divine, unique, abstract]
    effects:
      - on: Oracle Caster Level
        type: levels
        magnitude: 1
      - override: query-oracle-caster-level
      - override: query-oracle-caster-level-for
      - override: query-oracle-casts-spell-level
      - override: query-oracle-on-spell-list
  - id: query-oracle-caster-level
    name: "Oracle Caster Level"
    tags: [query]
    overrides: query-caster-level
    steps:
      - add-value: [Oracle Caster Level, Caster Level]
        best-of: [alchemical, competence, enhancement, inherent, insight, luck, morale, profane, sacred, trait]
        sum-of: [levels, ancestry, circumstance, untyped, penalty]
      - add-query: query-negative-level-penalty
      - at-least: 0
  - id: query-oracle-caster-level-for
    name: "Oracle Caster Level For"
    tags: [query]
    overrides: query-caster-level-for
    params: [casting]
    steps:
      - count-cards-by-tags: [spellcasting/oracle, $casting]
      - at-most: 1
      - multiply-query: query-oracle-caster-level
  - id: query-oracle-casts-spell-level
    name: "Oracle Casts Spell Level"
    tags: [query]
    overrides: query-casts-spell-level
    params: [casting, spell-level]
    steps:
      - count-cards-by-tags: [spellcasting/oracle, $casting]
      - at-most: 1
      - multiply-query: query-spell-level-reached
        query-params:
          highest-spell-level: Oracle Highest Spell Level
          lowest-spell-level: 0
          spell-level: $spell-level
      - multiply-query: query-spell-level-score-met
        query-params:
          class: spellcasting/oracle
          ability-for: spellcasting-ability-for/oracle
          spell-level: $spell-level
  - id: query-oracle-on-spell-list
    name: "Oracle On Spell List"
    tags: [query]
    overrides: query-on-spell-list
    params: [casting]
    steps:
      - count-subject-tags: spell-level/cleric-0
      - count-subject-tags: spell-level/cleric-1
      - count-subject-tags: spell-level/cleric-2
      - count-subject-tags: spell-level/cleric-3
      - count-subject-tags: spell-level/cleric-4
      - count-subject-tags: spell-level/cleric-5
      - count-subject-tags: spell-level/cleric-6
      - count-subject-tags: spell-level/cleric-7
      - count-subject-tags: spell-level/cleric-8
      - count-subject-tags: spell-level/cleric-9
      - count-subject-tags: spell-level/oracle-2
      - count-subject-tags: spell-level/oracle-3
      - count-subject-tags: spell-level/oracle-4
      - count-subject-tags: spell-level/oracle-8
      - at-most: 1
      - multiply-query: query-casts-as
        query-params:
          class: spellcasting/oracle
          casting: $casting
  - id: oracle-spellcasting-1
    base: oracle-spellcasting
    name: "Oracle Spellcasting 1"
    decks: [oracle-spell-levels]
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/oracle
        minimum: 1
    effects:
      - on: Oracle Highest Spell Level
        type: base
        magnitude: 1
      - on: Oracle Spells per Day (1st)
        type: base
        magnitude: 3
      - on: Oracle Spells Known (0)
        type: base
        magnitude: 4
      - on: Oracle Spells Known (1st)
        type: base
        magnitude: 2
  - id: oracle-spellcasting-2
    base: oracle-spellcasting
    name: "Oracle Spellcasting 2"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/oracle
        minimum: 1
    effects:
      - on: Oracle Spells per Day (1st)
        type: base
        magnitude: 4
      - on: Oracle Spells Known (0)
        type: base
        magnitude: 5
  - id: oracle-spellcasting-3
    base: oracle-spellcasting
    name: "Oracle Spellcasting 3"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/oracle
        minimum: 2
    effects:
      - on: Oracle Spells per Day (1st)
        type: base
        magnitude: 5
      - on: Oracle Spells Known (1st)
        type: base
        magnitude: 3
  - id: oracle-spellcasting-4
    base: oracle-spellcasting
    name: "Oracle Spellcasting 4"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/oracle
        minimum: 3
    effects:
      - on: Oracle Highest Spell Level
        type: base
        magnitude: 2
      - on: Oracle Spells per Day (1st)
        type: base
        magnitude: 6
      - on: Oracle Spells per Day (2nd)
        type: base
        magnitude: 3
      - on: Oracle Spells Known (0)
        type: base
        magnitude: 6
      - on: Oracle Spells Known (2nd)
        type: base
        magnitude: 1
  - id: oracle-spellcasting-5
    base: oracle-spellcasting
    name: "Oracle Spellcasting 5"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/oracle
        minimum: 4
    effects:
      - on: Oracle Spells per Day (2nd)
        type: base
        magnitude: 4
      - on: Oracle Spells Known (1st)
        type: base
        magnitude: 4
      - on: Oracle Spells Known (2nd)
        type: base
        magnitude: 2
  - id: oracle-spellcasting-6
    base: oracle-spellcasting
    name: "Oracle Spellcasting 6"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/oracle
        minimum: 5
    effects:
      - on: Oracle Highest Spell Level
        type: base
        magnitude: 3
      - on: Oracle Spells per Day (2nd)
        type: base
        magnitude: 5
      - on: Oracle Spells per Day (3rd)
        type: base
        magnitude: 3
      - on: Oracle Spells Known (0)
        type: base
        magnitude: 7
      - on: Oracle Spells Known (3rd)
        type: base
        magnitude: 1
  - id: oracle-spellcasting-7
    base: oracle-spellcasting
    name: "Oracle Spellcasting 7"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/oracle
        minimum: 6
    effects:
      - on: Oracle Spells per Day (2nd)
        type: base
        magnitude: 6
      - on: Oracle Spells per Day (3rd)
        type: base
        magnitude: 4
      - on: Oracle Spells Known (1st)
        type: base
        magnitude: 5
      - on: Oracle Spells Known (2nd)
        type: base
        magnitude: 3
      - on: Oracle Spells Known (3rd)
        type: base
        magnitude: 2
  - id: oracle-spellcasting-8
    base: oracle-spellcasting
    name: "Oracle Spellcasting 8"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/oracle
        minimum: 7
    effects:
      - on: Oracle Highest Spell Level
        type: base
        magnitude: 4
      - on: Oracle Spells per Day (3rd)
        type: base
        magnitude: 5
      - on: Oracle Spells per Day (4th)
        type: base
        magnitude: 3
      - on: Oracle Spells Known (0)
        type: base
        magnitude: 8
      - on: Oracle Spells Known (4th)
        type: base
        magnitude: 1
  - id: oracle-spellcasting-9
    base: oracle-spellcasting
    name: "Oracle Spellcasting 9"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/oracle
        minimum: 8
    effects:
      - on: Oracle Spells per Day (3rd)
        type: base
        magnitude: 6
      - on: Oracle Spells per Day (4th)
        type: base
        magnitude: 4
      - on: Oracle Spells Known (2nd)
        type: base
        magnitude: 4
      - on: Oracle Spells Known (3rd)
        type: base
        magnitude: 3
      - on: Oracle Spells Known (4th)
        type: base
        magnitude: 2
  - id: oracle-spellcasting-10
    base: oracle-spellcasting
    name: "Oracle Spellcasting 10"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/oracle
        minimum: 9
    effects:
      - on: Oracle Highest Spell Level
        type: base
        magnitude: 5
      - on: Oracle Spells per Day (4th)
        type: base
        magnitude: 5
      - on: Oracle Spells per Day (5th)
        type: base
        magnitude: 3
      - on: Oracle Spells Known (0)
        type: base
        magnitude: 9
      - on: Oracle Spells Known (5th)
        type: base
        magnitude: 1
  - id: oracle-spellcasting-11
    base: oracle-spellcasting
    name: "Oracle Spellcasting 11"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/oracle
        minimum: 10
    effects:
      - on: Oracle Spells per Day (4th)
        type: base
        magnitude: 6
      - on: Oracle Spells per Day (5th)
        type: base
        magnitude: 4
      - on: Oracle Spells Known (2nd)
        type: base
        magnitude: 5
      - on: Oracle Spells Known (3rd)
        type: base
        magnitude: 4
      - on: Oracle Spells Known (4th)
        type: base
        magnitude: 3
      - on: Oracle Spells Known (5th)
        type: base
        magnitude: 2
  - id: oracle-spellcasting-12
    base: oracle-spellcasting
    name: "Oracle Spellcasting 12"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/oracle
        minimum: 11
    effects:
      - on: Oracle Highest Spell Level
        type: base
        magnitude: 6
      - on: Oracle Spells per Day (5th)
        type: base
        magnitude: 5
      - on: Oracle Spells per Day (6th)
        type: base
        magnitude: 3
      - on: Oracle Spells Known (6th)
        type: base
        magnitude: 1
  - id: oracle-spellcasting-13
    base: oracle-spellcasting
    name: "Oracle Spellcasting 13"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/oracle
        minimum: 12
    effects:
      - on: Oracle Spells per Day (5th)
        type: base
        magnitude: 6
      - on: Oracle Spells per Day (6th)
        type: base
        magnitude: 4
      - on: Oracle Spells Known (4th)
        type: base
        magnitude: 4
      - on: Oracle Spells Known (5th)
        type: base
        magnitude: 3
      - on: Oracle Spells Known (6th)
        type: base
        magnitude: 2
  - id: oracle-spellcasting-14
    base: oracle-spellcasting
    name: "Oracle Spellcasting 14"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/oracle
        minimum: 13
    effects:
      - on: Oracle Highest Spell Level
        type: base
        magnitude: 7
      - on: Oracle Spells per Day (6th)
        type: base
        magnitude: 5
      - on: Oracle Spells per Day (7th)
        type: base
        magnitude: 3
      - on: Oracle Spells Known (7th)
        type: base
        magnitude: 1
  - id: oracle-spellcasting-15
    base: oracle-spellcasting
    name: "Oracle Spellcasting 15"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/oracle
        minimum: 14
    effects:
      - on: Oracle Spells per Day (6th)
        type: base
        magnitude: 6
      - on: Oracle Spells per Day (7th)
        type: base
        magnitude: 4
      - on: Oracle Spells Known (5th)
        type: base
        magnitude: 4
      - on: Oracle Spells Known (6th)
        type: base
        magnitude: 3
      - on: Oracle Spells Known (7th)
        type: base
        magnitude: 2
  - id: oracle-spellcasting-16
    base: oracle-spellcasting
    name: "Oracle Spellcasting 16"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/oracle
        minimum: 15
    effects:
      - on: Oracle Highest Spell Level
        type: base
        magnitude: 8
      - on: Oracle Spells per Day (7th)
        type: base
        magnitude: 5
      - on: Oracle Spells per Day (8th)
        type: base
        magnitude: 3
      - on: Oracle Spells Known (8th)
        type: base
        magnitude: 1
  - id: oracle-spellcasting-17
    base: oracle-spellcasting
    name: "Oracle Spellcasting 17"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/oracle
        minimum: 16
    effects:
      - on: Oracle Spells per Day (7th)
        type: base
        magnitude: 6
      - on: Oracle Spells per Day (8th)
        type: base
        magnitude: 4
      - on: Oracle Spells Known (7th)
        type: base
        magnitude: 3
      - on: Oracle Spells Known (8th)
        type: base
        magnitude: 2
  - id: oracle-spellcasting-18
    base: oracle-spellcasting
    name: "Oracle Spellcasting 18"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/oracle
        minimum: 17
    effects:
      - on: Oracle Highest Spell Level
        type: base
        magnitude: 9
      - on: Oracle Spells per Day (8th)
        type: base
        magnitude: 5
      - on: Oracle Spells per Day (9th)
        type: base
        magnitude: 3
      - on: Oracle Spells Known (9th)
        type: base
        magnitude: 1
  - id: oracle-spellcasting-19
    base: oracle-spellcasting
    name: "Oracle Spellcasting 19"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/oracle
        minimum: 18
    effects:
      - on: Oracle Spells per Day (8th)
        type: base
        magnitude: 6
      - on: Oracle Spells per Day (9th)
        type: base
        magnitude: 4
      - on: Oracle Spells Known (8th)
        type: base
        magnitude: 3
      - on: Oracle Spells Known (9th)
        type: base
        magnitude: 2
  - id: oracle-spellcasting-20
    base: oracle-spellcasting
    name: "Oracle Spellcasting 20"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/oracle
        minimum: 19
    effects:
      - on: Oracle Spells per Day (9th)
        type: base
        magnitude: 6
      - on: Oracle Spells Known (9th)
        type: base
        magnitude: 3
  - id: oracle-level-0
    name: "Oracle"
    tags: [class-level, class-level/oracle, level-slot, abstract, unique]
    decks: [oracle-features, oracle-spellcasting-level]
  - id: oracle-level-1
    base: oracle-level-0
    name: "Oracle 1"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/oracle
        maximum: 0
        as-of: levels
    decks:
      - id: oracle-features
        cards: [will-good-bonus, oracle-orisons, oracle-cure-or-inflict-spells]
      - id: oracle-class-skills
        name: "Class Skills"
        cards: [class-skill-arcana, class-skill-fieldcraft, class-skill-medicine, class-skill-mysticism, class-skill-persuasion, class-skill-sense-motive, class-skill-society, class-skill-theology]
      - id: proficiencies
        name: "Proficiencies"
        cards: [simple-weapon-proficiency, armor-proficiency-light, armor-proficiency-medium, shield-proficiency]
      - oracle-mystery
      - oracle-curse
      - oracle-revelation-1
  - id: oracle-level-2
    base: oracle-level-0
    name: "Oracle 2"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/oracle
        minimum: 1
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/oracle
        maximum: 1
        as-of: levels
  - id: oracle-level-3
    base: oracle-level-0
    name: "Oracle 3"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/oracle
        minimum: 2
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/oracle
        maximum: 2
        as-of: levels
    decks:
      - oracle-revelation-3
  - id: oracle-level-4
    base: oracle-level-0
    name: "Oracle 4"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/oracle
        minimum: 3
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/oracle
        maximum: 3
        as-of: levels
  - id: oracle-level-5
    base: oracle-level-0
    name: "Oracle 5"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/oracle
        minimum: 4
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/oracle
        maximum: 4
        as-of: levels
  - id: oracle-level-6
    base: oracle-level-0
    name: "Oracle 6"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/oracle
        minimum: 5
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/oracle
        maximum: 5
        as-of: levels
  - id: oracle-level-7
    base: oracle-level-0
    name: "Oracle 7"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/oracle
        minimum: 6
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/oracle
        maximum: 6
        as-of: levels
    decks:
      - oracle-revelation-7
  - id: oracle-level-8
    base: oracle-level-0
    name: "Oracle 8"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/oracle
        minimum: 7
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/oracle
        maximum: 7
        as-of: levels
  - id: oracle-level-9
    base: oracle-level-0
    name: "Oracle 9"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/oracle
        minimum: 8
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/oracle
        maximum: 8
        as-of: levels
  - id: oracle-level-10
    base: oracle-level-0
    name: "Oracle 10"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/oracle
        minimum: 9
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/oracle
        maximum: 9
        as-of: levels
  - id: oracle-level-11
    base: oracle-level-0
    name: "Oracle 11"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/oracle
        minimum: 10
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/oracle
        maximum: 10
        as-of: levels
    decks:
      - oracle-revelation
  - id: oracle-level-12
    base: oracle-level-0
    name: "Oracle 12"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/oracle
        minimum: 11
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/oracle
        maximum: 11
        as-of: levels
  - id: oracle-level-13
    base: oracle-level-0
    name: "Oracle 13"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/oracle
        minimum: 12
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/oracle
        maximum: 12
        as-of: levels
  - id: oracle-level-14
    base: oracle-level-0
    name: "Oracle 14"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/oracle
        minimum: 13
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/oracle
        maximum: 13
        as-of: levels
  - id: oracle-level-15
    base: oracle-level-0
    name: "Oracle 15"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/oracle
        minimum: 14
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/oracle
        maximum: 14
        as-of: levels
    decks:
      - oracle-revelation
  - id: oracle-level-16
    base: oracle-level-0
    name: "Oracle 16"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/oracle
        minimum: 15
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/oracle
        maximum: 15
        as-of: levels
  - id: oracle-level-17
    base: oracle-level-0
    name: "Oracle 17"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/oracle
        minimum: 16
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/oracle
        maximum: 16
        as-of: levels
  - id: oracle-level-18
    base: oracle-level-0
    name: "Oracle 18"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/oracle
        minimum: 17
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/oracle
        maximum: 17
        as-of: levels
  - id: oracle-level-19
    base: oracle-level-0
    name: "Oracle 19"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/oracle
        minimum: 18
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/oracle
        maximum: 18
        as-of: levels
    decks:
      - oracle-revelation
  - id: oracle-level-20
    base: oracle-level-0
    name: "Oracle 20"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/oracle
        minimum: 19
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/oracle
        maximum: 19
        as-of: levels
  - id: oracle-level-point
    name: "Oracle Level +1"
    on: Oracle Level
    type: levels
    magnitude: 1
  - id: query-oracle-level
    name: "Oracle Level"
    tags: [query]
    steps:
      - add-value: Oracle Level
        sum-of: [levels]
  - id: query-oracle-final-revelation
    name: "Final Revelation"
    tags: [query]
    steps:
      - add-query: query-oracle-level
      - subtract: 19
      - at-least: 0
      - at-most: 1
  - id: oracle-orisons
    name: "Orisons"
  - id: oracle-cure-or-inflict-spells
    name: "Cure or Inflict Spells"
    decks:
      - id: oracle-cure-or-inflict-spells-kind
        name: "Cure or Inflict"
        capacity:
          - tag: oracle-choice/cure-inflict
            value: 1
  - id: oracle-cure-spells
    name: "Cure Spells"
    tags: [oracle-choice/cure-inflict]
    decks:
      - id: oracle-cure-or-inflict-known
        name: "Known Cure Spells"
        cards: [spell-cure-minor-wounds, spell-cure-light-wounds, spell-cure-moderate-wounds, spell-cure-serious-wounds, spell-cure-critical-wounds, spell-cure-light-wounds-mass, spell-cure-moderate-wounds-mass, spell-cure-serious-wounds-mass, spell-cure-critical-wounds-mass]
  - id: oracle-inflict-spells
    name: "Inflict Spells"
    tags: [oracle-choice/cure-inflict]
    decks:
      - id: oracle-cure-or-inflict-known
        name: "Known Inflict Spells"
        cards: [spell-inflict-minor-wounds, spell-inflict-light-wounds, spell-inflict-moderate-wounds, spell-inflict-serious-wounds, spell-inflict-critical-wounds, spell-inflict-light-wounds-mass, spell-inflict-moderate-wounds-mass, spell-inflict-serious-wounds-mass, spell-inflict-critical-wounds-mass]
  - id: oracle-spells-0
    name: "Oracle Spells (0)"
    tags: [action]
    decks:
      - id: oracle-known-0
        name: "Known (0)"
        capacity:
          - tag: [spell-level/cleric-0, spell-level/oracle-0]
            value: query-spells-known
            query-params:
              spells-known: Oracle Spells Known (0)
    do:
      - id: cast
        cast: [oracle-known-0, oracle-cure-or-inflict-known]
        spell-levels:
          - level: 0
            tag: [spell-level/cleric-0, spell-level/oracle-0]
        caster-level: query-oracle-caster-level
        query-params:
          class: spellcasting/oracle
          ability-for: spellcasting-ability-for/oracle
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2-from-4
            minimum: 0
  - id: oracle-spells-1
    name: "Oracle Spells (1st)"
    tags: [action]
    decks:
      - id: oracle-known-1
        name: "Known (1st)"
        capacity:
          - tag: [spell-level/cleric-1, spell-level/oracle-1]
            value: query-spells-known
            query-params:
              spells-known: Oracle Spells Known (1st)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/oracle
          ability-for: spellcasting-ability-for/oracle
          spells-per-day: Oracle Spells per Day (1st)
          highest-spell-level: Oracle Highest Spell Level
          spell-level: 1
    do:
      - id: cast
        cast: [oracle-known-0, oracle-known-1, oracle-cure-or-inflict-known]
        spell-levels:
          - level: 0
            tag: [spell-level/cleric-0, spell-level/oracle-0]
          - level: 1
            tag: [spell-level/cleric-1, spell-level/oracle-1]
        caster-level: query-oracle-caster-level
        query-params:
          class: spellcasting/oracle
          ability-for: spellcasting-ability-for/oracle
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2-from-4
            minimum: 0
    recoil:
      - spend: spent
  - id: oracle-spells-2
    name: "Oracle Spells (2nd)"
    tags: [action]
    decks:
      - id: oracle-known-2
        name: "Known (2nd)"
        capacity:
          - tag: [spell-level/cleric-2, spell-level/oracle-2]
            value: query-spells-known
            query-params:
              spells-known: Oracle Spells Known (2nd)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/oracle
          ability-for: spellcasting-ability-for/oracle
          spells-per-day: Oracle Spells per Day (2nd)
          highest-spell-level: Oracle Highest Spell Level
          spell-level: 2
    do:
      - id: cast
        cast: [oracle-known-0, oracle-known-1, oracle-known-2, oracle-cure-or-inflict-known]
        spell-levels:
          - level: 0
            tag: [spell-level/cleric-0, spell-level/oracle-0]
          - level: 1
            tag: [spell-level/cleric-1, spell-level/oracle-1]
          - level: 2
            tag: [spell-level/cleric-2, spell-level/oracle-2]
        caster-level: query-oracle-caster-level
        query-params:
          class: spellcasting/oracle
          ability-for: spellcasting-ability-for/oracle
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2-from-4
            minimum: 0
    recoil:
      - spend: spent
  - id: oracle-spells-3
    name: "Oracle Spells (3rd)"
    tags: [action]
    decks:
      - id: oracle-known-3
        name: "Known (3rd)"
        capacity:
          - tag: [spell-level/cleric-3, spell-level/oracle-3]
            value: query-spells-known
            query-params:
              spells-known: Oracle Spells Known (3rd)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/oracle
          ability-for: spellcasting-ability-for/oracle
          spells-per-day: Oracle Spells per Day (3rd)
          highest-spell-level: Oracle Highest Spell Level
          spell-level: 3
    do:
      - id: cast
        cast: [oracle-known-0, oracle-known-1, oracle-known-2, oracle-known-3, oracle-cure-or-inflict-known]
        spell-levels:
          - level: 0
            tag: [spell-level/cleric-0, spell-level/oracle-0]
          - level: 1
            tag: [spell-level/cleric-1, spell-level/oracle-1]
          - level: 2
            tag: [spell-level/cleric-2, spell-level/oracle-2]
          - level: 3
            tag: [spell-level/cleric-3, spell-level/oracle-3]
        caster-level: query-oracle-caster-level
        query-params:
          class: spellcasting/oracle
          ability-for: spellcasting-ability-for/oracle
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2-from-4
            minimum: 0
    recoil:
      - spend: spent
  - id: oracle-spells-4
    name: "Oracle Spells (4th)"
    tags: [action]
    decks:
      - id: oracle-known-4
        name: "Known (4th)"
        capacity:
          - tag: [spell-level/cleric-4, spell-level/oracle-4]
            value: query-spells-known
            query-params:
              spells-known: Oracle Spells Known (4th)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/oracle
          ability-for: spellcasting-ability-for/oracle
          spells-per-day: Oracle Spells per Day (4th)
          highest-spell-level: Oracle Highest Spell Level
          spell-level: 4
    do:
      - id: cast
        cast: [oracle-known-0, oracle-known-1, oracle-known-2, oracle-known-3, oracle-known-4, oracle-cure-or-inflict-known]
        spell-levels:
          - level: 0
            tag: [spell-level/cleric-0, spell-level/oracle-0]
          - level: 1
            tag: [spell-level/cleric-1, spell-level/oracle-1]
          - level: 2
            tag: [spell-level/cleric-2, spell-level/oracle-2]
          - level: 3
            tag: [spell-level/cleric-3, spell-level/oracle-3]
          - level: 4
            tag: [spell-level/cleric-4, spell-level/oracle-4]
        caster-level: query-oracle-caster-level
        query-params:
          class: spellcasting/oracle
          ability-for: spellcasting-ability-for/oracle
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2-from-4
            minimum: 0
    recoil:
      - spend: spent
  - id: oracle-spells-5
    name: "Oracle Spells (5th)"
    tags: [action]
    decks:
      - id: oracle-known-5
        name: "Known (5th)"
        capacity:
          - tag: [spell-level/cleric-5, spell-level/oracle-5]
            value: query-spells-known
            query-params:
              spells-known: Oracle Spells Known (5th)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/oracle
          ability-for: spellcasting-ability-for/oracle
          spells-per-day: Oracle Spells per Day (5th)
          highest-spell-level: Oracle Highest Spell Level
          spell-level: 5
    do:
      - id: cast
        cast: [oracle-known-0, oracle-known-1, oracle-known-2, oracle-known-3, oracle-known-4, oracle-known-5, oracle-cure-or-inflict-known]
        spell-levels:
          - level: 0
            tag: [spell-level/cleric-0, spell-level/oracle-0]
          - level: 1
            tag: [spell-level/cleric-1, spell-level/oracle-1]
          - level: 2
            tag: [spell-level/cleric-2, spell-level/oracle-2]
          - level: 3
            tag: [spell-level/cleric-3, spell-level/oracle-3]
          - level: 4
            tag: [spell-level/cleric-4, spell-level/oracle-4]
          - level: 5
            tag: [spell-level/cleric-5, spell-level/oracle-5]
        caster-level: query-oracle-caster-level
        query-params:
          class: spellcasting/oracle
          ability-for: spellcasting-ability-for/oracle
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2-from-4
            minimum: 0
    recoil:
      - spend: spent
  - id: oracle-spells-6
    name: "Oracle Spells (6th)"
    tags: [action]
    decks:
      - id: oracle-known-6
        name: "Known (6th)"
        capacity:
          - tag: [spell-level/cleric-6, spell-level/oracle-6]
            value: query-spells-known
            query-params:
              spells-known: Oracle Spells Known (6th)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/oracle
          ability-for: spellcasting-ability-for/oracle
          spells-per-day: Oracle Spells per Day (6th)
          highest-spell-level: Oracle Highest Spell Level
          spell-level: 6
    do:
      - id: cast
        cast: [oracle-known-0, oracle-known-1, oracle-known-2, oracle-known-3, oracle-known-4, oracle-known-5, oracle-known-6, oracle-cure-or-inflict-known]
        spell-levels:
          - level: 0
            tag: [spell-level/cleric-0, spell-level/oracle-0]
          - level: 1
            tag: [spell-level/cleric-1, spell-level/oracle-1]
          - level: 2
            tag: [spell-level/cleric-2, spell-level/oracle-2]
          - level: 3
            tag: [spell-level/cleric-3, spell-level/oracle-3]
          - level: 4
            tag: [spell-level/cleric-4, spell-level/oracle-4]
          - level: 5
            tag: [spell-level/cleric-5, spell-level/oracle-5]
          - level: 6
            tag: [spell-level/cleric-6, spell-level/oracle-6]
        caster-level: query-oracle-caster-level
        query-params:
          class: spellcasting/oracle
          ability-for: spellcasting-ability-for/oracle
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2-from-4
            minimum: 0
    recoil:
      - spend: spent
  - id: oracle-spells-7
    name: "Oracle Spells (7th)"
    tags: [action]
    decks:
      - id: oracle-known-7
        name: "Known (7th)"
        capacity:
          - tag: [spell-level/cleric-7, spell-level/oracle-7]
            value: query-spells-known
            query-params:
              spells-known: Oracle Spells Known (7th)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/oracle
          ability-for: spellcasting-ability-for/oracle
          spells-per-day: Oracle Spells per Day (7th)
          highest-spell-level: Oracle Highest Spell Level
          spell-level: 7
    do:
      - id: cast
        cast: [oracle-known-0, oracle-known-1, oracle-known-2, oracle-known-3, oracle-known-4, oracle-known-5, oracle-known-6, oracle-known-7, oracle-cure-or-inflict-known]
        spell-levels:
          - level: 0
            tag: [spell-level/cleric-0, spell-level/oracle-0]
          - level: 1
            tag: [spell-level/cleric-1, spell-level/oracle-1]
          - level: 2
            tag: [spell-level/cleric-2, spell-level/oracle-2]
          - level: 3
            tag: [spell-level/cleric-3, spell-level/oracle-3]
          - level: 4
            tag: [spell-level/cleric-4, spell-level/oracle-4]
          - level: 5
            tag: [spell-level/cleric-5, spell-level/oracle-5]
          - level: 6
            tag: [spell-level/cleric-6, spell-level/oracle-6]
          - level: 7
            tag: [spell-level/cleric-7, spell-level/oracle-7]
        caster-level: query-oracle-caster-level
        query-params:
          class: spellcasting/oracle
          ability-for: spellcasting-ability-for/oracle
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2-from-4
            minimum: 0
    recoil:
      - spend: spent
  - id: oracle-spells-8
    name: "Oracle Spells (8th)"
    tags: [action]
    decks:
      - id: oracle-known-8
        name: "Known (8th)"
        capacity:
          - tag: [spell-level/cleric-8, spell-level/oracle-8]
            value: query-spells-known
            query-params:
              spells-known: Oracle Spells Known (8th)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/oracle
          ability-for: spellcasting-ability-for/oracle
          spells-per-day: Oracle Spells per Day (8th)
          highest-spell-level: Oracle Highest Spell Level
          spell-level: 8
    do:
      - id: cast
        cast: [oracle-known-0, oracle-known-1, oracle-known-2, oracle-known-3, oracle-known-4, oracle-known-5, oracle-known-6, oracle-known-7, oracle-known-8, oracle-cure-or-inflict-known]
        spell-levels:
          - level: 0
            tag: [spell-level/cleric-0, spell-level/oracle-0]
          - level: 1
            tag: [spell-level/cleric-1, spell-level/oracle-1]
          - level: 2
            tag: [spell-level/cleric-2, spell-level/oracle-2]
          - level: 3
            tag: [spell-level/cleric-3, spell-level/oracle-3]
          - level: 4
            tag: [spell-level/cleric-4, spell-level/oracle-4]
          - level: 5
            tag: [spell-level/cleric-5, spell-level/oracle-5]
          - level: 6
            tag: [spell-level/cleric-6, spell-level/oracle-6]
          - level: 7
            tag: [spell-level/cleric-7, spell-level/oracle-7]
          - level: 8
            tag: [spell-level/cleric-8, spell-level/oracle-8]
        caster-level: query-oracle-caster-level
        query-params:
          class: spellcasting/oracle
          ability-for: spellcasting-ability-for/oracle
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2-from-4
            minimum: 0
    recoil:
      - spend: spent
  - id: oracle-spells-9
    name: "Oracle Spells (9th)"
    tags: [action]
    decks:
      - id: oracle-known-9
        name: "Known (9th)"
        capacity:
          - tag: [spell-level/cleric-9, spell-level/oracle-9]
            value: query-spells-known
            query-params:
              spells-known: Oracle Spells Known (9th)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/oracle
          ability-for: spellcasting-ability-for/oracle
          spells-per-day: Oracle Spells per Day (9th)
          highest-spell-level: Oracle Highest Spell Level
          spell-level: 9
    do:
      - id: cast
        cast: [oracle-known-0, oracle-known-1, oracle-known-2, oracle-known-3, oracle-known-4, oracle-known-5, oracle-known-6, oracle-known-7, oracle-known-8, oracle-known-9, oracle-cure-or-inflict-known]
        spell-levels:
          - level: 0
            tag: [spell-level/cleric-0, spell-level/oracle-0]
          - level: 1
            tag: [spell-level/cleric-1, spell-level/oracle-1]
          - level: 2
            tag: [spell-level/cleric-2, spell-level/oracle-2]
          - level: 3
            tag: [spell-level/cleric-3, spell-level/oracle-3]
          - level: 4
            tag: [spell-level/cleric-4, spell-level/oracle-4]
          - level: 5
            tag: [spell-level/cleric-5, spell-level/oracle-5]
          - level: 6
            tag: [spell-level/cleric-6, spell-level/oracle-6]
          - level: 7
            tag: [spell-level/cleric-7, spell-level/oracle-7]
          - level: 8
            tag: [spell-level/cleric-8, spell-level/oracle-8]
          - level: 9
            tag: [spell-level/cleric-9, spell-level/oracle-9]
        caster-level: query-oracle-caster-level
        query-params:
          class: spellcasting/oracle
          ability-for: spellcasting-ability-for/oracle
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2-from-4
            minimum: 0
    recoil:
      - spend: spent
---

# Oracle

_Class_

![[rangoric-art/pictures/class-default.png|300]]

- **Hit Die** d8
- **[[rangoric-srd/rules/Base Attack Bonus|Attack Bonus]]** 3/4
- **[[rangoric-srd/rules/Saving Throws|Good Saves]]** Will
- **Skill Points** 4 + Int
- **Alignment** Any

Although the gods work through many agents, perhaps none is more mysterious than the oracle. These divine vessels are granted power without their choice, selected by providence to wield powers that even they do not fully understand. Unlike a cleric, who draws her magic through devotion to a deity, oracles garner strength and power from many sources, namely those patron deities who support their ideals. Instead of worshiping a single source, oracles tend to venerate all of the gods that share their beliefs. While some see the powers of the oracle as a gift, others view them as a curse, changing the life of the chosen in unforeseen ways.

**Role**: Oracles do not usually associate with any one church or temple, instead preferring to strike out on their own, or with a small group of like-minded individuals. Oracles typically use their spells and revelations to further their understanding of their mystery, be it through fighting mighty battles or tending to the poor and sick.

## Class Skills

The oracle’s class skills (and the key ability for each skill) are [[rangoric-srd/skills/Arcana|Arcana]] (Int), [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] (Wis), [[rangoric-srd/skills/Medicine|Medicine]] (Int), [[rangoric-srd/skills/Mysticism|Mysticism]] (Int), [[rangoric-srd/skills/Persuasion|Persuasion]] (Cha), [[rangoric-srd/skills/Sense Motive|Sense Motive]] (Wis), [[rangoric-srd/skills/Society|Society]] (Int), and [[rangoric-srd/skills/Theology|Theology]] (Int). In addition, oracles receive additional class skills depending upon their [[rangoric-srd/class-options/mysteries/Mysteries|oracle mystery]].

**Table: The Oracle** ^table-the-oracle

| Level | Special                                      | Spells per Day: 1st | Spells per Day: 2nd | Spells per Day: 3rd | Spells per Day: 4th | Spells per Day: 5th | Spells per Day: 6th | Spells per Day: 7th | Spells per Day: 8th | Spells per Day: 9th |
| ----- | -------------------------------------------- | ------------------- | ------------------- | ------------------- | ------------------- | ------------------- | ------------------- | ------------------- | ------------------- | ------------------- |
| 1st   | Mystery, oracle's curse, orisons, revelation | 3                   | —                   | —                   | —                   | —                   | —                   | —                   | —                   | —                   |
| 2nd   | Mystery spell                                | 4                   | —                   | —                   | —                   | —                   | —                   | —                   | —                   | —                   |
| 3rd   | Revelation                                   | 5                   | —                   | —                   | —                   | —                   | —                   | —                   | —                   | —                   |
| 4th   | Mystery spell                                | 6                   | 3                   | —                   | —                   | —                   | —                   | —                   | —                   | —                   |
| 5th   | —                                            | 6                   | 4                   | —                   | —                   | —                   | —                   | —                   | —                   | —                   |
| 6th   | Mystery spell                                | 6                   | 5                   | 3                   | —                   | —                   | —                   | —                   | —                   | —                   |
| 7th   | Revelation                                   | 6                   | 6                   | 4                   | —                   | —                   | —                   | —                   | —                   | —                   |
| 8th   | Mystery spell                                | 6                   | 6                   | 5                   | 3                   | —                   | —                   | —                   | —                   | —                   |
| 9th   | —                                            | 6                   | 6                   | 6                   | 4                   | —                   | —                   | —                   | —                   | —                   |
| 10th  | Mystery spell                                | 6                   | 6                   | 6                   | 5                   | 3                   | —                   | —                   | —                   | —                   |
| 11th  | Revelation                                   | 6                   | 6                   | 6                   | 6                   | 4                   | —                   | —                   | —                   | —                   |
| 12th  | Mystery spell                                | 6                   | 6                   | 6                   | 6                   | 5                   | 3                   | —                   | —                   | —                   |
| 13th  | —                                            | 6                   | 6                   | 6                   | 6                   | 6                   | 4                   | —                   | —                   | —                   |
| 14th  | Mystery spell                                | 6                   | 6                   | 6                   | 6                   | 6                   | 5                   | 3                   | —                   | —                   |
| 15th  | Revelation                                   | 6                   | 6                   | 6                   | 6                   | 6                   | 6                   | 4                   | —                   | —                   |
| 16th  | Mystery spell                                | 6                   | 6                   | 6                   | 6                   | 6                   | 6                   | 5                   | 3                   | —                   |
| 17th  | —                                            | 6                   | 6                   | 6                   | 6                   | 6                   | 6                   | 6                   | 4                   | —                   |
| 18th  | Mystery spell                                | 6                   | 6                   | 6                   | 6                   | 6                   | 6                   | 6                   | 5                   | 3                   |
| 19th  | Revelation                                   | 6                   | 6                   | 6                   | 6                   | 6                   | 6                   | 6                   | 6                   | 4                   |
| 20th  | Final revelation                             | 6                   | 6                   | 6                   | 6                   | 6                   | 6                   | 6                   | 6                   | 6                   |

**Table: Oracle Spells Known** ^table-oracle-spells-known

| Level | Spells Known: 0 | Spells Known: 1st | Spells Known: 2nd | Spells Known: 3rd | Spells Known: 4th | Spells Known: 5th | Spells Known: 6th | Spells Known: 7th | Spells Known: 8th | Spells Known: 9th |
| ----- | --------------- | ----------------- | ----------------- | ----------------- | ----------------- | ----------------- | ----------------- | ----------------- | ----------------- | ----------------- |
| 1st   | 4               | 2                 | —                 | —                 | —                 | —                 | —                 | —                 | —                 | —                 |
| 2nd   | 5               | 2                 | —                 | —                 | —                 | —                 | —                 | —                 | —                 | —                 |
| 3rd   | 5               | 3                 | —                 | —                 | —                 | —                 | —                 | —                 | —                 | —                 |
| 4th   | 6               | 3                 | 1                 | —                 | —                 | —                 | —                 | —                 | —                 | —                 |
| 5th   | 6               | 4                 | 2                 | —                 | —                 | —                 | —                 | —                 | —                 | —                 |
| 6th   | 7               | 4                 | 2                 | 1                 | —                 | —                 | —                 | —                 | —                 | —                 |
| 7th   | 7               | 5                 | 3                 | 2                 | —                 | —                 | —                 | —                 | —                 | —                 |
| 8th   | 8               | 5                 | 3                 | 2                 | 1                 | —                 | —                 | —                 | —                 | —                 |
| 9th   | 8               | 5                 | 4                 | 3                 | 2                 | —                 | —                 | —                 | —                 | —                 |
| 10th  | 9               | 5                 | 4                 | 3                 | 2                 | 1                 | —                 | —                 | —                 | —                 |
| 11th  | 9               | 5                 | 5                 | 4                 | 3                 | 2                 | —                 | —                 | —                 | —                 |
| 12th  | 9               | 5                 | 5                 | 4                 | 3                 | 2                 | 1                 | —                 | —                 | —                 |
| 13th  | 9               | 5                 | 5                 | 4                 | 4                 | 3                 | 2                 | —                 | —                 | —                 |
| 14th  | 9               | 5                 | 5                 | 4                 | 4                 | 3                 | 2                 | 1                 | —                 | —                 |
| 15th  | 9               | 5                 | 5                 | 4                 | 4                 | 4                 | 3                 | 2                 | —                 | —                 |
| 16th  | 9               | 5                 | 5                 | 4                 | 4                 | 4                 | 3                 | 2                 | 1                 | —                 |
| 17th  | 9               | 5                 | 5                 | 4                 | 4                 | 4                 | 3                 | 3                 | 2                 | —                 |
| 18th  | 9               | 5                 | 5                 | 4                 | 4                 | 4                 | 3                 | 3                 | 2                 | 1                 |
| 19th  | 9               | 5                 | 5                 | 4                 | 4                 | 4                 | 3                 | 3                 | 3                 | 2                 |
| 20th  | 9               | 5                 | 5                 | 4                 | 4                 | 4                 | 3                 | 3                 | 3                 | 3                 |

## Class Features

All of the following are class features of the oracle.

**Weapon and Armor Proficiency**: Oracles are proficient with all simple weapons, light armor, medium armor, and shields (except tower shields). Some oracle revelations grant additional proficiencies.

**Spells**: An oracle casts divine spells drawn from the [[rangoric-srd/spells/Cleric Spell List|cleric spell list]]. She can cast any spell she knows without preparing it ahead of time. To learn or cast a spell, an oracle must have a Charisma score equal to at least 10 + the spell level. The attack bonus of an oracle’s spell is the spell's level + the oracle’s Charisma modifier. She can also learn the oracle’s own spells, which are on no cleric list and carry an “Ora” level: _[[rangoric-srd/spells/Oracle’s Burden|oracle’s burden]]_ (2nd), _[[rangoric-srd/spells/Borrow Fortune|borrow fortune]]_ (3rd), _[[rangoric-srd/spells/Oracle’s Vessel|oracle’s vessel]]_ (4th), and _[[rangoric-srd/spells/Divine Vessel|divine vessel]]_ (8th). ^oracle-spells

Like other spellcasters, an oracle can cast only a certain number of spells per day of each spell level. Her base daily spell allotment is given on [[rangoric-srd/classes/Oracle#^table-the-oracle|Table: The Oracle]]. In addition, she receives bonus spells per day if she has a high Charisma score.

Unlike other divine spellcasters, an oracle’s selection of spells is extremely limited. An oracle begins play knowing four 0-level spells and two 1st-level spells of her choice. At each new oracle level, she gains one or more new spells, as indicated on [[rangoric-srd/classes/Oracle#^table-oracle-spells-known|Table: Oracle Spells Known]]. Unlike spells per day, the number of spells an oracle knows is not affected by her Charisma score; the numbers on that table are fixed.

In addition to the spells gained by oracles as they gain levels, each oracle also adds all of either the cure spells or the inflict spells to her list of spells known (cure spells include all spells with “cure” in the name, inflict spells include all spells with “inflict” in the name). These spells are added as soon as the oracle is capable of casting them. This choice is made when the oracle gains her first level and cannot be changed.

Upon reaching 4th level, and at every even-numbered oracle level after that (6th, 8th, and so on), an oracle can choose to learn a new spell in place of one she already knows. In effect, the oracle loses the old spell in exchange for the new one. The new spell's level must be the same as that of the spell being exchanged. An oracle may swap only a single spell at any given level, and must choose whether or not to swap the spell at the same time that she gains new spells known for the level. She cannot swap any cure or inflict spells, nor can she swap any spells gained from her mystery.

Unlike a cleric, an oracle need not prepare her spells in advance. She can cast any spell she knows at any time, assuming she has not yet used up her spells per day for that spell level. Oracles do not need to provide a [[rangoric-srd/spells/Magic Overview#^divine-focus|divine focus]] to cast spells.

**Mystery**: Each oracle draws upon a divine mystery to grant her spells and powers. This mystery also grants additional class skills and other special abilities. This mystery can represent a devotion to one ideal, prayers to deities that support the concept, or a natural calling to champion a cause. For example, an oracle with the waves mystery might have been born at sea and found a natural calling to worship the gods of the oceans, rivers, and lakes, be they benign or malevolent. Regardless of its source, the mystery manifests in a number of ways as the oracle gains levels. An oracle must pick one mystery upon taking her first level of oracle. Once made, this choice cannot be changed. The mysteries are in [[rangoric-srd/class-options/mysteries/Mysteries|Mysteries]], each with its own note. ^oracle-mystery

At 2nd level, and every two levels thereafter, an oracle learns an additional spell derived from her mystery. These spells are in addition to the number of spells given on [[rangoric-srd/classes/Oracle#^table-oracle-spells-known|Table: Oracle Spells Known]]. They cannot be exchanged for different spells at higher levels.

**Oracle’s Curse (Ex)**: Each oracle is cursed, but this curse comes with a benefit as well as a hindrance. This choice is made at 1st level, and once made, it cannot be changed. The oracle’s curse cannot be removed or dispelled without the aid of a deity. An oracle’s curse is based on her oracle level plus one for every two levels or Hit Dice other than oracle. Each oracle must choose one of the following curses. The curses are in [[rangoric-srd/class-options/curses/Oracle Curses|Oracle Curses]]. ^oracle-curse

![[rangoric-srd/class-options/curses/Clouded Vision Curse]]

![[rangoric-srd/class-options/curses/Deaf Curse]]

![[rangoric-srd/class-options/curses/Haunted Curse]]

![[rangoric-srd/class-options/curses/Lame Curse]]

![[rangoric-srd/class-options/curses/Tongues Curse]]

![[rangoric-srd/class-options/curses/Wasting Curse]]

Other curses, some open only to oracles of certain ancestries, are in [[rangoric-srd/class-options/curses/Oracle Curses|Oracle Curses]].

**Orisons**: Oracles learn a number of orisons, or 0-level spells, as noted on [[rangoric-srd/classes/Oracle#^table-oracle-spells-known|Table: Oracle Spells Known]]. These spells are cast like any other spell, but they do not consume any slots and may be used again. ^oracle-orisons

**Revelation**: At 1st level, 3rd level, and every four levels thereafter (7th, 11th, and so on), an oracle uncovers a new secret about her mystery that grants her powers and abilities. The oracle must select a revelation from the list of revelations available to her [[rangoric-srd/class-options/mysteries/Mysteries|mystery]] (each revelation has its own note in [[rangoric-srd/class-options/revelations/Revelations|Revelations]]). If a revelation is chosen at a later level, the oracle gains all of the abilities and bonuses granted by that revelation based on her current level. Unless otherwise noted, activating the power of a revelation is a standard action. Unless otherwise noted, the attack bonus of a revelation against a defense is 1/2 the oracle’s level + the oracle’s Charisma modifier. Effects that duplicate spells use the oracle’s class level as her caster level. ^oracle-revelation

**Final Revelation**: At 20th level, an oracle learns the final revelation about her mystery, granting her amazing powers and abilities. The nature of these bonuses depends upon the oracle's mystery. ^oracle-final-revelation

**Archetypes**: An oracle can take one or more [[rangoric-srd/class-options/archetypes/Archetypes|archetypes]], which replace some of the class features above with others. The oracle’s archetypes, with what each replaces: ^oracle-archetypes

![[rangoric-srd/class-options/archetypes/Archetypes Index.base#Oracle]]

**Class Bonuses**: Members of some ancestries gain a [[rangoric-srd/ancestries/PC Ancestries#^class-bonuses|class bonus]] for each level they have in this class. The oracle’s class bonuses, by ancestry: ^oracle-class-bonuses

![[rangoric-srd/ancestries/class-bonuses/Class Bonuses.base#Oracle]]
