---
srd-type: "class"
section: "Classes"
aliases:
  - "Psychic"
alignment: "Any"
hit-die: "d6"
bab: weak
fort: poor
ref: poor
will: good
skill-points: "2 + Int modifier"
status: draft
pi-review: 2026-11-17
kind: "Class"
image: "[[rangoric-art/pictures/class-default.png]]"
cssclasses: [srd-card, srd-class]
decks:
  - id: psychic-spellcasting-level
    name: "Spellcasting"
    capacity:
      - tag: spellcasting/psychic
        value: 1
  - id: psychic-features
    name: "Class Features"
    cards: [hit-die-d6, bab-weak, fortitude-poor, reflex-poor, will-good, skill-points-2, psychic-level-point]
  - id: psychic-discipline
    name: "Psychic Discipline"
    capacity:
      - tag: option-type/psychic-discipline
        value: 1
  - id: psychic-amplification-slot
    name: "Phrenic Amplification"
    capacity:
      - tag: option-type/phrenic-amplification
        value: 1
      - tag: phrenic-amplification-level/11
        value: 0
  - id: psychic-major-amplification-slot
    name: "Phrenic or Major Amplification"
    capacity:
      - tag: option-type/phrenic-amplification
        value: 1
  - id: psychic-spell-levels
    name: "Spell Levels"
    cards: [psychic-spells-0, psychic-spells-1, psychic-spells-2, psychic-spells-3, psychic-spells-4, psychic-spells-5, psychic-spells-6, psychic-spells-7, psychic-spells-8, psychic-spells-9]
