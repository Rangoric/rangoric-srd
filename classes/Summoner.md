---
srd-type: "class"
section: "Classes"
alignment: "Any"
hit-die: "d8"
bab: medium
fort: poor
ref: poor
will: good
skill-points: "2 + Int modifier"
status: draft
pi-review: 2026-11-10
kind: "Class"
image: "[[rangoric-art/pictures/class-default.png]]"
cssclasses: [srd-card, srd-class]
decks:
  - id: summoner-spellcasting-level
    name: "Spellcasting"
    capacity:
      - tag: spellcasting/summoner
        value: 1
  - id: summoner-features
    name: "Class Features"
    cards: [hit-die-d8, bab-medium, fortitude-poor, reflex-poor, will-good, skill-points-2, summoner-level-point]
  - id: summoner-eidolon-subtype
    name: "Eidolon Subtype"
    capacity:
      - tag: option-type/eidolon-subtype
        value: 1
  - id: summoner-spell-levels
    name: "Spell Levels"
    cards: [summoner-spells-0, summoner-spells-1, summoner-spells-2, summoner-spells-3, summoner-spells-4, summoner-spells-5, summoner-spells-6]
cards:
  - id: summoner-spellcasting
    name: "Summoner Spellcasting"
    tags: [spellcasting, spellcasting/summoner, spellcasting-ability/charisma, spell-type/arcane, unique, abstract]
    effects:
      - on: Summoner Caster Level
        type: levels
        magnitude: 1
      - override: query-summoner-caster-level
      - override: query-summoner-caster-level-for
      - override: query-summoner-casts-spell-level
      - override: query-summoner-on-spell-list
  - id: query-summoner-caster-level
    name: "Summoner Caster Level"
    tags: [query]
    overrides: query-caster-level
    steps:
      - add-value: [Summoner Caster Level, Caster Level]
        best-of: [alchemical, competence, enhancement, inherent, insight, luck, morale, profane, sacred, trait]
        sum-of: [levels, ancestry, circumstance, untyped, penalty]
      - add-query: query-negative-level-penalty
      - at-least: 0
  - id: query-summoner-caster-level-for
    name: "Summoner Caster Level For"
    tags: [query]
    overrides: query-caster-level-for
    params: [casting]
    steps:
      - count-cards-by-tags: [spellcasting/summoner, $casting]
      - at-most: 1
      - multiply-query: query-summoner-caster-level
  - id: query-summoner-casts-spell-level
    name: "Summoner Casts Spell Level"
    tags: [query]
    overrides: query-casts-spell-level
    params: [casting, spell-level]
    steps:
      - count-cards-by-tags: [spellcasting/summoner, $casting]
      - at-most: 1
      - multiply-query: query-spell-level-reached
        query-params:
          highest-spell-level: Summoner Highest Spell Level
          lowest-spell-level: 0
          spell-level: $spell-level
      - multiply-query: query-spell-level-score-met
        query-params:
          class: spellcasting/summoner
          ability-for: spellcasting-ability-for/summoner
          spell-level: $spell-level
  - id: query-summoner-on-spell-list
    name: "Summoner On Spell List"
    tags: [query]
    overrides: query-on-spell-list
    params: [casting]
    steps:
      - count-subject-tags: spell-level/summoner-0
      - count-subject-tags: spell-level/summoner-1
      - count-subject-tags: spell-level/summoner-2
      - count-subject-tags: spell-level/summoner-3
      - count-subject-tags: spell-level/summoner-4
      - count-subject-tags: spell-level/summoner-5
      - count-subject-tags: spell-level/summoner-6
      - at-most: 1
      - multiply-query: query-casts-as
        query-params:
          class: spellcasting/summoner
          casting: $casting
  - id: summoner-spellcasting-1
    base: summoner-spellcasting
    name: "Summoner Spellcasting 1"
    decks: [summoner-spell-levels]
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/summoner
        minimum: 1
    effects:
      - on: Summoner Highest Spell Level
        type: base
        magnitude: 1
      - on: Summoner Spells per Day (1st)
        type: base
        magnitude: 1
      - on: Summoner Spells Known (0)
        type: base
        magnitude: 4
      - on: Summoner Spells Known (1st)
        type: base
        magnitude: 2
  - id: summoner-spellcasting-2
    base: summoner-spellcasting
    name: "Summoner Spellcasting 2"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/summoner
        minimum: 1
    effects:
      - on: Summoner Spells per Day (1st)
        type: base
        magnitude: 2
      - on: Summoner Spells Known (0)
        type: base
        magnitude: 5
      - on: Summoner Spells Known (1st)
        type: base
        magnitude: 3
  - id: summoner-spellcasting-3
    base: summoner-spellcasting
    name: "Summoner Spellcasting 3"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/summoner
        minimum: 2
    effects:
      - on: Summoner Spells per Day (1st)
        type: base
        magnitude: 3
      - on: Summoner Spells Known (0)
        type: base
        magnitude: 6
      - on: Summoner Spells Known (1st)
        type: base
        magnitude: 4
  - id: summoner-spellcasting-4
    base: summoner-spellcasting
    name: "Summoner Spellcasting 4"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/summoner
        minimum: 3
    effects:
      - on: Summoner Highest Spell Level
        type: base
        magnitude: 2
      - on: Summoner Spells per Day (2nd)
        type: base
        magnitude: 1
      - on: Summoner Spells Known (2nd)
        type: base
        magnitude: 2
  - id: summoner-spellcasting-5
    base: summoner-spellcasting
    name: "Summoner Spellcasting 5"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/summoner
        minimum: 4
    effects:
      - on: Summoner Spells per Day (1st)
        type: base
        magnitude: 4
      - on: Summoner Spells per Day (2nd)
        type: base
        magnitude: 2
      - on: Summoner Spells Known (2nd)
        type: base
        magnitude: 3
  - id: summoner-spellcasting-6
    base: summoner-spellcasting
    name: "Summoner Spellcasting 6"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/summoner
        minimum: 5
    effects:
      - on: Summoner Spells per Day (2nd)
        type: base
        magnitude: 3
      - on: Summoner Spells Known (2nd)
        type: base
        magnitude: 4
  - id: summoner-spellcasting-7
    base: summoner-spellcasting
    name: "Summoner Spellcasting 7"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/summoner
        minimum: 6
    effects:
      - on: Summoner Highest Spell Level
        type: base
        magnitude: 3
      - on: Summoner Spells per Day (3rd)
        type: base
        magnitude: 1
      - on: Summoner Spells Known (1st)
        type: base
        magnitude: 5
      - on: Summoner Spells Known (3rd)
        type: base
        magnitude: 2
  - id: summoner-spellcasting-8
    base: summoner-spellcasting
    name: "Summoner Spellcasting 8"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/summoner
        minimum: 7
    effects:
      - on: Summoner Spells per Day (2nd)
        type: base
        magnitude: 4
      - on: Summoner Spells per Day (3rd)
        type: base
        magnitude: 2
      - on: Summoner Spells Known (3rd)
        type: base
        magnitude: 3
  - id: summoner-spellcasting-9
    base: summoner-spellcasting
    name: "Summoner Spellcasting 9"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/summoner
        minimum: 8
    effects:
      - on: Summoner Spells per Day (1st)
        type: base
        magnitude: 5
      - on: Summoner Spells per Day (3rd)
        type: base
        magnitude: 3
      - on: Summoner Spells Known (3rd)
        type: base
        magnitude: 4
  - id: summoner-spellcasting-10
    base: summoner-spellcasting
    name: "Summoner Spellcasting 10"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/summoner
        minimum: 9
    effects:
      - on: Summoner Highest Spell Level
        type: base
        magnitude: 4
      - on: Summoner Spells per Day (4th)
        type: base
        magnitude: 1
      - on: Summoner Spells Known (2nd)
        type: base
        magnitude: 5
      - on: Summoner Spells Known (4th)
        type: base
        magnitude: 2
  - id: summoner-spellcasting-11
    base: summoner-spellcasting
    name: "Summoner Spellcasting 11"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/summoner
        minimum: 10
    effects:
      - on: Summoner Spells per Day (3rd)
        type: base
        magnitude: 4
      - on: Summoner Spells per Day (4th)
        type: base
        magnitude: 2
      - on: Summoner Spells Known (1st)
        type: base
        magnitude: 6
      - on: Summoner Spells Known (4th)
        type: base
        magnitude: 3
  - id: summoner-spellcasting-12
    base: summoner-spellcasting
    name: "Summoner Spellcasting 12"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/summoner
        minimum: 11
    effects:
      - on: Summoner Spells per Day (2nd)
        type: base
        magnitude: 5
      - on: Summoner Spells per Day (4th)
        type: base
        magnitude: 3
      - on: Summoner Spells Known (4th)
        type: base
        magnitude: 4
  - id: summoner-spellcasting-13
    base: summoner-spellcasting
    name: "Summoner Spellcasting 13"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/summoner
        minimum: 12
    effects:
      - on: Summoner Highest Spell Level
        type: base
        magnitude: 5
      - on: Summoner Spells per Day (5th)
        type: base
        magnitude: 1
      - on: Summoner Spells Known (3rd)
        type: base
        magnitude: 5
      - on: Summoner Spells Known (5th)
        type: base
        magnitude: 2
  - id: summoner-spellcasting-14
    base: summoner-spellcasting
    name: "Summoner Spellcasting 14"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/summoner
        minimum: 13
    effects:
      - on: Summoner Spells per Day (4th)
        type: base
        magnitude: 4
      - on: Summoner Spells per Day (5th)
        type: base
        magnitude: 2
      - on: Summoner Spells Known (2nd)
        type: base
        magnitude: 6
      - on: Summoner Spells Known (5th)
        type: base
        magnitude: 3
  - id: summoner-spellcasting-15
    base: summoner-spellcasting
    name: "Summoner Spellcasting 15"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/summoner
        minimum: 14
    effects:
      - on: Summoner Spells per Day (3rd)
        type: base
        magnitude: 5
      - on: Summoner Spells per Day (5th)
        type: base
        magnitude: 3
      - on: Summoner Spells Known (5th)
        type: base
        magnitude: 4
  - id: summoner-spellcasting-16
    base: summoner-spellcasting
    name: "Summoner Spellcasting 16"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/summoner
        minimum: 15
    effects:
      - on: Summoner Highest Spell Level
        type: base
        magnitude: 6
      - on: Summoner Spells per Day (6th)
        type: base
        magnitude: 1
      - on: Summoner Spells Known (4th)
        type: base
        magnitude: 5
      - on: Summoner Spells Known (6th)
        type: base
        magnitude: 2
  - id: summoner-spellcasting-17
    base: summoner-spellcasting
    name: "Summoner Spellcasting 17"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/summoner
        minimum: 16
    effects:
      - on: Summoner Spells per Day (5th)
        type: base
        magnitude: 4
      - on: Summoner Spells per Day (6th)
        type: base
        magnitude: 2
      - on: Summoner Spells Known (3rd)
        type: base
        magnitude: 6
      - on: Summoner Spells Known (6th)
        type: base
        magnitude: 3
  - id: summoner-spellcasting-18
    base: summoner-spellcasting
    name: "Summoner Spellcasting 18"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/summoner
        minimum: 17
    effects:
      - on: Summoner Spells per Day (4th)
        type: base
        magnitude: 5
      - on: Summoner Spells per Day (6th)
        type: base
        magnitude: 3
      - on: Summoner Spells Known (6th)
        type: base
        magnitude: 4
  - id: summoner-spellcasting-19
    base: summoner-spellcasting
    name: "Summoner Spellcasting 19"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/summoner
        minimum: 18
    effects:
      - on: Summoner Spells per Day (5th)
        type: base
        magnitude: 5
      - on: Summoner Spells per Day (6th)
        type: base
        magnitude: 4
      - on: Summoner Spells Known (5th)
        type: base
        magnitude: 5
  - id: summoner-spellcasting-20
    base: summoner-spellcasting
    name: "Summoner Spellcasting 20"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/summoner
        minimum: 19
    effects:
      - on: Summoner Spells per Day (6th)
        type: base
        magnitude: 5
      - on: Summoner Spells Known (4th)
        type: base
        magnitude: 6
      - on: Summoner Spells Known (6th)
        type: base
        magnitude: 5
  - id: summoner-level-0
    name: "Summoner"
    tags: [class-level, class-level/summoner, level-slot, abstract, unique]
    decks: [summoner-features, summoner-spellcasting-level]
  - id: summoner-level-1
    base: summoner-level-0
    name: "Summoner 1"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/summoner
        maximum: 0
        as-of: levels
    decks:
      - id: summoner-features
        cards: [will-good-bonus, summoner-cantrips, summoner-eidolon, summoner-life-link, summoner-summon-monster]
      - id: summoner-class-skills
        name: "Class Skills"
        cards: [class-skill-acrobatics, class-skill-emulation, class-skill-engineering, class-skill-knowledge-all, class-skill-mysticism]
      - id: proficiencies
        name: "Proficiencies"
        cards: [simple-weapon-proficiency, armor-proficiency-light]
      - summoner-eidolon-subtype
  - id: summoner-level-2
    base: summoner-level-0
    name: "Summoner 2"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/summoner
        minimum: 1
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/summoner
        maximum: 1
        as-of: levels
    decks:
      - id: summoner-features
        cards: [summoner-bond-senses]
  - id: summoner-level-3
    base: summoner-level-0
    name: "Summoner 3"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/summoner
        minimum: 2
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/summoner
        maximum: 2
        as-of: levels
  - id: summoner-level-4
    base: summoner-level-0
    name: "Summoner 4"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/summoner
        minimum: 3
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/summoner
        maximum: 3
        as-of: levels
    decks:
      - id: summoner-features
        cards: [summoner-shield-ally]
  - id: summoner-level-5
    base: summoner-level-0
    name: "Summoner 5"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/summoner
        minimum: 4
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/summoner
        maximum: 4
        as-of: levels
  - id: summoner-level-6
    base: summoner-level-0
    name: "Summoner 6"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/summoner
        minimum: 5
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/summoner
        maximum: 5
        as-of: levels
    decks:
      - id: summoner-features
        cards: [summoner-makers-call]
  - id: summoner-level-7
    base: summoner-level-0
    name: "Summoner 7"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/summoner
        minimum: 6
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/summoner
        maximum: 6
        as-of: levels
  - id: summoner-level-8
    base: summoner-level-0
    name: "Summoner 8"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/summoner
        minimum: 7
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/summoner
        maximum: 7
        as-of: levels
    decks:
      - id: summoner-features
        cards: [summoner-transposition]
  - id: summoner-level-9
    base: summoner-level-0
    name: "Summoner 9"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/summoner
        minimum: 8
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/summoner
        maximum: 8
        as-of: levels
  - id: summoner-level-10
    base: summoner-level-0
    name: "Summoner 10"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/summoner
        minimum: 9
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/summoner
        maximum: 9
        as-of: levels
    decks:
      - id: summoner-features
        cards: [summoner-aspect]
  - id: summoner-level-11
    base: summoner-level-0
    name: "Summoner 11"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/summoner
        minimum: 10
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/summoner
        maximum: 10
        as-of: levels
  - id: summoner-level-12
    base: summoner-level-0
    name: "Summoner 12"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/summoner
        minimum: 11
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/summoner
        maximum: 11
        as-of: levels
    decks:
      - id: summoner-features
        cards: [summoner-greater-shield-ally]
  - id: summoner-level-13
    base: summoner-level-0
    name: "Summoner 13"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/summoner
        minimum: 12
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/summoner
        maximum: 12
        as-of: levels
  - id: summoner-level-14
    base: summoner-level-0
    name: "Summoner 14"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/summoner
        minimum: 13
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/summoner
        maximum: 13
        as-of: levels
    decks:
      - id: summoner-features
        cards: [summoner-life-bond]
  - id: summoner-level-15
    base: summoner-level-0
    name: "Summoner 15"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/summoner
        minimum: 14
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/summoner
        maximum: 14
        as-of: levels
  - id: summoner-level-16
    base: summoner-level-0
    name: "Summoner 16"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/summoner
        minimum: 15
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/summoner
        maximum: 15
        as-of: levels
    decks:
      - id: summoner-features
        cards: [summoner-merge-forms]
  - id: summoner-level-17
    base: summoner-level-0
    name: "Summoner 17"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/summoner
        minimum: 16
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/summoner
        maximum: 16
        as-of: levels
  - id: summoner-level-18
    base: summoner-level-0
    name: "Summoner 18"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/summoner
        minimum: 17
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/summoner
        maximum: 17
        as-of: levels
    decks:
      - id: summoner-features
        cards: [summoner-greater-aspect]
  - id: summoner-level-19
    base: summoner-level-0
    name: "Summoner 19"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/summoner
        minimum: 18
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/summoner
        maximum: 18
        as-of: levels
  - id: summoner-level-20
    base: summoner-level-0
    name: "Summoner 20"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/summoner
        minimum: 19
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/summoner
        maximum: 19
        as-of: levels
    decks:
      - id: summoner-features
        cards: [summoner-twin-eidolon]
  - id: summoner-level-point
    name: "Summoner Level +1"
    on: Summoner Level
    type: levels
    magnitude: 1
  - id: query-summoner-level
    name: "Summoner Level"
    tags: [query]
    steps:
      - add-value: Summoner Level
        sum-of: [levels]
  - id: summoner-cantrips
    name: "Cantrips"
  - id: summoner-eidolon
    name: "Eidolon"
  - id: summoner-life-link
    name: "Life Link"
  - id: summoner-summon-monster
    name: "Summon Monster"
    tags: [summon-monster-pool]
    scalars:
      - id: uses-spent
        max: query-summoner-summon-monster-uses
  - id: summoner-bond-senses
    name: "Bond Senses"
    scalars:
      - id: rounds-spent
        max: query-summoner-level
  - id: summoner-shield-ally
    name: "Shield Ally"
  - id: summoner-makers-call
    name: "Maker's Call"
    scalars:
      - id: uses-spent
        max: query-summoner-makers-call-uses
  - id: summoner-transposition
    name: "Transposition"
  - id: summoner-aspect
    name: "Aspect"
  - id: summoner-greater-shield-ally
    name: "Greater Shield Ally"
  - id: summoner-life-bond
    name: "Life Bond"
  - id: summoner-merge-forms
    name: "Merge Forms"
    scalars:
      - id: rounds-spent
        max: query-summoner-level
  - id: summoner-greater-aspect
    name: "Greater Aspect"
  - id: summoner-twin-eidolon
    name: "Twin Eidolon"
    scalars:
      - id: minutes-spent
        max: query-summoner-level
  - id: query-summoner-summon-monster-uses
    name: "Summon Monster Uses per Day"
    tags: [query]
    steps:
      - add: 3
      - add-query: query-charisma-modifier
      - add-value: Summon Monster Uses
        sum-of: [untyped]
      - at-least: 0
  - id: query-summon-monster-pool
    name: "Summon Monster Pools"
    tags: [query]
    steps:
      - count-cards-by-tags: summon-monster-pool
  - id: query-summoner-makers-call-uses
    name: "Maker's Call Uses"
    tags: [query]
    steps:
      - add-query: query-summoner-level
      - subtract: 2
      - divide: 4
  - id: eidolon-without-a-subtype
    name: "Eidolon Without a Subtype"
    tags: [option-type/eidolon-subtype, unique]
  - id: summoner-spells-0
    name: "Summoner Spells (0)"
    tags: [action]
    decks:
      - id: summoner-known-0
        name: "Known (0)"
        capacity:
          - tag: spell-level/summoner-0
            value: query-spells-known
            query-params:
              spells-known: Summoner Spells Known (0)
    do:
      - id: cast
        cast: summoner-known-0
        spell-levels:
          - level: 0
            tag: spell-level/summoner-0
        caster-level: query-summoner-caster-level
        query-params:
          class: spellcasting/summoner
          ability-for: spellcasting-ability-for/summoner
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
  - id: summoner-spells-1
    name: "Summoner Spells (1st)"
    tags: [action]
    decks:
      - id: summoner-known-1
        name: "Known (1st)"
        capacity:
          - tag: spell-level/summoner-1
            value: query-spells-known
            query-params:
              spells-known: Summoner Spells Known (1st)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/summoner
          ability-for: spellcasting-ability-for/summoner
          spells-per-day: Summoner Spells per Day (1st)
          highest-spell-level: Summoner Highest Spell Level
          spell-level: 1
    do:
      - id: cast
        cast: [summoner-known-0, summoner-known-1]
        spell-levels:
          - level: 0
            tag: spell-level/summoner-0
          - level: 1
            tag: spell-level/summoner-1
        caster-level: query-summoner-caster-level
        query-params:
          class: spellcasting/summoner
          ability-for: spellcasting-ability-for/summoner
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: spent
  - id: summoner-spells-2
    name: "Summoner Spells (2nd)"
    tags: [action]
    decks:
      - id: summoner-known-2
        name: "Known (2nd)"
        capacity:
          - tag: spell-level/summoner-2
            value: query-spells-known
            query-params:
              spells-known: Summoner Spells Known (2nd)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/summoner
          ability-for: spellcasting-ability-for/summoner
          spells-per-day: Summoner Spells per Day (2nd)
          highest-spell-level: Summoner Highest Spell Level
          spell-level: 2
    do:
      - id: cast
        cast: [summoner-known-0, summoner-known-1, summoner-known-2]
        spell-levels:
          - level: 0
            tag: spell-level/summoner-0
          - level: 1
            tag: spell-level/summoner-1
          - level: 2
            tag: spell-level/summoner-2
        caster-level: query-summoner-caster-level
        query-params:
          class: spellcasting/summoner
          ability-for: spellcasting-ability-for/summoner
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: spent
  - id: summoner-spells-3
    name: "Summoner Spells (3rd)"
    tags: [action]
    decks:
      - id: summoner-known-3
        name: "Known (3rd)"
        capacity:
          - tag: spell-level/summoner-3
            value: query-spells-known
            query-params:
              spells-known: Summoner Spells Known (3rd)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/summoner
          ability-for: spellcasting-ability-for/summoner
          spells-per-day: Summoner Spells per Day (3rd)
          highest-spell-level: Summoner Highest Spell Level
          spell-level: 3
    do:
      - id: cast
        cast: [summoner-known-0, summoner-known-1, summoner-known-2, summoner-known-3]
        spell-levels:
          - level: 0
            tag: spell-level/summoner-0
          - level: 1
            tag: spell-level/summoner-1
          - level: 2
            tag: spell-level/summoner-2
          - level: 3
            tag: spell-level/summoner-3
        caster-level: query-summoner-caster-level
        query-params:
          class: spellcasting/summoner
          ability-for: spellcasting-ability-for/summoner
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: spent
  - id: summoner-spells-4
    name: "Summoner Spells (4th)"
    tags: [action]
    decks:
      - id: summoner-known-4
        name: "Known (4th)"
        capacity:
          - tag: spell-level/summoner-4
            value: query-spells-known
            query-params:
              spells-known: Summoner Spells Known (4th)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/summoner
          ability-for: spellcasting-ability-for/summoner
          spells-per-day: Summoner Spells per Day (4th)
          highest-spell-level: Summoner Highest Spell Level
          spell-level: 4
    do:
      - id: cast
        cast: [summoner-known-0, summoner-known-1, summoner-known-2, summoner-known-3, summoner-known-4]
        spell-levels:
          - level: 0
            tag: spell-level/summoner-0
          - level: 1
            tag: spell-level/summoner-1
          - level: 2
            tag: spell-level/summoner-2
          - level: 3
            tag: spell-level/summoner-3
          - level: 4
            tag: spell-level/summoner-4
        caster-level: query-summoner-caster-level
        query-params:
          class: spellcasting/summoner
          ability-for: spellcasting-ability-for/summoner
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: spent
  - id: summoner-spells-5
    name: "Summoner Spells (5th)"
    tags: [action]
    decks:
      - id: summoner-known-5
        name: "Known (5th)"
        capacity:
          - tag: spell-level/summoner-5
            value: query-spells-known
            query-params:
              spells-known: Summoner Spells Known (5th)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/summoner
          ability-for: spellcasting-ability-for/summoner
          spells-per-day: Summoner Spells per Day (5th)
          highest-spell-level: Summoner Highest Spell Level
          spell-level: 5
    do:
      - id: cast
        cast: [summoner-known-0, summoner-known-1, summoner-known-2, summoner-known-3, summoner-known-4, summoner-known-5]
        spell-levels:
          - level: 0
            tag: spell-level/summoner-0
          - level: 1
            tag: spell-level/summoner-1
          - level: 2
            tag: spell-level/summoner-2
          - level: 3
            tag: spell-level/summoner-3
          - level: 4
            tag: spell-level/summoner-4
          - level: 5
            tag: spell-level/summoner-5
        caster-level: query-summoner-caster-level
        query-params:
          class: spellcasting/summoner
          ability-for: spellcasting-ability-for/summoner
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: spent
  - id: summoner-spells-6
    name: "Summoner Spells (6th)"
    tags: [action]
    decks:
      - id: summoner-known-6
        name: "Known (6th)"
        capacity:
          - tag: spell-level/summoner-6
            value: query-spells-known
            query-params:
              spells-known: Summoner Spells Known (6th)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/summoner
          ability-for: spellcasting-ability-for/summoner
          spells-per-day: Summoner Spells per Day (6th)
          highest-spell-level: Summoner Highest Spell Level
          spell-level: 6
    do:
      - id: cast
        cast: [summoner-known-0, summoner-known-1, summoner-known-2, summoner-known-3, summoner-known-4, summoner-known-5, summoner-known-6]
        spell-levels:
          - level: 0
            tag: spell-level/summoner-0
          - level: 1
            tag: spell-level/summoner-1
          - level: 2
            tag: spell-level/summoner-2
          - level: 3
            tag: spell-level/summoner-3
          - level: 4
            tag: spell-level/summoner-4
          - level: 5
            tag: spell-level/summoner-5
          - level: 6
            tag: spell-level/summoner-6
        caster-level: query-summoner-caster-level
        query-params:
          class: spellcasting/summoner
          ability-for: spellcasting-ability-for/summoner
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: spent
---

