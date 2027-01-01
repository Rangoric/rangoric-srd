---
srd-type: "class"
section: "Classes"
alignment: "Any"
hit-die: "d6"
bab: weak
fort: poor
ref: poor
will: good
skill-points: "2 + Int modifier"
status: draft
pi-review: 2026-11-02
kind: "Class"
image: "[[rangoric-art/pictures/class-sorcerer.png]]"
cssclasses: [srd-card, srd-class]
decks:
  - id: sorcerer-spellcasting-level
    name: "Spellcasting"
    capacity:
      - tag: spellcasting/sorcerer
        value: 1
  - id: sorcerer-features
    name: "Class Features"
    cards: [hit-die-d6, bab-weak, fortitude-poor, reflex-poor, will-good, skill-points-2, sorcerer-level-point]
  - id: sorcerer-bloodline
    name: "Bloodline"
    capacity:
      - tag: option-type/bloodline
        value: 1
  - id: sorcerer-bloodline-power-3
    name: "Bloodline Power"
    capacity:
      - tag: sorcerer-bloodline-power/3
        value: 1
  - id: sorcerer-bloodline-power-9
    name: "Bloodline Power"
    capacity:
      - tag: sorcerer-bloodline-power/9
        value: 1
  - id: sorcerer-bloodline-power-15
    name: "Bloodline Power"
    capacity:
      - tag: sorcerer-bloodline-power/15
        value: 1
  - id: sorcerer-bloodline-power-20
    name: "Bloodline Power"
    capacity:
      - tag: sorcerer-bloodline-power/20
        value: 1
  - id: sorcerer-spell-levels
    name: "Spell Levels"
    cards: [sorcerer-spells-0, sorcerer-spells-1, sorcerer-spells-2, sorcerer-spells-3, sorcerer-spells-4, sorcerer-spells-5, sorcerer-spells-6, sorcerer-spells-7, sorcerer-spells-8, sorcerer-spells-9]
