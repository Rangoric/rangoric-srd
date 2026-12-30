---
srd-type: "class"
section: "Classes"
alignment: "Any nonlawful"
hit-die: "d8"
bab: medium
fort: poor
ref: good
will: good
skill-points: "6 + Int modifier"
status: draft
pi-review: 2026-11-06
decks:
  - id: bard-spellcasting-level
    name: "Spellcasting"
    capacity:
      - tag: spellcasting/bard
        value: 1
  - id: bard-features
    name: "Class Features"
    cards: [hit-die-d8, bab-medium, fortitude-poor, reflex-good, will-good, skill-points-6, bard-level-point]
  - id: bard-versatile-performance
    name: "Versatile Performance"
    capacity:
      - tag: versatile-performance
        value: 1
  - id: bard-spell-levels
    name: "Spell Levels"
    cards: [bard-spells-0, bard-spells-1, bard-spells-2, bard-spells-3, bard-spells-4, bard-spells-5, bard-spells-6]
cards:
  - id: bard-spellcasting
    name: "Bard Spellcasting"
    tags: [spellcasting, spellcasting/bard, spellcasting-ability/charisma, spell-type/arcane, unique, abstract]
    effects:
      - on: Bard Caster Level
        type: levels
        magnitude: 1
      - override: query-bard-caster-level
      - override: query-bard-caster-level-for
      - override: query-bard-casts-spell-level
      - override: query-bard-on-spell-list
  - id: query-bard-caster-level
    name: "Bard Caster Level"
    tags: [query]
    overrides: query-caster-level
    steps:
      - add-value: [Bard Caster Level, Caster Level]
        best-of: [alchemical, competence, enhancement, inherent, insight, luck, morale, profane, sacred, trait]
        sum-of: [levels, ancestry, circumstance, untyped, penalty]
      - add-query: query-negative-level-penalty
      - at-least: 0
  - id: query-bard-caster-level-for
    name: "Bard Caster Level For"
    tags: [query]
    overrides: query-caster-level-for
    params: [casting]
    steps:
      - count-cards-by-tags: [spellcasting/bard, $casting]
      - at-most: 1
      - multiply-query: query-bard-caster-level
  - id: query-bard-casts-spell-level
    name: "Bard Casts Spell Level"
    tags: [query]
    overrides: query-casts-spell-level
    params: [casting, spell-level]
    steps:
      - count-cards-by-tags: [spellcasting/bard, $casting]
      - at-most: 1
      - multiply-query: query-spell-level-reached
        query-params:
          highest-spell-level: Bard Highest Spell Level
          lowest-spell-level: 0
          spell-level: $spell-level
      - multiply-query: query-spell-level-score-met
        query-params:
          class: spellcasting/bard
          ability-for: spellcasting-ability-for/bard
          spell-level: $spell-level
  - id: query-bard-on-spell-list
    name: "Bard On Spell List"
    tags: [query]
    overrides: query-on-spell-list
    params: [casting]
    steps:
      - count-subject-tags: spell-level/bard-0
      - count-subject-tags: spell-level/bard-1
      - count-subject-tags: spell-level/bard-2
      - count-subject-tags: spell-level/bard-3
      - count-subject-tags: spell-level/bard-4
      - count-subject-tags: spell-level/bard-5
      - count-subject-tags: spell-level/bard-6
      - at-most: 1
      - multiply-query: query-casts-as
        query-params:
          class: spellcasting/bard
          casting: $casting
  - id: bard-spellcasting-1
    base: bard-spellcasting
    name: "Bard Spellcasting 1"
    decks: [bard-spell-levels]
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/bard
        minimum: 1
    effects:
      - on: Bard Highest Spell Level
        type: base
        magnitude: 1
      - on: Bard Spells per Day (1st)
        type: base
        magnitude: 1
      - on: Bard Spells Known (0)
        type: base
        magnitude: 4
      - on: Bard Spells Known (1st)
        type: base
        magnitude: 2
  - id: bard-spellcasting-2
    base: bard-spellcasting
    name: "Bard Spellcasting 2"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/bard
        minimum: 1
    effects:
      - on: Bard Spells per Day (1st)
        type: base
        magnitude: 2
      - on: Bard Spells Known (0)
        type: base
        magnitude: 5
      - on: Bard Spells Known (1st)
        type: base
        magnitude: 3
  - id: bard-spellcasting-3
    base: bard-spellcasting
    name: "Bard Spellcasting 3"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/bard
        minimum: 2
    effects:
      - on: Bard Spells per Day (1st)
        type: base
        magnitude: 3
      - on: Bard Spells Known (0)
        type: base
        magnitude: 6
      - on: Bard Spells Known (1st)
        type: base
        magnitude: 4
  - id: bard-spellcasting-4
    base: bard-spellcasting
    name: "Bard Spellcasting 4"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/bard
        minimum: 3
    effects:
      - on: Bard Highest Spell Level
        type: base
        magnitude: 2
      - on: Bard Spells per Day (2nd)
        type: base
        magnitude: 1
      - on: Bard Spells Known (2nd)
        type: base
        magnitude: 2
  - id: bard-spellcasting-5
    base: bard-spellcasting
    name: "Bard Spellcasting 5"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/bard
        minimum: 4
    effects:
      - on: Bard Spells per Day (1st)
        type: base
        magnitude: 4
      - on: Bard Spells per Day (2nd)
        type: base
        magnitude: 2
      - on: Bard Spells Known (2nd)
        type: base
        magnitude: 3
  - id: bard-spellcasting-6
    base: bard-spellcasting
    name: "Bard Spellcasting 6"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/bard
        minimum: 5
    effects:
      - on: Bard Spells per Day (2nd)
        type: base
        magnitude: 3
      - on: Bard Spells Known (2nd)
        type: base
        magnitude: 4
  - id: bard-spellcasting-7
    base: bard-spellcasting
    name: "Bard Spellcasting 7"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/bard
        minimum: 6
    effects:
      - on: Bard Highest Spell Level
        type: base
        magnitude: 3
      - on: Bard Spells per Day (3rd)
        type: base
        magnitude: 1
      - on: Bard Spells Known (1st)
        type: base
        magnitude: 5
      - on: Bard Spells Known (3rd)
        type: base
        magnitude: 2
  - id: bard-spellcasting-8
    base: bard-spellcasting
    name: "Bard Spellcasting 8"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/bard
        minimum: 7
    effects:
      - on: Bard Spells per Day (2nd)
        type: base
        magnitude: 4
      - on: Bard Spells per Day (3rd)
        type: base
        magnitude: 2
      - on: Bard Spells Known (3rd)
        type: base
        magnitude: 3
  - id: bard-spellcasting-9
    base: bard-spellcasting
    name: "Bard Spellcasting 9"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/bard
        minimum: 8
    effects:
      - on: Bard Spells per Day (1st)
        type: base
        magnitude: 5
      - on: Bard Spells per Day (3rd)
        type: base
        magnitude: 3
      - on: Bard Spells Known (3rd)
        type: base
        magnitude: 4
  - id: bard-spellcasting-10
    base: bard-spellcasting
    name: "Bard Spellcasting 10"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/bard
        minimum: 9
    effects:
      - on: Bard Highest Spell Level
        type: base
        magnitude: 4
      - on: Bard Spells per Day (4th)
        type: base
        magnitude: 1
      - on: Bard Spells Known (2nd)
        type: base
        magnitude: 5
      - on: Bard Spells Known (4th)
        type: base
        magnitude: 2
  - id: bard-spellcasting-11
    base: bard-spellcasting
    name: "Bard Spellcasting 11"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/bard
        minimum: 10
    effects:
      - on: Bard Spells per Day (3rd)
        type: base
        magnitude: 4
      - on: Bard Spells per Day (4th)
        type: base
        magnitude: 2
      - on: Bard Spells Known (1st)
        type: base
        magnitude: 6
      - on: Bard Spells Known (4th)
        type: base
        magnitude: 3
  - id: bard-spellcasting-12
    base: bard-spellcasting
    name: "Bard Spellcasting 12"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/bard
        minimum: 11
    effects:
      - on: Bard Spells per Day (2nd)
        type: base
        magnitude: 5
      - on: Bard Spells per Day (4th)
        type: base
        magnitude: 3
      - on: Bard Spells Known (4th)
        type: base
        magnitude: 4
  - id: bard-spellcasting-13
    base: bard-spellcasting
    name: "Bard Spellcasting 13"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/bard
        minimum: 12
    effects:
      - on: Bard Highest Spell Level
        type: base
        magnitude: 5
      - on: Bard Spells per Day (5th)
        type: base
        magnitude: 1
      - on: Bard Spells Known (3rd)
        type: base
        magnitude: 5
      - on: Bard Spells Known (5th)
        type: base
        magnitude: 2
  - id: bard-spellcasting-14
    base: bard-spellcasting
    name: "Bard Spellcasting 14"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/bard
        minimum: 13
    effects:
      - on: Bard Spells per Day (4th)
        type: base
        magnitude: 4
      - on: Bard Spells per Day (5th)
        type: base
        magnitude: 2
      - on: Bard Spells Known (2nd)
        type: base
        magnitude: 6
      - on: Bard Spells Known (5th)
        type: base
        magnitude: 3
  - id: bard-spellcasting-15
    base: bard-spellcasting
    name: "Bard Spellcasting 15"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/bard
        minimum: 14
    effects:
      - on: Bard Spells per Day (3rd)
        type: base
        magnitude: 5
      - on: Bard Spells per Day (5th)
        type: base
        magnitude: 3
      - on: Bard Spells Known (5th)
        type: base
        magnitude: 4
  - id: bard-spellcasting-16
    base: bard-spellcasting
    name: "Bard Spellcasting 16"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/bard
        minimum: 15
    effects:
      - on: Bard Highest Spell Level
        type: base
        magnitude: 6
      - on: Bard Spells per Day (6th)
        type: base
        magnitude: 1
      - on: Bard Spells Known (4th)
        type: base
        magnitude: 5
      - on: Bard Spells Known (6th)
        type: base
        magnitude: 2
  - id: bard-spellcasting-17
    base: bard-spellcasting
    name: "Bard Spellcasting 17"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/bard
        minimum: 16
    effects:
      - on: Bard Spells per Day (5th)
        type: base
        magnitude: 4
      - on: Bard Spells per Day (6th)
        type: base
        magnitude: 2
      - on: Bard Spells Known (3rd)
        type: base
        magnitude: 6
      - on: Bard Spells Known (6th)
        type: base
        magnitude: 3
  - id: bard-spellcasting-18
    base: bard-spellcasting
    name: "Bard Spellcasting 18"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/bard
        minimum: 17
    effects:
      - on: Bard Spells per Day (4th)
        type: base
        magnitude: 5
      - on: Bard Spells per Day (6th)
        type: base
        magnitude: 3
      - on: Bard Spells Known (6th)
        type: base
        magnitude: 4
  - id: bard-spellcasting-19
    base: bard-spellcasting
    name: "Bard Spellcasting 19"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/bard
        minimum: 18
    effects:
      - on: Bard Spells per Day (5th)
        type: base
        magnitude: 5
      - on: Bard Spells per Day (6th)
        type: base
        magnitude: 4
      - on: Bard Spells Known (5th)
        type: base
        magnitude: 5
  - id: bard-spellcasting-20
    base: bard-spellcasting
    name: "Bard Spellcasting 20"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/bard
        minimum: 19
    effects:
      - on: Bard Spells per Day (6th)
        type: base
        magnitude: 5
      - on: Bard Spells Known (4th)
        type: base
        magnitude: 6
      - on: Bard Spells Known (6th)
        type: base
        magnitude: 5
  - id: bard-level-0
    name: "Bard"
    tags: [class-level, class-level/bard, level-slot, abstract, unique]
    decks: [bard-features, bard-spellcasting-level]
  - id: bard-level-1
    base: bard-level-0
    name: "Bard 1"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/bard
        maximum: 0
        as-of: levels
    decks:
      - id: bard-features
        cards: [reflex-good-bonus, will-good-bonus, bard-bardic-knowledge, bard-bardic-performance, bard-cantrips, bard-masterpieces, bard-countersong, bard-distraction, bard-fascinate, bard-inspire-courage]
      - id: bard-class-skills
        name: "Class Skills"
        cards: [class-skill-acrobatics, class-skill-athletics, class-skill-deception, class-skill-emulation, class-skill-escape-artist, class-skill-imitation, class-skill-intimidation, class-skill-investigation, class-skill-knowledge-all, class-skill-mysticism, class-skill-perception, class-skill-persuasion, class-skill-sense-motive, class-skill-sleight-of-hand, class-skill-stealth]
      - id: proficiencies
        name: "Proficiencies"
        cards: [simple-weapon-proficiency, weapon-proficiency-longsword, weapon-proficiency-rapier, weapon-proficiency-sap, weapon-proficiency-short-sword, weapon-proficiency-shortbow, weapon-proficiency-whip, armor-proficiency-light, shield-proficiency]
  - id: bard-level-2
    base: bard-level-0
    name: "Bard 2"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/bard
        minimum: 1
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/bard
        maximum: 1
        as-of: levels
    decks:
      - bard-versatile-performance
      - id: bard-features
        cards: [bard-well-versed]
  - id: bard-level-3
    base: bard-level-0
    name: "Bard 3"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/bard
        minimum: 2
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/bard
        maximum: 2
        as-of: levels
    decks:
      - id: bard-features
        cards: [bard-inspire-competence]
  - id: bard-level-4
    base: bard-level-0
    name: "Bard 4"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/bard
        minimum: 3
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/bard
        maximum: 3
        as-of: levels
  - id: bard-level-5
    base: bard-level-0
    name: "Bard 5"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/bard
        minimum: 4
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/bard
        maximum: 4
        as-of: levels
    decks:
      - id: bard-features
        cards: [bard-lore-master]
  - id: bard-level-6
    base: bard-level-0
    name: "Bard 6"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/bard
        minimum: 5
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/bard
        maximum: 5
        as-of: levels
    decks:
      - bard-versatile-performance
      - id: bard-features
        cards: [bard-suggestion]
  - id: bard-level-7
    base: bard-level-0
    name: "Bard 7"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/bard
        minimum: 6
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/bard
        maximum: 6
        as-of: levels
  - id: bard-level-8
    base: bard-level-0
    name: "Bard 8"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/bard
        minimum: 7
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/bard
        maximum: 7
        as-of: levels
    decks:
      - id: bard-features
        cards: [bard-dirge-of-doom]
  - id: bard-level-9
    base: bard-level-0
    name: "Bard 9"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/bard
        minimum: 8
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/bard
        maximum: 8
        as-of: levels
    decks:
      - id: bard-features
        cards: [bard-inspire-greatness]
  - id: bard-level-10
    base: bard-level-0
    name: "Bard 10"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/bard
        minimum: 9
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/bard
        maximum: 9
        as-of: levels
    decks:
      - bard-versatile-performance
      - id: bard-features
        cards: [bard-jack-of-all-trades]
  - id: bard-level-11
    base: bard-level-0
    name: "Bard 11"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/bard
        minimum: 10
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/bard
        maximum: 10
        as-of: levels
  - id: bard-level-12
    base: bard-level-0
    name: "Bard 12"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/bard
        minimum: 11
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/bard
        maximum: 11
        as-of: levels
    decks:
      - id: bard-features
        cards: [bard-soothing-performance, bard-song-of-freedom]
  - id: bard-level-13
    base: bard-level-0
    name: "Bard 13"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/bard
        minimum: 12
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/bard
        maximum: 12
        as-of: levels
  - id: bard-level-14
    base: bard-level-0
    name: "Bard 14"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/bard
        minimum: 13
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/bard
        maximum: 13
        as-of: levels
    decks:
      - bard-versatile-performance
      - id: bard-features
        cards: [bard-frightening-tune]
  - id: bard-level-15
    base: bard-level-0
    name: "Bard 15"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/bard
        minimum: 14
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/bard
        maximum: 14
        as-of: levels
    decks:
      - id: bard-features
        cards: [bard-inspire-heroics]
  - id: bard-level-16
    base: bard-level-0
    name: "Bard 16"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/bard
        minimum: 15
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/bard
        maximum: 15
        as-of: levels
    decks:
      - id: bard-features
        cards: [bard-jack-of-all-trades-class-skills]
  - id: bard-level-17
    base: bard-level-0
    name: "Bard 17"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/bard
        minimum: 16
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/bard
        maximum: 16
        as-of: levels
  - id: bard-level-18
    base: bard-level-0
    name: "Bard 18"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/bard
        minimum: 17
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/bard
        maximum: 17
        as-of: levels
    decks:
      - bard-versatile-performance
      - id: bard-features
        cards: [bard-mass-suggestion]
  - id: bard-level-19
    base: bard-level-0
    name: "Bard 19"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/bard
        minimum: 18
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/bard
        maximum: 18
        as-of: levels
    decks:
      - id: bard-features
        cards: [bard-jack-of-all-trades-take-10]
  - id: bard-level-20
    base: bard-level-0
    name: "Bard 20"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/bard
        minimum: 19
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/bard
        maximum: 19
        as-of: levels
    decks:
      - id: bard-features
        cards: [bard-deadly-performance]
  - id: bard-level-point
    name: "Bard Level +1"
    on: Bard Level
    type: levels
    magnitude: 1
  - id: query-bard-level
    name: "Bard Level"
    tags: [query]
    steps:
      - add-value: Bard Level
        sum-of: [levels]
  - id: bard-bardic-knowledge
    name: "Bardic Knowledge"
    effects:
      - on: Knowledge
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 1
      - on: Knowledge
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 4
      - on: Knowledge
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 6
      - on: Knowledge
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 8
      - on: Knowledge
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 10
      - on: Knowledge
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 12
      - on: Knowledge
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 14
      - on: Knowledge
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 16
      - on: Knowledge
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 18
      - on: Knowledge
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 20
      - on: Background (astrology)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 1
      - on: Background (astrology)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 4
      - on: Background (astrology)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 6
      - on: Background (astrology)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 8
      - on: Background (astrology)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 10
      - on: Background (astrology)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 12
      - on: Background (astrology)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 14
      - on: Background (astrology)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 16
      - on: Background (astrology)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 18
      - on: Background (astrology)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 20
      - on: Background (dragons)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 1
      - on: Background (dragons)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 4
      - on: Background (dragons)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 6
      - on: Background (dragons)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 8
      - on: Background (dragons)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 10
      - on: Background (dragons)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 12
      - on: Background (dragons)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 14
      - on: Background (dragons)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 16
      - on: Background (dragons)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 18
      - on: Background (dragons)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 20
      - on: Background (fey)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 1
      - on: Background (fey)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 4
      - on: Background (fey)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 6
      - on: Background (fey)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 8
      - on: Background (fey)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 10
      - on: Background (fey)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 12
      - on: Background (fey)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 14
      - on: Background (fey)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 16
      - on: Background (fey)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 18
      - on: Background (fey)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 20
      - on: Background (folk tales)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 1
      - on: Background (folk tales)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 4
      - on: Background (folk tales)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 6
      - on: Background (folk tales)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 8
      - on: Background (folk tales)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 10
      - on: Background (folk tales)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 12
      - on: Background (folk tales)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 14
      - on: Background (folk tales)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 16
      - on: Background (folk tales)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 18
      - on: Background (folk tales)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 20
      - on: Background (heraldry)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 1
      - on: Background (heraldry)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 4
      - on: Background (heraldry)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 6
      - on: Background (heraldry)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 8
      - on: Background (heraldry)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 10
      - on: Background (heraldry)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 12
      - on: Background (heraldry)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 14
      - on: Background (heraldry)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 16
      - on: Background (heraldry)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 18
      - on: Background (heraldry)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 20
      - on: Background (poisons)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 1
      - on: Background (poisons)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 4
      - on: Background (poisons)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 6
      - on: Background (poisons)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 8
      - on: Background (poisons)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 10
      - on: Background (poisons)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 12
      - on: Background (poisons)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 14
      - on: Background (poisons)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 16
      - on: Background (poisons)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 18
      - on: Background (poisons)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 20
      - on: Background (runes)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 1
      - on: Background (runes)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 4
      - on: Background (runes)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 6
      - on: Background (runes)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 8
      - on: Background (runes)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 10
      - on: Background (runes)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 12
      - on: Background (runes)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 14
      - on: Background (runes)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 16
      - on: Background (runes)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 18
      - on: Background (runes)
        type: untyped
        magnitude: 1
        conditional-when-query: query-bard-level
        conditional-minimum: 20
      - on: Arcana Untrained Use
        type: base
        magnitude: 1
      - on: Dungeoneering Untrained Use
        type: base
        magnitude: 1
      - on: Nature Untrained Use
        type: base
        magnitude: 1
      - on: Psionics Untrained Use
        type: base
        magnitude: 1
      - on: Psychic Untrained Use
        type: base
        magnitude: 1
      - on: Society Untrained Use
        type: base
        magnitude: 1
      - on: Tactics Untrained Use
        type: base
        magnitude: 1
      - on: Theology Untrained Use
        type: base
        magnitude: 1
      - on: Background Lore Untrained Use
        type: base
        magnitude: 1
  - id: query-bardic-knowledge-check
    name: "Bardic Knowledge Check"
    tags: [query]
    steps:
      - add-query: query-bard-level
      - add-query: query-intelligence-modifier
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: bard-bardic-performance
    name: "Bardic Performance"
    tags: [bardic-performance]
    scalars:
      - id: rounds-spent
        max: query-bard-performance-rounds
  - id: query-bard-performance-rounds
    name: "Bardic Performance Rounds per Day"
    tags: [query]
    steps:
      - add-query: query-bard-level
      - multiply: 2
      - add: 2
      - add-query: query-charisma-modifier
      - add-value: Bardic Performance Rounds
        sum-of: [untyped]
      - at-least: 0
  - id: query-bardic-performance
    name: "Bardic Performance"
    tags: [query]
    steps:
      - count-cards-by-tags: bardic-performance
  - id: bard-cantrips
    name: "Cantrips"
  - id: bard-masterpieces
    name: "Masterpieces"
  - id: bard-countersong
    name: "Countersong"
    tags: [bardic-performance-type]
  - id: bard-distraction
    name: "Distraction"
    tags: [bardic-performance-type]
  - id: bard-fascinate
    name: "Fascinate"
    tags: [bardic-performance-type]
  - id: bard-inspire-courage
    name: "Inspire Courage"
    tags: [bardic-performance-type]
  - id: bard-inspire-competence
    name: "Inspire Competence"
    tags: [bardic-performance-type]
  - id: bard-suggestion
    name: "Suggestion"
    tags: [bardic-performance-type]
  - id: bard-dirge-of-doom
    name: "Dirge of Doom"
    tags: [bardic-performance-type]
  - id: bard-inspire-greatness
    name: "Inspire Greatness"
    tags: [bardic-performance-type]
  - id: bard-soothing-performance
    name: "Soothing Performance"
    tags: [bardic-performance-type]
  - id: bard-song-of-freedom
    name: "Song of Freedom"
    tags: [bardic-performance-type]
  - id: bard-frightening-tune
    name: "Frightening Tune"
    tags: [bardic-performance-type]
  - id: bard-inspire-heroics
    name: "Inspire Heroics"
    tags: [bardic-performance-type]
  - id: bard-mass-suggestion
    name: "Mass Suggestion"
    tags: [bardic-performance-type]
  - id: bard-deadly-performance
    name: "Deadly Performance"
    tags: [bardic-performance-type]
  - id: bard-well-versed
    name: "Well-Versed"
  - id: bard-lore-master
    name: "Lore Master"
    scalars:
      - id: uses-spent
        max: query-bard-lore-master-uses
    effects:
      - on: Arcana Take 10 Under Stress
        type: base
        magnitude: 1
        conditional-when-query: query-skill-arcana-trained
      - on: Dungeoneering Take 10 Under Stress
        type: base
        magnitude: 1
        conditional-when-query: query-skill-dungeoneering-trained
      - on: Nature Take 10 Under Stress
        type: base
        magnitude: 1
        conditional-when-query: query-skill-nature-trained
      - on: Psionics Take 10 Under Stress
        type: base
        magnitude: 1
        conditional-when-query: query-skill-psionics-trained
      - on: Psychic Take 10 Under Stress
        type: base
        magnitude: 1
        conditional-when-query: query-skill-psychic-trained
      - on: Society Take 10 Under Stress
        type: base
        magnitude: 1
        conditional-when-query: query-skill-society-trained
      - on: Tactics Take 10 Under Stress
        type: base
        magnitude: 1
        conditional-when-query: query-skill-tactics-trained
      - on: Theology Take 10 Under Stress
        type: base
        magnitude: 1
        conditional-when-query: query-skill-theology-trained
    decks:
      - id: actions
        name: "Actions"
        cards: [bard-lore-master-take-20]
  - id: bard-lore-master-take-20
    name: "Lore Master: Take 20"
    tags: [action, purely-mental]
    action-type: standard
    recoil:
      - spend: uses-spent
        of: bard-lore-master
  - id: query-bard-lore-master-uses
    name: "Lore Master Uses"
    tags: [query]
    steps:
      - add-query: query-bard-level
      - add: 1
      - divide: 6
      - at-most: 3
  - id: bard-jack-of-all-trades
    name: "Jack-of-All-Trades"
    effects:
      - on: Arcana Untrained Use
        type: base
        magnitude: 1
      - on: Dungeoneering Untrained Use
        type: base
        magnitude: 1
      - on: Nature Untrained Use
        type: base
        magnitude: 1
      - on: Psionics Untrained Use
        type: base
        magnitude: 1
      - on: Psychic Untrained Use
        type: base
        magnitude: 1
      - on: Society Untrained Use
        type: base
        magnitude: 1
      - on: Tactics Untrained Use
        type: base
        magnitude: 1
      - on: Theology Untrained Use
        type: base
        magnitude: 1
      - on: Background Lore Untrained Use
        type: base
        magnitude: 1
  - id: bard-jack-of-all-trades-class-skills
    name: "Jack-of-All-Trades: Class Skills"
    decks:
      - id: bard-all-class-skills
        name: "Class Skills"
        cards: [class-skill-acrobatics, class-skill-alchemy, class-skill-animal-handling, class-skill-appraise, class-skill-arcana, class-skill-athletics, class-skill-background, class-skill-computers, class-skill-deception, class-skill-dungeoneering, class-skill-emulation, class-skill-engineering, class-skill-escape-artist, class-skill-fieldcraft, class-skill-imitation, class-skill-intimidation, class-skill-investigation, class-skill-linguistics, class-skill-medicine, class-skill-meditation, class-skill-mysticism, class-skill-nature, class-skill-perception, class-skill-performance, class-skill-persuasion, class-skill-piloting, class-skill-psionics, class-skill-psychic, class-skill-sense-motive, class-skill-sleight-of-hand, class-skill-society, class-skill-stealth, class-skill-tactics, class-skill-theology]
  - id: bard-jack-of-all-trades-take-10
    name: "Jack-of-All-Trades: Take 10"
    effects:
      - on: Take 10 Under Stress
        type: base
        magnitude: 1
      - on: Take 10 Where Not Allowed
        type: base
        magnitude: 1
  - id: query-versatile-performance-act-deception
    name: "Deception by Performance (act)"
    tags: [query]
    overrides: query-skill-deception
    steps:
      - add-query: query-skill-performance
        query-params:
          skill: "Performance (act)"
  - id: query-versatile-performance-act-imitation
    name: "Imitation by Performance (act)"
    tags: [query]
    overrides: query-skill-imitation
    steps:
      - add-query: query-skill-performance
        query-params:
          skill: "Performance (act)"
  - id: query-versatile-performance-comedy-deception
    name: "Deception by Performance (comedy)"
    tags: [query]
    overrides: query-skill-deception
    steps:
      - add-query: query-skill-performance
        query-params:
          skill: "Performance (comedy)"
  - id: query-versatile-performance-comedy-intimidation
    name: "Intimidation by Performance (comedy)"
    tags: [query]
    overrides: query-skill-intimidation
    steps:
      - add-query: query-skill-performance
        query-params:
          skill: "Performance (comedy)"
  - id: query-versatile-performance-dance-acrobatics
    name: "Acrobatics by Performance (dance)"
    tags: [query]
    overrides: query-skill-acrobatics
    steps:
      - add-query: query-skill-performance
        query-params:
          skill: "Performance (dance)"
  - id: query-versatile-performance-keyboard-instruments-intimidation
    name: "Intimidation by Performance (keyboard instruments)"
    tags: [query]
    overrides: query-skill-intimidation
    steps:
      - add-query: query-skill-performance
        query-params:
          skill: "Performance (keyboard instruments)"
  - id: query-versatile-performance-keyboard-instruments-persuasion
    name: "Persuasion by Performance (keyboard instruments)"
    tags: [query]
    overrides: query-skill-persuasion
    steps:
      - add-query: query-skill-performance
        query-params:
          skill: "Performance (keyboard instruments)"
  - id: query-versatile-performance-oratory-persuasion
    name: "Persuasion by Performance (oratory)"
    tags: [query]
    overrides: query-skill-persuasion
    steps:
      - add-query: query-skill-performance
        query-params:
          skill: "Performance (oratory)"
  - id: query-versatile-performance-oratory-sense-motive
    name: "Sense Motive by Performance (oratory)"
    tags: [query]
    overrides: query-skill-sense-motive
    steps:
      - add-query: query-skill-performance
        query-params:
          skill: "Performance (oratory)"
  - id: query-versatile-performance-percussion-instruments-animal-handling
    name: "Animal Handling by Performance (percussion instruments)"
    tags: [query]
    overrides: query-skill-animal-handling
    steps:
      - add-query: query-skill-performance
        query-params:
          skill: "Performance (percussion instruments)"
  - id: query-versatile-performance-percussion-instruments-intimidation
    name: "Intimidation by Performance (percussion instruments)"
    tags: [query]
    overrides: query-skill-intimidation
    steps:
      - add-query: query-skill-performance
        query-params:
          skill: "Performance (percussion instruments)"
  - id: query-versatile-performance-sing-deception
    name: "Deception by Performance (sing)"
    tags: [query]
    overrides: query-skill-deception
    steps:
      - add-query: query-skill-performance
        query-params:
          skill: "Performance (sing)"
  - id: query-versatile-performance-sing-sense-motive
    name: "Sense Motive by Performance (sing)"
    tags: [query]
    overrides: query-skill-sense-motive
    steps:
      - add-query: query-skill-performance
        query-params:
          skill: "Performance (sing)"
  - id: query-versatile-performance-string-instruments-deception
    name: "Deception by Performance (string instruments)"
    tags: [query]
    overrides: query-skill-deception
    steps:
      - add-query: query-skill-performance
        query-params:
          skill: "Performance (string instruments)"
  - id: query-versatile-performance-string-instruments-persuasion
    name: "Persuasion by Performance (string instruments)"
    tags: [query]
    overrides: query-skill-persuasion
    steps:
      - add-query: query-skill-performance
        query-params:
          skill: "Performance (string instruments)"
  - id: query-versatile-performance-wind-instruments-animal-handling
    name: "Animal Handling by Performance (wind instruments)"
    tags: [query]
    overrides: query-skill-animal-handling
    steps:
      - add-query: query-skill-performance
        query-params:
          skill: "Performance (wind instruments)"
  - id: query-versatile-performance-wind-instruments-persuasion
    name: "Persuasion by Performance (wind instruments)"
    tags: [query]
    overrides: query-skill-persuasion
    steps:
      - add-query: query-skill-performance
        query-params:
          skill: "Performance (wind instruments)"
  - id: query-versatile-performance-dance-acrobatics-fly
    name: "Acrobatics to fly by Performance (dance)"
    tags: [query]
    overrides: query-skill-acrobatics-fly
    steps:
      - add-query: query-skill-performance
        query-params:
          skill: "Performance (dance)"
      - add-query: query-acrobatics-fly-maneuverability
      - add-query: query-acrobatics-fly-size
  - id: query-versatile-performance-dance-acrobatics-balance
    name: "Acrobatics to balance by Performance (dance)"
    tags: [query]
    overrides: query-skill-acrobatics-balance
    steps:
      - add-query: query-skill-performance
        query-params:
          skill: "Performance (dance)"
  - id: query-versatile-performance-dance-acrobatics-tumble
    name: "Acrobatics to tumble by Performance (dance)"
    tags: [query]
    overrides: query-skill-acrobatics-tumble
    steps:
      - add-query: query-skill-performance
        query-params:
          skill: "Performance (dance)"
      - add-value: Acrobatics to tumble
        sum-of: [penalty]
  - id: versatile-performance-act
    name: "Versatile Performance: Act"
    short-name: "Act"
    tags: [versatile-performance, unique]
    effects:
      - override: query-versatile-performance-act-deception
      - override: query-versatile-performance-act-imitation
  - id: versatile-performance-comedy
    name: "Versatile Performance: Comedy"
    short-name: "Comedy"
    tags: [versatile-performance, unique]
    effects:
      - override: query-versatile-performance-comedy-deception
      - override: query-versatile-performance-comedy-intimidation
  - id: versatile-performance-dance
    name: "Versatile Performance: Dance"
    short-name: "Dance"
    tags: [versatile-performance, unique]
    effects:
      - override: query-versatile-performance-dance-acrobatics
      - override: query-versatile-performance-dance-acrobatics-fly
      - override: query-versatile-performance-dance-acrobatics-balance
      - override: query-versatile-performance-dance-acrobatics-tumble
  - id: versatile-performance-keyboard-instruments
    name: "Versatile Performance: Keyboard Instruments"
    short-name: "Keyboard Instruments"
    tags: [versatile-performance, unique]
    effects:
      - override: query-versatile-performance-keyboard-instruments-intimidation
      - override: query-versatile-performance-keyboard-instruments-persuasion
  - id: versatile-performance-oratory
    name: "Versatile Performance: Oratory"
    short-name: "Oratory"
    tags: [versatile-performance, skald-versatile-performance, unique]
    effects:
      - override: query-versatile-performance-oratory-persuasion
      - override: query-versatile-performance-oratory-sense-motive
  - id: versatile-performance-percussion-instruments
    name: "Versatile Performance: Percussion Instruments"
    short-name: "Percussion Instruments"
    tags: [versatile-performance, skald-versatile-performance, unique]
    effects:
      - override: query-versatile-performance-percussion-instruments-animal-handling
      - override: query-versatile-performance-percussion-instruments-intimidation
  - id: versatile-performance-sing
    name: "Versatile Performance: Sing"
    short-name: "Sing"
    tags: [versatile-performance, skald-versatile-performance, unique]
    effects:
      - override: query-versatile-performance-sing-deception
      - override: query-versatile-performance-sing-sense-motive
  - id: versatile-performance-string-instruments
    name: "Versatile Performance: String Instruments"
    short-name: "String Instruments"
    tags: [versatile-performance, skald-versatile-performance, unique]
    effects:
      - override: query-versatile-performance-string-instruments-deception
      - override: query-versatile-performance-string-instruments-persuasion
  - id: versatile-performance-wind-instruments
    name: "Versatile Performance: Wind Instruments"
    short-name: "Wind Instruments"
    tags: [versatile-performance, skald-versatile-performance, unique]
    effects:
      - override: query-versatile-performance-wind-instruments-animal-handling
      - override: query-versatile-performance-wind-instruments-persuasion
  - id: bard-spells-0
    name: "Bard Spells (0)"
    tags: [action]
    decks:
      - id: bard-known-0
        name: "Known (0)"
        capacity:
          - tag: spell-level/bard-0
            value: query-spells-known
            query-params:
              spells-known: Bard Spells Known (0)
    do:
      - id: cast
        cast: bard-known-0
        spell-levels:
          - level: 0
            tag: spell-level/bard-0
        caster-level: query-bard-caster-level
        query-params:
          class: spellcasting/bard
          ability-for: spellcasting-ability-for/bard
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
  - id: bard-spells-1
    name: "Bard Spells (1st)"
    tags: [action]
    decks:
      - id: bard-known-1
        name: "Known (1st)"
        capacity:
          - tag: spell-level/bard-1
            value: query-spells-known
            query-params:
              spells-known: Bard Spells Known (1st)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/bard
          ability-for: spellcasting-ability-for/bard
          spells-per-day: Bard Spells per Day (1st)
          highest-spell-level: Bard Highest Spell Level
          spell-level: 1
    do:
      - id: cast
        cast: [bard-known-0, bard-known-1]
        spell-levels:
          - level: 0
            tag: spell-level/bard-0
          - level: 1
            tag: spell-level/bard-1
        caster-level: query-bard-caster-level
        query-params:
          class: spellcasting/bard
          ability-for: spellcasting-ability-for/bard
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: spent
  - id: bard-spells-2
    name: "Bard Spells (2nd)"
    tags: [action]
    decks:
      - id: bard-known-2
        name: "Known (2nd)"
        capacity:
          - tag: spell-level/bard-2
            value: query-spells-known
            query-params:
              spells-known: Bard Spells Known (2nd)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/bard
          ability-for: spellcasting-ability-for/bard
          spells-per-day: Bard Spells per Day (2nd)
          highest-spell-level: Bard Highest Spell Level
          spell-level: 2
    do:
      - id: cast
        cast: [bard-known-0, bard-known-1, bard-known-2]
        spell-levels:
          - level: 0
            tag: spell-level/bard-0
          - level: 1
            tag: spell-level/bard-1
          - level: 2
            tag: spell-level/bard-2
        caster-level: query-bard-caster-level
        query-params:
          class: spellcasting/bard
          ability-for: spellcasting-ability-for/bard
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: spent
  - id: bard-spells-3
    name: "Bard Spells (3rd)"
    tags: [action]
    decks:
      - id: bard-known-3
        name: "Known (3rd)"
        capacity:
          - tag: spell-level/bard-3
            value: query-spells-known
            query-params:
              spells-known: Bard Spells Known (3rd)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/bard
          ability-for: spellcasting-ability-for/bard
          spells-per-day: Bard Spells per Day (3rd)
          highest-spell-level: Bard Highest Spell Level
          spell-level: 3
    do:
      - id: cast
        cast: [bard-known-0, bard-known-1, bard-known-2, bard-known-3]
        spell-levels:
          - level: 0
            tag: spell-level/bard-0
          - level: 1
            tag: spell-level/bard-1
          - level: 2
            tag: spell-level/bard-2
          - level: 3
            tag: spell-level/bard-3
        caster-level: query-bard-caster-level
        query-params:
          class: spellcasting/bard
          ability-for: spellcasting-ability-for/bard
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: spent
  - id: bard-spells-4
    name: "Bard Spells (4th)"
    tags: [action]
    decks:
      - id: bard-known-4
        name: "Known (4th)"
        capacity:
          - tag: spell-level/bard-4
            value: query-spells-known
            query-params:
              spells-known: Bard Spells Known (4th)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/bard
          ability-for: spellcasting-ability-for/bard
          spells-per-day: Bard Spells per Day (4th)
          highest-spell-level: Bard Highest Spell Level
          spell-level: 4
    do:
      - id: cast
        cast: [bard-known-0, bard-known-1, bard-known-2, bard-known-3, bard-known-4]
        spell-levels:
          - level: 0
            tag: spell-level/bard-0
          - level: 1
            tag: spell-level/bard-1
          - level: 2
            tag: spell-level/bard-2
          - level: 3
            tag: spell-level/bard-3
          - level: 4
            tag: spell-level/bard-4
        caster-level: query-bard-caster-level
        query-params:
          class: spellcasting/bard
          ability-for: spellcasting-ability-for/bard
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: spent
  - id: bard-spells-5
    name: "Bard Spells (5th)"
    tags: [action]
    decks:
      - id: bard-known-5
        name: "Known (5th)"
        capacity:
          - tag: spell-level/bard-5
            value: query-spells-known
            query-params:
              spells-known: Bard Spells Known (5th)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/bard
          ability-for: spellcasting-ability-for/bard
          spells-per-day: Bard Spells per Day (5th)
          highest-spell-level: Bard Highest Spell Level
          spell-level: 5
    do:
      - id: cast
        cast: [bard-known-0, bard-known-1, bard-known-2, bard-known-3, bard-known-4, bard-known-5]
        spell-levels:
          - level: 0
            tag: spell-level/bard-0
          - level: 1
            tag: spell-level/bard-1
          - level: 2
            tag: spell-level/bard-2
          - level: 3
            tag: spell-level/bard-3
          - level: 4
            tag: spell-level/bard-4
          - level: 5
            tag: spell-level/bard-5
        caster-level: query-bard-caster-level
        query-params:
          class: spellcasting/bard
          ability-for: spellcasting-ability-for/bard
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: spent
  - id: bard-spells-6
    name: "Bard Spells (6th)"
    tags: [action]
    decks:
      - id: bard-known-6
        name: "Known (6th)"
        capacity:
          - tag: spell-level/bard-6
            value: query-spells-known
            query-params:
              spells-known: Bard Spells Known (6th)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/bard
          ability-for: spellcasting-ability-for/bard
          spells-per-day: Bard Spells per Day (6th)
          highest-spell-level: Bard Highest Spell Level
          spell-level: 6
    do:
      - id: cast
        cast: [bard-known-0, bard-known-1, bard-known-2, bard-known-3, bard-known-4, bard-known-5, bard-known-6]
        spell-levels:
          - level: 0
            tag: spell-level/bard-0
          - level: 1
            tag: spell-level/bard-1
          - level: 2
            tag: spell-level/bard-2
          - level: 3
            tag: spell-level/bard-3
          - level: 4
            tag: spell-level/bard-4
          - level: 5
            tag: spell-level/bard-5
          - level: 6
            tag: spell-level/bard-6
        caster-level: query-bard-caster-level
        query-params:
          class: spellcasting/bard
          ability-for: spellcasting-ability-for/bard
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: spent
---