# Summoner

_Class_

![[rangoric-art/pictures/class-default.png|300]]

- **Hit Die** d8
- **[[rangoric-srd/rules/Base Attack Bonus|Attack Bonus]]** 3/4
- **[[rangoric-srd/rules/Saving Throws|Good Saves]]** Will
- **Skill Points** 2 + Int
- **Alignment** Any

There are those who take a different path when pursuing the arcane arts, reaching across the boundaries of the world to the far-flung planes to call forth all manner of creatures to do their bidding. Known as summoners, these arcane practitioners form close bonds with particular outsiders, known as eidolons, which increase in power along with their callers. In the end, summoners and their eidolons become linked, sharing shards of the same souls.

**Role**: Summoners spend much of their time exploring the arcane arts alongside their eidolons. While their power comes from within, they rely heavily on their eidolon companions in dangerous situations. While a summoner and his eidolon function as individuals, their true power lies in what they can accomplish together.

## Class Skills

The summoner’s class skills (and the key ability for each skill) are [[rangoric-srd/skills/Acrobatics|Acrobatics]] (Dex), [[rangoric-srd/skills/Emulation|Emulation]] (Cha), [[rangoric-srd/skills/Engineering|Engineering]] (Int), all [[rangoric-srd/skills/Knowledge|Knowledge skills]] (Int), and [[rangoric-srd/skills/Mysticism|Mysticism]] (Int).

