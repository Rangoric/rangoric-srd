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
pi-review: 2026-11-08
kind: "Class"
image: "[[rangoric-art/pictures/class-default.png]]"
cssclasses: [srd-card, srd-class]
decks:
  - id: shaman-spellcasting-level
    name: "Spellcasting"
    capacity:
      - tag: spellcasting/shaman
        value: 1
  - id: shaman-features
    name: "Class Features"
    cards: [hit-die-d8, bab-medium, fortitude-poor, reflex-poor, will-good, skill-points-4, shaman-level-point]
  - id: shaman-spirit
    name: "Spirit"
    capacity:
      - tag: option-type/spirit
        value: 1
  - id: shaman-hex-slot
    name: "Hex"
    capacity:
      - tag: shaman-hex
        value: 1
  - id: shaman-wandering-spirit
    name: "Wandering Spirit"
    capacity:
      - tag: shaman-wandering-spirit
        value: 1
  - id: shaman-wandering-spirit-greater
    name: "Wandering Spirit (Greater)"
    capacity:
      - tag: shaman-spirit-power/greater
        value: query-shaman-wandering-spirit-greater
  - id: shaman-wandering-spirit-true
    name: "Wandering Spirit (True)"
    capacity:
      - tag: shaman-spirit-power/true
        value: query-shaman-wandering-spirit-true
  - id: shaman-spirit-greater
    name: "Spirit (Greater)"
    capacity:
      - tag: shaman-spirit-power/greater
        value: 1
  - id: shaman-spirit-true
    name: "Spirit (True)"
    capacity:
      - tag: shaman-spirit-power/true
        value: 1
  - id: shaman-manifestation
    name: "Manifestation"
    capacity:
      - tag: shaman-spirit-power/manifestation
        value: 1
  - id: shaman-spell-levels
    name: "Spell Levels"
    cards: [shaman-spells-0, shaman-spells-1, shaman-spells-2, shaman-spells-3, shaman-spells-4, shaman-spells-5, shaman-spells-6, shaman-spells-7, shaman-spells-8, shaman-spells-9]