cards:
  - id: sorcerer-spellcasting
    name: "Sorcerer Spellcasting"
    tags: [spellcasting, spellcasting/sorcerer, spellcasting-ability/charisma, spell-type/arcane, unique, abstract]
    effects:
      - on: Sorcerer Caster Level
        type: levels
        magnitude: 1
      - override: query-sorcerer-caster-level
      - override: query-sorcerer-caster-level-for
      - override: query-sorcerer-casts-spell-level
      - override: query-sorcerer-on-spell-list
      - override: query-sorcerer-cast-is-purely-mental
  - id: query-sorcerer-caster-level
    name: "Sorcerer Caster Level"
    tags: [query]
    overrides: query-caster-level
    steps:
      - add-value: [Sorcerer Caster Level, Caster Level]
        best-of: [alchemical, competence, enhancement, inherent, insight, luck, morale, profane, sacred, trait]
        sum-of: [levels, ancestry, circumstance, untyped, penalty]
      - add-query: query-negative-level-penalty
      - at-least: 0
  - id: query-sorcerer-caster-level-for
    name: "Sorcerer Caster Level For"
    tags: [query]
    overrides: query-caster-level-for
    params: [casting]
    steps:
      - add-query: query-sorcerer-spells-count-as
        query-params:
          casting: $casting
      - multiply-query: query-sorcerer-caster-level
  - id: query-sorcerer-casts-spell-level
    name: "Sorcerer Casts Spell Level"
    tags: [query]
    overrides: query-casts-spell-level
    params: [casting, spell-level]
    steps:
      - add-query: query-sorcerer-spells-count-as
        query-params:
          casting: $casting
      - multiply-query: query-spell-level-reached
        query-params:
          highest-spell-level: Sorcerer Highest Spell Level
          lowest-spell-level: 0
          spell-level: $spell-level
      - multiply-query: query-spell-level-score-met
        query-params:
          class: spellcasting/sorcerer
          ability-for: spellcasting-ability-for/sorcerer
          spell-level: $spell-level
  - id: query-sorcerer-on-spell-list
    name: "Sorcerer On Spell List"
    tags: [query]
    overrides: query-on-spell-list
    params: [casting]
    steps:
      - count-subject-tags: spell-level/sorcerer-wizard-0
      - count-subject-tags: spell-level/sorcerer-wizard-1
      - count-subject-tags: spell-level/sorcerer-wizard-2
      - count-subject-tags: spell-level/sorcerer-wizard-3
      - count-subject-tags: spell-level/sorcerer-wizard-4
      - count-subject-tags: spell-level/sorcerer-wizard-5
      - count-subject-tags: spell-level/sorcerer-wizard-6
      - count-subject-tags: spell-level/sorcerer-wizard-7
      - count-subject-tags: spell-level/sorcerer-wizard-8
      - count-subject-tags: spell-level/sorcerer-wizard-9
      - at-most: 1
      - multiply-query: query-sorcerer-spells-count-as
        query-params:
          casting: $casting
  - id: query-sorcerer-spells-count-as # 1 when his sorcerer spells are among `casting`: what his rows say, with the type a bloodline arcana gives them and without the one it takes away; 0 with no row
    name: "Sorcerer Spells Count As"
    tags: [query]
    params: [casting]
    steps:
      - count-cards-by-tags: [spellcasting/sorcerer, $casting]
      - count-cards-by-tags: [sorcerer-spell-type/gained, $casting]
      - multiply-query: query-spellcasting-level
        query-params:
          class: spellcasting/sorcerer
      - at-most: 1
      - subtract-query: query-sorcerer-spell-type-lost
        query-params:
          casting: $casting
      - at-least: 0
  - id: query-sorcerer-spell-type-lost # 1 when a card takes the type `casting` away from his sorcerer spells
    name: "Sorcerer Spell Type Lost"
    tags: [query]
    params: [casting]
    steps:
      - count-cards-by-tags: [sorcerer-spell-type/lost, $casting]
      - at-most: 1
  - id: query-sorcerer-cast-is-purely-mental # a cast as a sorcerer, while his sorcerer spells count as psychic; any other class's cast has no card with both tags
    name: "Sorcerer Cast Is Purely Mental"
    tags: [query]
    overrides: query-cast-is-purely-mental
    params: [class]
    steps:
      - count-cards-by-tags: [$class, spellcasting/sorcerer]
      - at-most: 1
      - multiply-query: query-sorcerer-spells-count-as
        query-params:
          casting: spell-type/psychic
  - id: sorcerer-spellcasting-1
    base: sorcerer-spellcasting
    name: "Sorcerer Spellcasting 1"
    decks: [sorcerer-spell-levels]
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/sorcerer
        minimum: 1
    effects:
      - on: Sorcerer Highest Spell Level
        type: base
        magnitude: 1
      - on: Sorcerer Spells per Day (1st)
        type: base
        magnitude: 3
      - on: Sorcerer Spells Known (0)
        type: base
        magnitude: 4
      - on: Sorcerer Spells Known (1st)
        type: base
        magnitude: 2
  - id: sorcerer-spellcasting-2
    base: sorcerer-spellcasting
    name: "Sorcerer Spellcasting 2"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/sorcerer
        minimum: 1
    effects:
      - on: Sorcerer Spells per Day (1st)
        type: base
        magnitude: 4
      - on: Sorcerer Spells Known (0)
        type: base
        magnitude: 5
  - id: sorcerer-spellcasting-3
    base: sorcerer-spellcasting
    name: "Sorcerer Spellcasting 3"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/sorcerer
        minimum: 2
    effects:
      - on: Sorcerer Spells per Day (1st)
        type: base
        magnitude: 5
      - on: Sorcerer Spells Known (1st)
        type: base
        magnitude: 3
  - id: sorcerer-spellcasting-4
    base: sorcerer-spellcasting
    name: "Sorcerer Spellcasting 4"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/sorcerer
        minimum: 3
    effects:
      - on: Sorcerer Highest Spell Level
        type: base
        magnitude: 2
      - on: Sorcerer Spells per Day (1st)
        type: base
        magnitude: 6
      - on: Sorcerer Spells per Day (2nd)
        type: base
        magnitude: 3
      - on: Sorcerer Spells Known (0)
        type: base
        magnitude: 6
      - on: Sorcerer Spells Known (2nd)
        type: base
        magnitude: 1
  - id: sorcerer-spellcasting-5
    base: sorcerer-spellcasting
    name: "Sorcerer Spellcasting 5"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/sorcerer
        minimum: 4
    effects:
      - on: Sorcerer Spells per Day (2nd)
        type: base
        magnitude: 4
      - on: Sorcerer Spells Known (1st)
        type: base
        magnitude: 4
      - on: Sorcerer Spells Known (2nd)
        type: base
        magnitude: 2
  - id: sorcerer-spellcasting-6
    base: sorcerer-spellcasting
    name: "Sorcerer Spellcasting 6"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/sorcerer
        minimum: 5
    effects:
      - on: Sorcerer Highest Spell Level
        type: base
        magnitude: 3
      - on: Sorcerer Spells per Day (2nd)
        type: base
        magnitude: 5
      - on: Sorcerer Spells per Day (3rd)
        type: base
        magnitude: 3
      - on: Sorcerer Spells Known (0)
        type: base
        magnitude: 7
      - on: Sorcerer Spells Known (3rd)
        type: base
        magnitude: 1
  - id: sorcerer-spellcasting-7
    base: sorcerer-spellcasting
    name: "Sorcerer Spellcasting 7"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/sorcerer
        minimum: 6
    effects:
      - on: Sorcerer Spells per Day (2nd)
        type: base
        magnitude: 6
      - on: Sorcerer Spells per Day (3rd)
        type: base
        magnitude: 4
      - on: Sorcerer Spells Known (1st)
        type: base
        magnitude: 5
      - on: Sorcerer Spells Known (2nd)
        type: base
        magnitude: 3
      - on: Sorcerer Spells Known (3rd)
        type: base
        magnitude: 2
  - id: sorcerer-spellcasting-8
    base: sorcerer-spellcasting
    name: "Sorcerer Spellcasting 8"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/sorcerer
        minimum: 7
    effects:
      - on: Sorcerer Highest Spell Level
        type: base
        magnitude: 4
      - on: Sorcerer Spells per Day (3rd)
        type: base
        magnitude: 5
      - on: Sorcerer Spells per Day (4th)
        type: base
        magnitude: 3
      - on: Sorcerer Spells Known (0)
        type: base
        magnitude: 8
      - on: Sorcerer Spells Known (4th)
        type: base
        magnitude: 1
  - id: sorcerer-spellcasting-9
    base: sorcerer-spellcasting
    name: "Sorcerer Spellcasting 9"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/sorcerer
        minimum: 8
    effects:
      - on: Sorcerer Spells per Day (3rd)
        type: base
        magnitude: 6
      - on: Sorcerer Spells per Day (4th)
        type: base
        magnitude: 4
      - on: Sorcerer Spells Known (2nd)
        type: base
        magnitude: 4
      - on: Sorcerer Spells Known (3rd)
        type: base
        magnitude: 3
      - on: Sorcerer Spells Known (4th)
        type: base
        magnitude: 2
  - id: sorcerer-spellcasting-10
    base: sorcerer-spellcasting
    name: "Sorcerer Spellcasting 10"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/sorcerer
        minimum: 9
    effects:
      - on: Sorcerer Highest Spell Level
        type: base
        magnitude: 5
      - on: Sorcerer Spells per Day (4th)
        type: base
        magnitude: 5
      - on: Sorcerer Spells per Day (5th)
        type: base
        magnitude: 3
      - on: Sorcerer Spells Known (0)
        type: base
        magnitude: 9
      - on: Sorcerer Spells Known (5th)
        type: base
        magnitude: 1
  - id: sorcerer-spellcasting-11
    base: sorcerer-spellcasting
    name: "Sorcerer Spellcasting 11"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/sorcerer
        minimum: 10
    effects:
      - on: Sorcerer Spells per Day (4th)
        type: base
        magnitude: 6
      - on: Sorcerer Spells per Day (5th)
        type: base
        magnitude: 4
      - on: Sorcerer Spells Known (2nd)
        type: base
        magnitude: 5
      - on: Sorcerer Spells Known (3rd)
        type: base
        magnitude: 4
      - on: Sorcerer Spells Known (4th)
        type: base
        magnitude: 3
      - on: Sorcerer Spells Known (5th)
        type: base
        magnitude: 2
  - id: sorcerer-spellcasting-12
    base: sorcerer-spellcasting
    name: "Sorcerer Spellcasting 12"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/sorcerer
        minimum: 11
    effects:
      - on: Sorcerer Highest Spell Level
        type: base
        magnitude: 6
      - on: Sorcerer Spells per Day (5th)
        type: base
        magnitude: 5
      - on: Sorcerer Spells per Day (6th)
        type: base
        magnitude: 3
      - on: Sorcerer Spells Known (6th)
        type: base
        magnitude: 1
  - id: sorcerer-spellcasting-13
    base: sorcerer-spellcasting
    name: "Sorcerer Spellcasting 13"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/sorcerer
        minimum: 12
    effects:
      - on: Sorcerer Spells per Day (5th)
        type: base
        magnitude: 6
      - on: Sorcerer Spells per Day (6th)
        type: base
        magnitude: 4
      - on: Sorcerer Spells Known (4th)
        type: base
        magnitude: 4
      - on: Sorcerer Spells Known (5th)
        type: base
        magnitude: 3
      - on: Sorcerer Spells Known (6th)
        type: base
        magnitude: 2
  - id: sorcerer-spellcasting-14
    base: sorcerer-spellcasting
    name: "Sorcerer Spellcasting 14"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/sorcerer
        minimum: 13
    effects:
      - on: Sorcerer Highest Spell Level
        type: base
        magnitude: 7
      - on: Sorcerer Spells per Day (6th)
        type: base
        magnitude: 5
      - on: Sorcerer Spells per Day (7th)
        type: base
        magnitude: 3
      - on: Sorcerer Spells Known (7th)
        type: base
        magnitude: 1
  - id: sorcerer-spellcasting-15
    base: sorcerer-spellcasting
    name: "Sorcerer Spellcasting 15"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/sorcerer
        minimum: 14
    effects:
      - on: Sorcerer Spells per Day (6th)
        type: base
        magnitude: 6
      - on: Sorcerer Spells per Day (7th)
        type: base
        magnitude: 4
      - on: Sorcerer Spells Known (5th)
        type: base
        magnitude: 4
      - on: Sorcerer Spells Known (6th)
        type: base
        magnitude: 3
      - on: Sorcerer Spells Known (7th)
        type: base
        magnitude: 2
  - id: sorcerer-spellcasting-16
    base: sorcerer-spellcasting
    name: "Sorcerer Spellcasting 16"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/sorcerer
        minimum: 15
    effects:
      - on: Sorcerer Highest Spell Level
        type: base
        magnitude: 8
      - on: Sorcerer Spells per Day (7th)
        type: base
        magnitude: 5
      - on: Sorcerer Spells per Day (8th)
        type: base
        magnitude: 3
      - on: Sorcerer Spells Known (8th)
        type: base
        magnitude: 1
  - id: sorcerer-spellcasting-17
    base: sorcerer-spellcasting
    name: "Sorcerer Spellcasting 17"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/sorcerer
        minimum: 16
    effects:
      - on: Sorcerer Spells per Day (7th)
        type: base
        magnitude: 6
      - on: Sorcerer Spells per Day (8th)
        type: base
        magnitude: 4
      - on: Sorcerer Spells Known (7th)
        type: base
        magnitude: 3
      - on: Sorcerer Spells Known (8th)
        type: base
        magnitude: 2
  - id: sorcerer-spellcasting-18
    base: sorcerer-spellcasting
    name: "Sorcerer Spellcasting 18"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/sorcerer
        minimum: 17
    effects:
      - on: Sorcerer Highest Spell Level
        type: base
        magnitude: 9
      - on: Sorcerer Spells per Day (8th)
        type: base
        magnitude: 5
      - on: Sorcerer Spells per Day (9th)
        type: base
        magnitude: 3
      - on: Sorcerer Spells Known (9th)
        type: base
        magnitude: 1
  - id: sorcerer-spellcasting-19
    base: sorcerer-spellcasting
    name: "Sorcerer Spellcasting 19"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/sorcerer
        minimum: 18
    effects:
      - on: Sorcerer Spells per Day (8th)
        type: base
        magnitude: 6
      - on: Sorcerer Spells per Day (9th)
        type: base
        magnitude: 4
      - on: Sorcerer Spells Known (8th)
        type: base
        magnitude: 3
      - on: Sorcerer Spells Known (9th)
        type: base
        magnitude: 2
  - id: sorcerer-spellcasting-20
    base: sorcerer-spellcasting
    name: "Sorcerer Spellcasting 20"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/sorcerer
        minimum: 19
    effects:
      - on: Sorcerer Spells per Day (9th)
        type: base
        magnitude: 6
      - on: Sorcerer Spells Known (9th)
        type: base
        magnitude: 3
  - id: sorcerer-level-0
    name: "Sorcerer"
    tags: [class-level, class-level/sorcerer, level-slot, abstract, unique]
    decks: [sorcerer-features, sorcerer-spellcasting-level]
  - id: sorcerer-level-1
    base: sorcerer-level-0
    name: "Sorcerer 1"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/sorcerer
        maximum: 0
        as-of: levels
    decks:
      - id: sorcerer-features
        cards: [will-good-bonus, sorcerer-cantrips]
      - id: sorcerer-eschew-materials-feat
        name: "Eschew Materials"
        granted: true
        cards: [eschew-materials]
      - id: sorcerer-class-skills
        name: "Class Skills"
        cards: [class-skill-acrobatics, class-skill-arcana, class-skill-deception, class-skill-emulation, class-skill-intimidation, class-skill-mysticism]
      - id: proficiencies
        name: "Proficiencies"
        cards: [simple-weapon-proficiency]
      - sorcerer-bloodline
  - id: sorcerer-level-2
    base: sorcerer-level-0
    name: "Sorcerer 2"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/sorcerer
        minimum: 1
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/sorcerer
        maximum: 1
        as-of: levels
  - id: sorcerer-level-3
    base: sorcerer-level-0
    name: "Sorcerer 3"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/sorcerer
        minimum: 2
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/sorcerer
        maximum: 2
        as-of: levels
    decks:
      - sorcerer-bloodline-power-3
  - id: sorcerer-level-4
    base: sorcerer-level-0
    name: "Sorcerer 4"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/sorcerer
        minimum: 3
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/sorcerer
        maximum: 3
        as-of: levels
  - id: sorcerer-level-5
    base: sorcerer-level-0
    name: "Sorcerer 5"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/sorcerer
        minimum: 4
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/sorcerer
        maximum: 4
        as-of: levels
  - id: sorcerer-level-6
    base: sorcerer-level-0
    name: "Sorcerer 6"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/sorcerer
        minimum: 5
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/sorcerer
        maximum: 5
        as-of: levels
  - id: sorcerer-level-7
    base: sorcerer-level-0
    name: "Sorcerer 7"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/sorcerer
        minimum: 6
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/sorcerer
        maximum: 6
        as-of: levels
  - id: sorcerer-level-8
    base: sorcerer-level-0
    name: "Sorcerer 8"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/sorcerer
        minimum: 7
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/sorcerer
        maximum: 7
        as-of: levels
  - id: sorcerer-level-9
    base: sorcerer-level-0
    name: "Sorcerer 9"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/sorcerer
        minimum: 8
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/sorcerer
        maximum: 8
        as-of: levels
    decks:
      - sorcerer-bloodline-power-9
  - id: sorcerer-level-10
    base: sorcerer-level-0
    name: "Sorcerer 10"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/sorcerer
        minimum: 9
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/sorcerer
        maximum: 9
        as-of: levels
  - id: sorcerer-level-11
    base: sorcerer-level-0
    name: "Sorcerer 11"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/sorcerer
        minimum: 10
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/sorcerer
        maximum: 10
        as-of: levels
  - id: sorcerer-level-12
    base: sorcerer-level-0
    name: "Sorcerer 12"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/sorcerer
        minimum: 11
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/sorcerer
        maximum: 11
        as-of: levels
  - id: sorcerer-level-13
    base: sorcerer-level-0
    name: "Sorcerer 13"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/sorcerer
        minimum: 12
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/sorcerer
        maximum: 12
        as-of: levels
  - id: sorcerer-level-14
    base: sorcerer-level-0
    name: "Sorcerer 14"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/sorcerer
        minimum: 13
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/sorcerer
        maximum: 13
        as-of: levels
  - id: sorcerer-level-15
    base: sorcerer-level-0
    name: "Sorcerer 15"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/sorcerer
        minimum: 14
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/sorcerer
        maximum: 14
        as-of: levels
    decks:
      - sorcerer-bloodline-power-15
  - id: sorcerer-level-16
    base: sorcerer-level-0
    name: "Sorcerer 16"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/sorcerer
        minimum: 15
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/sorcerer
        maximum: 15
        as-of: levels
  - id: sorcerer-level-17
    base: sorcerer-level-0
    name: "Sorcerer 17"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/sorcerer
        minimum: 16
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/sorcerer
        maximum: 16
        as-of: levels
  - id: sorcerer-level-18
    base: sorcerer-level-0
    name: "Sorcerer 18"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/sorcerer
        minimum: 17
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/sorcerer
        maximum: 17
        as-of: levels
  - id: sorcerer-level-19
    base: sorcerer-level-0
    name: "Sorcerer 19"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/sorcerer
        minimum: 18
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/sorcerer
        maximum: 18
        as-of: levels
  - id: sorcerer-level-20
    base: sorcerer-level-0
    name: "Sorcerer 20"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/sorcerer
        minimum: 19
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/sorcerer
        maximum: 19
        as-of: levels
    decks:
      - sorcerer-bloodline-power-20
  - id: sorcerer-level-point
    name: "Sorcerer Level +1"
    on: Sorcerer Level
    type: levels
    magnitude: 1
  - id: query-sorcerer-level
    name: "Sorcerer Level"
    tags: [query]
    steps:
      - add-value: Sorcerer Level
        sum-of: [levels]
  - id: query-sorcerer-bloodline-feats
    name: "Bloodline Feats"
    tags: [query]
    steps:
      - add-query: query-sorcerer-level
      - subtract: 1
      - divide: 6
      - at-least: 0
      - at-most: 3
  - id: bloodline-claws-grown # what the claws a sorcerer bloodline grows share; each writes the power whose rounds it spends
    name: "Claws (grown)"
    tags: [abstract, buff, grown-claws, unique]
    decks:
      - id: natural-weapons
        name: "Natural Weapons"
        cards: [bloodline-claw, bloodline-claw-second]
      - id: actions
        name: "Actions"
        cards: []
  - id: bloodline-claw
    base: claw
    name: "Claw"
    tags: [bloodline-claw, grown-claw-attack]
    counts-as: claw
    applies-when-query: query-claws-chosen
  - id: bloodline-claw-second
    base: claw-second
    name: "Claw (second)"
    tags: [bloodline-claw, grown-claw-attack]
    applies-when-query: query-claws-chosen
  - id: query-bloodline-claw-rounds
    name: "Bloodline Claw Rounds per Day"
    tags: [query]
    steps:
      - add: 3
      - add-query: query-charisma-modifier
      - at-least: 0
  - id: sorcerer-cantrips
    name: "Cantrips"
  - id: sorcerer-spells-0
    name: "Sorcerer Spells (0)"
    tags: [action]
    decks:
      - id: sorcerer-known-0
        name: "Known (0)"
        capacity:
          - tag: spell-level/sorcerer-wizard-0
            value: query-spells-known
            query-params:
              spells-known: Sorcerer Spells Known (0)
    do:
      - id: cast
        cast: sorcerer-known-0
        spell-levels:
          - level: 0
            tag: spell-level/sorcerer-wizard-0
        caster-level: query-sorcerer-caster-level
        query-params:
          class: spellcasting/sorcerer
          ability-for: spellcasting-ability-for/sorcerer
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2-from-4
            minimum: 0
  - id: sorcerer-spells-1
    name: "Sorcerer Spells (1st)"
    tags: [action]
    decks:
      - id: sorcerer-known-1
        name: "Known (1st)"
        capacity:
          - tag: spell-level/sorcerer-wizard-1
            value: query-spells-known
            query-params:
              spells-known: Sorcerer Spells Known (1st)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/sorcerer
          ability-for: spellcasting-ability-for/sorcerer
          spells-per-day: Sorcerer Spells per Day (1st)
          highest-spell-level: Sorcerer Highest Spell Level
          spell-level: 1
    do:
      - id: cast
        cast: [sorcerer-known-0, sorcerer-known-1]
        spell-levels:
          - level: 0
            tag: spell-level/sorcerer-wizard-0
          - level: 1
            tag: spell-level/sorcerer-wizard-1
        caster-level: query-sorcerer-caster-level
        query-params:
          class: spellcasting/sorcerer
          ability-for: spellcasting-ability-for/sorcerer
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2-from-4
            minimum: 0
    recoil:
      - spend: spent
  - id: sorcerer-spells-2
    name: "Sorcerer Spells (2nd)"
    tags: [action]
    decks:
      - id: sorcerer-known-2
        name: "Known (2nd)"
        capacity:
          - tag: spell-level/sorcerer-wizard-2
            value: query-spells-known
            query-params:
              spells-known: Sorcerer Spells Known (2nd)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/sorcerer
          ability-for: spellcasting-ability-for/sorcerer
          spells-per-day: Sorcerer Spells per Day (2nd)
          highest-spell-level: Sorcerer Highest Spell Level
          spell-level: 2
    do:
      - id: cast
        cast: [sorcerer-known-0, sorcerer-known-1, sorcerer-known-2]
        spell-levels:
          - level: 0
            tag: spell-level/sorcerer-wizard-0
          - level: 1
            tag: spell-level/sorcerer-wizard-1
          - level: 2
            tag: spell-level/sorcerer-wizard-2
        caster-level: query-sorcerer-caster-level
        query-params:
          class: spellcasting/sorcerer
          ability-for: spellcasting-ability-for/sorcerer
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2-from-4
            minimum: 0
    recoil:
      - spend: spent
  - id: sorcerer-spells-3
    name: "Sorcerer Spells (3rd)"
    tags: [action]
    decks:
      - id: sorcerer-known-3
        name: "Known (3rd)"
        capacity:
          - tag: spell-level/sorcerer-wizard-3
            value: query-spells-known
            query-params:
              spells-known: Sorcerer Spells Known (3rd)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/sorcerer
          ability-for: spellcasting-ability-for/sorcerer
          spells-per-day: Sorcerer Spells per Day (3rd)
          highest-spell-level: Sorcerer Highest Spell Level
          spell-level: 3
    do:
      - id: cast
        cast: [sorcerer-known-0, sorcerer-known-1, sorcerer-known-2, sorcerer-known-3]
        spell-levels:
          - level: 0
            tag: spell-level/sorcerer-wizard-0
          - level: 1
            tag: spell-level/sorcerer-wizard-1
          - level: 2
            tag: spell-level/sorcerer-wizard-2
          - level: 3
            tag: spell-level/sorcerer-wizard-3
        caster-level: query-sorcerer-caster-level
        query-params:
          class: spellcasting/sorcerer
          ability-for: spellcasting-ability-for/sorcerer
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2-from-4
            minimum: 0
    recoil:
      - spend: spent
  - id: sorcerer-spells-4
    name: "Sorcerer Spells (4th)"
    tags: [action]
    decks:
      - id: sorcerer-known-4
        name: "Known (4th)"
        capacity:
          - tag: spell-level/sorcerer-wizard-4
            value: query-spells-known
            query-params:
              spells-known: Sorcerer Spells Known (4th)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/sorcerer
          ability-for: spellcasting-ability-for/sorcerer
          spells-per-day: Sorcerer Spells per Day (4th)
          highest-spell-level: Sorcerer Highest Spell Level
          spell-level: 4
    do:
      - id: cast
        cast: [sorcerer-known-0, sorcerer-known-1, sorcerer-known-2, sorcerer-known-3, sorcerer-known-4]
        spell-levels:
          - level: 0
            tag: spell-level/sorcerer-wizard-0
          - level: 1
            tag: spell-level/sorcerer-wizard-1
          - level: 2
            tag: spell-level/sorcerer-wizard-2
          - level: 3
            tag: spell-level/sorcerer-wizard-3
          - level: 4
            tag: spell-level/sorcerer-wizard-4
        caster-level: query-sorcerer-caster-level
        query-params:
          class: spellcasting/sorcerer
          ability-for: spellcasting-ability-for/sorcerer
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2-from-4
            minimum: 0
    recoil:
      - spend: spent
  - id: sorcerer-spells-5
    name: "Sorcerer Spells (5th)"
    tags: [action]
    decks:
      - id: sorcerer-known-5
        name: "Known (5th)"
        capacity:
          - tag: spell-level/sorcerer-wizard-5
            value: query-spells-known
            query-params:
              spells-known: Sorcerer Spells Known (5th)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/sorcerer
          ability-for: spellcasting-ability-for/sorcerer
          spells-per-day: Sorcerer Spells per Day (5th)
          highest-spell-level: Sorcerer Highest Spell Level
          spell-level: 5
    do:
      - id: cast
        cast: [sorcerer-known-0, sorcerer-known-1, sorcerer-known-2, sorcerer-known-3, sorcerer-known-4, sorcerer-known-5]
        spell-levels:
          - level: 0
            tag: spell-level/sorcerer-wizard-0
          - level: 1
            tag: spell-level/sorcerer-wizard-1
          - level: 2
            tag: spell-level/sorcerer-wizard-2
          - level: 3
            tag: spell-level/sorcerer-wizard-3
          - level: 4
            tag: spell-level/sorcerer-wizard-4
          - level: 5
            tag: spell-level/sorcerer-wizard-5
        caster-level: query-sorcerer-caster-level
        query-params:
          class: spellcasting/sorcerer
          ability-for: spellcasting-ability-for/sorcerer
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2-from-4
            minimum: 0
    recoil:
      - spend: spent
  - id: sorcerer-spells-6
    name: "Sorcerer Spells (6th)"
    tags: [action]
    decks:
      - id: sorcerer-known-6
        name: "Known (6th)"
        capacity:
          - tag: spell-level/sorcerer-wizard-6
            value: query-spells-known
            query-params:
              spells-known: Sorcerer Spells Known (6th)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/sorcerer
          ability-for: spellcasting-ability-for/sorcerer
          spells-per-day: Sorcerer Spells per Day (6th)
          highest-spell-level: Sorcerer Highest Spell Level
          spell-level: 6
    do:
      - id: cast
        cast: [sorcerer-known-0, sorcerer-known-1, sorcerer-known-2, sorcerer-known-3, sorcerer-known-4, sorcerer-known-5, sorcerer-known-6]
        spell-levels:
          - level: 0
            tag: spell-level/sorcerer-wizard-0
          - level: 1
            tag: spell-level/sorcerer-wizard-1
          - level: 2
            tag: spell-level/sorcerer-wizard-2
          - level: 3
            tag: spell-level/sorcerer-wizard-3
          - level: 4
            tag: spell-level/sorcerer-wizard-4
          - level: 5
            tag: spell-level/sorcerer-wizard-5
          - level: 6
            tag: spell-level/sorcerer-wizard-6
        caster-level: query-sorcerer-caster-level
        query-params:
          class: spellcasting/sorcerer
          ability-for: spellcasting-ability-for/sorcerer
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2-from-4
            minimum: 0
    recoil:
      - spend: spent
  - id: sorcerer-spells-7
    name: "Sorcerer Spells (7th)"
    tags: [action]
    decks:
      - id: sorcerer-known-7
        name: "Known (7th)"
        capacity:
          - tag: spell-level/sorcerer-wizard-7
            value: query-spells-known
            query-params:
              spells-known: Sorcerer Spells Known (7th)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/sorcerer
          ability-for: spellcasting-ability-for/sorcerer
          spells-per-day: Sorcerer Spells per Day (7th)
          highest-spell-level: Sorcerer Highest Spell Level
          spell-level: 7
    do:
      - id: cast
        cast: [sorcerer-known-0, sorcerer-known-1, sorcerer-known-2, sorcerer-known-3, sorcerer-known-4, sorcerer-known-5, sorcerer-known-6, sorcerer-known-7]
        spell-levels:
          - level: 0
            tag: spell-level/sorcerer-wizard-0
          - level: 1
            tag: spell-level/sorcerer-wizard-1
          - level: 2
            tag: spell-level/sorcerer-wizard-2
          - level: 3
            tag: spell-level/sorcerer-wizard-3
          - level: 4
            tag: spell-level/sorcerer-wizard-4
          - level: 5
            tag: spell-level/sorcerer-wizard-5
          - level: 6
            tag: spell-level/sorcerer-wizard-6
          - level: 7
            tag: spell-level/sorcerer-wizard-7
        caster-level: query-sorcerer-caster-level
        query-params:
          class: spellcasting/sorcerer
          ability-for: spellcasting-ability-for/sorcerer
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2-from-4
            minimum: 0
    recoil:
      - spend: spent
  - id: sorcerer-spells-8
    name: "Sorcerer Spells (8th)"
    tags: [action]
    decks:
      - id: sorcerer-known-8
        name: "Known (8th)"
        capacity:
          - tag: spell-level/sorcerer-wizard-8
            value: query-spells-known
            query-params:
              spells-known: Sorcerer Spells Known (8th)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/sorcerer
          ability-for: spellcasting-ability-for/sorcerer
          spells-per-day: Sorcerer Spells per Day (8th)
          highest-spell-level: Sorcerer Highest Spell Level
          spell-level: 8
    do:
      - id: cast
        cast: [sorcerer-known-0, sorcerer-known-1, sorcerer-known-2, sorcerer-known-3, sorcerer-known-4, sorcerer-known-5, sorcerer-known-6, sorcerer-known-7, sorcerer-known-8]
        spell-levels:
          - level: 0
            tag: spell-level/sorcerer-wizard-0
          - level: 1
            tag: spell-level/sorcerer-wizard-1
          - level: 2
            tag: spell-level/sorcerer-wizard-2
          - level: 3
            tag: spell-level/sorcerer-wizard-3
          - level: 4
            tag: spell-level/sorcerer-wizard-4
          - level: 5
            tag: spell-level/sorcerer-wizard-5
          - level: 6
            tag: spell-level/sorcerer-wizard-6
          - level: 7
            tag: spell-level/sorcerer-wizard-7
          - level: 8
            tag: spell-level/sorcerer-wizard-8
        caster-level: query-sorcerer-caster-level
        query-params:
          class: spellcasting/sorcerer
          ability-for: spellcasting-ability-for/sorcerer
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2-from-4
            minimum: 0
    recoil:
      - spend: spent
  - id: sorcerer-spells-9
    name: "Sorcerer Spells (9th)"
    tags: [action]
    decks:
      - id: sorcerer-known-9
        name: "Known (9th)"
        capacity:
          - tag: spell-level/sorcerer-wizard-9
            value: query-spells-known
            query-params:
              spells-known: Sorcerer Spells Known (9th)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/sorcerer
          ability-for: spellcasting-ability-for/sorcerer
          spells-per-day: Sorcerer Spells per Day (9th)
          highest-spell-level: Sorcerer Highest Spell Level
          spell-level: 9
    do:
      - id: cast
        cast: [sorcerer-known-0, sorcerer-known-1, sorcerer-known-2, sorcerer-known-3, sorcerer-known-4, sorcerer-known-5, sorcerer-known-6, sorcerer-known-7, sorcerer-known-8, sorcerer-known-9]
        spell-levels:
          - level: 0
            tag: spell-level/sorcerer-wizard-0
          - level: 1
            tag: spell-level/sorcerer-wizard-1
          - level: 2
            tag: spell-level/sorcerer-wizard-2
          - level: 3
            tag: spell-level/sorcerer-wizard-3
          - level: 4
            tag: spell-level/sorcerer-wizard-4
          - level: 5
            tag: spell-level/sorcerer-wizard-5
          - level: 6
            tag: spell-level/sorcerer-wizard-6
          - level: 7
            tag: spell-level/sorcerer-wizard-7
          - level: 8
            tag: spell-level/sorcerer-wizard-8
          - level: 9
            tag: spell-level/sorcerer-wizard-9
        caster-level: query-sorcerer-caster-level
        query-params:
          class: spellcasting/sorcerer
          ability-for: spellcasting-ability-for/sorcerer
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2-from-4
            minimum: 0
    recoil:
      - spend: spent