**Table: The Summoner** ^table-the-summoner

| Level | Special                                                                                    | Spells per Day: 1st | Spells per Day: 2nd | Spells per Day: 3rd | Spells per Day: 4th | Spells per Day: 5th | Spells per Day: 6th |
| ----- | ------------------------------------------------------------------------------------------ | ------------------- | ------------------- | ------------------- | ------------------- | ------------------- | ------------------- |
| 1st   | Cantrips, eidolon, life link, _[[rangoric-srd/spells/Summon Monster I\|summon monster I]]_ | 1                   | —                   | —                   | —                   | —                   | —                   |
| 2nd   | Bond senses                                                                                | 2                   | —                   | —                   | —                   | —                   | —                   |
| 3rd   | _[[rangoric-srd/spells/Summon Monster II\|Summon monster II]]_                             | 3                   | —                   | —                   | —                   | —                   | —                   |
| 4th   | Shield ally                                                                                | 3                   | 1                   | —                   | —                   | —                   | —                   |
| 5th   | _[[rangoric-srd/spells/Summon Monster III\|Summon monster III]]_                           | 4                   | 2                   | —                   | —                   | —                   | —                   |
| 6th   | Maker's call                                                                               | 4                   | 3                   | —                   | —                   | —                   | —                   |
| 7th   | _[[rangoric-srd/spells/Summon Monster IV\|Summon monster IV]]_                             | 4                   | 3                   | 1                   | —                   | —                   | —                   |
| 8th   | Transposition                                                                              | 4                   | 4                   | 2                   | —                   | —                   | —                   |
| 9th   | _[[rangoric-srd/spells/Summon Monster V\|Summon monster V]]_                               | 5                   | 4                   | 3                   | —                   | —                   | —                   |
| 10th  | Aspect                                                                                     | 5                   | 4                   | 3                   | 1                   | —                   | —                   |
| 11th  | _[[rangoric-srd/spells/Summon Monster VI\|Summon monster VI]]_                             | 5                   | 4                   | 4                   | 2                   | —                   | —                   |
| 12th  | Greater shield ally                                                                        | 5                   | 5                   | 4                   | 3                   | —                   | —                   |
| 13th  | _[[rangoric-srd/spells/Summon Monster VII\|Summon monster VII]]_                           | 5                   | 5                   | 4                   | 3                   | 1                   | —                   |
| 14th  | Life bond                                                                                  | 5                   | 5                   | 4                   | 4                   | 2                   | —                   |
| 15th  | _[[rangoric-srd/spells/Summon Monster VIII\|Summon monster VIII]]_                         | 5                   | 5                   | 5                   | 4                   | 3                   | —                   |
| 16th  | Merge forms                                                                                | 5                   | 5                   | 5                   | 4                   | 3                   | 1                   |
| 17th  | _[[rangoric-srd/spells/Summon Monster IX\|Summon monster IX]]_                             | 5                   | 5                   | 5                   | 4                   | 4                   | 2                   |
| 18th  | Greater aspect                                                                             | 5                   | 5                   | 5                   | 5                   | 4                   | 3                   |
| 19th  | _[[rangoric-srd/spells/Gate\|Gate]]_                                                       | 5                   | 5                   | 5                   | 5                   | 5                   | 4                   |
| 20th  | Twin eidolon                                                                               | 5                   | 5                   | 5                   | 5                   | 5                   | 5                   |

**Table: Summoner Spells Known** ^table-summoner-spells-known

| Level | Spells Known: 0 | Spells Known: 1st | Spells Known: 2nd | Spells Known: 3rd | Spells Known: 4th | Spells Known: 5th | Spells Known: 6th |
| ----- | --------------- | ----------------- | ----------------- | ----------------- | ----------------- | ----------------- | ----------------- |
| 1st   | 4               | 2                 | —                 | —                 | —                 | —                 | —                 |
| 2nd   | 5               | 3                 | —                 | —                 | —                 | —                 | —                 |
| 3rd   | 6               | 4                 | —                 | —                 | —                 | —                 | —                 |
| 4th   | 6               | 4                 | 2                 | —                 | —                 | —                 | —                 |
| 5th   | 6               | 4                 | 3                 | —                 | —                 | —                 | —                 |
| 6th   | 6               | 4                 | 4                 | —                 | —                 | —                 | —                 |
| 7th   | 6               | 5                 | 4                 | 2                 | —                 | —                 | —                 |
| 8th   | 6               | 5                 | 4                 | 3                 | —                 | —                 | —                 |
| 9th   | 6               | 5                 | 4                 | 4                 | —                 | —                 | —                 |
| 10th  | 6               | 5                 | 5                 | 4                 | 2                 | —                 | —                 |
| 11th  | 6               | 6                 | 5                 | 4                 | 3                 | —                 | —                 |
| 12th  | 6               | 6                 | 5                 | 4                 | 4                 | —                 | —                 |
| 13th  | 6               | 6                 | 5                 | 5                 | 4                 | 2                 | —                 |
| 14th  | 6               | 6                 | 6                 | 5                 | 4                 | 3                 | —                 |
| 15th  | 6               | 6                 | 6                 | 5                 | 4                 | 4                 | —                 |
| 16th  | 6               | 6                 | 6                 | 5                 | 5                 | 4                 | 2                 |
| 17th  | 6               | 6                 | 6                 | 6                 | 5                 | 4                 | 3                 |
| 18th  | 6               | 6                 | 6                 | 6                 | 5                 | 4                 | 4                 |
| 19th  | 6               | 6                 | 6                 | 6                 | 5                 | 5                 | 4                 |
| 20th  | 6               | 6                 | 6                 | 6                 | 6                 | 5                 | 5                 |

## Class Features

All of the following are class features of the summoner.

**Weapon and Armor Proficiency**: Summoners are proficient with all simple weapons and light armor. A summoner can cast summoner spells while wearing light armor without incurring the normal arcane spell failure chance. Like any other arcane spellcaster, a summoner wearing medium or heavy armor, or using a shield, incurs a chance of arcane spell failure if the spell in question has a somatic component. A summoner still incurs the normal arcane spell failure chance for arcane spells granted by other classes. ^summoner-weapon-and-armor-proficiency

**Spells**: A summoner casts arcane spells drawn from the [[rangoric-srd/spells/Summoner Spell List|summoner spell list]]. He can cast any spell he knows without preparing it ahead of time. ^summoner-spells

To learn or cast a spell, a summoner must have a Charisma score equal to at least 10 + the spell level. The attack bonus of a summoner’s spell is the spell level + the summoner’s Charisma modifier.