## Character Classes

### Bard

Untold wonders and secrets exist for those skillful enough to discover them. Through cleverness, talent, and magic, these cunning few unravel the wiles of the world, becoming adept in the arts of persuasion, manipulation, and inspiration. Typically masters of one or many forms of artistry, bards possess an uncanny ability to know more than they should and use what they learn to keep themselves and their allies ever one step ahead of danger. Bards are quick-witted and captivating, and their skills might lead them down many paths, be they gamblers or jacks-of-all-trades, scholars or performers, leaders or scoundrels, or even all of the above. For bards, every day brings its own opportunities, adventures, and challenges, and only by bucking the odds, knowing the most, and being the best might they claim the treasures of each.

**Role**: Bards capably confuse and confound their foes while inspiring their allies to ever-greater daring. While accomplished with both weapons and magic, the true strength of bards lies outside melee, where they can support their companions and undermine their foes without fear of interruptions to their performances.

**Alignment**: Any nonlawful.

**Hit Die**: d8.

**[[rangoric-srd/rules/Base Attack Bonus|Base Attack Bonus]]**: Medium (3/4 per level).

**[[rangoric-srd/rules/Saving Throws|Saving Throws]]**: Good Reflex and Will, poor Fortitude.

###### Class Skills

The bard’s class skills (and the key ability for each skill) are [[rangoric-srd/skills/Acrobatics|Acrobatics]] (Dex), [[rangoric-srd/skills/Athletics|Athletics]] (Str), [[rangoric-srd/skills/Deception|Deception]] (Cha), [[rangoric-srd/skills/Emulation|Emulation]] (Cha), [[rangoric-srd/skills/Escape Artist|Escape Artist]] (Dex), [[rangoric-srd/skills/Imitation|Imitation]] (Int), [[rangoric-srd/skills/Intimidation|Intimidation]] (Cha), [[rangoric-srd/skills/Investigation|Investigation]] (Int), all [[rangoric-srd/skills/Knowledge|Knowledge skills]] (Int), [[rangoric-srd/skills/Mysticism|Mysticism]] (Int), [[rangoric-srd/skills/Perception|Perception]] (Wis), [[rangoric-srd/skills/Persuasion|Persuasion]] (Cha), [[rangoric-srd/skills/Sense Motive|Sense Motive]] (Wis), [[rangoric-srd/skills/Sleight of Hand|Sleight of Hand]] (Dex), and [[rangoric-srd/skills/Stealth|Stealth]] (Dex).