cards:
  - id: shaman-spellcasting
    name: "Shaman Spellcasting"
    tags: [spellcasting, spellcasting/shaman, spellcasting-ability/wisdom, spell-type/divine, unique, abstract]
    effects:
      - on: Shaman Caster Level
        type: levels
        magnitude: 1
      - override: query-shaman-caster-level
      - override: query-shaman-caster-level-for
      - override: query-shaman-casts-spell-level
      - override: query-shaman-on-spell-list
  - id: query-shaman-caster-level
    name: "Shaman Caster Level"
    tags: [query]
    overrides: query-caster-level
    steps:
      - add-value: [Shaman Caster Level, Caster Level]
        best-of: [alchemical, competence, enhancement, inherent, insight, luck, morale, profane, sacred, trait]
        sum-of: [levels, ancestry, circumstance, untyped, penalty]
      - add-query: query-negative-level-penalty
      - at-least: 0
  - id: query-shaman-caster-level-for
    name: "Shaman Caster Level For"
    tags: [query]
    overrides: query-caster-level-for
    params: [casting]
    steps:
      - count-cards-by-tags: [spellcasting/shaman, $casting]
      - at-most: 1
      - multiply-query: query-shaman-caster-level
  - id: query-shaman-casts-spell-level
    name: "Shaman Casts Spell Level"
    tags: [query]
    overrides: query-casts-spell-level
    params: [casting, spell-level]
    steps:
      - count-cards-by-tags: [spellcasting/shaman, $casting]
      - at-most: 1
      - multiply-query: query-spell-level-reached
        query-params:
          highest-spell-level: Shaman Highest Spell Level
          lowest-spell-level: 0
          spell-level: $spell-level
      - multiply-query: query-spell-level-score-met
        query-params:
          class: spellcasting/shaman
          ability-for: spellcasting-ability-for/shaman
          spell-level: $spell-level
  - id: query-shaman-on-spell-list
    name: "Shaman On Spell List"
    tags: [query]
    overrides: query-on-spell-list
    params: [casting]
    steps:
      - count-subject-tags: spell-level/shaman-0
      - count-subject-tags: spell-level/shaman-1
      - count-subject-tags: spell-level/shaman-2
      - count-subject-tags: spell-level/shaman-3
      - count-subject-tags: spell-level/shaman-4
      - count-subject-tags: spell-level/shaman-5
      - count-subject-tags: spell-level/shaman-6
      - count-subject-tags: spell-level/shaman-7
      - count-subject-tags: spell-level/shaman-8
      - count-subject-tags: spell-level/shaman-9
      - at-most: 1
      - multiply-query: query-casts-as
        query-params:
          class: spellcasting/shaman
          casting: $casting
  - id: shaman-spellcasting-1
    base: shaman-spellcasting
    name: "Shaman Spellcasting 1"
    decks: [shaman-spell-levels]
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/shaman
        minimum: 1
    effects:
      - on: Shaman Highest Spell Level
        type: base
        magnitude: 1
      - on: Shaman Spells per Day (0)
        type: base
        magnitude: 3
      - on: Shaman Spells per Day (1st)
        type: base
        magnitude: 1
  - id: shaman-spellcasting-2
    base: shaman-spellcasting
    name: "Shaman Spellcasting 2"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/shaman
        minimum: 1
    effects:
      - on: Shaman Spells per Day (0)
        type: base
        magnitude: 4
      - on: Shaman Spells per Day (1st)
        type: base
        magnitude: 2
  - id: shaman-spellcasting-3
    base: shaman-spellcasting
    name: "Shaman Spellcasting 3"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/shaman
        minimum: 2
    effects:
      - on: Shaman Highest Spell Level
        type: base
        magnitude: 2
      - on: Shaman Spells per Day (2nd)
        type: base
        magnitude: 1
  - id: shaman-spellcasting-4
    base: shaman-spellcasting
    name: "Shaman Spellcasting 4"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/shaman
        minimum: 3
    effects:
      - on: Shaman Spells per Day (1st)
        type: base
        magnitude: 3
      - on: Shaman Spells per Day (2nd)
        type: base
        magnitude: 2
  - id: shaman-spellcasting-5
    base: shaman-spellcasting
    name: "Shaman Spellcasting 5"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/shaman
        minimum: 4
    effects:
      - on: Shaman Highest Spell Level
        type: base
        magnitude: 3
      - on: Shaman Spells per Day (3rd)
        type: base
        magnitude: 1
  - id: shaman-spellcasting-6
    base: shaman-spellcasting
    name: "Shaman Spellcasting 6"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/shaman
        minimum: 5
    effects:
      - on: Shaman Spells per Day (2nd)
        type: base
        magnitude: 3
      - on: Shaman Spells per Day (3rd)
        type: base
        magnitude: 2
  - id: shaman-spellcasting-7
    base: shaman-spellcasting
    name: "Shaman Spellcasting 7"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/shaman
        minimum: 6
    effects:
      - on: Shaman Highest Spell Level
        type: base
        magnitude: 4
      - on: Shaman Spells per Day (1st)
        type: base
        magnitude: 4
      - on: Shaman Spells per Day (4th)
        type: base
        magnitude: 1
  - id: shaman-spellcasting-8
    base: shaman-spellcasting
    name: "Shaman Spellcasting 8"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/shaman
        minimum: 7
    effects:
      - on: Shaman Spells per Day (3rd)
        type: base
        magnitude: 3
      - on: Shaman Spells per Day (4th)
        type: base
        magnitude: 2
  - id: shaman-spellcasting-9
    base: shaman-spellcasting
    name: "Shaman Spellcasting 9"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/shaman
        minimum: 8
    effects:
      - on: Shaman Highest Spell Level
        type: base
        magnitude: 5
      - on: Shaman Spells per Day (2nd)
        type: base
        magnitude: 4
      - on: Shaman Spells per Day (5th)
        type: base
        magnitude: 1
  - id: shaman-spellcasting-10
    base: shaman-spellcasting
    name: "Shaman Spellcasting 10"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/shaman
        minimum: 9
    effects:
      - on: Shaman Spells per Day (4th)
        type: base
        magnitude: 3
      - on: Shaman Spells per Day (5th)
        type: base
        magnitude: 2
  - id: shaman-spellcasting-11
    base: shaman-spellcasting
    name: "Shaman Spellcasting 11"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/shaman
        minimum: 10
    effects:
      - on: Shaman Highest Spell Level
        type: base
        magnitude: 6
      - on: Shaman Spells per Day (3rd)
        type: base
        magnitude: 4
      - on: Shaman Spells per Day (6th)
        type: base
        magnitude: 1
  - id: shaman-spellcasting-12
    base: shaman-spellcasting
    name: "Shaman Spellcasting 12"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/shaman
        minimum: 11
    effects:
      - on: Shaman Spells per Day (5th)
        type: base
        magnitude: 3
      - on: Shaman Spells per Day (6th)
        type: base
        magnitude: 2
  - id: shaman-spellcasting-13
    base: shaman-spellcasting
    name: "Shaman Spellcasting 13"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/shaman
        minimum: 12
    effects:
      - on: Shaman Highest Spell Level
        type: base
        magnitude: 7
      - on: Shaman Spells per Day (4th)
        type: base
        magnitude: 4
      - on: Shaman Spells per Day (7th)
        type: base
        magnitude: 1
  - id: shaman-spellcasting-14
    base: shaman-spellcasting
    name: "Shaman Spellcasting 14"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/shaman
        minimum: 13
    effects:
      - on: Shaman Spells per Day (6th)
        type: base
        magnitude: 3
      - on: Shaman Spells per Day (7th)
        type: base
        magnitude: 2
  - id: shaman-spellcasting-15
    base: shaman-spellcasting
    name: "Shaman Spellcasting 15"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/shaman
        minimum: 14
    effects:
      - on: Shaman Highest Spell Level
        type: base
        magnitude: 8
      - on: Shaman Spells per Day (5th)
        type: base
        magnitude: 4
      - on: Shaman Spells per Day (8th)
        type: base
        magnitude: 1
  - id: shaman-spellcasting-16
    base: shaman-spellcasting
    name: "Shaman Spellcasting 16"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/shaman
        minimum: 15
    effects:
      - on: Shaman Spells per Day (7th)
        type: base
        magnitude: 3
      - on: Shaman Spells per Day (8th)
        type: base
        magnitude: 2
  - id: shaman-spellcasting-17
    base: shaman-spellcasting
    name: "Shaman Spellcasting 17"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/shaman
        minimum: 16
    effects:
      - on: Shaman Highest Spell Level
        type: base
        magnitude: 9
      - on: Shaman Spells per Day (6th)
        type: base
        magnitude: 4
      - on: Shaman Spells per Day (9th)
        type: base
        magnitude: 1
  - id: shaman-spellcasting-18
    base: shaman-spellcasting
    name: "Shaman Spellcasting 18"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/shaman
        minimum: 17
    effects:
      - on: Shaman Spells per Day (8th)
        type: base
        magnitude: 3
      - on: Shaman Spells per Day (9th)
        type: base
        magnitude: 2
  - id: shaman-spellcasting-19
    base: shaman-spellcasting
    name: "Shaman Spellcasting 19"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/shaman
        minimum: 18
    effects:
      - on: Shaman Spells per Day (7th)
        type: base
        magnitude: 4
      - on: Shaman Spells per Day (9th)
        type: base
        magnitude: 3
  - id: shaman-spellcasting-20
    base: shaman-spellcasting
    name: "Shaman Spellcasting 20"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/shaman
        minimum: 19
    effects:
      - on: Shaman Spells per Day (8th)
        type: base
        magnitude: 4
      - on: Shaman Spells per Day (9th)
        type: base
        magnitude: 4
  - id: shaman-level-0
    name: "Shaman"
    tags: [class-level, class-level/shaman, level-slot, abstract, unique]
    decks: [shaman-features, shaman-spellcasting-level]
  - id: shaman-level-1
    base: shaman-level-0
    name: "Shaman 1"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/shaman
        maximum: 0
        as-of: levels
    decks:
      - id: shaman-features
        cards: [will-good-bonus, shaman-orisons, shaman-spirit-animal, shaman-spirit-magic]
      - id: shaman-class-skills
        name: "Class Skills"
        cards: [class-skill-acrobatics, class-skill-arcana, class-skill-fieldcraft, class-skill-medicine, class-skill-mysticism, class-skill-nature, class-skill-persuasion, class-skill-theology]
      - id: proficiencies
        name: "Proficiencies"
        cards: [simple-weapon-proficiency, armor-proficiency-light, armor-proficiency-medium]
      - shaman-spirit
  - id: shaman-level-2
    base: shaman-level-0
    name: "Shaman 2"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/shaman
        minimum: 1
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/shaman
        maximum: 1
        as-of: levels
    decks:
      - shaman-hex-slot
  - id: shaman-level-3
    base: shaman-level-0
    name: "Shaman 3"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/shaman
        minimum: 2
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/shaman
        maximum: 2
        as-of: levels
  - id: shaman-level-4
    base: shaman-level-0
    name: "Shaman 4"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/shaman
        minimum: 3
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/shaman
        maximum: 3
        as-of: levels
    decks:
      - shaman-hex-slot
      - shaman-wandering-spirit
  - id: shaman-level-5
    base: shaman-level-0
    name: "Shaman 5"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/shaman
        minimum: 4
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/shaman
        maximum: 4
        as-of: levels
  - id: shaman-level-6
    base: shaman-level-0
    name: "Shaman 6"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/shaman
        minimum: 5
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/shaman
        maximum: 5
        as-of: levels
    decks:
      - id: shaman-features
        cards: [shaman-wandering-hex]
  - id: shaman-level-7
    base: shaman-level-0
    name: "Shaman 7"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/shaman
        minimum: 6
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/shaman
        maximum: 6
        as-of: levels
  - id: shaman-level-8
    base: shaman-level-0
    name: "Shaman 8"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/shaman
        minimum: 7
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/shaman
        maximum: 7
        as-of: levels
    decks:
      - shaman-hex-slot
      - shaman-spirit-greater
  - id: shaman-level-9
    base: shaman-level-0
    name: "Shaman 9"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/shaman
        minimum: 8
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/shaman
        maximum: 8
        as-of: levels
  - id: shaman-level-10
    base: shaman-level-0
    name: "Shaman 10"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/shaman
        minimum: 9
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/shaman
        maximum: 9
        as-of: levels
    decks:
      - shaman-hex-slot
  - id: shaman-level-11
    base: shaman-level-0
    name: "Shaman 11"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/shaman
        minimum: 10
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/shaman
        maximum: 10
        as-of: levels
  - id: shaman-level-12
    base: shaman-level-0
    name: "Shaman 12"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/shaman
        minimum: 11
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/shaman
        maximum: 11
        as-of: levels
    decks:
      - shaman-hex-slot
  - id: shaman-level-13
    base: shaman-level-0
    name: "Shaman 13"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/shaman
        minimum: 12
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/shaman
        maximum: 12
        as-of: levels
  - id: shaman-level-14
    base: shaman-level-0
    name: "Shaman 14"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/shaman
        minimum: 13
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/shaman
        maximum: 13
        as-of: levels
    decks:
      - id: shaman-features
        cards: [shaman-wandering-hex-2]
  - id: shaman-level-15
    base: shaman-level-0
    name: "Shaman 15"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/shaman
        minimum: 14
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/shaman
        maximum: 14
        as-of: levels
  - id: shaman-level-16
    base: shaman-level-0
    name: "Shaman 16"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/shaman
        minimum: 15
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/shaman
        maximum: 15
        as-of: levels
    decks:
      - shaman-hex-slot
      - shaman-spirit-true
  - id: shaman-level-17
    base: shaman-level-0
    name: "Shaman 17"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/shaman
        minimum: 16
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/shaman
        maximum: 16
        as-of: levels
  - id: shaman-level-18
    base: shaman-level-0
    name: "Shaman 18"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/shaman
        minimum: 17
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/shaman
        maximum: 17
        as-of: levels
    decks:
      - shaman-hex-slot
  - id: shaman-level-19
    base: shaman-level-0
    name: "Shaman 19"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/shaman
        minimum: 18
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/shaman
        maximum: 18
        as-of: levels
  - id: shaman-level-20
    base: shaman-level-0
    name: "Shaman 20"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/shaman
        minimum: 19
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/shaman
        maximum: 19
        as-of: levels
    decks:
      - shaman-hex-slot
      - shaman-manifestation
  - id: shaman-level-point
    name: "Shaman Level +1"
    on: Shaman Level
    type: levels
    magnitude: 1
  - id: query-shaman-level
    name: "Shaman Level"
    tags: [query]
    steps:
      - add-value: Shaman Level
        sum-of: [levels]
  - id: shaman-orisons
    name: "Orisons"
  - id: shaman-spirit-animal
    name: "Spirit Animal"
    tags: [familiar]
  - id: shaman-spirit-magic
    name: "Spirit Magic"
  - id: shaman-wandering-hex
    name: "Wandering Hex"
  - id: shaman-wandering-hex-2
    name: "Wandering Hex (Two Hexes)"
  - id: query-shaman-wandering-spirit-greater
    name: "Wandering Spirit (Greater)"
    tags: [query]
    steps:
      - add-query: query-shaman-level
      - subtract: 11
      - at-least: 0
      - at-most: 1
  - id: query-shaman-wandering-spirit-true
    name: "Wandering Spirit (True)"
    tags: [query]
    steps:
      - add-query: query-shaman-level
      - subtract: 19
      - at-least: 0
      - at-most: 1
  - id: query-shaman-spirit-greater-bond
    name: "Greater Spirit Bond"
    tags: [query]
    params: [spirit, wandering]
    steps:
      - count-cards-by-template: $wandering
      - multiply-query: query-shaman-wandering-spirit-greater
      - count-cards-by-template: $spirit
  - id: query-shaman-spirit-true-bond
    name: "True Spirit Bond"
    tags: [query]
    params: [spirit, wandering]
    steps:
      - count-cards-by-template: $wandering
      - multiply-query: query-shaman-wandering-spirit-true
      - count-cards-by-template: $spirit
  - id: shaman-spells-0
    name: "Shaman Spells (0)"
    tags: [action]
    decks:
      - id: shaman-prepared-0
        name: "Prepared (0)"
        capacity:
          - tag: spell-level/shaman-0
            value: query-spells-per-day
            query-params:
              class: spellcasting/shaman
              ability-for: spellcasting-ability-for/shaman
              spells-per-day: Shaman Spells per Day (0)
              highest-spell-level: Shaman Highest Spell Level
              spell-level: 0
    do:
      - id: cast
        cast: shaman-prepared-0
        spell-levels:
          - level: 0
            tag: spell-level/shaman-0
        caster-level: query-shaman-caster-level
        query-params:
          class: spellcasting/shaman
          ability-for: spellcasting-ability-for/shaman
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2
            minimum: 0
  - id: shaman-spells-1
    name: "Shaman Spells (1st)"
    tags: [action]
    decks:
      - id: shaman-prepared-1
        name: "Prepared (1st)"
        capacity:
          - tag: [spell-level/shaman-0, spell-level/shaman-1]
            value: query-spells-per-day
            query-params:
              class: spellcasting/shaman
              ability-for: spellcasting-ability-for/shaman
              spells-per-day: Shaman Spells per Day (1st)
              highest-spell-level: Shaman Highest Spell Level
              spell-level: 1
    do:
      - id: cast
        cast: shaman-prepared-1
        spell-levels:
          - level: 0
            tag: spell-level/shaman-0
          - level: 1
            tag: spell-level/shaman-1
        caster-level: query-shaman-caster-level
        query-params:
          class: spellcasting/shaman
          ability-for: spellcasting-ability-for/shaman
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
  - id: shaman-spells-2
    name: "Shaman Spells (2nd)"
    tags: [action]
    decks:
      - id: shaman-prepared-2
        name: "Prepared (2nd)"
        capacity:
          - tag: [spell-level/shaman-0, spell-level/shaman-1, spell-level/shaman-2]
            value: query-spells-per-day
            query-params:
              class: spellcasting/shaman
              ability-for: spellcasting-ability-for/shaman
              spells-per-day: Shaman Spells per Day (2nd)
              highest-spell-level: Shaman Highest Spell Level
              spell-level: 2
    do:
      - id: cast
        cast: shaman-prepared-2
        spell-levels:
          - level: 0
            tag: spell-level/shaman-0
          - level: 1
            tag: spell-level/shaman-1
          - level: 2
            tag: spell-level/shaman-2
        caster-level: query-shaman-caster-level
        query-params:
          class: spellcasting/shaman
          ability-for: spellcasting-ability-for/shaman
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
  - id: shaman-spells-3
    name: "Shaman Spells (3rd)"
    tags: [action]
    decks:
      - id: shaman-prepared-3
        name: "Prepared (3rd)"
        capacity:
          - tag: [spell-level/shaman-0, spell-level/shaman-1, spell-level/shaman-2, spell-level/shaman-3]
            value: query-spells-per-day
            query-params:
              class: spellcasting/shaman
              ability-for: spellcasting-ability-for/shaman
              spells-per-day: Shaman Spells per Day (3rd)
              highest-spell-level: Shaman Highest Spell Level
              spell-level: 3
    do:
      - id: cast
        cast: shaman-prepared-3
        spell-levels:
          - level: 0
            tag: spell-level/shaman-0
          - level: 1
            tag: spell-level/shaman-1
          - level: 2
            tag: spell-level/shaman-2
          - level: 3
            tag: spell-level/shaman-3
        caster-level: query-shaman-caster-level
        query-params:
          class: spellcasting/shaman
          ability-for: spellcasting-ability-for/shaman
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
  - id: shaman-spells-4
    name: "Shaman Spells (4th)"
    tags: [action]
    decks:
      - id: shaman-prepared-4
        name: "Prepared (4th)"
        capacity:
          - tag: [spell-level/shaman-0, spell-level/shaman-1, spell-level/shaman-2, spell-level/shaman-3, spell-level/shaman-4]
            value: query-spells-per-day
            query-params:
              class: spellcasting/shaman
              ability-for: spellcasting-ability-for/shaman
              spells-per-day: Shaman Spells per Day (4th)
              highest-spell-level: Shaman Highest Spell Level
              spell-level: 4
    do:
      - id: cast
        cast: shaman-prepared-4
        spell-levels:
          - level: 0
            tag: spell-level/shaman-0
          - level: 1
            tag: spell-level/shaman-1
          - level: 2
            tag: spell-level/shaman-2
          - level: 3
            tag: spell-level/shaman-3
          - level: 4
            tag: spell-level/shaman-4
        caster-level: query-shaman-caster-level
        query-params:
          class: spellcasting/shaman
          ability-for: spellcasting-ability-for/shaman
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
  - id: shaman-spells-5
    name: "Shaman Spells (5th)"
    tags: [action]
    decks:
      - id: shaman-prepared-5
        name: "Prepared (5th)"
        capacity:
          - tag: [spell-level/shaman-0, spell-level/shaman-1, spell-level/shaman-2, spell-level/shaman-3, spell-level/shaman-4, spell-level/shaman-5]
            value: query-spells-per-day
            query-params:
              class: spellcasting/shaman
              ability-for: spellcasting-ability-for/shaman
              spells-per-day: Shaman Spells per Day (5th)
              highest-spell-level: Shaman Highest Spell Level
              spell-level: 5
    do:
      - id: cast
        cast: shaman-prepared-5
        spell-levels:
          - level: 0
            tag: spell-level/shaman-0
          - level: 1
            tag: spell-level/shaman-1
          - level: 2
            tag: spell-level/shaman-2
          - level: 3
            tag: spell-level/shaman-3
          - level: 4
            tag: spell-level/shaman-4
          - level: 5
            tag: spell-level/shaman-5
        caster-level: query-shaman-caster-level
        query-params:
          class: spellcasting/shaman
          ability-for: spellcasting-ability-for/shaman
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
  - id: shaman-spells-6
    name: "Shaman Spells (6th)"
    tags: [action]
    decks:
      - id: shaman-prepared-6
        name: "Prepared (6th)"
        capacity:
          - tag: [spell-level/shaman-0, spell-level/shaman-1, spell-level/shaman-2, spell-level/shaman-3, spell-level/shaman-4, spell-level/shaman-5, spell-level/shaman-6]
            value: query-spells-per-day
            query-params:
              class: spellcasting/shaman
              ability-for: spellcasting-ability-for/shaman
              spells-per-day: Shaman Spells per Day (6th)
              highest-spell-level: Shaman Highest Spell Level
              spell-level: 6
    do:
      - id: cast
        cast: shaman-prepared-6
        spell-levels:
          - level: 0
            tag: spell-level/shaman-0
          - level: 1
            tag: spell-level/shaman-1
          - level: 2
            tag: spell-level/shaman-2
          - level: 3
            tag: spell-level/shaman-3
          - level: 4
            tag: spell-level/shaman-4
          - level: 5
            tag: spell-level/shaman-5
          - level: 6
            tag: spell-level/shaman-6
        caster-level: query-shaman-caster-level
        query-params:
          class: spellcasting/shaman
          ability-for: spellcasting-ability-for/shaman
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
  - id: shaman-spells-7
    name: "Shaman Spells (7th)"
    tags: [action]
    decks:
      - id: shaman-prepared-7
        name: "Prepared (7th)"
        capacity:
          - tag: [spell-level/shaman-0, spell-level/shaman-1, spell-level/shaman-2, spell-level/shaman-3, spell-level/shaman-4, spell-level/shaman-5, spell-level/shaman-6, spell-level/shaman-7]
            value: query-spells-per-day
            query-params:
              class: spellcasting/shaman
              ability-for: spellcasting-ability-for/shaman
              spells-per-day: Shaman Spells per Day (7th)
              highest-spell-level: Shaman Highest Spell Level
              spell-level: 7
    do:
      - id: cast
        cast: shaman-prepared-7
        spell-levels:
          - level: 0
            tag: spell-level/shaman-0
          - level: 1
            tag: spell-level/shaman-1
          - level: 2
            tag: spell-level/shaman-2
          - level: 3
            tag: spell-level/shaman-3
          - level: 4
            tag: spell-level/shaman-4
          - level: 5
            tag: spell-level/shaman-5
          - level: 6
            tag: spell-level/shaman-6
          - level: 7
            tag: spell-level/shaman-7
        caster-level: query-shaman-caster-level
        query-params:
          class: spellcasting/shaman
          ability-for: spellcasting-ability-for/shaman
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
  - id: shaman-spells-8
    name: "Shaman Spells (8th)"
    tags: [action]
    decks:
      - id: shaman-prepared-8
        name: "Prepared (8th)"
        capacity:
          - tag: [spell-level/shaman-0, spell-level/shaman-1, spell-level/shaman-2, spell-level/shaman-3, spell-level/shaman-4, spell-level/shaman-5, spell-level/shaman-6, spell-level/shaman-7, spell-level/shaman-8]
            value: query-spells-per-day
            query-params:
              class: spellcasting/shaman
              ability-for: spellcasting-ability-for/shaman
              spells-per-day: Shaman Spells per Day (8th)
              highest-spell-level: Shaman Highest Spell Level
              spell-level: 8
    do:
      - id: cast
        cast: shaman-prepared-8
        spell-levels:
          - level: 0
            tag: spell-level/shaman-0
          - level: 1
            tag: spell-level/shaman-1
          - level: 2
            tag: spell-level/shaman-2
          - level: 3
            tag: spell-level/shaman-3
          - level: 4
            tag: spell-level/shaman-4
          - level: 5
            tag: spell-level/shaman-5
          - level: 6
            tag: spell-level/shaman-6
          - level: 7
            tag: spell-level/shaman-7
          - level: 8
            tag: spell-level/shaman-8
        caster-level: query-shaman-caster-level
        query-params:
          class: spellcasting/shaman
          ability-for: spellcasting-ability-for/shaman
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
  - id: shaman-spells-9
    name: "Shaman Spells (9th)"
    tags: [action]
    decks:
      - id: shaman-prepared-9
        name: "Prepared (9th)"
        capacity:
          - tag: [spell-level/shaman-0, spell-level/shaman-1, spell-level/shaman-2, spell-level/shaman-3, spell-level/shaman-4, spell-level/shaman-5, spell-level/shaman-6, spell-level/shaman-7, spell-level/shaman-8, spell-level/shaman-9]
            value: query-spells-per-day
            query-params:
              class: spellcasting/shaman
              ability-for: spellcasting-ability-for/shaman
              spells-per-day: Shaman Spells per Day (9th)
              highest-spell-level: Shaman Highest Spell Level
              spell-level: 9
    do:
      - id: cast
        cast: shaman-prepared-9
        spell-levels:
          - level: 0
            tag: spell-level/shaman-0
          - level: 1
            tag: spell-level/shaman-1
          - level: 2
            tag: spell-level/shaman-2
          - level: 3
            tag: spell-level/shaman-3
          - level: 4
            tag: spell-level/shaman-4
          - level: 5
            tag: spell-level/shaman-5
          - level: 6
            tag: spell-level/shaman-6
          - level: 7
            tag: spell-level/shaman-7
          - level: 8
            tag: spell-level/shaman-8
          - level: 9
            tag: spell-level/shaman-9
        caster-level: query-shaman-caster-level
        query-params:
          class: spellcasting/shaman
          ability-for: spellcasting-ability-for/shaman
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
---