cards:
  - id: psychic-spellcasting
    name: "Psychic Spellcasting"
    tags: [spellcasting, spellcasting/psychic, spellcasting-ability/intelligence, spell-type/psychic, unique, abstract]
    effects:
      - on: Psychic Caster Level
        type: levels
        magnitude: 1
      - override: query-psychic-caster-level
      - override: query-psychic-caster-level-for
      - override: query-psychic-casts-spell-level
      - override: query-psychic-on-spell-list
  - id: query-psychic-caster-level
    name: "Psychic Caster Level"
    tags: [query]
    overrides: query-caster-level
    steps:
      - add-value: [Psychic Caster Level, Caster Level]
        best-of: [alchemical, competence, enhancement, inherent, insight, luck, morale, profane, sacred, trait]
        sum-of: [levels, ancestry, circumstance, untyped, penalty]
      - add-query: query-negative-level-penalty
      - at-least: 0
  - id: query-psychic-caster-level-for
    name: "Psychic Caster Level For"
    tags: [query]
    overrides: query-caster-level-for
    params: [casting]
    steps:
      - count-cards-by-tags: [spellcasting/psychic, $casting]
      - at-most: 1
      - multiply-query: query-psychic-caster-level
  - id: query-psychic-casts-spell-level
    name: "Psychic Casts Spell Level"
    tags: [query]
    overrides: query-casts-spell-level
    params: [casting, spell-level]
    steps:
      - count-cards-by-tags: [spellcasting/psychic, $casting]
      - at-most: 1
      - multiply-query: query-spell-level-reached
        query-params:
          highest-spell-level: Psychic Highest Spell Level
          lowest-spell-level: 0
          spell-level: $spell-level
      - multiply-query: query-spell-level-score-met
        query-params:
          class: spellcasting/psychic
          ability-for: spellcasting-ability-for/psychic
          spell-level: $spell-level
  - id: query-psychic-on-spell-list
    name: "Psychic On Spell List"
    tags: [query]
    overrides: query-on-spell-list
    params: [casting]
    steps:
      - count-subject-tags: spell-level/psychic-0
      - count-subject-tags: spell-level/psychic-1
      - count-subject-tags: spell-level/psychic-2
      - count-subject-tags: spell-level/psychic-3
      - count-subject-tags: spell-level/psychic-4
      - count-subject-tags: spell-level/psychic-5
      - count-subject-tags: spell-level/psychic-6
      - count-subject-tags: spell-level/psychic-7
      - count-subject-tags: spell-level/psychic-8
      - count-subject-tags: spell-level/psychic-9
      - at-most: 1
      - multiply-query: query-casts-as
        query-params:
          class: spellcasting/psychic
          casting: $casting
  - id: psychic-spellcasting-1
    base: psychic-spellcasting
    name: "Psychic Spellcasting 1"
    decks: [psychic-spell-levels]
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/psychic
        minimum: 1
    effects:
      - on: Psychic Highest Spell Level
        type: base
        magnitude: 1
      - on: Psychic Spells per Day (1st)
        type: base
        magnitude: 3
      - on: Psychic Spells Known (0)
        type: base
        magnitude: 4
      - on: Psychic Spells Known (1st)
        type: base
        magnitude: 2
  - id: psychic-spellcasting-2
    base: psychic-spellcasting
    name: "Psychic Spellcasting 2"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/psychic
        minimum: 1
    effects:
      - on: Psychic Spells per Day (1st)
        type: base
        magnitude: 4
      - on: Psychic Spells Known (0)
        type: base
        magnitude: 5
  - id: psychic-spellcasting-3
    base: psychic-spellcasting
    name: "Psychic Spellcasting 3"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/psychic
        minimum: 2
    effects:
      - on: Psychic Spells per Day (1st)
        type: base
        magnitude: 5
      - on: Psychic Spells Known (1st)
        type: base
        magnitude: 3
  - id: psychic-spellcasting-4
    base: psychic-spellcasting
    name: "Psychic Spellcasting 4"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/psychic
        minimum: 3
    effects:
      - on: Psychic Highest Spell Level
        type: base
        magnitude: 2
      - on: Psychic Spells per Day (1st)
        type: base
        magnitude: 6
      - on: Psychic Spells per Day (2nd)
        type: base
        magnitude: 3
      - on: Psychic Spells Known (0)
        type: base
        magnitude: 6
      - on: Psychic Spells Known (2nd)
        type: base
        magnitude: 1
  - id: psychic-spellcasting-5
    base: psychic-spellcasting
    name: "Psychic Spellcasting 5"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/psychic
        minimum: 4
    effects:
      - on: Psychic Spells per Day (2nd)
        type: base
        magnitude: 4
      - on: Psychic Spells Known (1st)
        type: base
        magnitude: 4
      - on: Psychic Spells Known (2nd)
        type: base
        magnitude: 2
  - id: psychic-spellcasting-6
    base: psychic-spellcasting
    name: "Psychic Spellcasting 6"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/psychic
        minimum: 5
    effects:
      - on: Psychic Highest Spell Level
        type: base
        magnitude: 3
      - on: Psychic Spells per Day (2nd)
        type: base
        magnitude: 5
      - on: Psychic Spells per Day (3rd)
        type: base
        magnitude: 3
      - on: Psychic Spells Known (0)
        type: base
        magnitude: 7
      - on: Psychic Spells Known (3rd)
        type: base
        magnitude: 1
  - id: psychic-spellcasting-7
    base: psychic-spellcasting
    name: "Psychic Spellcasting 7"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/psychic
        minimum: 6
    effects:
      - on: Psychic Spells per Day (2nd)
        type: base
        magnitude: 6
      - on: Psychic Spells per Day (3rd)
        type: base
        magnitude: 4
      - on: Psychic Spells Known (1st)
        type: base
        magnitude: 5
      - on: Psychic Spells Known (2nd)
        type: base
        magnitude: 3
      - on: Psychic Spells Known (3rd)
        type: base
        magnitude: 2
  - id: psychic-spellcasting-8
    base: psychic-spellcasting
    name: "Psychic Spellcasting 8"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/psychic
        minimum: 7
    effects:
      - on: Psychic Highest Spell Level
        type: base
        magnitude: 4
      - on: Psychic Spells per Day (3rd)
        type: base
        magnitude: 5
      - on: Psychic Spells per Day (4th)
        type: base
        magnitude: 3
      - on: Psychic Spells Known (0)
        type: base
        magnitude: 8
      - on: Psychic Spells Known (4th)
        type: base
        magnitude: 1
  - id: psychic-spellcasting-9
    base: psychic-spellcasting
    name: "Psychic Spellcasting 9"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/psychic
        minimum: 8
    effects:
      - on: Psychic Spells per Day (3rd)
        type: base
        magnitude: 6
      - on: Psychic Spells per Day (4th)
        type: base
        magnitude: 4
      - on: Psychic Spells Known (2nd)
        type: base
        magnitude: 4
      - on: Psychic Spells Known (3rd)
        type: base
        magnitude: 3
      - on: Psychic Spells Known (4th)
        type: base
        magnitude: 2
  - id: psychic-spellcasting-10
    base: psychic-spellcasting
    name: "Psychic Spellcasting 10"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/psychic
        minimum: 9
    effects:
      - on: Psychic Highest Spell Level
        type: base
        magnitude: 5
      - on: Psychic Spells per Day (4th)
        type: base
        magnitude: 5
      - on: Psychic Spells per Day (5th)
        type: base
        magnitude: 3
      - on: Psychic Spells Known (0)
        type: base
        magnitude: 9
      - on: Psychic Spells Known (5th)
        type: base
        magnitude: 1
  - id: psychic-spellcasting-11
    base: psychic-spellcasting
    name: "Psychic Spellcasting 11"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/psychic
        minimum: 10
    effects:
      - on: Psychic Spells per Day (4th)
        type: base
        magnitude: 6
      - on: Psychic Spells per Day (5th)
        type: base
        magnitude: 4
      - on: Psychic Spells Known (2nd)
        type: base
        magnitude: 5
      - on: Psychic Spells Known (3rd)
        type: base
        magnitude: 4
      - on: Psychic Spells Known (4th)
        type: base
        magnitude: 3
      - on: Psychic Spells Known (5th)
        type: base
        magnitude: 2
  - id: psychic-spellcasting-12
    base: psychic-spellcasting
    name: "Psychic Spellcasting 12"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/psychic
        minimum: 11
    effects:
      - on: Psychic Highest Spell Level
        type: base
        magnitude: 6
      - on: Psychic Spells per Day (5th)
        type: base
        magnitude: 5
      - on: Psychic Spells per Day (6th)
        type: base
        magnitude: 3
      - on: Psychic Spells Known (6th)
        type: base
        magnitude: 1
  - id: psychic-spellcasting-13
    base: psychic-spellcasting
    name: "Psychic Spellcasting 13"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/psychic
        minimum: 12
    effects:
      - on: Psychic Spells per Day (5th)
        type: base
        magnitude: 6
      - on: Psychic Spells per Day (6th)
        type: base
        magnitude: 4
      - on: Psychic Spells Known (4th)
        type: base
        magnitude: 4
      - on: Psychic Spells Known (5th)
        type: base
        magnitude: 3
      - on: Psychic Spells Known (6th)
        type: base
        magnitude: 2
  - id: psychic-spellcasting-14
    base: psychic-spellcasting
    name: "Psychic Spellcasting 14"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/psychic
        minimum: 13
    effects:
      - on: Psychic Highest Spell Level
        type: base
        magnitude: 7
      - on: Psychic Spells per Day (6th)
        type: base
        magnitude: 5
      - on: Psychic Spells per Day (7th)
        type: base
        magnitude: 3
      - on: Psychic Spells Known (7th)
        type: base
        magnitude: 1
  - id: psychic-spellcasting-15
    base: psychic-spellcasting
    name: "Psychic Spellcasting 15"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/psychic
        minimum: 14
    effects:
      - on: Psychic Spells per Day (6th)
        type: base
        magnitude: 6
      - on: Psychic Spells per Day (7th)
        type: base
        magnitude: 4
      - on: Psychic Spells Known (5th)
        type: base
        magnitude: 4
      - on: Psychic Spells Known (6th)
        type: base
        magnitude: 3
      - on: Psychic Spells Known (7th)
        type: base
        magnitude: 2
  - id: psychic-spellcasting-16
    base: psychic-spellcasting
    name: "Psychic Spellcasting 16"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/psychic
        minimum: 15
    effects:
      - on: Psychic Highest Spell Level
        type: base
        magnitude: 8
      - on: Psychic Spells per Day (7th)
        type: base
        magnitude: 5
      - on: Psychic Spells per Day (8th)
        type: base
        magnitude: 3
      - on: Psychic Spells Known (8th)
        type: base
        magnitude: 1
  - id: psychic-spellcasting-17
    base: psychic-spellcasting
    name: "Psychic Spellcasting 17"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/psychic
        minimum: 16
    effects:
      - on: Psychic Spells per Day (7th)
        type: base
        magnitude: 6
      - on: Psychic Spells per Day (8th)
        type: base
        magnitude: 4
      - on: Psychic Spells Known (7th)
        type: base
        magnitude: 3
      - on: Psychic Spells Known (8th)
        type: base
        magnitude: 2
  - id: psychic-spellcasting-18
    base: psychic-spellcasting
    name: "Psychic Spellcasting 18"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/psychic
        minimum: 17
    effects:
      - on: Psychic Highest Spell Level
        type: base
        magnitude: 9
      - on: Psychic Spells per Day (8th)
        type: base
        magnitude: 5
      - on: Psychic Spells per Day (9th)
        type: base
        magnitude: 3
      - on: Psychic Spells Known (9th)
        type: base
        magnitude: 1
  - id: psychic-spellcasting-19
    base: psychic-spellcasting
    name: "Psychic Spellcasting 19"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/psychic
        minimum: 18
    effects:
      - on: Psychic Spells per Day (8th)
        type: base
        magnitude: 6
      - on: Psychic Spells per Day (9th)
        type: base
        magnitude: 4
      - on: Psychic Spells Known (8th)
        type: base
        magnitude: 3
      - on: Psychic Spells Known (9th)
        type: base
        magnitude: 2
  - id: psychic-spellcasting-20
    base: psychic-spellcasting
    name: "Psychic Spellcasting 20"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/psychic
        minimum: 19
    effects:
      - on: Psychic Spells per Day (9th)
        type: base
        magnitude: 6
      - on: Psychic Spells Known (9th)
        type: base
        magnitude: 3
  - id: psychic-level-0
    name: "Psychic"
    tags: [class-level, class-level/psychic, level-slot, abstract, unique]
    decks: [psychic-features, psychic-spellcasting-level]
  - id: psychic-level-1
    base: psychic-level-0
    name: "Psychic 1"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/psychic
        maximum: 0
        as-of: levels
    decks:
      - id: psychic-features
        cards: [will-good-bonus, psychic-knacks, psychic-phrenic-pool]
      - id: psychic-class-skills
        name: "Class Skills"
        cards: [class-skill-acrobatics, class-skill-deception, class-skill-engineering, class-skill-intimidation, class-skill-investigation, class-skill-knowledge-all, class-skill-mysticism, class-skill-perception, class-skill-persuasion, class-skill-sense-motive]
      - id: proficiencies
        name: "Proficiencies"
        cards: [simple-weapon-proficiency]
      - psychic-discipline
      - psychic-amplification-slot
  - id: psychic-level-2
    base: psychic-level-0
    name: "Psychic 2"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/psychic
        minimum: 1
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/psychic
        maximum: 1
        as-of: levels
    decks:
      - id: psychic-features
        cards: [psychic-detect-thoughts]
  - id: psychic-level-3
    base: psychic-level-0
    name: "Psychic 3"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/psychic
        minimum: 2
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/psychic
        maximum: 2
        as-of: levels
    decks:
      - psychic-amplification-slot
  - id: psychic-level-4
    base: psychic-level-0
    name: "Psychic 4"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/psychic
        minimum: 3
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/psychic
        maximum: 3
        as-of: levels
  - id: psychic-level-5
    base: psychic-level-0
    name: "Psychic 5"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/psychic
        minimum: 4
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/psychic
        maximum: 4
        as-of: levels
  - id: psychic-level-6
    base: psychic-level-0
    name: "Psychic 6"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/psychic
        minimum: 5
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/psychic
        maximum: 5
        as-of: levels
  - id: psychic-level-7
    base: psychic-level-0
    name: "Psychic 7"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/psychic
        minimum: 6
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/psychic
        maximum: 6
        as-of: levels
    decks:
      - psychic-amplification-slot
  - id: psychic-level-8
    base: psychic-level-0
    name: "Psychic 8"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/psychic
        minimum: 7
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/psychic
        maximum: 7
        as-of: levels
  - id: psychic-level-9
    base: psychic-level-0
    name: "Psychic 9"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/psychic
        minimum: 8
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/psychic
        maximum: 8
        as-of: levels
    decks:
      - id: psychic-features
        cards: [psychic-telepathic-bond]
  - id: psychic-level-10
    base: psychic-level-0
    name: "Psychic 10"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/psychic
        minimum: 9
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/psychic
        maximum: 9
        as-of: levels
  - id: psychic-level-11
    base: psychic-level-0
    name: "Psychic 11"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/psychic
        minimum: 10
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/psychic
        maximum: 10
        as-of: levels
    decks:
      - psychic-major-amplification-slot
  - id: psychic-level-12
    base: psychic-level-0
    name: "Psychic 12"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/psychic
        minimum: 11
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/psychic
        maximum: 11
        as-of: levels
  - id: psychic-level-13
    base: psychic-level-0
    name: "Psychic 13"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/psychic
        minimum: 12
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/psychic
        maximum: 12
        as-of: levels
  - id: psychic-level-14
    base: psychic-level-0
    name: "Psychic 14"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/psychic
        minimum: 13
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/psychic
        maximum: 13
        as-of: levels
  - id: psychic-level-15
    base: psychic-level-0
    name: "Psychic 15"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/psychic
        minimum: 14
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/psychic
        maximum: 14
        as-of: levels
    decks:
      - psychic-major-amplification-slot
  - id: psychic-level-16
    base: psychic-level-0
    name: "Psychic 16"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/psychic
        minimum: 15
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/psychic
        maximum: 15
        as-of: levels
  - id: psychic-level-17
    base: psychic-level-0
    name: "Psychic 17"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/psychic
        minimum: 16
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/psychic
        maximum: 16
        as-of: levels
    decks:
      - id: psychic-features
        cards: [psychic-telepathy]
  - id: psychic-level-18
    base: psychic-level-0
    name: "Psychic 18"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/psychic
        minimum: 17
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/psychic
        maximum: 17
        as-of: levels
  - id: psychic-level-19
    base: psychic-level-0
    name: "Psychic 19"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/psychic
        minimum: 18
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/psychic
        maximum: 18
        as-of: levels
    decks:
      - psychic-major-amplification-slot
  - id: psychic-level-20
    base: psychic-level-0
    name: "Psychic 20"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/psychic
        minimum: 19
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/psychic
        maximum: 19
        as-of: levels
    decks:
      - id: psychic-features
        cards: [psychic-remade-self]
  - id: psychic-level-point
    name: "Psychic Level +1"
    on: Psychic Level
    type: levels
    magnitude: 1
  - id: query-psychic-level
    name: "Psychic Level"
    tags: [query]
    steps:
      - add-value: Psychic Level
        sum-of: [levels]
  - id: psychic-knacks
    name: "Knacks"
  - id: psychic-phrenic-pool
    name: "Phrenic Pool"
  - id: psychic-detect-thoughts
    name: "Detect Thoughts"
  - id: psychic-telepathic-bond
    name: "Telepathic Bond"
  - id: psychic-telepathy
    name: "Telepathy"
  - id: psychic-remade-self
    name: "Remade Self"
  - id: query-psychic-discipline-power-5
    name: "Discipline Power from 5th Level"
    tags: [query]
    steps:
      - add-query: query-psychic-level
      - subtract: 4
      - at-least: 0
      - at-most: 1
  - id: query-psychic-discipline-power-13
    name: "Discipline Power from 13th Level"
    tags: [query]
    steps:
      - add-query: query-psychic-level
      - subtract: 12
      - at-least: 0
      - at-most: 1
  - id: psychic-spells-0
    name: "Psychic Spells (0)"
    tags: [action]
    decks:
      - id: psychic-known-0
        name: "Known (0)"
        capacity:
          - tag: spell-level/psychic-0
            value: query-spells-known
            query-params:
              spells-known: Psychic Spells Known (0)
    do:
      - id: cast
        cast: psychic-known-0
        spell-levels:
          - level: 0
            tag: spell-level/psychic-0
        caster-level: query-psychic-caster-level
        query-params:
          class: spellcasting/psychic
          ability-for: spellcasting-ability-for/psychic
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2-from-4
            minimum: 0
  - id: psychic-spells-1
    name: "Psychic Spells (1st)"
    tags: [action]
    decks:
      - id: psychic-known-1
        name: "Known (1st)"
        capacity:
          - tag: spell-level/psychic-1
            value: query-spells-known
            query-params:
              spells-known: Psychic Spells Known (1st)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/psychic
          ability-for: spellcasting-ability-for/psychic
          spells-per-day: Psychic Spells per Day (1st)
          highest-spell-level: Psychic Highest Spell Level
          spell-level: 1
    do:
      - id: cast
        cast: [psychic-known-0, psychic-known-1]
        spell-levels:
          - level: 0
            tag: spell-level/psychic-0
          - level: 1
            tag: spell-level/psychic-1
        caster-level: query-psychic-caster-level
        query-params:
          class: spellcasting/psychic
          ability-for: spellcasting-ability-for/psychic
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2-from-4
            minimum: 0
    recoil:
      - spend: spent
  - id: psychic-spells-2
    name: "Psychic Spells (2nd)"
    tags: [action]
    decks:
      - id: psychic-known-2
        name: "Known (2nd)"
        capacity:
          - tag: spell-level/psychic-2
            value: query-spells-known
            query-params:
              spells-known: Psychic Spells Known (2nd)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/psychic
          ability-for: spellcasting-ability-for/psychic
          spells-per-day: Psychic Spells per Day (2nd)
          highest-spell-level: Psychic Highest Spell Level
          spell-level: 2
    do:
      - id: cast
        cast: [psychic-known-0, psychic-known-1, psychic-known-2]
        spell-levels:
          - level: 0
            tag: spell-level/psychic-0
          - level: 1
            tag: spell-level/psychic-1
          - level: 2
            tag: spell-level/psychic-2
        caster-level: query-psychic-caster-level
        query-params:
          class: spellcasting/psychic
          ability-for: spellcasting-ability-for/psychic
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2-from-4
            minimum: 0
    recoil:
      - spend: spent
  - id: psychic-spells-3
    name: "Psychic Spells (3rd)"
    tags: [action]
    decks:
      - id: psychic-known-3
        name: "Known (3rd)"
        capacity:
          - tag: spell-level/psychic-3
            value: query-spells-known
            query-params:
              spells-known: Psychic Spells Known (3rd)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/psychic
          ability-for: spellcasting-ability-for/psychic
          spells-per-day: Psychic Spells per Day (3rd)
          highest-spell-level: Psychic Highest Spell Level
          spell-level: 3
    do:
      - id: cast
        cast: [psychic-known-0, psychic-known-1, psychic-known-2, psychic-known-3]
        spell-levels:
          - level: 0
            tag: spell-level/psychic-0
          - level: 1
            tag: spell-level/psychic-1
          - level: 2
            tag: spell-level/psychic-2
          - level: 3
            tag: spell-level/psychic-3
        caster-level: query-psychic-caster-level
        query-params:
          class: spellcasting/psychic
          ability-for: spellcasting-ability-for/psychic
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2-from-4
            minimum: 0
    recoil:
      - spend: spent
  - id: psychic-spells-4
    name: "Psychic Spells (4th)"
    tags: [action]
    decks:
      - id: psychic-known-4
        name: "Known (4th)"
        capacity:
          - tag: spell-level/psychic-4
            value: query-spells-known
            query-params:
              spells-known: Psychic Spells Known (4th)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/psychic
          ability-for: spellcasting-ability-for/psychic
          spells-per-day: Psychic Spells per Day (4th)
          highest-spell-level: Psychic Highest Spell Level
          spell-level: 4
    do:
      - id: cast
        cast: [psychic-known-0, psychic-known-1, psychic-known-2, psychic-known-3, psychic-known-4]
        spell-levels:
          - level: 0
            tag: spell-level/psychic-0
          - level: 1
            tag: spell-level/psychic-1
          - level: 2
            tag: spell-level/psychic-2
          - level: 3
            tag: spell-level/psychic-3
          - level: 4
            tag: spell-level/psychic-4
        caster-level: query-psychic-caster-level
        query-params:
          class: spellcasting/psychic
          ability-for: spellcasting-ability-for/psychic
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2-from-4
            minimum: 0
    recoil:
      - spend: spent
  - id: psychic-spells-5
    name: "Psychic Spells (5th)"
    tags: [action]
    decks:
      - id: psychic-known-5
        name: "Known (5th)"
        capacity:
          - tag: spell-level/psychic-5
            value: query-spells-known
            query-params:
              spells-known: Psychic Spells Known (5th)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/psychic
          ability-for: spellcasting-ability-for/psychic
          spells-per-day: Psychic Spells per Day (5th)
          highest-spell-level: Psychic Highest Spell Level
          spell-level: 5
    do:
      - id: cast
        cast: [psychic-known-0, psychic-known-1, psychic-known-2, psychic-known-3, psychic-known-4, psychic-known-5]
        spell-levels:
          - level: 0
            tag: spell-level/psychic-0
          - level: 1
            tag: spell-level/psychic-1
          - level: 2
            tag: spell-level/psychic-2
          - level: 3
            tag: spell-level/psychic-3
          - level: 4
            tag: spell-level/psychic-4
          - level: 5
            tag: spell-level/psychic-5
        caster-level: query-psychic-caster-level
        query-params:
          class: spellcasting/psychic
          ability-for: spellcasting-ability-for/psychic
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2-from-4
            minimum: 0
    recoil:
      - spend: spent
  - id: psychic-spells-6
    name: "Psychic Spells (6th)"
    tags: [action]
    decks:
      - id: psychic-known-6
        name: "Known (6th)"
        capacity:
          - tag: spell-level/psychic-6
            value: query-spells-known
            query-params:
              spells-known: Psychic Spells Known (6th)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/psychic
          ability-for: spellcasting-ability-for/psychic
          spells-per-day: Psychic Spells per Day (6th)
          highest-spell-level: Psychic Highest Spell Level
          spell-level: 6
    do:
      - id: cast
        cast: [psychic-known-0, psychic-known-1, psychic-known-2, psychic-known-3, psychic-known-4, psychic-known-5, psychic-known-6]
        spell-levels:
          - level: 0
            tag: spell-level/psychic-0
          - level: 1
            tag: spell-level/psychic-1
          - level: 2
            tag: spell-level/psychic-2
          - level: 3
            tag: spell-level/psychic-3
          - level: 4
            tag: spell-level/psychic-4
          - level: 5
            tag: spell-level/psychic-5
          - level: 6
            tag: spell-level/psychic-6
        caster-level: query-psychic-caster-level
        query-params:
          class: spellcasting/psychic
          ability-for: spellcasting-ability-for/psychic
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2-from-4
            minimum: 0
    recoil:
      - spend: spent
  - id: psychic-spells-7
    name: "Psychic Spells (7th)"
    tags: [action]
    decks:
      - id: psychic-known-7
        name: "Known (7th)"
        capacity:
          - tag: spell-level/psychic-7
            value: query-spells-known
            query-params:
              spells-known: Psychic Spells Known (7th)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/psychic
          ability-for: spellcasting-ability-for/psychic
          spells-per-day: Psychic Spells per Day (7th)
          highest-spell-level: Psychic Highest Spell Level
          spell-level: 7
    do:
      - id: cast
        cast: [psychic-known-0, psychic-known-1, psychic-known-2, psychic-known-3, psychic-known-4, psychic-known-5, psychic-known-6, psychic-known-7]
        spell-levels:
          - level: 0
            tag: spell-level/psychic-0
          - level: 1
            tag: spell-level/psychic-1
          - level: 2
            tag: spell-level/psychic-2
          - level: 3
            tag: spell-level/psychic-3
          - level: 4
            tag: spell-level/psychic-4
          - level: 5
            tag: spell-level/psychic-5
          - level: 6
            tag: spell-level/psychic-6
          - level: 7
            tag: spell-level/psychic-7
        caster-level: query-psychic-caster-level
        query-params:
          class: spellcasting/psychic
          ability-for: spellcasting-ability-for/psychic
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2-from-4
            minimum: 0
    recoil:
      - spend: spent
  - id: psychic-spells-8
    name: "Psychic Spells (8th)"
    tags: [action]
    decks:
      - id: psychic-known-8
        name: "Known (8th)"
        capacity:
          - tag: spell-level/psychic-8
            value: query-spells-known
            query-params:
              spells-known: Psychic Spells Known (8th)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/psychic
          ability-for: spellcasting-ability-for/psychic
          spells-per-day: Psychic Spells per Day (8th)
          highest-spell-level: Psychic Highest Spell Level
          spell-level: 8
    do:
      - id: cast
        cast: [psychic-known-0, psychic-known-1, psychic-known-2, psychic-known-3, psychic-known-4, psychic-known-5, psychic-known-6, psychic-known-7, psychic-known-8]
        spell-levels:
          - level: 0
            tag: spell-level/psychic-0
          - level: 1
            tag: spell-level/psychic-1
          - level: 2
            tag: spell-level/psychic-2
          - level: 3
            tag: spell-level/psychic-3
          - level: 4
            tag: spell-level/psychic-4
          - level: 5
            tag: spell-level/psychic-5
          - level: 6
            tag: spell-level/psychic-6
          - level: 7
            tag: spell-level/psychic-7
          - level: 8
            tag: spell-level/psychic-8
        caster-level: query-psychic-caster-level
        query-params:
          class: spellcasting/psychic
          ability-for: spellcasting-ability-for/psychic
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2-from-4
            minimum: 0
    recoil:
      - spend: spent
  - id: psychic-spells-9
    name: "Psychic Spells (9th)"
    tags: [action]
    decks:
      - id: psychic-known-9
        name: "Known (9th)"
        capacity:
          - tag: spell-level/psychic-9
            value: query-spells-known
            query-params:
              spells-known: Psychic Spells Known (9th)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/psychic
          ability-for: spellcasting-ability-for/psychic
          spells-per-day: Psychic Spells per Day (9th)
          highest-spell-level: Psychic Highest Spell Level
          spell-level: 9
    do:
      - id: cast
        cast: [psychic-known-0, psychic-known-1, psychic-known-2, psychic-known-3, psychic-known-4, psychic-known-5, psychic-known-6, psychic-known-7, psychic-known-8, psychic-known-9]
        spell-levels:
          - level: 0
            tag: spell-level/psychic-0
          - level: 1
            tag: spell-level/psychic-1
          - level: 2
            tag: spell-level/psychic-2
          - level: 3
            tag: spell-level/psychic-3
          - level: 4
            tag: spell-level/psychic-4
          - level: 5
            tag: spell-level/psychic-5
          - level: 6
            tag: spell-level/psychic-6
          - level: 7
            tag: spell-level/psychic-7
          - level: 8
            tag: spell-level/psychic-8
          - level: 9
            tag: spell-level/psychic-9
        caster-level: query-psychic-caster-level
        query-params:
          class: spellcasting/psychic
          ability-for: spellcasting-ability-for/psychic
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2-from-4
            minimum: 0
    recoil:
      - spend: spent