**Skill Points at Each Level**: 6 + Int modifier.

**Table: The Bard** ^table-the-bard

| Level | Special                                                                                                 | Spells per Day: 1st | Spells per Day: 2nd | Spells per Day: 3rd | Spells per Day: 4th | Spells per Day: 5th | Spells per Day: 6th |
| ----- | ------------------------------------------------------------------------------------------------------- | ------------------- | ------------------- | ------------------- | ------------------- | ------------------- | ------------------- |
| 1st   | Bardic knowledge, bardic performance, cantrips, countersong, distraction, fascinate, inspire courage +1 | 1                   | —                   | —                   | —                   | —                   | —                   |
| 2nd   | Versatile performance, well-versed                                                                      | 2                   | —                   | —                   | —                   | —                   | —                   |
| 3rd   | Inspire competence +2                                                                                   | 3                   | —                   | —                   | —                   | —                   | —                   |
| 4th   | —                                                                                                       | 3                   | 1                   | —                   | —                   | —                   | —                   |
| 5th   | Inspire courage +2, lore master 1/day                                                                   | 4                   | 2                   | —                   | —                   | —                   | —                   |
| 6th   | Suggestion, versatile performance                                                                       | 4                   | 3                   | —                   | —                   | —                   | —                   |
| 7th   | Inspire competence +3                                                                                   | 4                   | 3                   | 1                   | —                   | —                   | —                   |
| 8th   | Dirge of doom                                                                                           | 4                   | 4                   | 2                   | —                   | —                   | —                   |
| 9th   | Inspire greatness                                                                                       | 5                   | 4                   | 3                   | —                   | —                   | —                   |
| 10th  | Jack-of-all-trades, versatile performance                                                               | 5                   | 4                   | 3                   | 1                   | —                   | —                   |
| 11th  | Inspire competence +4, inspire courage +3, lore master 2/day                                            | 5                   | 4                   | 4                   | 2                   | —                   | —                   |
| 12th  | Soothing performance, song of freedom                                                                   | 5                   | 5                   | 4                   | 3                   | —                   | —                   |
| 13th  | —                                                                                                       | 5                   | 5                   | 4                   | 3                   | 1                   | —                   |
| 14th  | Frightening tune, versatile performance                                                                 | 5                   | 5                   | 4                   | 4                   | 2                   | —                   |
| 15th  | Inspire competence +5, inspire heroics                                                                  | 5                   | 5                   | 5                   | 4                   | 3                   | —                   |
| 16th  | —                                                                                                       | 5                   | 5                   | 5                   | 4                   | 3                   | 1                   |
| 17th  | Inspire courage +4, lore master 3/day                                                                   | 5                   | 5                   | 5                   | 4                   | 4                   | 2                   |
| 18th  | Mass suggestion, versatile performance                                                                  | 5                   | 5                   | 5                   | 5                   | 4                   | 3                   |
| 19th  | Inspire competence +6                                                                                   | 5                   | 5                   | 5                   | 5                   | 5                   | 4                   |
| 20th  | Deadly performance                                                                                      | 5                   | 5                   | 5                   | 5                   | 5                   | 5                   |