---

# Sorcerer

_Class_

![[rangoric-art/pictures/class-sorcerer.png|300]]

- **Hit Die** d6
- **[[rangoric-srd/rules/Base Attack Bonus|Attack Bonus]]** 1/2
- **[[rangoric-srd/rules/Saving Throws|Good Saves]]** Will
- **Skill Points** 2 + Int
- **Alignment** Any

## Class Skills

The sorcerer’s class skills (and the key ability for each skill) are [[rangoric-srd/skills/Acrobatics|Acrobatics]] (Dex), [[rangoric-srd/skills/Arcana|Arcana]] (Int), [[rangoric-srd/skills/Deception|Deception]] (Cha), [[rangoric-srd/skills/Emulation|Emulation]] (Cha), [[rangoric-srd/skills/Intimidation|Intimidation]] (Cha), and [[rangoric-srd/skills/Mysticism|Mysticism]] (Int).

**Table: The Sorcerer** ^table-the-sorcerer

| Level | Special                                     | Spells per Day: 1st | Spells per Day: 2nd | Spells per Day: 3rd | Spells per Day: 4th | Spells per Day: 5th | Spells per Day: 6th | Spells per Day: 7th | Spells per Day: 8th | Spells per Day: 9th |
| ----- | ------------------------------------------- | ------------------- | ------------------- | ------------------- | ------------------- | ------------------- | ------------------- | ------------------- | ------------------- | ------------------- |
| 1st   | Bloodline power, cantrips, Eschew Materials | 3                   | —                   | —                   | —                   | —                   | —                   | —                   | —                   | —                   |
| 2nd   |                                             | 4                   | —                   | —                   | —                   | —                   | —                   | —                   | —                   | —                   |
| 3rd   | Bloodline power, bloodline spell            | 5                   | —                   | —                   | —                   | —                   | —                   | —                   | —                   | —                   |
| 4th   |                                             | 6                   | 3                   | —                   | —                   | —                   | —                   | —                   | —                   | —                   |
| 5th   | Bloodline spell                             | 6                   | 4                   | —                   | —                   | —                   | —                   | —                   | —                   | —                   |
| 6th   |                                             | 6                   | 5                   | 3                   | —                   | —                   | —                   | —                   | —                   | —                   |
| 7th   | Bloodline feat, bloodline spell             | 6                   | 6                   | 4                   | —                   | —                   | —                   | —                   | —                   | —                   |
| 8th   |                                             | 6                   | 6                   | 5                   | 3                   | —                   | —                   | —                   | —                   | —                   |
| 9th   | Bloodline power, bloodline spell            | 6                   | 6                   | 6                   | 4                   | —                   | —                   | —                   | —                   | —                   |
| 10th  |                                             | 6                   | 6                   | 6                   | 5                   | 3                   | —                   | —                   | —                   | —                   |
| 11th  | Bloodline spell                             | 6                   | 6                   | 6                   | 6                   | 4                   | —                   | —                   | —                   | —                   |
| 12th  |                                             | 6                   | 6                   | 6                   | 6                   | 5                   | 3                   | —                   | —                   | —                   |
| 13th  | Bloodline feat, bloodline spell             | 6                   | 6                   | 6                   | 6                   | 6                   | 4                   | —                   | —                   | —                   |
| 14th  |                                             | 6                   | 6                   | 6                   | 6                   | 6                   | 5                   | 3                   | —                   | —                   |
| 15th  | Bloodline power, bloodline spell            | 6                   | 6                   | 6                   | 6                   | 6                   | 6                   | 4                   | —                   | —                   |
| 16th  |                                             | 6                   | 6                   | 6                   | 6                   | 6                   | 6                   | 5                   | 3                   | —                   |
| 17th  | Bloodline spell                             | 6                   | 6                   | 6                   | 6                   | 6                   | 6                   | 6                   | 4                   | —                   |
| 18th  |                                             | 6                   | 6                   | 6                   | 6                   | 6                   | 6                   | 6                   | 5                   | 3                   |
| 19th  | Bloodline feat, bloodline spell             | 6                   | 6                   | 6                   | 6                   | 6                   | 6                   | 6                   | 6                   | 4                   |
| 20th  | Bloodline power                             | 6                   | 6                   | 6                   | 6                   | 6                   | 6                   | 6                   | 6                   | 6                   |