# Shaman

_Class_

![[rangoric-art/pictures/class-default.png|300]]

- **Hit Die** d8
- **[[rangoric-srd/rules/Base Attack Bonus|Attack Bonus]]** 3/4
- **[[rangoric-srd/rules/Saving Throws|Good Saves]]** Will
- **Skill Points** 4 + Int
- **Alignment** Any

While some heroes speak to gods or consort with otherworldly muses, shamans commune with the spirits of the world and the energies that exist in every living thing. These divine adventurers draw upon their power to shape the world and expand the influence of their spiritual patrons. Shamans have strong ties to natural spirits. They form powerful bonds with particular spirits, and as their power grows they learn to call upon other spirits in times of need.

**Role**: Shamans make for potent divine spellcasters, capable of using divine spells and the power of their spirits to aid their allies and destroy their foes. While they aren’t the healers that clerics are, they can still fill that role when needed.

## Class Skills

The shaman’s class skills (and the key ability for each skill) are [[rangoric-srd/skills/Acrobatics|Acrobatics]] (Dex), [[rangoric-srd/skills/Arcana|Arcana]] (Int), [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] (Wis), [[rangoric-srd/skills/Medicine|Medicine]] (Int), [[rangoric-srd/skills/Mysticism|Mysticism]] (Int), [[rangoric-srd/skills/Nature|Nature]] (Int), [[rangoric-srd/skills/Persuasion|Persuasion]] (Cha), and [[rangoric-srd/skills/Theology|Theology]] (Int).