**Table: Bard Spells Known** ^table-bard-spells-known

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

###### Class Features

All of the following are class features of the bard.

**Weapon and Armor Proficiency**: A bard is proficient with all simple weapons, plus the longsword, rapier, sap, short sword, shortbow, and whip. Bards are also proficient with light armor and shields (except tower shields). A bard can cast bard spells while wearing light armor and use a shield without incurring the normal arcane spell failure chance. Like any other arcane spellcaster, a bard wearing medium or heavy armor incurs a chance of arcane spell failure if the spell in question has a somatic component. A multiclass bard still incurs the normal arcane spell failure chance for arcane spells received from other classes. ^bard-weapon-and-armor-proficiency

**Spells**: A bard casts arcane spells drawn from the [[rangoric-srd/spells/Bard Spell List|bard spell list]]. He can cast any spell he knows without preparing it ahead of time. Every bard spell has a verbal component (song, recitation, or music). To learn or cast a spell, a bard must have a Charisma score equal to at least 10 + the spell level. The attack bonus of a bard's spell is the spell level + the bard's Charisma modifier.

Like other spellcasters, a bard can cast only a certain number of spells of each spell level per day. His base daily spell allotment is given on Table: The Bard. In addition, he receives bonus spells per day if he has a high Charisma score.

The bard's selection of spells is extremely limited. A bard begins play knowing four 0-level spells and two 1st-level spells of the bard's choice. At each new bard level, he gains one or more new spells, as indicated on Table: Bard Spells Known. (Unlike spells per day, the number of spells a bard knows is not affected by his Charisma score. The numbers on Table: Bard Spells Known are fixed.)