**Table: Sorcerer Spells Known** ^table-sorcerer-spells-known

|       | Spells Known | Spells Known | Spells Known | Spells Known | Spells Known | Spells Known | Spells Known | Spells Known | Spells Known | Spells Known |
| ----- | ------------ | ------------ | ------------ | ------------ | ------------ | ------------ | ------------ | ------------ | ------------ | ------------ |
| Level | 0            | 1st          | 2nd          | 3rd          | 4th          | 5th          | 6th          | 7th          | 8th          | 9th          |
| 1st   | 4            | 2            | —            | —            | —            | —            | —            | —            | —            | —            |
| 2nd   | 5            | 2            | —            | —            | —            | —            | —            | —            | —            | —            |
| 3rd   | 5            | 3            | —            | —            | —            | —            | —            | —            | —            | —            |
| 4th   | 6            | 3            | 1            | —            | —            | —            | —            | —            | —            | —            |
| 5th   | 6            | 4            | 2            | —            | —            | —            | —            | —            | —            | —            |
| 6th   | 7            | 4            | 2            | 1            | —            | —            | —            | —            | —            | —            |
| 7th   | 7            | 5            | 3            | 2            | —            | —            | —            | —            | —            | —            |
| 8th   | 8            | 5            | 3            | 2            | 1            | —            | —            | —            | —            | —            |
| 9th   | 8            | 5            | 4            | 3            | 2            | —            | —            | —            | —            | —            |
| 10th  | 9            | 5            | 4            | 3            | 2            | 1            | —            | —            | —            | —            |
| 11th  | 9            | 5            | 5            | 4            | 3            | 2            | —            | —            | —            | —            |
| 12th  | 9            | 5            | 5            | 4            | 3            | 2            | 1            | —            | —            | —            |
| 13th  | 9            | 5            | 5            | 4            | 4            | 3            | 2            | —            | —            | —            |
| 14th  | 9            | 5            | 5            | 4            | 4            | 3            | 2            | 1            | —            | —            |
| 15th  | 9            | 5            | 5            | 4            | 4            | 4            | 3            | 2            | —            | —            |
| 16th  | 9            | 5            | 5            | 4            | 4            | 4            | 3            | 2            | 1            | —            |
| 17th  | 9            | 5            | 5            | 4            | 4            | 4            | 3            | 3            | 2            | —            |
| 18th  | 9            | 5            | 5            | 4            | 4            | 4            | 3            | 3            | 2            | 1            |
| 19th  | 9            | 5            | 5            | 4            | 4            | 4            | 3            | 3            | 3            | 2            |
| 20th  | 9            | 5            | 5            | 4            | 4            | 4            | 3            | 3            | 3            | 3            |