**Table: The Shaman** ^table-the-shaman

| Level | Special                                      | Spells per Day: 0 | Spells per Day: 1st | Spells per Day: 2nd | Spells per Day: 3rd | Spells per Day: 4th | Spells per Day: 5th | Spells per Day: 6th | Spells per Day: 7th | Spells per Day: 8th | Spells per Day: 9th |
| ----- | -------------------------------------------- | ----------------- | ------------------- | ------------------- | ------------------- | ------------------- | ------------------- | ------------------- | ------------------- | ------------------- | ------------------- |
| 1st   | Orisons, spirit, spirit animal, spirit magic | 3                 | 1                   | —                   | —                   | —                   | —                   | —                   | —                   | —                   | —                   |
| 2nd   | Hex                                          | 4                 | 2                   | —                   | —                   | —                   | —                   | —                   | —                   | —                   | —                   |
| 3rd   | —                                            | 4                 | 2                   | 1                   | —                   | —                   | —                   | —                   | —                   | —                   | —                   |
| 4th   | Hex, wandering spirit                        | 4                 | 3                   | 2                   | —                   | —                   | —                   | —                   | —                   | —                   | —                   |
| 5th   | —                                            | 4                 | 3                   | 2                   | 1                   | —                   | —                   | —                   | —                   | —                   | —                   |
| 6th   | Wandering hex                                | 4                 | 3                   | 3                   | 2                   | —                   | —                   | —                   | —                   | —                   | —                   |
| 7th   | —                                            | 4                 | 4                   | 3                   | 2                   | 1                   | —                   | —                   | —                   | —                   | —                   |
| 8th   | Hex, spirit (greater)                        | 4                 | 4                   | 3                   | 3                   | 2                   | —                   | —                   | —                   | —                   | —                   |
| 9th   | —                                            | 4                 | 4                   | 4                   | 3                   | 2                   | 1                   | —                   | —                   | —                   | —                   |
| 10th  | Hex                                          | 4                 | 4                   | 4                   | 3                   | 3                   | 2                   | —                   | —                   | —                   | —                   |
| 11th  | —                                            | 4                 | 4                   | 4                   | 4                   | 3                   | 2                   | 1                   | —                   | —                   | —                   |
| 12th  | Hex, wandering spirit (greater)              | 4                 | 4                   | 4                   | 4                   | 3                   | 3                   | 2                   | —                   | —                   | —                   |
| 13th  | —                                            | 4                 | 4                   | 4                   | 4                   | 4                   | 3                   | 2                   | 1                   | —                   | —                   |
| 14th  | Wandering hex (2 hexes)                      | 4                 | 4                   | 4                   | 4                   | 4                   | 3                   | 3                   | 2                   | —                   | —                   |
| 15th  | —                                            | 4                 | 4                   | 4                   | 4                   | 4                   | 4                   | 3                   | 2                   | 1                   | —                   |
| 16th  | Hex, spirit (true)                           | 4                 | 4                   | 4                   | 4                   | 4                   | 4                   | 3                   | 3                   | 2                   | —                   |
| 17th  | —                                            | 4                 | 4                   | 4                   | 4                   | 4                   | 4                   | 4                   | 3                   | 2                   | 1                   |
| 18th  | Hex                                          | 4                 | 4                   | 4                   | 4                   | 4                   | 4                   | 4                   | 3                   | 3                   | 2                   |
| 19th  | —                                            | 4                 | 4                   | 4                   | 4                   | 4                   | 4                   | 4                   | 4                   | 3                   | 3                   |
| 20th  | Hex, manifestation, wandering spirit (true)  | 4                 | 4                   | 4                   | 4                   | 4                   | 4                   | 4                   | 4                   | 4                   | 4                   |