Upon reaching 5th level, and at every third bard level after that (8th, 11th, and so on), a bard can choose to learn a new spell in place of one he already knows. In effect, the bard “loses” the old spell in exchange for the new one. The new spell's level must be the same as that of the spell being exchanged, and it must be at least one level lower than the highest-level bard spell the bard can cast. A bard may swap only a single spell at any given level and must choose whether or not to swap the spell at the same time that he gains new spells known for the level.

A bard need not prepare his spells in advance. He can cast any spell he knows at any time, assuming he has not yet used up his allotment of spells per day for the spell's level.

A bard can also learn and call stars and constellations, but never higher than his highest spell level; see [[rangoric-srd/rules/star magic/Star Magic#^bardic-stargazing|Star Magic]].

**Cantrips**: Bards learn a number of cantrips, or 0-level spells, as noted on Table: Bard Spells Known under “Spells Known.” These spells are cast like any other spell, but they do not consume any slots and may be used again. ^bard-cantrips

**Bardic Knowledge (Ex)**: A bard adds half his class level (minimum 1) on all [[rangoric-srd/skills/Knowledge|Knowledge skill]] checks and may make all Knowledge skill checks untrained. ^bardic-knowledge

In addition, a bard may make a special bardic knowledge check with a bonus equal to his bard level + his Intelligence modifier to see whether he knows some relevant information about local notable people, legendary items, or noteworthy places. Any [[rangoric-srd/skills/Knowledge|Knowledge skill]] that fits the question can be used in its place, against the same DC.

A successful bardic knowledge check will not reveal the powers of a magic item but may give a hint as to its general function. A bard may not take 10 or take 20 on this check; this sort of knowledge is essentially random.

| DC  | Type of Knowledge                                                                                                                                                       |
| --- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 10  | Common, known by at least a substantial minority of the local population.                                                                                               |
| 20  | Uncommon but available, known by only a few people in the area.                                                                                                         |
| 25  | Obscure, known by few, hard to come by.                                                                                                                                 |
| 30  | Extremely obscure, known by very few, possibly forgotten by most who once knew it, possibly known only by those who don’t understand the significance of the knowledge. |

**Bardic Performance**: A bard is trained to use the [[rangoric-srd/skills/Performance|Performance]] skill to create magical effects on those around him, including himself if desired. He can use this ability for a number of rounds per day equal to 4 + his Charisma modifier. At each level after 1st a bard can use bardic performance for 2 additional rounds per day. Each round, the bard can produce any one of the types of bardic performance that he has mastered, as indicated by his level. ^bardic-music

Starting a bardic performance is a standard action, but it can be maintained each round as a free action. Changing a bardic performance from one effect to another requires the bard to stop the previous performance and start a new one as a standard action. A bardic performance cannot be disrupted, but it ends immediately if the bard is killed, paralyzed, stunned, knocked unconscious, or otherwise prevented from taking a free action to maintain it each round. A bard cannot have more than one bardic performance in effect at one time.

At 7th level, a bard can start a bardic performance as a move action instead of a standard action. At 13th level, a bard can start a bardic performance as a swift action.

Each bardic performance has audible components, visual components, or both.

If a bardic performance has audible components, the targets must be able to hear the bard for the performance to have any effect, and many such performances are language dependent (as noted in the description). A deaf bard has a 20% chance to fail when attempting to use a bardic performance with an audible component. If he fails this check, the attempt still counts against his daily limit. Deaf creatures are immune to bardic performances with audible components.

If a bardic performance has a visual component, the targets must have line of sight to the bard for the performance to have any effect. A blind bard has a 50% chance to fail when attempting to use a bardic performance with a visual component. If he fails this check, the attempt still counts against his daily limit. Blind creatures are immune to bardic performances with visual components.

**Bardic music in older rules**: where a rule says “bardic music”, it means bardic performance. A rule that grants or spends a use of bardic music grants or spends 3 rounds of bardic performance (so [[rangoric-srd/feats/Extra Music|Extra Music]] grants 12 rounds), and a rule that needs “bardic music inspiration abilities” means inspire courage, inspire competence, inspire greatness and inspire heroics. The older minimum Performance ranks for each ability no longer apply. ^bardic-music-in-older-rules

The bard’s performances, by the level each is gained (see Table: The Bard):

_Countersong (Su)_: At 1st level, a bard learns to counter magic effects that depend on sound (but not spells that have verbal components). Each round of the countersong he makes a Performance (keyboard instruments, percussion instruments, wind instruments, string instruments, or sing) check. Any creature within 30 feet of the bard (including the bard himself) that is affected by a sonic or language-dependent magical attack may use 10 + the bard’s Performance bonus in place of its defense if that is higher. If a creature within range of the countersong is already under the effect of a noninstantaneous sonic or language-dependent magical attack, the effect attacks it again each round it hears the countersong, against 10 + the bard’s Performance bonus in place of its defense, and ends on a miss. Countersong does not work on effects that don't attack a defense. Countersong relies on audible components. ^countersong

_Distraction (Su)_: At 1st level, a bard can use his performance to counter magic effects that depend on sight. Each round of the distraction, he makes a Performance (act, comedy, dance, or oratory) check. Any creature within 30 feet of the bard (including the bard himself) that is affected by an illusion (pattern) or illusion (figment) magical attack may use 10 + the bard’s Performance bonus in place of its defense if that is higher. If a creature within range of the distraction is already under the effect of a noninstantaneous illusion (pattern) or illusion (figment) magical attack, the effect attacks it again each round it sees the distraction, against 10 + the bard’s Performance bonus in place of its defense, and ends on a miss. Distraction does not work on effects that don't attack a defense. Distraction relies on visual components. ^bard-distraction

_Fascinate (Su)_: At 1st level, a bard can use his performance to cause one or more creatures to become [[rangoric-srd/rules/Special Abilities and Conditions#^fascinated|fascinated]] with him. Each creature to be fascinated must be within 90 feet, able to see and hear the bard, and capable of paying attention to him. The bard must also be able to see the creatures affected. The distraction of a nearby combat or other dangers prevents this ability from working. For every three levels the bard has attained beyond 1st, he can target one additional creature with this ability. ^bard-fascinate

The performance attacks the Will of each creature within range, its attack bonus 1/2 the bard's level + the bard's Cha modifier. If the attack misses a creature, the bard cannot attempt to fascinate that creature again for 24 hours. If it hits, the creature sits quietly and observes the performance for as long as the bard continues to maintain it. While fascinated, a target takes a –4 penalty on all skill checks made as reactions, such as Perception checks. Any potential threat to the target makes the effect attack the target again, ending on a miss. Any obvious threat, such as someone drawing a weapon, casting a spell, or aiming a weapon at the target, automatically breaks the effect.

Fascinate is an enchantment (compulsion), mind-affecting ability. Fascinate relies on audible and visual components in order to function.

_Inspire Courage (Su)_: A 1st-level bard can use his performance to inspire courage in his allies (including himself), bolstering them against fear and improving their combat abilities. To be affected, an ally must be able to perceive the bard's performance. An affected ally receives a +1 morale bonus on defenses against charm and fear effects and a +1 competence bonus on attack and weapon damage rolls. At 5th level, and every six bard levels thereafter, this bonus increases by +1, to a maximum of +4 at 17th level. Inspire courage is a mind-affecting ability. Inspire courage can use audible or visual components. The bard must choose which component to use when starting his performance. ^inspire-courage

_Inspire Competence (Su)_: A bard of 3rd level or higher can use his performance to help an ally succeed at a task. That ally must be within 30 feet and be able to hear the bard. The ally gets a +2 competence bonus on skill checks with a particular skill as long as she continues to hear the bard's performance. This bonus increases by +1 for every four levels the bard has attained beyond 3rd (+3 at 7th, +4 at 11th, +5 at 15th, and +6 at 19th). Certain uses of this ability are infeasible, such as Stealth, and may be disallowed at the GM's discretion. A bard can't inspire competence in himself. Inspire competence relies on audible components. ^inspire-competence

_Suggestion (Sp)_: A bard of 6th level or higher can use his performance to make a _[[rangoric-srd/spells/Suggestion|suggestion]]_ (as per the spell) to a creature he has already fascinated (see above). Using this ability does not disrupt the fascinate effect, but it does require a standard action to activate (in addition to the free action to continue the fascinate effect). A bard can use this ability more than once against an individual creature during an individual performance. ^bard-suggestion

Making a _[[rangoric-srd/spells/Suggestion|suggestion]]_ does not count against a bard's daily use of bardic performance. The suggestion attacks the target's Will, its attack bonus 1/2 the bard's level + the bard's Cha modifier. This ability affects only a single creature. _[[rangoric-srd/spells/Suggestion|Suggestion]]_ is an enchantment (compulsion), mind-affecting, language-dependent ability and relies on audible components.

_Dirge of Doom (Su)_: A bard of 8th level or higher can use his performance to foster a sense of growing dread in his enemies, causing them to become [[rangoric-srd/rules/Special Abilities and Conditions#^shaken|shaken]]. To be affected, an enemy must be within 30 feet and able to see and hear the bard's performance. The effect persists for as long as the enemy is within 30 feet and the bard continues his performance. This performance cannot cause a creature to become [[rangoric-srd/rules/Special Abilities and Conditions#^frightened|frightened]] or [[rangoric-srd/rules/Special Abilities and Conditions#^panicked|panicked]], even if the targets are already shaken from another effect. Dirge of doom is a mind-affecting fear effect, and it relies on audible and visual components. ^bard-dirge-of-doom

_Inspire Greatness (Su)_: A bard of 9th level or higher can use his performance to inspire greatness in himself or a single willing ally within 30 feet, granting extra fighting capability. For every three levels the bard attains beyond 9th, he can target an additional ally while using this performance (up to a maximum of four targets at 18th level). To inspire greatness, all of the targets must be able to see and hear the bard. A creature inspired with greatness gains 2 bonus Hit Dice (d10s), the commensurate number of temporary hit points (apply the target's Constitution modifier, if any, to these bonus Hit Dice), a +2 competence bonus on attack rolls, and a +1 competence bonus on Fortitude Defense. The bonus Hit Dice count as regular Hit Dice for determining the effect of spells that are Hit Dice dependent. Inspire greatness is a mind-affecting ability and it relies on audible and visual components. ^inspire-greatness

_Soothing Performance (Su)_: A bard of 12th level or higher can use his performance to create an effect equivalent to a _[[rangoric-srd/spells/Cure Serious Wounds, Mass|mass cure serious wounds]]_, using the bard's level as the caster level. In addition, this performance removes the [[rangoric-srd/rules/Special Abilities and Conditions#^fatigued|fatigued]], [[rangoric-srd/rules/Special Abilities and Conditions#^sickened|sickened]], and [[rangoric-srd/rules/Special Abilities and Conditions#^shaken|shaken]] conditions from all those affected. Using this ability requires 4 rounds of continuous performance, and the targets must be able to see and hear the bard throughout the performance. Soothing performance affects all targets that remain within 30 feet throughout the performance. Soothing performance relies on audible and visual components. ^bard-soothing-performance

_Song of Freedom (Sp)_: A bard of 12th level or higher can use his performance to create an effect equivalent to the _[[rangoric-srd/spells/Break Enchantment|break enchantment]]_ spell (caster level equals the bard’s level). Using this ability requires 1 minute (10 rounds) of uninterrupted performance, and it functions on a single target within 30 feet. A bard can’t use song of freedom on himself. ^song-of-freedom

_Frightening Tune (Sp)_: A bard of 14th level or higher can use his performance to cause fear in his enemies. To be affected, an enemy must be able to hear the bard perform and be within 30 feet. The tune attacks the Will of each enemy within range, its attack bonus 1/2 the bard's level + the bard's Cha modifier. If the attack misses, the creature is immune to this ability for 24 hours. If it hits, the target becomes [[rangoric-srd/rules/Special Abilities and Conditions#^frightened|frightened]] and flees for as long as the target can hear the bard's performance. Frightening tune relies on audible components. ^bard-frightening-tune

_Inspire Heroics (Su)_: A bard of 15th level or higher can inspire tremendous heroism in himself or a single ally within 30 feet. For every three bard levels the character attains beyond 15th, he can inspire heroics in an additional creature. To inspire heroics, all of the targets must be able to see and hear the bard. Inspired creatures gain a +4 morale bonus on defenses and a +4 dodge bonus to AC. This effect lasts for as long as the targets are able to witness the performance. Inspire heroics is a mind-affecting ability that relies on audible and visual components. ^inspire-heroics

_Mass Suggestion (Sp)_: This ability functions just like _[[rangoric-srd/spells/Suggestion|suggestion]]_, but allows a bard of 18th level or higher to make a _[[rangoric-srd/spells/Suggestion|suggestion]]_ simultaneously to any number of creatures that he has already fascinated. _Mass suggestion_ is an enchantment (compulsion), mind-affecting, language-dependent ability that relies on audible components. ^bard-mass-suggestion

_Deadly Performance (Su)_: A bard of 20th level or higher can use his performance to cause one enemy to die from joy or sorrow. To be affected, the target must be able to see and hear the bard perform for 1 full round and be within 30 feet. The performance attacks the target's Will, its attack bonus 1/2 the bard's level + the bard's Cha modifier. If the attack misses, the target is [[rangoric-srd/rules/Special Abilities and Conditions#^staggered|staggered]] for 1d4 rounds, and the bard cannot use deadly performance on that creature again for 24 hours. If it hits, the target dies. Deadly performance is a mind-affecting death effect that relies on audible and visual components. ^bard-deadly-performance

**Masterpieces**: A bard can learn [[rangoric-srd/class-options/masterpieces/Masterpieces|masterpieces]], unusual uses of bardic performance that take special training. Like feats, masterpieces have prerequisites, usually ranks in one or more categories of [[rangoric-srd/skills/Performance|Performance]]. To learn one, the bard spends a feat or one of his bard spells known of the level the masterpiece lists, or of any higher level. A masterpiece’s effects are supernatural unless it says otherwise. A masterpiece attacks the Will of an unwilling creature unless it names another defense, and its attack bonus is 1/2 the bard’s level + the bard’s Cha modifier unless it gives its own. A masterpiece that duplicates a spell uses the bard’s caster level as the spell’s caster level. ^bard-masterpieces

Each masterpiece says how many rounds of bardic performance it uses. The bard spends them when he starts performing it; if he is interrupted, the attempt fails and the rounds are lost. Some masterpieces can be kept going by spending more rounds, like any other bardic performance. Each also says the action it takes; one that takes only a standard action to start becomes a move action at 7th level and a swift action at 13th, as starting a bardic performance does. Unless a masterpiece says otherwise, effects that extend the duration of bardic performance (such as [[rangoric-srd/feats/Lingering Performance|Lingering Performance]]) don’t apply to it.

**Versatile Performance (Ex)**: At 2nd level, a bard can choose one type of [[rangoric-srd/skills/Performance|Performance]] skill. He can use his bonus in that skill in place of his bonus in associated skills. When substituting in this way, the bard uses his total Performance skill bonus, including class skill bonus, in place of its associated skill's bonus, whether or not he has ranks in that skill or if it is a class skill. At 6th level, and every 4 levels thereafter, the bard can select an additional type of Performance to substitute. ^bard-versatile-performance

The types of Performance and their associated skills are: Act (Deception, Imitation), Comedy (Deception, Intimidation), Dance (Acrobatics), Keyboard Instruments (Intimidation, Persuasion), Oratory (Persuasion, Sense Motive), Percussion Instruments (Animal Handling, Intimidation), Sing (Deception, Sense Motive), String Instruments (Deception, Persuasion), and Wind Instruments (Animal Handling, Persuasion).

**Well-Versed (Ex)**: At 2nd level, the bard becomes resistant to the bardic performance of others, and to sonic effects in general. The bard gains a +4 bonus on defenses against bardic performance, sonic, and language-dependent effects. ^bard-well-versed

**Lore Master (Ex)**: At 5th level, the bard becomes a master of lore and can take 10 on any Knowledge skill check that he has ranks in. A bard can choose not to take 10 and can instead roll normally. In addition, once per day, the bard can take 20 on any Knowledge skill check as a standard action. He can use this ability one additional time per day for every six levels he possesses beyond 5th, to a maximum of three times per day at 17th level. ^bard-lore-master

**Jack-of-All-Trades (Ex)**: At 10th level, the bard can use any skill, even if the skill normally requires him to be trained. At 16th level, the bard considers all skills to be class skills. At 19th level, the bard can take 10 on any skill check, even if it is not normally allowed. ^bard-jack-of-all-trades

**Archetypes**: A bard can take one or more [[rangoric-srd/class-options/archetypes/Archetypes|archetypes]], which replace some of the class features above with others. The bard’s archetypes, with what each replaces: ^bard-archetypes

![[rangoric-srd/class-options/archetypes/Archetypes Index.base#Bard]]

**Class Bonuses**: Members of some ancestries gain a [[rangoric-srd/ancestries/PC Ancestries#^class-bonuses|class bonus]] for each level they have in this class. The bard’s class bonuses, by ancestry: ^bard-class-bonuses

![[rangoric-srd/ancestries/class-bonuses/Class Bonuses.base#Bard]]

###### Ex-Bards

A bard who becomes lawful in alignment cannot progress in levels as a bard, though he retains all his bard abilities.