---

# Psychic

_Class_

![[rangoric-art/pictures/class-default.png|300]]

- **Hit Die** d6
- **[[rangoric-srd/rules/Base Attack Bonus|Attack Bonus]]** 1/2
- **[[rangoric-srd/rules/Saving Throws|Good Saves]]** Will
- **Skill Points** 2 + Int
- **Alignment** Any

Within the mind of any sentient being lies power to rival that of the greatest magical artifact or holy site. By accessing these staggering vaults of mental energy, the psychic can shape the world around her, the minds of others, and pathways across the planes. No place or idea is too secret or remote for a psychic to access, and she can pull from every type of [[rangoric-srd/spells/Magic Overview#Psychic Magic|psychic magic]]. Many methods allow psychics to tap into their mental abilities, and the disciplines they follow affect their abilities.

**Role**: With a large suite of spells, psychics can handle many situations, but they excel at moving and manipulating objects, as well as reading and influencing thoughts.

## Class Skills

The psychic’s class skills (and the key ability for each skill) are [[rangoric-srd/skills/Acrobatics|Acrobatics]] (Dex), [[rangoric-srd/skills/Deception|Deception]] (Cha), [[rangoric-srd/skills/Engineering|Engineering]] (Int), [[rangoric-srd/skills/Intimidation|Intimidation]] (Cha), [[rangoric-srd/skills/Investigation|Investigation]] (Int), all [[rangoric-srd/skills/Knowledge|Knowledge skills]] (Int), [[rangoric-srd/skills/Mysticism|Mysticism]] (Int), [[rangoric-srd/skills/Perception|Perception]] (Wis), [[rangoric-srd/skills/Persuasion|Persuasion]] (Cha), and [[rangoric-srd/skills/Sense Motive|Sense Motive]] (Wis).

**Table: The Psychic** ^table-the-psychic

| Level | Special                                                                                             | Spells per Day: 1st | Spells per Day: 2nd | Spells per Day: 3rd | Spells per Day: 4th | Spells per Day: 5th | Spells per Day: 6th | Spells per Day: 7th | Spells per Day: 8th | Spells per Day: 9th |
| ----- | --------------------------------------------------------------------------------------------------- | ------------------- | ------------------- | ------------------- | ------------------- | ------------------- | ------------------- | ------------------- | ------------------- | ------------------- |
| 1st   | Discipline power, discipline spell, knacks, phrenic amplification, phrenic pool, psychic discipline | 3                   | —                   | —                   | —                   | —                   | —                   | —                   | —                   | —                   |
| 2nd   | Detect thoughts                                                                                     | 4                   | —                   | —                   | —                   | —                   | —                   | —                   | —                   | —                   |
| 3rd   | Phrenic amplification                                                                               | 5                   | —                   | —                   | —                   | —                   | —                   | —                   | —                   | —                   |
| 4th   | Discipline spell                                                                                    | 6                   | 3                   | —                   | —                   | —                   | —                   | —                   | —                   | —                   |
| 5th   | Discipline power                                                                                    | 6                   | 4                   | —                   | —                   | —                   | —                   | —                   | —                   | —                   |
| 6th   | Discipline spell                                                                                    | 6                   | 5                   | 3                   | —                   | —                   | —                   | —                   | —                   | —                   |
| 7th   | Phrenic amplification                                                                               | 6                   | 6                   | 4                   | —                   | —                   | —                   | —                   | —                   | —                   |
| 8th   | Discipline spell                                                                                    | 6                   | 6                   | 5                   | 3                   | —                   | —                   | —                   | —                   | —                   |
| 9th   | Telepathic bond                                                                                     | 6                   | 6                   | 6                   | 4                   | —                   | —                   | —                   | —                   | —                   |
| 10th  | Discipline spell                                                                                    | 6                   | 6                   | 6                   | 5                   | 3                   | —                   | —                   | —                   | —                   |
| 11th  | Major amplifications, phrenic amplification                                                         | 6                   | 6                   | 6                   | 6                   | 4                   | —                   | —                   | —                   | —                   |
| 12th  | Discipline spell                                                                                    | 6                   | 6                   | 6                   | 6                   | 5                   | 3                   | —                   | —                   | —                   |
| 13th  | Discipline power                                                                                    | 6                   | 6                   | 6                   | 6                   | 6                   | 4                   | —                   | —                   | —                   |
| 14th  | Discipline spell                                                                                    | 6                   | 6                   | 6                   | 6                   | 6                   | 5                   | 3                   | —                   | —                   |
| 15th  | Phrenic amplification                                                                               | 6                   | 6                   | 6                   | 6                   | 6                   | 6                   | 4                   | —                   | —                   |
| 16th  | Discipline spell                                                                                    | 6                   | 6                   | 6                   | 6                   | 6                   | 6                   | 5                   | 3                   | —                   |
| 17th  | Telepathy                                                                                           | 6                   | 6                   | 6                   | 6                   | 6                   | 6                   | 6                   | 4                   | —                   |
| 18th  | Discipline spell                                                                                    | 6                   | 6                   | 6                   | 6                   | 6                   | 6                   | 6                   | 5                   | 3                   |
| 19th  | Phrenic amplification                                                                               | 6                   | 6                   | 6                   | 6                   | 6                   | 6                   | 6                   | 6                   | 4                   |
| 20th  | Remade self                                                                                         | 6                   | 6                   | 6                   | 6                   | 6                   | 6                   | 6                   | 6                   | 6                   |

**Table: Psychic Spells Known** ^table-psychic-spells-known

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

All of the following are class features of the psychic.

**Weapon and Armor Proficiency**: A psychic is proficient with all simple weapons, but not with any type of armor or shield. ^psychic-proficiency

**Spells**: A psychic casts [[rangoric-srd/spells/Magic Overview#Psychic Magic|psychic spells]] drawn from the [[rangoric-srd/spells/Psychic Spell List|psychic spell list]]. She can cast any spell she knows without preparing it ahead of time. To learn or cast a spell, a psychic must have an Intelligence score equal to at least 10 + the spell level. The attack bonus of a psychic’s spell is equal to the spell’s level + the psychic’s Intelligence modifier. ^psychic-spells

A psychic can cast only a certain number of spells of each spell level per day. Her base daily spell allotment is given on [[rangoric-srd/classes/Psychic (Class)#^table-the-psychic|Table: The Psychic]]. In addition, she receives bonus spells per day if she has a high Intelligence score.

The psychic’s selection of spells is limited. A psychic begins play knowing four 0-level spells and two 1st-level spells of the psychic’s choice. At each new psychic level, she learns one or more new spells, as indicated on [[rangoric-srd/classes/Psychic (Class)#^table-psychic-spells-known|Table: Psychic Spells Known]]. Unlike a psychic’s spells per day, the number of spells a psychic knows isn’t affected by her Intelligence score; the numbers on Table: Psychic Spells Known are fixed.

At 4th level and every even-numbered level thereafter (6th, 8th, and so on), a psychic can choose to learn a single new spell in place of one she already knows. In effect, the psychic loses the old spell in exchange for the new one. The new spell’s level must be the same as that of the spell being exchanged, and it must be at least 1 level lower than the highest-level spell from the psychic’s class list that the psychic can cast. A psychic can swap only a single spell at any given level, and must choose whether or not to swap the spell at the same time that she gains new spells known for the level.

A psychic need not prepare her spells in advance. She can cast any psychic spell she knows at any time, assuming she has not yet used up her allotment of spells per day for the spell’s level.

**Knacks**: Psychics learn a number of knacks, or 0-level spells, as noted on Table: Psychic Spells Known. These spells are cast like any other spell, but they don’t consume any slots and can be used again. Knacks cast using other spell slots (due to metamagic feats, for example) consume spell slots as normal. ^psychic-knacks

**Phrenic Pool (Su)**: A psychic has a pool of supernatural mental energy that she can draw upon to manipulate psychic spells as she casts them. The maximum number of points in a psychic’s phrenic pool is equal to 1/2 her psychic level + her Wisdom or Charisma modifier, as determined by her [[rangoric-srd/classes/Psychic (Class)#^psychic-discipline|psychic discipline]]. The phrenic pool is replenished each morning after 8 hours of rest or meditation; these hours don’t need to be consecutive. The psychic might be able to recharge points in her phrenic pool in additional circumstances dictated by her psychic discipline. Points gained in excess of the pool’s maximum are lost. ^psychic-phrenic-pool

**Phrenic Amplifications**: A psychic develops particular techniques to empower her spellcasting, called [[rangoric-srd/class-options/phrenic-amplifications/Phrenic Amplifications|phrenic amplifications]]. The psychic can activate a phrenic amplification only while casting a spell using psychic magic, and the amplification modifies either the spell’s effects or the process of casting it. The spell being cast is called the linked spell. The psychic can activate only one amplification each time she casts a spell, and doing so is part of the action used to cast the spell. She can use any amplification she knows with any psychic spell, unless the amplification’s description states that it can be linked only to certain types of spells. A psychic learns one phrenic amplification at 1st level, selected from the list below. At 3rd level and every 4 levels thereafter, the psychic learns a new phrenic amplification. A phrenic amplification can’t be selected more than once. Once a phrenic amplification has been selected, it can’t be changed. Phrenic amplifications require the psychic to expend 1 or more points from her phrenic pool to function. ^psychic-phrenic-amplifications

![[rangoric-srd/class-options/phrenic-amplifications/Complex Countermeasure (Phrenic Amplification)]]

![[rangoric-srd/class-options/phrenic-amplifications/Conjured Armor (Phrenic Amplification)]]

![[rangoric-srd/class-options/phrenic-amplifications/Defensive Prognostication (Phrenic Amplification)]]

![[rangoric-srd/class-options/phrenic-amplifications/Focused Force (Phrenic Amplification)]]

![[rangoric-srd/class-options/phrenic-amplifications/Intense Focus (Phrenic Amplification)]]

![[rangoric-srd/class-options/phrenic-amplifications/Mindshield (Phrenic Amplification)]]

![[rangoric-srd/class-options/phrenic-amplifications/Mindtouch (Phrenic Amplification)]]

![[rangoric-srd/class-options/phrenic-amplifications/Ongoing Defense (Phrenic Amplification)]]

![[rangoric-srd/class-options/phrenic-amplifications/Overpowering Mind (Phrenic Amplification)]]

![[rangoric-srd/class-options/phrenic-amplifications/Relentless Casting (Phrenic Amplification)]]

![[rangoric-srd/class-options/phrenic-amplifications/Undercast Surge (Phrenic Amplification)]]

![[rangoric-srd/class-options/phrenic-amplifications/Will of the Dead (Phrenic Amplification)]]

**Psychic Discipline (Ex or Sp)**: Each psychic accesses and improves her mental powers through a particular method, such as rigorous study or attaining a particular mental state. This is called her psychic discipline. She gains additional spells known based on her selected discipline. The choice of discipline must be made at 1st level; once made, it can’t be changed. Each psychic discipline gives the psychic a number of discipline powers (at 1st, 5th, and 13th levels), and grants her additional spells known. In addition, the discipline determines which ability score the psychic uses for her phrenic pool and phrenic amplifications abilities. The attack bonus of a psychic discipline ability against a defense equals 1/2 the psychic’s level + the psychic’s Intelligence modifier. ^psychic-discipline

At 1st level, a psychic learns an additional spell determined by her discipline. She learns another additional spell at 4th level and every 2 levels thereafter, until learning the final one at 18th level. These spells are in addition to the number of spells given on Table: Psychic Spells Known. Spells learned from a discipline can’t be exchanged for different spells at higher levels.

The disciplines are in [[rangoric-srd/class-options/psychic-disciplines/Psychic Disciplines|Psychic Disciplines]], one note each: [[rangoric-srd/class-options/psychic-disciplines/Abomination Discipline|abomination]], [[rangoric-srd/class-options/psychic-disciplines/Dream Discipline|dream]], [[rangoric-srd/class-options/psychic-disciplines/Faith Discipline|faith]], [[rangoric-srd/class-options/psychic-disciplines/Lore Discipline|lore]], [[rangoric-srd/class-options/psychic-disciplines/Pain Discipline|pain]], [[rangoric-srd/class-options/psychic-disciplines/Psychedelia Discipline|psychedelia]], [[rangoric-srd/class-options/psychic-disciplines/Rapport Discipline|rapport]], [[rangoric-srd/class-options/psychic-disciplines/Self-Perfection Discipline|self-perfection]], [[rangoric-srd/class-options/psychic-disciplines/Tranquility Discipline|tranquility]].

**Detect Thoughts (Sp)**: At 2nd level, a psychic can use _[[rangoric-srd/spells/Detect Thoughts|detect thoughts]]_ as a spell-like ability once per day. She can also expend any unused spell slot of 1st level or higher to cast _detect thoughts_. If she does so, she uses the level of the spell slot expended to determine the attack bonus against Will. When a psychic gains this ability, if she knows _detect thoughts_, she can learn a different 1st-level spell in place of _detect thoughts_, losing the old spell in exchange for the new one. ^psychic-detect-thoughts

**Telepathic Bond (Sp)**: At 9th level, a psychic can use _[[rangoric-srd/spells/Telepathic Bond|telepathic bond]]_ as a spell-like ability once per day, using her psychic level as her caster level. She can’t leave herself out of a bond created in this way. She can also expend any unused spell slot of 4th level or higher to cast _telepathic bond_. Casting the spell using a higher-level spell slot gives no benefit on its own, but the psychic can apply metamagic feats that would increase the spell level to the appropriate level. For instance, if the psychic knows [[rangoric-srd/feats/Extend Spell|Extend Spell]], she can use a 5th-level spell slot to cast extended _telepathic bond_ as a full action. When a psychic who knows _telepathic bond_ gains this ability, she can learn a different 4th-level spell in place of _telepathic bond_, losing the old spell in exchange for the new one. ^psychic-telepathic-bond

**Major Amplifications**: At 11th level and every 4 levels thereafter, a psychic can choose one of the following major amplifications in place of a phrenic amplification. ^psychic-major-amplifications

![[rangoric-srd/class-options/phrenic-amplifications/Dispelling Pulse (Phrenic Amplification)]]

![[rangoric-srd/class-options/phrenic-amplifications/Dual Amplification (Phrenic Amplification)]]

![[rangoric-srd/class-options/phrenic-amplifications/Mimic Metamagic (Phrenic Amplification)]]

![[rangoric-srd/class-options/phrenic-amplifications/Space-Rending Spell (Phrenic Amplification)]]

![[rangoric-srd/class-options/phrenic-amplifications/Subordinate Spell (Phrenic Amplification)]]

![[rangoric-srd/class-options/phrenic-amplifications/Synaptic Shock (Phrenic Amplification)]]

![[rangoric-srd/class-options/phrenic-amplifications/Turning Shield (Phrenic Amplification)]]

**Telepathy (Su)**: At 17th level, the psychic can mentally communicate with any other creature within 100 feet that has a language. It is possible to address multiple creatures at once telepathically, although maintaining a telepathic conversation with more than one creature at a time is just as difficult as both speaking and listening to multiple people at the same time. When a psychic who knows _[[rangoric-srd/spells/Telepathy|telepathy]]_ gains this ability, she can learn a different 5th-level spell in place of _telepathy_, losing the old spell in exchange for the new one. ^psychic-telepathy

**Remade Self (Sp)**: At 20th level, the psychic is affected by one of the following spells as a constant spell-like ability: _[[rangoric-srd/spells/Arcane Sight|arcane sight]]_, _[[rangoric-srd/spells/Fly|fly]]_, _[[rangoric-srd/spells/Haste|haste]]_, _[[rangoric-srd/spells/Heroism|heroism]]_, _[[rangoric-srd/spells/Nondetection|nondetection]]_, or _[[rangoric-srd/spells/Tongues|tongues]]_. This ability is chosen when the psychic reaches 20th level and can’t be changed. While the psychic is under the effects of this spell-like ability, each time she casts a psychic spell, she can link one phrenic amplification or major amplification she knows that has a point cost of 1 to that spell without spending any points from her phrenic pool. This amplification is in addition to the normal maximum of one amplification per spell. ^psychic-remade-self

**Archetypes**: A psychic can take one or more [[rangoric-srd/class-options/archetypes/Archetypes|archetypes]], which replace some of the class features above with others. The psychic’s archetypes, with what each replaces: ^psychic-archetypes

![[rangoric-srd/class-options/archetypes/Archetypes Index.base#Psychic]]