A summoner can cast only a certain number of spells of each spell level each day. His base daily spell allotment is given on [[rangoric-srd/classes/Summoner#^table-the-summoner|Table: The Summoner]]. In addition, he gains bonus spells per day if he has a high Charisma score.

A summoner’s selection of spells is limited. A summoner begins play knowing four 0-level spells and two 1st-level spells of the summoner’s choice. At each new summoner level, he gains one or more new spells as indicated on [[rangoric-srd/classes/Summoner#^table-summoner-spells-known|Table: Summoner Spells Known]]. (Unlike spells per day, the number of spells a summoner knows is not affected by his Charisma score. The numbers on [[rangoric-srd/classes/Summoner#^table-summoner-spells-known|Table: Summoner Spells Known]] are fixed.)

Upon reaching 5th level, and at every third summoner level thereafter (8th, 11th, and so on), a summoner can choose to learn a new spell in place of one he already knows. In effect, the summoner “loses” the old spell in exchange for the new one. The new spell’s level must be the same as that of the spell being exchanged, and it must be at least 1 level lower than the highest-level summoner spell the summoner can cast. A summoner can swap out only a single spell at any given level and must choose whether or not to swap the spell at the same time that he gains new spells known.

A summoner doesn’t need to prepare his spells in advance. He can cast any spell he knows at any time, assuming he has not yet used up his allotment of spells per day for the level.

**Cantrips**: A summoner learns a number of cantrips, or 0-level spells, as noted on [[rangoric-srd/classes/Summoner#^table-summoner-spells-known|Table: Summoner Spells Known]]. These spells are cast like any other spell, but they do not consume any slots and may be used again. Cantrips prepared using other spell slots (due to metamagic feats, for example) consume spell slots as normal. ^summoner-cantrips

**Eidolon**: A summoner begins play with the ability to summon to his side a powerful outsider called an eidolon. The eidolon forms a link with the summoner, who forever after summons an aspect of the same creature. Each eidolon has a subtype, chosen when the eidolon is first summoned, that determines its origin and many of its abilities. An eidolon must be within one alignment step of the summoner who calls it (so a neutral good summoner can call a neutral, lawful good, or chaotic good eidolon) and can speak all of his languages. An eidolon is treated as a summoned creature, except it is not sent back to its home plane until reduced to a number of negative hit points equal to or greater than its Constitution score. In addition, due to its tie to its summoner, an eidolon can touch and attack creatures warded by [[rangoric-srd/spells/Protection from Evil|protection from evil]] and similar effects that prevent contact with summoned creatures. ^summoner-eidolon

A summoner can summon his eidolon in a ritual that takes 1 minute to perform. When summoned in this way, the eidolon’s hit points are unchanged from the last time it was summoned. The only exception to this is if the eidolon was slain, in which case it returns with half its normal hit points. The eidolon does not heal naturally. The eidolon remains until dismissed by the summoner (a standard action). If the eidolon is sent back to its home plane due to death, it cannot be summoned again until the following day. The eidolon cannot be sent back to its home plane by means of [[rangoric-srd/spells/Dispel Magic|dispel magic]], but spells such as _[[rangoric-srd/spells/Dismissal|dismissal]]_ and [[rangoric-srd/spells/Banishment|banishment]] function normally. If the summoner is unconscious, asleep, or killed, his eidolon is immediately banished.

The eidolon’s rules are under [[rangoric-srd/classes/Summoner#^summoner-eidolons|Eidolons]] below, its subtypes in [[rangoric-srd/class-options/eidolon-subtypes/Eidolon Subtypes|Eidolon Subtypes]] and its evolutions in [[rangoric-srd/classes/Summoner#^summoner-evolutions|Evolutions]]. The eidolon takes a form shaped by the summoner’s desires. The eidolon’s Hit Dice, saving throws, skills, feats, and abilities are tied to the summoner’s class level and increase as the summoner gains levels. In addition, each eidolon gains a pool of evolution points based on the summoner’s class level that can be used to give the eidolon different abilities and powers. Whenever the summoner gains a level, he must decide how these points are spent, and they are set until he gains another level of summoner.

The eidolon’s physical appearance is up to the summoner, but it always appears as some sort of fantastical creature appropriate to its subtype. This control is not fine enough to make the eidolon appear like a specific creature. The eidolon also bears a glowing rune that is identical to a rune that appears on the summoner’s forehead as long as the eidolon is summoned. While this rune can be hidden through mundane means, it cannot be concealed through magic that changes appearance, such as [[rangoric-srd/spells/Alter Self|alter self]] or _[[rangoric-srd/spells/Polymorph|polymorph]]_ (although _[[rangoric-srd/spells/Invisibility|invisibility]]_ does conceal it as long as the spell lasts).

**Life Link (Su)**: At 1st level, a summoner forms a close bond with his eidolon. Whenever the eidolon takes enough damage to send it back to its home plane, as a reaction to the damage, the summoner can sacrifice any number of hit points he has without using an action. Each hit point sacrificed in this way prevents 1 point of damage dealt to the eidolon. This can prevent the eidolon from being sent back to its home plane. ^summoner-life-link

In addition, the eidolon and the summoner must remain within 100 feet of one another for the eidolon to remain at full strength. If the eidolon is beyond 100 feet but closer than 1,000 feet, its current and maximum hit point totals are reduced by 50%. If the eidolon is more than 1,000 feet away but closer than 10,000 feet, its current and maximum hit point totals are reduced by 75%. If the eidolon is more than 10,000 feet away, it is immediately returned to its home plane. Current hit points lost in this way are not restored when the eidolon gets closer to its summoner, but its maximum hit point total does climb to the levels indicated and eventually returns to normal.

**_Summon Monster I (Sp)_**: At 1st level, a summoner can cast [[rangoric-srd/spells/Summon Monster I|summon monster I]] as a spell-like ability a number of times per day equal to 3 + his Charisma modifier. Drawing on this ability uses up the same power that the summoner uses to call his eidolon. As a result, he can use this ability only when his eidolon is not summoned. He can cast this spell as a standard action, and the creatures remain for 1 minute per level (instead of 1 round per level). At 3rd level, and every 2 levels thereafter, the power of this ability increases by 1 spell level, allowing him to summon more powerful creatures (to a maximum of [[rangoric-srd/spells/Summon Monster IX|summon monster IX]] at 17th level). At 19th level, this ability can be used as _[[rangoric-srd/spells/Gate|gate]]_ or [[rangoric-srd/spells/Summon Monster IX|summon monster IX]]. If used as _[[rangoric-srd/spells/Gate|gate]]_, the summoner must pay any required material components. A summoner cannot have more than one _summon monster_ or _[[rangoric-srd/spells/Gate|gate]]_ spell active in this way at one time. If this ability is used again, any existing _summon monster_ or _[[rangoric-srd/spells/Gate|gate]]_ from this spell-like ability immediately ends. These summon spells are considered to be part of the summoner’s spell list for the purposes of spell trigger and spell completion items. In addition, the summoner can expend uses of this ability to fulfill the construction requirements of any magic item he creates, so long as he can use this ability to cast the required spell. ^summoner-summon-monster

**Bond Senses (Su)**: At 2nd level, a summoner can, as a standard action, share the senses of his eidolon, hearing, seeing, smelling, tasting, and touching everything the eidolon does. He can use this ability a number of rounds per day equal to his summoner level. There is no maximum range to this effect, but the eidolon and the summoner must be on the same plane. The summoner can end this effect as a free action. ^summoner-bond-senses

**Shield Ally (Ex)**: At 4th level, whenever a summoner is within his eidolon’s reach, the summoner gains a +2 shield bonus to his Armor Class and a +2 circumstance bonus on his defenses. This bonus does not apply if the eidolon is grappled, helpless, paralyzed, stunned, or unconscious. ^summoner-shield-ally

**Maker’s Call (Su)**: At 6th level, as a standard action, a summoner can call his eidolon to his side. This functions as [[rangoric-srd/spells/Dimension Door|dimension door]], using the summoner’s caster level. When this ability is used, the eidolon appears adjacent to the summoner (or as close as possible if all adjacent spaces are occupied). If the eidolon is out of range, the ability is wasted. The summoner can use this ability once per day at 6th level, plus one additional time per day for every four levels beyond 6th. ^summoner-makers-call

**Transposition (Su)**: At 8th level, a summoner can use his [[rangoric-srd/classes/Summoner#^summoner-makers-call|maker’s call]] ability to swap locations with his eidolon. If the eidolon occupies more squares than the summoner, the summoner can appear in any square occupied by the eidolon. The eidolon must occupy the square that was occupied by the summoner if able, or as close as possible if it is not able. ^summoner-transposition

**Aspect (Su)**: At 10th level, a summoner can divert up to 2 points from his eidolon’s evolution pool to add evolutions to himself. He cannot select any evolution that the eidolon could not possess, and he must be able to meet the requirements as well (except for subtype requirements, so long as his eidolon meets the subtype requirement). He cannot select the [[rangoric-srd/class-options/evolutions/Ability Increase (Evolution)|ability increase]] evolution through this ability. Any points spent in this way are taken from the eidolon’s evolution pool (reducing the total number available to the eidolon). The summoner can change the evolutions granted by these points anytime he can change the eidolon’s evolutions. ^summoner-aspect

**Greater Shield Ally (Su)**: At 12th level, whenever an ally is within reach of the summoner’s eidolon, the ally gains a +2 shield bonus to its Armor Class and a +2 circumstance bonus on its defenses. If this ally is the summoner, these bonuses increase to +4. This bonus does not apply if the eidolon is grappled, helpless, paralyzed, stunned, or unconscious. ^summoner-greater-shield-ally

**Life Bond (Su)**: At 14th level, the summoner’s life becomes linked to his eidolon’s. As long as the eidolon has 1 or more hit points, the summoner is protected from harm. Damage in excess of that which would reduce the summoner to 0 hit points is instead transferred to the eidolon. This damage is transferred 1 point at a time, meaning that as soon as the eidolon is reduced to a number of negative hit points equal to its Constitution score, all excess damage remains with the summoner. Effects that cause death but don’t deal damage are unaffected by this ability. This ability does not affect spells such as [[rangoric-srd/spells/Baleful Polymorph|baleful polymorph]], [[rangoric-srd/spells/Flesh to Stone|flesh to stone]], [[rangoric-srd/spells/Imprisonment|imprisonment]], or other spells that don’t deal damage. ^summoner-life-bond

**Merge Forms (Su)**: At 16th level, as a full action, a summoner can touch his eidolon and the two can merge forms. This transformation includes all of the summoner’s gear. While merged in this way, the summoner is protected from harm and cannot be the target of spells or effects. All effects and spells currently targeting the summoner are suspended until the summoner emerges from the eidolon (although durations continue to expire). ^summoner-merge-forms

The summoner can cast spells while inside the eidolon by taking control of the eidolon for the duration of the casting. Any material components used for these spells are taken from the summoner’s gear, even though they are otherwise inaccessible. The summoner can direct all of the eidolon’s actions while merged, can perceive through its senses, and can speak through its voice.

The summoner can use this ability for a number of rounds per day equal to his summoner level. He can end this effect at any time as a swift action. The summoner emerges in a square adjacent to the eidolon if able. If the eidolon is returned to its home plane while the summoner is merged with it, the summoner is immediately ejected, takes 4d6 points of damage, and is stunned for 1 round.

**Greater Aspect (Su)**: At 18th level, a summoner can divert more of his eidolon’s evolutions to himself. This ability functions as the [[rangoric-srd/classes/Summoner#^summoner-aspect|aspect]] ability, but the maximum number of evolution points the summoner can divert increases to 6. In addition, the eidolon loses 1 point from its evolution pool for every 2 points (or fraction thereof) diverted to the summoner instead of losing 1 point from the evolution pool for each point diverted. ^summoner-greater-aspect

**Twin Eidolon (Su)**: At 20th level, a summoner and his eidolon share a true connection. As a standard action, the summoner can assume the shape of his eidolon, copying all of its evolutions, form, and abilities. His Strength, Dexterity, and Constitution scores change to match the base scores of his eidolon. He can choose to have any gear that he carries become absorbed by his new form, as with spells from the [[rangoric-srd/spells/Schools of Magic#^polymorph|polymorph]] subschool. Items with continuous effects continue to function while absorbed in this way. The summoner loses his natural attacks and all ancestry traits (except bonus feats, skills, and languages) in favor of the abilities granted by his eidolon’s evolutions. The summoner retains all of his class features. The summoner can keep this form for a number of minutes per day equal to his summoner level. This duration does not need to be consecutive, but it must be spent in 1-minute increments. The summoner can end this effect as a free action. ^summoner-twin-eidolon

**Archetypes**: A summoner can take one or more [[rangoric-srd/class-options/archetypes/Archetypes|archetypes]], which replace some of the class features above with others. The summoner’s archetypes, with what each replaces: ^summoner-archetypes

![[rangoric-srd/class-options/archetypes/Archetypes Index.base#Summoner]]

**Class Bonuses**: Members of some ancestries gain a [[rangoric-srd/ancestries/PC Ancestries#^class-bonuses|class bonus]] for each level they have in this class. The summoner’s class bonuses, by ancestry: ^summoner-class-bonuses

![[rangoric-srd/ancestries/class-bonuses/Class Bonuses.base#Summoner]]

### Eidolons

An eidolon’s abilities are determined by the summoner’s level and by the choices made using its evolution pool. [[rangoric-srd/classes/Summoner#^table-eidolon-base-statistics|Table: Eidolon Base Statistics]] determines many of the base statistics of the eidolon. Each eidolon possesses a base form that modifies these base statistics. Eidolons are outsiders for the purpose of determining which spells affect them. ^summoner-eidolons

**Class Level**: This is the character’s summoner level.

**HD**: This is the total number of 10-sided (d10) Hit Dice the eidolon possesses, each of which gains a Constitution modifier, as normal.

**BAB**: This is the eidolon’s base attack bonus. An eidolon’s base attack bonus is equal to its Hit Dice. Eidolons do not gain additional attacks using their natural weapons for a high base attack bonus.

**Good Saves and Poor Save**: These are the eidolon’s base saving throw bonuses. An eidolon possesses two good saving throws and one poor saving throw, determined by the creature’s base form.

**Skills**: This lists the eidolon’s total skill ranks. An eidolon can assign skill ranks to any skill, but it must possess the appropriate appendages to use some skills. Eidolons with Intelligence scores above the base value modify these totals as normal (an eidolon gains a number of skill ranks equal to 6 + its Intelligence modifier per Hit Die). An eidolon cannot have more ranks in a skill than it has Hit Dice. Eidolon skill ranks are set once chosen, even if the creature’s evolutions change when the summoner gains a new level.

**Feats**: This is the total number of feats possessed by an eidolon. Eidolons can select any feat they qualify for, but they must possess the appropriate appendages to use some feats. Eidolon feats are set once chosen, even if the creature changes when the summoner gains a new level. If, due to such changes, the eidolon no longer qualifies for a feat, the feat has no effect until the eidolon once again qualifies for the feat.

**Armor Bonus**: The number noted here is the eidolon’s base total armor bonus. This bonus can be split between an armor bonus and a natural armor bonus, as decided by the summoner. This number is modified by the eidolon’s base form and some options available through its evolution pool. An eidolon cannot wear armor of any kind, as the armor interferes with the summoner’s connection to the eidolon.

**Str/Dex Bonus**: Add this modifier to the eidolon’s Strength and Dexterity scores, which are determined by its base form. Some options available through the eidolon’s evolution pool might modify these scores.

**Evolution Pool**: The value given in this column is the total number of points in the eidolon’s evolution pool. Points in this pool can be spent on a wide variety of modifications and upgrades that add new abilities, attacks, and powers to the eidolon. Whenever the summoner gains a level, the number of points in this pool increases and the summoner can spend these points to change the abilities of the eidolon. These choices are not set—the summoner can change them whenever he gains a level (and through the _[[rangoric-srd/spells/Transmogrify|transmogrify]]_ spell).

**Max. Attacks**: This indicates the maximum number of attacks that the eidolon is allowed to possess at the given level. If the eidolon is at its maximum, it cannot take evolutions that grant additional attacks. Attacks made with weapons, including those granted by a high base attack bonus, are counted against this maximum.

**Special**: This includes a number of abilities gained by all eidolons as they increase in power (see the table below). Each of these bonuses is described below. The eidolon’s [[rangoric-srd/class-options/companion-features/Link (Companion Feature)|link]], [[rangoric-srd/class-options/companion-features/Share Spells (Companion Feature)|share spells]], [[rangoric-srd/class-options/companion-features/Evasion (Companion Feature)|evasion]], [[rangoric-srd/class-options/companion-features/Ability Score Increase (Companion Feature)|ability score increase]], [[rangoric-srd/class-options/companion-features/Devotion (Companion Feature)|devotion]], [[rangoric-srd/class-options/companion-features/Multiattack (Companion Feature)|multiattack]] and [[rangoric-srd/class-options/companion-features/Improved Evasion (Companion Feature)|improved evasion]] are its versions of an animal companion’s [[rangoric-srd/class-options/animal-companions/Animal Companions#^companion-features|companion features]], worded for the eidolon below.

**Darkvision (Ex)**: The eidolon has [[rangoric-srd/rules/Special Abilities and Conditions#Darkvision|darkvision]] with a range of 60 feet.

**Link (Ex)**: A summoner and his eidolon share a mental link that allows for communication across any distance (as long as they are on the same plane). This communication is a free action, allowing the summoner to give orders to his eidolon at any time. In addition, magic items interfere with the summoner’s connection to his eidolon. As a result, the summoner and his eidolon share magic item slots. For example, if the summoner is wearing a ring, his eidolon can wear no more than one ring. In case of a conflict, the items worn by the summoner remain active, and those used by the eidolon become dormant. The eidolon must possess the appropriate appendages to use a magic item. ^eidolon-link

**Share Spells (Ex)**: The summoner can cast a spell with a target of “you” on his eidolon (as a spell with a range of touch) instead of on himself. A summoner can cast spells on his eidolon even if the spells normally do not affect creatures of the eidolon’s type (outsider). Spells cast in this way must come from the summoner spell list. This ability does not allow the eidolon to share abilities that are not spells, even if they function like spells. ^eidolon-share-spells

**[[rangoric-srd/rules/Special Abilities and Conditions#Evasion and Improved Evasion|Evasion]] (Ex)**: If the eidolon is subjected to an attack against its Reflex Defense that normally deals half damage on a miss, it takes no damage on a miss. ^eidolon-evasion

**Ability Score Increase (Ex)**: The eidolon adds 1 to one of its ability scores. ^eidolon-ability-score-increase

**Devotion (Ex)**: An eidolon gains a +4 morale bonus on Will Defense against enchantment spells and effects. ^eidolon-devotion

**[[rangoric-srd/feats/Multiattack|Multiattack]]**: An eidolon gains [[rangoric-srd/feats/Multiattack|Multiattack]] as a bonus feat if it has three or more natural attacks and does not already have that feat. If it does not have the requisite three or more natural attacks (or it is reduced to fewer than three attacks), the eidolon instead gains a second attack with one of its natural weapons, albeit at a –5 penalty. If the eidolon later gains three or more natural attacks, it loses this additional attack and instead gains [[rangoric-srd/feats/Multiattack|Multiattack]]. ^eidolon-multiattack

**Improved Evasion (Ex)**: When subjected to an attack against its Reflex Defense that deals half damage on a miss, an eidolon takes no damage on a miss and only half damage on a hit. ^eidolon-improved-evasion

**Table: Eidolon Base Statistics** ^table-eidolon-base-statistics

| Class Level | HD  | BAB | Good Saves | Poor Save | Skills | Feats | Armor Bonus | Str/Dex Bonus | Evolution Pool | Max. Attacks | Special                        |
| ----------- | --- | --- | ---------- | --------- | ------ | ----- | ----------- | ------------- | -------------- | ------------ | ------------------------------ |
| 1st         | 1   | +1  | +2         | +0        | 4      | 1     | +0          | +0            | 1              | 3            | Darkvision, link, share spells |
| 2nd         | 2   | +2  | +3         | +0        | 8      | 1     | +2          | +1            | 2              | 3            | Evasion                        |
| 3rd         | 3   | +3  | +3         | +1        | 12     | 2     | +2          | +1            | 3              | 3            | —                              |
| 4th         | 3   | +3  | +3         | +1        | 12     | 2     | +2          | +1            | 3              | 4            | —                              |
| 5th         | 4   | +4  | +4         | +1        | 16     | 2     | +4          | +2            | 4              | 4            | Ability score increase         |
| 6th         | 5   | +5  | +4         | +1        | 20     | 3     | +4          | +2            | 5              | 4            | Devotion                       |
| 7th         | 6   | +6  | +5         | +2        | 24     | 3     | +6          | +3            | 6              | 4            | —                              |
| 8th         | 6   | +6  | +5         | +2        | 24     | 3     | +6          | +3            | 6              | 4            | —                              |
| 9th         | 7   | +7  | +5         | +2        | 28     | 4     | +6          | +3            | 7              | 5            | Multiattack                    |
| 10th        | 8   | +8  | +6         | +2        | 32     | 4     | +8          | +4            | 8              | 5            | Ability score increase         |
| 11th        | 9   | +9  | +6         | +3        | 36     | 5     | +8          | +4            | 9              | 5            | —                              |
| 12th        | 9   | +9  | +6         | +3        | 36     | 5     | +10         | +5            | 9              | 5            | —                              |
| 13th        | 10  | +10 | +7         | +3        | 40     | 5     | +10         | +5            | 10             | 5            | —                              |
| 14th        | 11  | +11 | +7         | +3        | 44     | 6     | +10         | +5            | 11             | 6            | Improved evasion               |
| 15th        | 12  | +12 | +8         | +4        | 48     | 6     | +12         | +6            | 12             | 6            | Ability score increase         |
| 16th        | 12  | +12 | +8         | +4        | 48     | 6     | +12         | +6            | 12             | 6            | —                              |
| 17th        | 13  | +13 | +8         | +4        | 52     | 7     | +14         | +7            | 13             | 6            | —                              |
| 18th        | 14  | +14 | +9         | +4        | 56     | 7     | +14         | +7            | 14             | 6            | —                              |
| 19th        | 15  | +15 | +9         | +5        | 60     | 8     | +14         | +7            | 15             | 7            | —                              |
| 20th        | 15  | +15 | +9         | +5        | 60     | 8     | +16         | +8            | 15             | 7            | —                              |

**Eidolon Skills**: The following skills are class skills for eidolons: [[rangoric-srd/skills/Deception|Deception]] (Cha), [[rangoric-srd/skills/Investigation|Investigation]] (Int), [[rangoric-srd/skills/Perception|Perception]] (Wis), [[rangoric-srd/skills/Sense Motive|Sense Motive]] (Wis), [[rangoric-srd/skills/Stealth|Stealth]] (Dex), and [[rangoric-srd/skills/Theology|Theology]] (Int). In addition, at 1st level, the summoner can choose four additional skills to be class skills for his eidolon. Note that eidolons with a fly speed gain [[rangoric-srd/skills/Acrobatics|Acrobatics]] (Dex) as a free class skill, even if they do not gain a fly speed until a later level. ^summoner-eidolon-skills

**Eidolons and Alignment**: Generally, the summoner controls the actions of his eidolon, even during combat, either through verbal commands or through the link ability, but this does not mean that the eidolon is a puppet that follows every command without question. Eidolons have been known to refuse actions that are against their ethoses or alignments (subject to the GM’s discretion) and are quick to chide the summoner about such requests. In addition, should the action of the summoner cause a shift in alignment such that the summoner’s alignment is more than one step away from the eidolon’s, the eidolon refuses the call of the summoner (although the summoner can still use his [[rangoric-srd/classes/Summoner#^summoner-summon-monster|summon monster]] class feature). If the summoner manages to restore his alignment, the eidolon returns to his service.

**Eidolon Subtypes**: The first time a summoner calls his eidolon, he must decide on its subtype. The eidolon’s subtype determines a number of its base statistics and abilities, as well as its overall look and theme. The subtype also determines what sort of evolutions the summoner can select for his eidolon using the evolution pool. Once the choice of subtype is made, it cannot be changed. ^summoner-eidolon-subtypes

As a summoner gains levels, his eidolon gains specific evolutions based on its subtype. Each subtype entry below includes the following information.

**Name**: This is the name of the eidolon’s subtype. The eidolon gains this as a subtype, but unless otherwise noted, it does not gain any of the features, abilities, or weaknesses of that subtype.

**Description**: This gives a basic overview of eidolons of this subtype, including general guidelines on appearance and personality.

**Alignment**: The eidolon is a creature of this alignment. If its alignment is chaotic, evil, lawful, or good, it gains that subtype.

**Base Form**: Eidolons of some subtypes are restricted in their choice of base form. Restrictions are spelled out here. The evolutions listed here are gained automatically, and do not cost points from the eidolon’s evolution pool.

**Base Evolutions**: This describes the base evolutions possessed by all eidolons of this subtype. Following the entry is a list of evolutions gained as the summoner gains levels; these evolutions are gained automatically, and do not cost points from the eidolon’s evolution pool. In some cases, eidolons of certain subtypes will gain abilities that are not evolutions. Unless otherwise noted, such abilities function as described in [[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities|Types, Subtypes, and Special Abilities]].

The subtypes are in [[rangoric-srd/class-options/eidolon-subtypes/Eidolon Subtypes|Eidolon Subtypes]], one note each: [[rangoric-srd/class-options/eidolon-subtypes/Agathion Eidolon|agathion]], [[rangoric-srd/class-options/eidolon-subtypes/Angel Eidolon|angel]], [[rangoric-srd/class-options/eidolon-subtypes/Archon Eidolon|archon]], [[rangoric-srd/class-options/eidolon-subtypes/Azata Eidolon|azata]], [[rangoric-srd/class-options/eidolon-subtypes/Daemon Eidolon|daemon]], [[rangoric-srd/class-options/eidolon-subtypes/Demon Eidolon|demon]], [[rangoric-srd/class-options/eidolon-subtypes/Devil Eidolon|devil]], [[rangoric-srd/class-options/eidolon-subtypes/Div Eidolon|div]], [[rangoric-srd/class-options/eidolon-subtypes/Elemental Eidolon|elemental]], [[rangoric-srd/class-options/eidolon-subtypes/Inevitable Eidolon|inevitable]], [[rangoric-srd/class-options/eidolon-subtypes/Protean Eidolon|protean]], and [[rangoric-srd/class-options/eidolon-subtypes/Psychopomp Eidolon|psychopomp]].

**Base Forms**: Each eidolon has one of three base forms that determines its starting size, speed, AC, attacks, and ability scores. All natural attacks are made using the eidolon’s full base attack bonus unless otherwise noted (such as in the case of secondary attacks). An eidolon’s attacks add the eidolon’s Strength modifier to the damage rolls, unless the eidolon has only one attack, in which case the attack adds 1-1/2 times the eidolon’s Strength modifier. ^summoner-base-forms

Alternatively, any one of these base forms can be used to make a Small eidolon. If the eidolon is Small, it gains a +2 bonus to Dexterity. It takes a –4 penalty to Strength and a –2 penalty to Constitution. It also has a +1 size bonus to AC and on attack rolls, a –1 penalty on combat maneuver checks and to CMD, a +2 bonus on Acrobatics checks to fly, and a +4 bonus on Stealth checks. Reduce the damage of all of its attacks by one step (for example, 1d6 becomes 1d4, and 1d4 becomes 1d3). If this choice is made, the eidolon can be made Medium whenever the summoner can change the eidolon’s evolution pool (which causes it to lose these modifiers for being Small). Likewise, a Medium eidolon can be made Small whenever the summoner can change the eidolon’s evolution pool.

**Biped**: **Size** Medium; **Speed** 30 ft.; **AC** +2 natural armor; **Saves** Fort (good), Ref (poor), Will (good); **Attack** 2 claws (1d4); **Ability Scores** Str 16, Dex 12, Con 13, Int 7, Wis 10, Cha 11.

**Quadruped**: **Size** Medium; **Speed** 40 ft.; **AC** +2 natural armor; **Saves** Fort (good), Ref (good), Will (poor); **Attack** bite (1d6); **Ability Scores** Str 14, Dex 14, Con 13, Int 7, Wis 10, Cha 11.

**Serpentine**: **Size** Medium; **Speed** 20 ft., climb 20 ft.; **AC** +2 natural armor; **Saves** Fort (poor), Ref (good), Will (good); **Attack** bite (1d6), tail slap (1d6); **Ability Scores** Str 12, Dex 16, Con 13, Int 7, Wis 10, Cha 11.

**Aquatic Base Form**: The eidolon can also take the [[rangoric-srd/classes/Summoner#^summoner-aquatic-base-form|aquatic base form]] (2026-11-10). It uses that form’s starting statistics but not its free evolutions: as with the base forms above, the eidolon’s subtype gives its base evolutions. ^summoner-subtype-aquatic-base-form

### Eidolon Without a Subtype

Instead of choosing a subtype, a summoner can call an eidolon without one (2026-12-02). Such an eidolon has the same alignment as the summoner that calls it, uses [[rangoric-srd/classes/Summoner#^table-eidolon-without-a-subtype|Table: Eidolon Without a Subtype]] in place of [[rangoric-srd/classes/Summoner#^table-eidolon-base-statistics|Table: Eidolon Base Statistics]], takes one of the base forms below with their free evolutions, and ignores evolutions’ subtype requirements. ^summoner-eidolon-without-a-subtype

**Table: Eidolon Without a Subtype** ^table-eidolon-without-a-subtype

| Class Level | HD  | BAB | Good Saves | Poor Save | Skills | Feats | Armor Bonus | Str/Dex Bonus | Evolution Pool | Max. Attacks | Special                        |
| ----------- | --- | --- | ---------- | --------- | ------ | ----- | ----------- | ------------- | -------------- | ------------ | ------------------------------ |
| 1st         | 1   | +1  | +2         | +0        | 4      | 1     | +0          | +0            | 3              | 3            | Darkvision, link, share spells |
| 2nd         | 2   | +2  | +3         | +0        | 8      | 1     | +2          | +1            | 4              | 3            | Evasion                        |
| 3rd         | 3   | +3  | +3         | +1        | 12     | 2     | +2          | +1            | 5              | 3            | —                              |
| 4th         | 3   | +3  | +3         | +1        | 12     | 2     | +2          | +1            | 7              | 4            | —                              |
| 5th         | 4   | +4  | +4         | +1        | 16     | 2     | +4          | +2            | 8              | 4            | Ability score increase         |
| 6th         | 5   | +5  | +4         | +1        | 20     | 3     | +4          | +2            | 9              | 4            | Devotion                       |
| 7th         | 6   | +6  | +5         | +2        | 24     | 3     | +6          | +3            | 10             | 4            | —                              |
| 8th         | 6   | +6  | +5         | +2        | 24     | 3     | +6          | +3            | 11             | 4            | —                              |
| 9th         | 7   | +7  | +5         | +2        | 28     | 4     | +6          | +3            | 13             | 5            | Multiattack                    |
| 10th        | 8   | +8  | +6         | +2        | 32     | 4     | +8          | +4            | 14             | 5            | Ability score increase         |
| 11th        | 9   | +9  | +6         | +3        | 36     | 5     | +8          | +4            | 15             | 5            | —                              |
| 12th        | 9   | +9  | +6         | +3        | 36     | 5     | +10         | +5            | 16             | 5            | —                              |
| 13th        | 10  | +10 | +7         | +3        | 40     | 5     | +10         | +5            | 17             | 5            | —                              |
| 14th        | 11  | +11 | +7         | +3        | 44     | 6     | +10         | +5            | 19             | 6            | Improved evasion               |
| 15th        | 12  | +12 | +8         | +4        | 48     | 6     | +12         | +6            | 20             | 6            | Ability score increase         |
| 16th        | 12  | +12 | +8         | +4        | 48     | 6     | +12         | +6            | 21             | 6            | —                              |
| 17th        | 13  | +13 | +8         | +4        | 52     | 7     | +14         | +7            | 22             | 6            | —                              |
| 18th        | 14  | +14 | +9         | +4        | 56     | 7     | +14         | +7            | 23             | 6            | —                              |
| 19th        | 15  | +15 | +9         | +5        | 60     | 8     | +14         | +7            | 25             | 7            | —                              |
| 20th        | 15  | +15 | +9         | +5        | 60     | 8     | +16         | +8            | 26             | 7            | —                              |

These base forms also note any free evolutions that base form possesses. The bonuses from these free evolutions are already factored into the starting statistics.

**Quadruped**: **Size** Medium; **Speed** 40 ft.; **AC** +2 natural armor; **Saves** Fort (good), Ref (good), Will (bad); **Attack** bite (1d6); **Ability Scores** Str 14, Dex 14, Con 13, Int 7, Wis 10, Cha 11; **Free Evolutions** [[rangoric-srd/class-options/evolutions/Bite (Evolution)|bite]], [[rangoric-srd/class-options/evolutions/Limbs (Evolution)|limbs (legs) (2)]].

**Biped**: **Size** Medium; **Speed** 30 ft.; **AC** +2 natural armor; **Saves** Fort (good), Ref (bad), Will (good); **Attack** 2 claws (1d4); **Ability Scores** Str 16, Dex 12, Con 13, Int 7, Wis 10, Cha 11; **Free Evolutions** [[rangoric-srd/class-options/evolutions/Claws (Evolution)|claws]], [[rangoric-srd/class-options/evolutions/Limbs (Evolution)|limbs (arms)]], [[rangoric-srd/class-options/evolutions/Limbs (Evolution)|limbs (legs)]].

**Serpentine**: **Size** Medium; **Speed** 20 ft., climb 20 ft.; **AC** +2 natural armor; **Saves** Fort (bad), Ref (good), Will (good); **Attack** bite (1d6), tail slap (1d6); **Ability Scores** Str 12, Dex 16, Con 13, Int 7, Wis 10, Cha 11; **Free Evolutions** [[rangoric-srd/class-options/evolutions/Bite (Evolution)|bite]], [[rangoric-srd/class-options/evolutions/Climb (Evolution)|climb]], [[rangoric-srd/class-options/evolutions/Reach (Evolution)|reach (bite)]], [[rangoric-srd/class-options/evolutions/Tail (Evolution)|tail]], [[rangoric-srd/class-options/evolutions/Tail Slap (Evolution)|tail slap]].

**Aquatic Base Form**: A fourth base form, aquatic, is available to eidolons in addition to the biped, quadruped, and serpentine base forms. The aquatic base form follows all of the normal rules for base forms and can select the [[rangoric-srd/class-options/evolutions/Mount (Evolution)|mount]] evolution. ^summoner-aquatic-base-form

**Aquatic**: **Size** Medium; **Speed** 20 ft., swim 40 ft.; **AC** +4 natural armor; **Saves** Fort (good), Ref (good), Will (bad); **Attack** bite (1d6); **Ability Scores** Str 16, Dex 12, Con 13, Int 7, Wis 10, Cha 11; **Free Evolutions** [[rangoric-srd/class-options/evolutions/Bite (Evolution)|bite]], [[rangoric-srd/class-options/evolutions/Improved Natural Armor (Evolution)|improved natural armor]], [[rangoric-srd/class-options/evolutions/Gills (Evolution)|gills]], [[rangoric-srd/class-options/evolutions/Swim (Evolution)|swim (2)]].

### Evolutions

Each eidolon gains a number of evolution points that can be spent to give the eidolon new abilities, powers, and other upgrades. These abilities, called evolutions, can be changed whenever the summoner gains a new level, but they are otherwise set. Some evolutions require that the eidolon have a specific base form or the summoner be of a specific level before they can be chosen. A number of evolutions grant the eidolon additional natural attacks. Natural attacks listed as primary are made using the eidolon’s full base attack bonus and add the eidolon’s Strength modifier on damage rolls. Natural attacks listed as secondary are made using the eidolon’s base attack bonus – 5 and add 1/2 the eidolon’s Strength modifier on damage rolls (if positive). If the eidolon has only a single natural attack, the attack is made using its full base attack bonus, and it adds 1-1/2 times its Strength modifier on damage rolls made with that attack, regardless of the attack’s type. ^summoner-evolutions

Evolutions are grouped by their cost in evolution points. Evolution points cannot be saved. All of the points must be spent whenever the summoner gains a level. Unless otherwise noted, each evolution can be selected only once.

The evolutions are in [[rangoric-srd/class-options/evolutions/Evolutions|Evolutions]], one note each:

![[rangoric-srd/class-options/evolutions/Evolutions#Summoner Evolutions]]

### Eidolon Models

Examples, not rules of their own, for the summoner’s eidolon (2026-11-10).

An eidolon can look like almost anything its summoner desires. Eidolon models are pre-built examples of base forms and evolutions that provide an easy guide to building an eidolon with a specific appearance or theme. ^summoner-eidolon-models

Using a model does not change the eidolon’s type or give it special abilities unavailable to other eidolons—it is basically a shortcut to allow a player or GM to quickly create an eidolon with a specific look in mind. Each model states the total number of evolution points required to build a complete eidolon with that model; in many cases this build requires most of the summoner’s evolution points, so only a more powerful summoner’s eidolon is a close approximation of the intended creature. For a low-level summoner, some of the eidolon’s features (such as extra hydra heads) may be cosmetic until he gains evolution points to spend.

The **Base Form** lists the eidolon’s recommended base form for that model. **Primary Evolutions** are a list of recommended evolutions to choose when you start building an eidolon with that model. **Additional Evolutions** are a list of other evolutions to complete the modeled eidolon’s form and abilities.

**Aboleth** (25 points): The eidolon looks like an aberrant aquatic creature such as an aboleth. **Base Form** aquatic; **Primary Evolutions** [[rangoric-srd/class-options/evolutions/Reach (Evolution)|reach]] (tentacles), [[rangoric-srd/class-options/evolutions/Tentacle (Evolution)|tentacles]] (2); **Secondary Evolutions** [[rangoric-srd/class-options/evolutions/Basic Magic (Evolution)|basic magic]] (_[[rangoric-srd/spells/Ghost Sound|ghost sound]]_), [[rangoric-srd/class-options/evolutions/Large (Evolution)|huge]], [[rangoric-srd/class-options/evolutions/Large (Evolution)|large]], [[rangoric-srd/class-options/evolutions/Major Magic (Evolution)|major magic]] (_[[rangoric-srd/spells/Minor Image|minor image]]_), [[rangoric-srd/class-options/evolutions/Minor Magic (Evolution)|minor magic]] (_[[rangoric-srd/spells/Silent Image|silent image]]_), [[rangoric-srd/class-options/evolutions/Tentacle (Evolution)|tentacles]] (2), [[rangoric-srd/class-options/evolutions/Ultimate Magic (Evolution)|ultimate magic]] (_[[rangoric-srd/spells/Major Image|major image]]_).

**Angel** (24 points): The eidolon looks like a celestial being such as an angel, archon, or azata. Angel eidolons usually appear as beautiful humanoids with large, feathered wings. **Base Form** biped; **Primary Evolutions** [[rangoric-srd/class-options/evolutions/Resistance (Evolution)|resistance]] (fire or electricity), [[rangoric-srd/class-options/evolutions/Weapon Training (Evolution)|weapon training]]; **Secondary Evolutions** [[rangoric-srd/class-options/evolutions/Basic Magic (Evolution)|basic magic]] (_[[rangoric-srd/spells/Stabilize (Spell)|stabilize]]_), [[rangoric-srd/class-options/evolutions/Damage Reduction (Evolution)|damage reduction]] (evil), [[rangoric-srd/class-options/evolutions/Flight (Evolution)|flight]], [[rangoric-srd/class-options/evolutions/Immunity (Evolution)|immunity]] (acid or cold), [[rangoric-srd/class-options/evolutions/Major Magic (Evolution)|major magic]] (_[[rangoric-srd/spells/Cure Moderate Wounds|cure moderate wounds]]_ or _[[rangoric-srd/spells/Invisibility|invisibility]]_), [[rangoric-srd/class-options/evolutions/Minor Magic (Evolution)|minor magic]] (_[[rangoric-srd/spells/Cure Light Wounds|cure light wounds]]_ or _[[rangoric-srd/spells/Detect Evil|detect evil]]_), [[rangoric-srd/class-options/evolutions/Spell Resistance (Evolution)|spell resistance]], [[rangoric-srd/class-options/evolutions/Ultimate Magic (Evolution)|ultimate magic]] (_[[rangoric-srd/spells/Cure Serious Wounds|cure serious wounds]]_, _[[rangoric-srd/spells/Daylight|daylight]]_, or _[[rangoric-srd/spells/Tongues|tongues]]_) or _[[rangoric-srd/spells/Dimension Door|dimension door]]_.

**Behir** (24 points): This model creates a multi-legged, reptilian eidolon that looks like a behir. **Base Form** quadruped; **Primary Evolutions** [[rangoric-srd/class-options/evolutions/Climb (Evolution)|climb]], [[rangoric-srd/class-options/evolutions/Limbs (Evolution)|limbs]] (legs); **Secondary Evolutions** [[rangoric-srd/class-options/evolutions/Breath Weapon (Evolution)|breath weapon]] (electricity), [[rangoric-srd/class-options/evolutions/Grab (Evolution)|grab]] (bite), [[rangoric-srd/class-options/evolutions/Immunity (Evolution)|immunity]] (electricity), [[rangoric-srd/class-options/evolutions/Large (Evolution)|large]], [[rangoric-srd/class-options/evolutions/Limbs (Evolution)|limbs]] (legs, 3), [[rangoric-srd/class-options/evolutions/Swallow Whole (Evolution)|swallow whole]].

**Bodyguard** (11 points): The eidolon looks like a humanoid warrior. The natural armor of a bodyguard eidolon appears to be a suit of metal plate, though this armor is actually part of the eidolon’s body. Bodyguard eidolons are normally trained in a variety of dangerous weapons. **Base Form** biped; **Primary Evolutions** [[rangoric-srd/class-options/evolutions/Improved Natural Armor (Evolution)|improved natural armor]], [[rangoric-srd/class-options/evolutions/Weapon Training (Evolution)|weapon training]]; **Secondary Evolutions** [[rangoric-srd/class-options/evolutions/Ability Increase (Evolution)|ability increase]] (Strength), [[rangoric-srd/class-options/evolutions/Fast Healing (Evolution)|fast healing]], [[rangoric-srd/class-options/evolutions/Weapon Training (Evolution)|weapon training]] (martial).

**Centaur** (13 points): The eidolon has the upper torso of a humanoid and the lower body of a quadruped (such as a horse). A centaur eidolon’s upper humanoid torso is smaller than its quadrupedal body. As a result, it wields weapons as if it were one size category smaller than its actual size (Medium for most centaur eidolons). The centaur model can also be used to create a lamia (a centaur eidolon with the upper body of a woman and the lower body of a lion) by replacing the hooves evolution with claws and taking basic magic (_[[rangoric-srd/spells/Touch of Fatigue|touch of fatigue]]_), minor magic (_[[rangoric-srd/spells/Ventriloquism|ventriloquism]]_), major magic (_[[rangoric-srd/spells/Daze Monster|daze monster]]_), and ultimate magic (_[[rangoric-srd/spells/Major Image|major image]]_), resulting in a 23-point model. **Base Form** quadruped; **Primary Evolutions** [[rangoric-srd/class-options/evolutions/Limbs (Evolution)|limbs]] (arms), [[rangoric-srd/class-options/evolutions/Hooves (Evolution)|hooves]]; **Secondary Evolutions** [[rangoric-srd/class-options/evolutions/Large (Evolution)|large]], [[rangoric-srd/class-options/evolutions/Trample (Evolution)|trample]], [[rangoric-srd/class-options/evolutions/Weapon Training (Evolution)|weapon training]], [[rangoric-srd/class-options/evolutions/Weapon Training (Evolution)|weapon training]] (martial).

**Chimera** (19 points): The eidolon looks like chimera—a lion with wings and two additional heads, those of a dragon and a goat. The color of the dragon’s head determines the chimera eidolon’s breath weapon type. **Base Form** quadruped; **Primary Evolutions** [[rangoric-srd/class-options/evolutions/Claws (Evolution)|claws]], [[rangoric-srd/class-options/evolutions/Head (Evolution)|head]]; **Secondary Evolutions** [[rangoric-srd/class-options/evolutions/Bite (Evolution)|bite]], [[rangoric-srd/class-options/evolutions/Breath Weapon (Evolution)|breath weapon]], [[rangoric-srd/class-options/evolutions/Flight (Evolution)|flight]], [[rangoric-srd/class-options/evolutions/Gore (Evolution)|gore]], [[rangoric-srd/class-options/evolutions/Head (Evolution)|head]], [[rangoric-srd/class-options/evolutions/Large (Evolution)|large]], [[rangoric-srd/class-options/evolutions/Scent (Evolution)|scent]].

**Demon** (26 points): The eidolon has a demonic appearance. Demon eidolons have no recommended base form, as demons can have almost any form. A marilith demon eidolon might have the serpentine base form, while a vrock demon eidolon would have the biped base form. **Base Form** any; **Primary Evolutions** [[rangoric-srd/class-options/evolutions/Resistance (Evolution)|resistance]] (acid, cold, fire); **Secondary Evolutions** basic magic (_[[rangoric-srd/spells/Acid Splash|acid splash]]_); bite, claws, slam, or tentacle; damage reduction (good); flight; immunity (electricity); magic attacks; major magic (_[[rangoric-srd/spells/Darkness|darkness]]_ or _[[rangoric-srd/spells/See Invisibility|see invisibility]]_); minor magic (_[[rangoric-srd/spells/Detect Good|detect good]]_ or _[[rangoric-srd/spells/Vanish|vanish]]_); spell resistance; ultimate magic (_[[rangoric-srd/spells/Gaseous Form|gaseous form]]_ or _[[rangoric-srd/spells/Stinking Cloud|stinking cloud]]_) or _[[rangoric-srd/spells/Dimension Door|dimension door]]_.

**Devil** (26 points): The eidolon has an infernal appearance. Devil eidolons might have large bat wings or could fly magically. **Base Form** biped; **Primary Evolutions** [[rangoric-srd/class-options/evolutions/Basic Magic (Evolution)|basic magic]] (_[[rangoric-srd/spells/Daze|daze]]_ or _[[rangoric-srd/spells/Ray of Frost|ray of frost]]_), [[rangoric-srd/class-options/evolutions/Magic Attacks (Evolution)|magic attacks]], [[rangoric-srd/class-options/evolutions/Resistance (Evolution)|resistance]] (acid or cold); **Secondary Evolutions** [[rangoric-srd/class-options/evolutions/Damage Reduction (Evolution)|damage reduction]] (good), [[rangoric-srd/class-options/evolutions/Flight (Evolution)|flight]], [[rangoric-srd/class-options/evolutions/Immunity (Evolution)|immunity]] (fire), [[rangoric-srd/class-options/evolutions/Major Magic (Evolution)|major magic]] (_[[rangoric-srd/spells/Invisibility|invisibility]]_, _[[rangoric-srd/spells/Minor Image|minor image]]_, or _[[rangoric-srd/spells/Scorching Ray|scorching ray]]_), [[rangoric-srd/class-options/evolutions/Minor Magic (Evolution)|minor magic]] (_[[rangoric-srd/spells/Burning Hands|burning hands]]_ or _[[rangoric-srd/spells/Detect Good|detect good]]_), [[rangoric-srd/class-options/evolutions/See in Darkness (Evolution)|see in darkness]], [[rangoric-srd/class-options/evolutions/Spell Resistance (Evolution)|spell resistance]], [[rangoric-srd/class-options/evolutions/Ultimate Magic (Evolution)|ultimate magic]] (_[[rangoric-srd/spells/Fireball|fireball]]_,_[[rangoric-srd/spells/Lightning Bolt|lightning bolt]]_, or _[[rangoric-srd/spells/Major Image|major image]]_) or _[[rangoric-srd/spells/Dimension Door|dimension door]]_.

**Dragon** (26 points): The eidolon appears to be a Medium dragon. Making a Small dragon eidolon creates a fairy dragon or pseudodragon. Large or Huge dragons can be created by exchanging one or more of the evolutions below for the large evolution. **Base Form** quadruped; **Primary Evolutions** [[rangoric-srd/class-options/evolutions/Claws (Evolution)|claws]], [[rangoric-srd/class-options/evolutions/Tail (Evolution)|tail]], [[rangoric-srd/class-options/evolutions/Tail Slap (Evolution)|tail slap]]; **Secondary Evolutions** [[rangoric-srd/class-options/evolutions/Basic Magic (Evolution)|basic magic]] (any), [[rangoric-srd/class-options/evolutions/Blindsense (Evolution)|blindsense]], [[rangoric-srd/class-options/evolutions/Breath Weapon (Evolution)|breath weapon]], [[rangoric-srd/class-options/evolutions/Flight (Evolution)|flight]], [[rangoric-srd/class-options/evolutions/Frightful Presence (Evolution)|frightful presence]], [[rangoric-srd/class-options/evolutions/Immunity (Evolution)|immunity]], [[rangoric-srd/class-options/evolutions/Magic Attacks (Evolution)|magic attacks]], [[rangoric-srd/class-options/evolutions/Minor Magic (Evolution)|minor magic]] (any), [[rangoric-srd/class-options/evolutions/Spell Resistance (Evolution)|spell resistance]], [[rangoric-srd/class-options/evolutions/Wing Buffet (Evolution)|wing buffet]].

**Drider** (25 points): This centaurlike eidolon has the upper torso of a humanoid and the lower body of a giant spider. A drider eidolon’s upper humanoid torso is smaller than its spider body. As a result, it wields weapons as if it were one size category smaller than its actual size (Medium for most drider eidolons). **Base Form** quadruped; **Primary Evolutions** [[rangoric-srd/class-options/evolutions/Climb (Evolution)|climb]], [[rangoric-srd/class-options/evolutions/Limbs (Evolution)|limbs]] (arms); **Secondary Evolutions** [[rangoric-srd/class-options/evolutions/Basic Magic (Evolution)|basic magic]] (_[[rangoric-srd/spells/Dancing Lights|dancing lights]]_ or _[[rangoric-srd/spells/Detect Magic|detect magic]]_), [[rangoric-srd/class-options/evolutions/Large (Evolution)|large]], [[rangoric-srd/class-options/evolutions/Limbs (Evolution)|limbs]] (legs, 2), [[rangoric-srd/class-options/evolutions/Minor Magic (Evolution)|minor magic]] (_detect good or detect law_), [[rangoric-srd/class-options/evolutions/Poison (Evolution)|poison]], [[rangoric-srd/class-options/evolutions/Spell Resistance (Evolution)|spell resistance]], [[rangoric-srd/class-options/evolutions/Weapon Training (Evolution)|weapon training]], [[rangoric-srd/class-options/evolutions/Web (Evolution)|web]].

**Fey** (22 points): The eidolon looks like a fey creature such as a [[rangoric-srd/monsters/nymphs/Dryad|dryad]], [[rangoric-srd/monsters/nymphs/Nymph|nymph]], pixie, or satyr. Fey eidolons usually appear as attractive humanoids and may have insect or butterfly wings. An aquatic fey such as a nixie can be created by adding the gills and swim evolutions, resulting in a 24-point model. **Base Form** biped; **Primary Evolutions** [[rangoric-srd/class-options/evolutions/Basic Magic (Evolution)|basic magic]] (_[[rangoric-srd/spells/Daze|daze]]_, _[[rangoric-srd/spells/Dancing Lights|dancing lights]]_, _[[rangoric-srd/spells/Detect Magic|detect magic]]_, or _[[rangoric-srd/spells/Ghost Sound|ghost sound]]_), [[rangoric-srd/class-options/evolutions/Weapon Training (Evolution)|weapon training]]; **Secondary Evolutions** [[rangoric-srd/class-options/evolutions/Damage Reduction (Evolution)|damage reduction]] (lawful), _[[rangoric-srd/spells/Dimension Door|dimension door]]_, [[rangoric-srd/class-options/evolutions/Flight (Evolution)|flight]], [[rangoric-srd/class-options/evolutions/Low-Light Vision (Evolution)|low-light vision]], [[rangoric-srd/class-options/evolutions/Major Magic (Evolution)|major magic]] (_[[rangoric-srd/spells/Cure Moderate Wounds|cure moderate wounds]]_ or _[[rangoric-srd/spells/Invisibility|invisibility]]_), [[rangoric-srd/class-options/evolutions/Minor Magic (Evolution)|minor magic]] (_[[rangoric-srd/spells/Obscuring Mist|obscuring mist]]_ or vanish), [[rangoric-srd/class-options/evolutions/Spell Resistance (Evolution)|spell resistance]].

**Genie** (21-23 points): The eidolon looks like a genie such as a djinni, efreeti, janni, marid, or shaitan. The eidolon’s movement, energy attacks, and immunity depend on what type of genie is created—a djinni has flight, electricity attacks, and immunity to acid; an efreeti has flight, fire attacks, and immunity to fire; a marid has swim, cold attacks, and immunity to cold; and a shaitan has burrow, acid attacks, and immunity to electricity. **Base Form** biped; **Primary Evolutions** [[rangoric-srd/class-options/evolutions/Basic Magic (Evolution)|basic magic]] (_[[rangoric-srd/spells/Detect Magic|detect magic]]_), [[rangoric-srd/class-options/evolutions/Weapon Training (Evolution)|weapon training]]; **Secondary Evolutions** burrow, flight, or swim; energy attacks; immunity; large; major magic (_[[rangoric-srd/spells/Acid Arrow|acid arrow]]_, _[[rangoric-srd/spells/Invisibility|invisibility]]_, or*[[rangoric-srd/spells/Scorching Ray|scorching ray]]*); minor magic (_[[rangoric-srd/spells/Burning Hands|burning hands]]_ or _[[rangoric-srd/spells/Obscuring Mist|obscuring mist]]_); ultimate magic (_[[rangoric-srd/spells/Create Food and Water|create food and water]]_, _[[rangoric-srd/spells/Gaseous Form|gaseous form]]_, or _[[rangoric-srd/spells/Water Breathing|water breathing]]_).

**Hydra** (20 points): The eidolon looks like a multi-headed hydra. This model creates a five-headed hydra. A cryohydra or pyrohydra can be created by adding the breath weapon and immunity evolutions, resulting in a 26-point model. **Base Form** serpentine; **Primary Evolutions** [[rangoric-srd/class-options/evolutions/Bite (Evolution)|bite]], [[rangoric-srd/class-options/evolutions/Head (Evolution)|head]]; **Secondary Evolutions** [[rangoric-srd/class-options/evolutions/Bite (Evolution)|bite]] (3), [[rangoric-srd/class-options/evolutions/Fast Healing (Evolution)|fast healing]], [[rangoric-srd/class-options/evolutions/Head (Evolution)|head]] (3), [[rangoric-srd/class-options/evolutions/Large (Evolution)|large]].

**Lindwurm** (23 points): The eidolon appears to be a Medium-sized lindwurm. Large or Huge lindwurms can be created by exchanging one or more of the evolutions below for the large evolution. This model can also be used to create a wingless dragon such as a Chinese dragon. **Base Form** serpentine; **Primary Evolutions** [[rangoric-srd/class-options/evolutions/Claws (Evolution)|claws]], [[rangoric-srd/class-options/evolutions/Limbs (Evolution)|limbs]] (legs); **Secondary Evolutions** [[rangoric-srd/class-options/evolutions/Breath Weapon (Evolution)|breath weapon]], [[rangoric-srd/class-options/evolutions/Fast Healing (Evolution)|fast healing]], [[rangoric-srd/class-options/evolutions/Flight (Evolution)|flight]], [[rangoric-srd/class-options/evolutions/Flight (Evolution)|flight]] (magic), [[rangoric-srd/class-options/evolutions/Immunity (Evolution)|immunity]], [[rangoric-srd/class-options/evolutions/Poison (Evolution)|poison]], [[rangoric-srd/class-options/evolutions/Spell Resistance (Evolution)|spell resistance]].

**Mammoth** (14 points (20 points for Huge)): The eidolon is a large, powerful creature with tusks and a prehensile trunk (using the tentacle evolution), such as an elephant or mastodon. **Base Form** quadruped; **Primary Evolutions** [[rangoric-srd/class-options/evolutions/Gore (Evolution)|gore]], [[rangoric-srd/class-options/evolutions/Tentacle (Evolution)|tentacle]]; **Secondary Evolutions** [[rangoric-srd/class-options/evolutions/Grab (Evolution)|grab]] (tentacle), [[rangoric-srd/class-options/evolutions/Large (Evolution)|huge]], [[rangoric-srd/class-options/evolutions/Large (Evolution)|large]], [[rangoric-srd/class-options/evolutions/Mount (Evolution)|mount]], [[rangoric-srd/class-options/evolutions/Scent (Evolution)|scent]], [[rangoric-srd/class-options/evolutions/Slam (Evolution)|slam]], [[rangoric-srd/class-options/evolutions/Trample (Evolution)|trample]].

**Merfolk** (18 points): The eidolon has the upper body of a humanoid and the lower body of a fish. This model can be used to create an aquatic humanoid such as a merfolk or sahuagin. **Base Form** aquatic; **Primary Evolutions** [[rangoric-srd/class-options/evolutions/Limbs (Evolution)|limbs]] (arms), [[rangoric-srd/class-options/evolutions/Tail (Evolution)|tail]]; **Secondary Evolutions** [[rangoric-srd/class-options/evolutions/Blindsense (Evolution)|blindsense]], [[rangoric-srd/class-options/evolutions/Claws (Evolution)|claws]] or [[rangoric-srd/class-options/evolutions/Pincers (Evolution)|pincers]], [[rangoric-srd/class-options/evolutions/Immunity (Evolution)|immunity]] (cold), [[rangoric-srd/class-options/evolutions/No Breath (Evolution)|no breath]], [[rangoric-srd/class-options/evolutions/Tail Slap (Evolution)|tail slap]], [[rangoric-srd/class-options/evolutions/Weapon Training (Evolution)|weapon training]], [[rangoric-srd/class-options/evolutions/Weapon Training (Evolution)|weapon training]] (martial).

**Nightmare** (17 points): The eidolon is a fiery equine similar to a nightmare, possibly suitable for use as a mount. **Base Form** quadruped; **Primary Evolutions** [[rangoric-srd/class-options/evolutions/Energy Attacks (Evolution)|energy attacks]] (fire), [[rangoric-srd/class-options/evolutions/Hooves (Evolution)|hooves]]; **Secondary Evolutions** [[rangoric-srd/class-options/evolutions/Flight (Evolution)|flight]] (magic), [[rangoric-srd/class-options/evolutions/Large (Evolution)|large]], [[rangoric-srd/class-options/evolutions/Minor Magic (Evolution)|minor magic]] (_[[rangoric-srd/spells/Obscuring Mist|obscuring mist]]_), [[rangoric-srd/class-options/evolutions/Mount (Evolution)|mount]], [[rangoric-srd/class-options/evolutions/Resistance (Evolution)|resistance]] (fire), [[rangoric-srd/class-options/evolutions/Trample (Evolution)|trample]].

**Sea Serpent** (18 points, 24 points (Huge)): This serpentine, aquatic eidolon looks like a sea serpent or aquatic worm. **Base Form** serpentine; **Primary Evolutions** [[rangoric-srd/class-options/evolutions/Gills (Evolution)|gills]], [[rangoric-srd/class-options/evolutions/Resistance (Evolution)|resist]] (fire), [[rangoric-srd/class-options/evolutions/Swim (Evolution)|swim]]; **Secondary Evolutions** [[rangoric-srd/class-options/evolutions/Constrict (Evolution)|constrict]], [[rangoric-srd/class-options/evolutions/Grab (Evolution)|grab]] (bite and tail slap), [[rangoric-srd/class-options/evolutions/Immunity (Evolution)|immunity]] (cold), [[rangoric-srd/class-options/evolutions/Large (Evolution)|large]], [[rangoric-srd/class-options/evolutions/Swallow Whole (Evolution)|swallow whole]].

**Shark** (16 points): The eidolon looks like a sleek aquatic predator such as a shark or orca. **Base Form** aquatic; **Primary Evolutions** [[rangoric-srd/class-options/evolutions/Grab (Evolution)|grab]] (bite), [[rangoric-srd/class-options/evolutions/Scent (Evolution)|scent]]; **Secondary Evolutions** [[rangoric-srd/class-options/evolutions/Blindsense (Evolution)|blindsense]], [[rangoric-srd/class-options/evolutions/Improved Damage (Evolution)|improved damage]] (bite), [[rangoric-srd/class-options/evolutions/Keen Scent (Evolution)|keen scent]], [[rangoric-srd/class-options/evolutions/Large (Evolution)|large]], [[rangoric-srd/class-options/evolutions/Swallow Whole (Evolution)|swallow whole]].

**Thing from Beyond** (25 points): The eidolon has a form that was not meant to be seen by mortal eyes, such as that of a [[rangoric-srd/monsters/mythos/Shoggoth|shoggoth]], [[rangoric-srd/monsters/mythos/Mi-Go|mi-go]], [[rangoric-srd/monsters/mythos/Star-Spawn of Cthulhu|star-spawn]], or something even worse. The Thing from Beyond can have any base form, with multiple mouths, eyes, claws, and tentacles. **Base Form** any; **Primary Evolutions** [[rangoric-srd/class-options/evolutions/Tentacle (Evolution)|tentacles]] (3); **Secondary Evolutions** [[rangoric-srd/class-options/evolutions/Blindsense (Evolution)|blindsense]], [[rangoric-srd/class-options/evolutions/Bite (Evolution)|bite]], [[rangoric-srd/class-options/evolutions/Grab (Evolution)|grab]] (bite or tentacle) immunity (cold, sonic), [[rangoric-srd/class-options/evolutions/Large (Evolution)|large]], [[rangoric-srd/class-options/evolutions/Resistance (Evolution)|resist]] (acid, electricity, fire), [[rangoric-srd/class-options/evolutions/Swallow Whole (Evolution)|swallow whole]], [[rangoric-srd/class-options/evolutions/Tremorsense (Evolution)|tremorsense]].

**Undead** (19 points): The eidolon appears to be an undead creature, whether a skeleton, zombie, mummy, or even an incorporeal ghost or shadow. A summoner with an undead eidolon must select the undead appearance evolution at 1st level. **Base Form** any; **Primary Evolutions** [[rangoric-srd/class-options/evolutions/Undead Appearance (Evolution)|undead appearance]], [[rangoric-srd/class-options/evolutions/Unnatural Aura (Evolution)|unnatural aura]]; **Secondary Evolutions** [[rangoric-srd/class-options/evolutions/Channel Resistance (Evolution)|channel resistance]], [[rangoric-srd/class-options/evolutions/Immunity (Evolution)|immunity]] (cold), [[rangoric-srd/class-options/evolutions/Incorporeal Form (Evolution)|incorporeal form]], [[rangoric-srd/class-options/evolutions/Lifesense (Evolution)|lifesense]], [[rangoric-srd/class-options/evolutions/No Breath (Evolution)|no breath]].

**Vermin** (16 points, 18 points (spider), 22 or 24 points (Huge)): The eidolon looks like a large insect or other vermin. Taking the limbs (legs) evolution an additional time creates a giant spider. **Base Form** quadruped; **Primary Evolutions** [[rangoric-srd/class-options/evolutions/Climb (Evolution)|climb]], [[rangoric-srd/class-options/evolutions/Limbs (Evolution)|limbs]] (legs); **Secondary Evolutions** [[rangoric-srd/class-options/evolutions/Flight (Evolution)|flight]], [[rangoric-srd/class-options/evolutions/Poison (Evolution)|poison]], [[rangoric-srd/class-options/evolutions/Sting (Evolution)|sting]], [[rangoric-srd/class-options/evolutions/Tail (Evolution)|tail]], [[rangoric-srd/class-options/evolutions/Trample (Evolution)|trample]], [[rangoric-srd/class-options/evolutions/Tremorsense (Evolution)|tremorsense]], [[rangoric-srd/class-options/evolutions/Web (Evolution)|web]].

**Winged Snake** (23 points (couatl), 26 points (lillend)): The eidolon looks like a serpent with wings, such as a couatl or lillend. **Base Form** serpentine; **Primary Evolutions** [[rangoric-srd/class-options/evolutions/Basic Magic (Evolution)|basic magic]] (any), [[rangoric-srd/class-options/evolutions/Grab (Evolution)|grab]]; **Secondary Evolutions** couatl (constrict, flight, large, magic attacks, major magic \[_[[rangoric-srd/spells/Invisibility|invisibility]]_\], minor magic \[_detect chaos/evil/good/law_\], poison, ultimate magic \[_[[rangoric-srd/spells/Gaseous Form|gaseous form]]_\]); lillend (constrict, flight, immunity \[electricity\], large, limbs \[arms\], magic attacks, major magic \[_[[rangoric-srd/spells/Darkness|darkness]]_ or _[[rangoric-srd/spells/Invisibility|invisibility]]_\], minor magic \[_[[rangoric-srd/spells/Cure Light Wounds|cure light wounds]]_\], resistance \[cold, fire\], skilled \[Performance\], weapon training \[martial\]).