## Class Features

All of the following are class features of the sorcerer.

**Weapon and Armor Proficiency**: Sorcerers are proficient with all simple weapons. They are not proficient with any type of armor or shield. Armor of any type interferes with a sorcerer’s gestures, which can cause his spells with somatic components to fail.

**Spells**: A sorcerer casts arcane spells which are drawn primarily from the [[rangoric-srd/spells/Sorcerer and Wizards Spell List|sorcerer/wizard spell list]]. He can cast any spell he knows without preparing it ahead of time, the way a wizard or a cleric must (see below).

To learn or cast a spell, a sorcerer must have a Charisma score equal to at least 10 + the spell level. The attack bonus of a sorcerer’s spell is the spell level + the sorcerer’s Charisma modifier.

Like other spellcasters, a sorcerer can cast only a certain number of spells of each spell level per day. His base daily spell allotment is given on Table: The Sorcerer. In addition, he receives bonus spells per day if he has a high Charisma score.

A sorcerer’s selection of spells is extremely limited. A sorcerer begins play knowing four 0-level spells and two 1st-level spells of your choice. At each new sorcerer level, he gains one or more new spells, as indicated on Table: Sorcerer Spells Known. (Unlike spells per day, the number of spells a sorcerer knows is not affected by his Charisma score; the numbers on Table: Sorcerer Spells Known are fixed.) These new spells can be common spells chosen from the sorcerer/wizard spell list, or they can be unusual spells that the sorcerer has gained some understanding of by study. The sorcerer can’t use this method of spell acquisition to learn spells at a faster rate, however.