## Class Features

All of the following are class features of the shaman.

**Weapon and Armor Proficiency**: A shaman is proficient with all simple weapons, and with light and medium armor.

**Spells**: A shaman casts divine spells drawn from the [[rangoric-srd/spells/Shaman Spell List|shaman spell list]]. A shaman must choose and prepare her spells in advance. ^shaman-spells

To prepare or cast a spell, a shaman must have a Wisdom score equal to at least 10 + the spell’s level. The attack bonus of a shaman’s spell is the spell’s level + the shaman’s Wisdom modifier.

Like other spellcasters, a shaman can cast only a certain number of spells of each spell level per day. Her base daily spell allotment is given on the table above. In addition, she receives bonus spells per day if she has a high Wisdom score.

Shamans commune with their spirit animals to prepare their spells. Each shaman must choose a time when she must spend 1 hour each day in quiet contemplation with her spirit animal to regain her daily allotment of spells. A shaman can prepare and cast any spell on the shaman spell list, provided that she can cast spells of that level, but she must choose which spells to prepare during her daily communion.

**Orisons**: Shamans can prepare a number of orisons, or 0-level spells, each day. These spells are cast like any other spell, but they are not expended when cast and may be used again.

**Spirit (Su)**: A shaman forms a mystical bond with the spirits of the world. She forms a lasting bond with a single spirit (see [[rangoric-srd/class-options/spirits/Spirits|spirits]]), which grants a number of abilities and defines many of her other class features.

At 1st level, a shaman gains the spirit ability granted by her chosen spirit. She adds the spells granted by that spirit to the list of spells that she can cast using spirit magic. She also adds the hexes possessed by that spirit to the list of hexes that she can use with the hex and wandering hex class features.

At 8th level, the shaman gains the abilities listed in the greater version of her selected spirit. At 16th level, the shaman gains the abilities listed for the true version of her selected spirit. Unless otherwise noted, the attack bonus of the special abilities granted by a spirit is 1/2 the shaman’s level + the shaman’s Wisdom modifier.

If the shaman takes levels in another class that grants a mystery (such as the [[rangoric-srd/classes/Oracle|oracle]]), the spirit and [[rangoric-srd/class-options/mysteries/Mysteries|mystery]] must match, even if that means one of them must change. At the GM’s discretion, the shaman can change her former mystery or spirit to make them conform. ^shaman-spirit

**Spirit Animal (Ex)**: At 1st level, a shaman forms a close bond with a spirit animal tied to her chosen spirit. This animal is her conduit to the spirit world, guiding her along the path to enlightenment. The animal also aids a shaman by granting her a special ability. See [[#Spirit Animal]], below.

A shaman must commune with her spirit animal each day to prepare her spells. While the spirit animal does not store the spells like a [[rangoric-srd/classes/Witch#^witch-familiar|witch’s familiar]] does, the spirit animal serves as her conduit to divine power. If a shaman’s spirit animal is slain, she cannot prepare new spells or use her spirit magic class feature until the spirit animal is replaced. ^shaman-spirit-animal

**Spirit Magic**: A shaman can spontaneously cast a limited number of spells per day beyond those she prepared ahead of time. She has one spell slot per day of each shaman spell level she can cast, not including orisons. She can choose these spells from the list of spells granted by her spirits (see the spirit class feature and the wandering spirit class feature) at the time she casts them. She can enhance these spells using any metamagic feat that she knows, using up a higher-level spell slot as required by the feat and increasing the time to cast the spell (see [[rangoric-srd/feats/Feats Overview|Spontaneous Casting and Metamagic Feats]]). ^shaman-spirit-magic

**Hex**: A shaman learns a number of magical tricks, called [[rangoric-srd/class-options/hexes/Hexes|hexes]], which grant her powers or weaken foes. At 2nd level, a shaman learns one hex. At 4th, 8th, 10th, 12th, 16th, 18th, and 20th level, the shaman learns new hexes. A shaman can select from any of the shaman hexes in [[rangoric-srd/class-options/hexes/Hexes|Hexes]] or from the hexes listed for her chosen spirit. A shaman cannot select a hex more than once unless noted otherwise.

Using a hex is a standard action that doesn’t provoke an attack of opportunity unless otherwise noted. The attack bonus of a hex is 1/2 the shaman’s level + the shaman’s Wisdom modifier. ^shaman-hex

**Wandering Spirit (Su)**: At 4th level, a shaman can form a temporary bond with a spirit other than the one selected using her spirit class feature. She must make this selection each day when preparing her spells. While this feature is active, she gains the spirit ability granted by the spirit. She also adds the spells granted by that spirit to her list of spells that she can cast using spirit magic. She does not add the hexes from her wandering spirit to her list of hexes that she can choose from with the hex class feature. At 12th level, she gains the abilities listed in the greater version of her wandering spirit. At 20th level, she gains the ability listed in the true version of her wandering spirit. ^shaman-wandering-spirit

**Wandering Hex**: At 6th level, a shaman can temporarily gain the use of one of the hexes possessed by either one of her spirits. She must make this selection each day when she prepares her spells. For the purposes of this ability, she can select any hex possessed by her spirit or wandering spirit. If she selects it from her wandering spirit, she loses the hex immediately if she bonds with another spirit, although she can then select a different hex to gain using this ability, from either her spirit or her new wandering spirit. At 14th level, a shaman can select two wandering hexes each day instead of one. This ability otherwise functions as the hex class feature. ^shaman-wandering-hex

**Manifestation (Su)**: Upon reaching 20th level, a shaman undergoes a transformation as she manifests as a pinnacle of her main spirit. The nature of this manifestation depends on the shaman’s spirit, and is described in its entry. ^shaman-manifestation

**Archetypes**: A shaman can take one or more [[rangoric-srd/class-options/archetypes/Archetypes|archetypes]], which replace some of the class features above with others. The shaman’s archetypes, with what each replaces: ^shaman-archetypes

![[rangoric-srd/class-options/archetypes/Archetypes Index.base#Shaman]]

**Class Bonuses**: Members of some ancestries gain a [[rangoric-srd/ancestries/PC Ancestries#^class-bonuses|class bonus]] for each level they have in this class. The shaman’s class bonuses, by ancestry: ^shaman-class-bonuses

![[rangoric-srd/ancestries/class-bonuses/Class Bonuses.base#Shaman]]

### Spirit Animal

By communing with the incredible powers of her spirit, the shaman forges a cherished bond with one specific servant of that spirit—known as a spirit animal. A spirit animal is a creature chosen by a shaman to serve as a conduit, allowing her to more fully access the magic of her spirit on a daily basis. The shaman’s spirit animal also grants her special powers. This uses Rangoric’s [[rangoric-srd/class-options/familiars/Familiars|familiar]] rules, and the spirit animal is treated as a familiar, except as noted below.

A shaman uses her level as her effective wizard level when determining the abilities of her spirit animal. A shaman can select any familiar available to wizards to serve as her spirit animal, although her spirit animal is augmented by the power of her chosen spirit. Once selected, the spirit animal cannot be changed. Although a shaman’s spirit animal uses the statistics of a specific animal, it is treated as an outsider with the native subtype for the purposes of spells and abilities that affect it.

Levels of different classes that are entitled to familiars stack with shaman levels for the purpose of determining any spirit animal abilities that depend on the shaman’s level. If a shaman possesses such levels in other classes, her spirit animal always uses the shaman rules for spirit animals, not those used by familiars of other classes (such as witches, wizards, or sorcerers with the arcane bloodline). If the shaman has [[rangoric-srd/classes/Witch|witch]] levels, her spirit animal also serves as the conduit to her patron and stores her witch spells. The shaman’s spirit animal is treated as a familiar for the purposes of all spells, effects, and abilities that affect familiars.

If a spirit animal is lost or dies, it can be replaced after 24 hours through a special ritual that consumes material components worth 500 gp per shaman level. The ritual takes 8 hours to complete. The new spirit animal must be of the same sort of creature as the previous one.

**Spirit Animal (Ex)**: At 1st level, a shaman’s spirit animal gains specific abilities, depending upon the type of spirit selected by the shaman using her spirit class feature. These abilities affect the animal’s appearance and grant it special abilities that can aid it in serving the shaman and the spirit it represents and is connected to. Each spirit’s note in [[rangoric-srd/class-options/spirits/Spirits|Spirits]] describes them.

**Deliver Touch Spells (Su)**: If a shaman is 3rd level or higher, her spirit animal can deliver touch spells or hexes for her. If the shaman and the spirit animal are in contact at the time the shaman casts a touch spell, she can designate her animal as the “toucher.” The spirit animal can then deliver the touch spell just as the shaman would. If the shaman casts another spell before the touch is delivered, the touch spell dissipates. If the shaman activates a hex, her spirit animal can be used to make the touch; she doesn’t have to be in contact with the animal to use this ability with hexes.