Upon reaching 4th level, and at every even-numbered sorcerer level after that (6th, 8th, and so on), a sorcerer can choose to learn a new spell in place of one he already knows. In effect, the sorcerer “loses” the old spell in exchange for the new one. The new spell’s level must be the same as that of the spell being exchanged, and it must be at least two levels lower than the highest-level sorcerer spell the sorcerer can cast. A sorcerer may swap only a single spell at any given level, and must choose whether or not to swap the spell at the same time that he gains new spells known for the level.

Unlike a wizard or a cleric, a sorcerer need not prepare his spells in advance. He can cast any spell he knows at any time, assuming he has not yet used up his spells per day for that spell level. He does not have to decide ahead of time which spells he’ll cast.

A sorcerer can also learn and call stars and constellations; see [[rangoric-srd/rules/star magic/Star Magic#^sorcerous-calling|Star Magic]].

**Cantrips**: A sorcerer learns a number of cantrips, or 0-level spells, as noted on Table: Sorcerer Spells Known. These spells are cast like any other spell, but they do not use up spell slots and can be cast again and again.

**Eschew Materials**: A sorcerer gains [[rangoric-srd/feats/Eschew Materials|Eschew Materials]] as a bonus feat at 1st level.

**Bloodline**: Each sorcerer has a source of magic somewhere in his heritage that grants him spells, bonus feats, an additional class skill, and other special abilities. This source can represent a blood relation or an extreme event involving a creature somewhere in the family’s past. For example, a sorcerer might have a dragon as a distant relative or his grandfather might have signed a terrible contract with a devil. Regardless of the source, this influence manifests in a number of ways as the sorcerer gains levels. A sorcerer must pick one bloodline upon taking his first level of sorcerer. Once made, this choice cannot be changed. ^sorcerer-bloodline

Each bloodline gives:

- **Class skill**: one more class skill.
- **Bloodline powers**: at 1st, 3rd, 9th, 15th, and 20th level.
- **Bloodline spells**: at 3rd level, and every two levels thereafter, a sorcerer learns an additional spell, derived from his bloodline. These spells are in addition to the number of spells given on Table: Sorcerer Spells Known. They cannot be exchanged for different spells at higher levels.
- **Bloodline feats**: at 7th level, and every six levels thereafter, a sorcerer receives one bonus feat, chosen from a list specific to each bloodline. The sorcerer must meet the prerequisites for these bonus feats.
- **Bloodline arcana**: an ability that is always on.

The bloodlines are in [[rangoric-srd/class-options/bloodlines/Bloodlines|Bloodlines]]: [[rangoric-srd/class-options/bloodlines/Aberrant Bloodline|aberrant]], [[rangoric-srd/class-options/bloodlines/Abyssal Bloodline|abyssal]], [[rangoric-srd/class-options/bloodlines/Accursed Bloodline|accursed]], [[rangoric-srd/class-options/bloodlines/Aquatic Bloodline|aquatic]], [[rangoric-srd/class-options/bloodlines/Arcane Bloodline|arcane]], [[rangoric-srd/class-options/bloodlines/Boreal Bloodline|boreal]], [[rangoric-srd/class-options/bloodlines/Celestial Bloodline|celestial]], [[rangoric-srd/class-options/bloodlines/Deep Earth Bloodline|deep earth]], [[rangoric-srd/class-options/bloodlines/Destined Bloodline|destined]], [[rangoric-srd/class-options/bloodlines/Djinni Bloodline|djinni]], [[rangoric-srd/class-options/bloodlines/Draconic Bloodline|draconic]], [[rangoric-srd/class-options/bloodlines/Dreamspun Bloodline|dreamspun]], [[rangoric-srd/class-options/bloodlines/Ectoplasm Bloodline|ectoplasm]], [[rangoric-srd/class-options/bloodlines/Efreeti Bloodline|efreeti]], [[rangoric-srd/class-options/bloodlines/Elemental Bloodline|elemental]], [[rangoric-srd/class-options/bloodlines/Fey Bloodline|fey]], [[rangoric-srd/class-options/bloodlines/Ghoul Bloodline|ghoul]], [[rangoric-srd/class-options/bloodlines/Imperious Bloodline|imperious]], [[rangoric-srd/class-options/bloodlines/Infernal Bloodline|infernal]], [[rangoric-srd/class-options/bloodlines/Kobold Bloodline|kobold]], [[rangoric-srd/class-options/bloodlines/Maestro Bloodline|maestro]], [[rangoric-srd/class-options/bloodlines/Marid Bloodline|marid]], [[rangoric-srd/class-options/bloodlines/Protean Bloodline|protean]], [[rangoric-srd/class-options/bloodlines/Psychic Bloodline|psychic]], [[rangoric-srd/class-options/bloodlines/Rakshasa Bloodline|rakshasa]], [[rangoric-srd/class-options/bloodlines/Serpentine Bloodline|serpentine]], [[rangoric-srd/class-options/bloodlines/Shadow Bloodline|shadow]], [[rangoric-srd/class-options/bloodlines/Shaitan Bloodline|shaitan]], [[rangoric-srd/class-options/bloodlines/Starsoul Bloodline|starsoul]], [[rangoric-srd/class-options/bloodlines/Stormborn Bloodline|stormborn]], [[rangoric-srd/class-options/bloodlines/Undead Bloodline|undead]], [[rangoric-srd/class-options/bloodlines/Verdant Bloodline|verdant]].

**Archetypes**: A sorcerer can take one or more [[rangoric-srd/class-options/archetypes/Archetypes|archetypes]], which replace some of the class features above with others. The sorcerer’s archetypes, with what each replaces: ^sorcerer-archetypes

![[rangoric-srd/class-options/archetypes/Archetypes Index.base#Sorcerer]]

**Class Bonuses**: Members of some ancestries gain a [[rangoric-srd/ancestries/PC Ancestries#^class-bonuses|class bonus]] for each level they have in this class. The sorcerer’s class bonuses, by ancestry: ^sorcerer-class-bonuses

![[rangoric-srd/ancestries/class-bonuses/Class Bonuses.base#Sorcerer]]
