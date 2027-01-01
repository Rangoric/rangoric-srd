---
srd-type: "class"
section: "Classes"
hit-die: "d6"
bab: weak
fort: poor
ref: poor
will: good
skill-points: "2 + Int modifier"
status: draft
pi-review: 2026-11-01
kind: "NPC class"
image: "[[rangoric-art/pictures/class-default.png]]"
cssclasses: [srd-card, srd-class]
decks:
  - id: adept-spellcasting-level
    name: "Spellcasting"
    capacity:
      - tag: spellcasting/adept
        value: 1
  - id: adept-features
    name: "Class Features"
    cards: [hit-die-d6, bab-weak, fortitude-poor, reflex-poor, will-good, skill-points-2, adept-level-point]
  - id: adept-spell-levels
    name: "Spell Levels"
    cards: [adept-spells-0, adept-spells-1, adept-spells-2, adept-spells-3, adept-spells-4, adept-spells-5]
cards:
  - id: adept-spellcasting
    name: "Adept Spellcasting"
    tags: [spellcasting, spellcasting/adept, spellcasting-ability/wisdom, spell-type/divine, unique, abstract]
    effects:
      - on: Adept Caster Level
        type: levels
        magnitude: 1
      - override: query-adept-caster-level
      - override: query-adept-caster-level-for
      - override: query-adept-casts-spell-level
      - override: query-adept-on-spell-list
  - id: query-adept-caster-level
    name: "Adept Caster Level"
    tags: [query]
    overrides: query-caster-level
    steps:
      - add-value: [Adept Caster Level, Caster Level]
        best-of: [alchemical, competence, enhancement, inherent, insight, luck, morale, profane, sacred, trait]
        sum-of: [levels, ancestry, circumstance, untyped, penalty]
      - add-query: query-negative-level-penalty
      - at-least: 0
  - id: query-caster-level-to-spare-adept # the caster level a cast has, less the one whose row first lists the spell's level (1, 4, 8, 12 and 16); below 0 it is too low
    name: "Caster Level to Spare (Adept)"
    tags: [query]
    params: [caster-level, spell-level]
    steps:
      - add: $spell-level
      - multiply: 4
      - subtract: 4
      - at-least: 1
      - multiply: -1
      - add: $caster-level
  - id: query-adept-caster-level-for
    name: "Adept Caster Level For"
    tags: [query]
    overrides: query-caster-level-for
    params: [casting]
    steps:
      - count-cards-by-tags: [spellcasting/adept, $casting]
      - at-most: 1
      - multiply-query: query-adept-caster-level
  - id: query-adept-casts-spell-level
    name: "Adept Casts Spell Level"
    tags: [query]
    overrides: query-casts-spell-level
    params: [casting, spell-level]
    steps:
      - count-cards-by-tags: [spellcasting/adept, $casting]
      - at-most: 1
      - multiply-query: query-spell-level-reached
        query-params:
          highest-spell-level: Adept Highest Spell Level
          lowest-spell-level: 0
          spell-level: $spell-level
      - multiply-query: query-spell-level-score-met
        query-params:
          class: spellcasting/adept
          ability-for: spellcasting-ability-for/adept
          spell-level: $spell-level
  - id: query-adept-on-spell-list
    name: "Adept On Spell List"
    tags: [query]
    overrides: query-on-spell-list
    params: [casting]
    steps:
      - count-subject-tags: spell-level/adept-0
      - count-subject-tags: spell-level/adept-1
      - count-subject-tags: spell-level/adept-2
      - count-subject-tags: spell-level/adept-3
      - count-subject-tags: spell-level/adept-4
      - count-subject-tags: spell-level/adept-5
      - at-most: 1
      - multiply-query: query-casts-as
        query-params:
          class: spellcasting/adept
          casting: $casting
  - id: adept-spellcasting-1
    base: adept-spellcasting
    name: "Adept Spellcasting 1"
    decks: [adept-spell-levels]
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/adept
        minimum: 1
    effects:
      - on: Adept Highest Spell Level
        type: base
        magnitude: 1
      - on: Adept Spells per Day (0)
        type: base
        magnitude: 3
      - on: Adept Spells per Day (1st)
        type: base
        magnitude: 1
  - id: adept-spellcasting-2
    base: adept-spellcasting
    name: "Adept Spellcasting 2"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/adept
        minimum: 1
  - id: adept-spellcasting-3
    base: adept-spellcasting
    name: "Adept Spellcasting 3"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/adept
        minimum: 2
    effects:
      - on: Adept Spells per Day (1st)
        type: base
        magnitude: 2
  - id: adept-spellcasting-4
    base: adept-spellcasting
    name: "Adept Spellcasting 4"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/adept
        minimum: 3
    effects:
      - on: Adept Highest Spell Level
        type: base
        magnitude: 2
  - id: adept-spellcasting-5
    base: adept-spellcasting
    name: "Adept Spellcasting 5"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/adept
        minimum: 4
    effects:
      - on: Adept Spells per Day (2nd)
        type: base
        magnitude: 1
  - id: adept-spellcasting-6
    base: adept-spellcasting
    name: "Adept Spellcasting 6"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/adept
        minimum: 5
  - id: adept-spellcasting-7
    base: adept-spellcasting
    name: "Adept Spellcasting 7"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/adept
        minimum: 6
    effects:
      - on: Adept Spells per Day (1st)
        type: base
        magnitude: 3
      - on: Adept Spells per Day (2nd)
        type: base
        magnitude: 2
  - id: adept-spellcasting-8
    base: adept-spellcasting
    name: "Adept Spellcasting 8"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/adept
        minimum: 7
    effects:
      - on: Adept Highest Spell Level
        type: base
        magnitude: 3
  - id: adept-spellcasting-9
    base: adept-spellcasting
    name: "Adept Spellcasting 9"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/adept
        minimum: 8
    effects:
      - on: Adept Spells per Day (3rd)
        type: base
        magnitude: 1
  - id: adept-spellcasting-10
    base: adept-spellcasting
    name: "Adept Spellcasting 10"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/adept
        minimum: 9
  - id: adept-spellcasting-11
    base: adept-spellcasting
    name: "Adept Spellcasting 11"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/adept
        minimum: 10
    effects:
      - on: Adept Spells per Day (2nd)
        type: base
        magnitude: 3
      - on: Adept Spells per Day (3rd)
        type: base
        magnitude: 2
  - id: adept-spellcasting-12
    base: adept-spellcasting
    name: "Adept Spellcasting 12"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/adept
        minimum: 11
    effects:
      - on: Adept Highest Spell Level
        type: base
        magnitude: 4
  - id: adept-spellcasting-13
    base: adept-spellcasting
    name: "Adept Spellcasting 13"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/adept
        minimum: 12
    effects:
      - on: Adept Spells per Day (4th)
        type: base
        magnitude: 1
  - id: adept-spellcasting-14
    base: adept-spellcasting
    name: "Adept Spellcasting 14"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/adept
        minimum: 13
  - id: adept-spellcasting-15
    base: adept-spellcasting
    name: "Adept Spellcasting 15"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/adept
        minimum: 14
    effects:
      - on: Adept Spells per Day (3rd)
        type: base
        magnitude: 3
      - on: Adept Spells per Day (4th)
        type: base
        magnitude: 2
  - id: adept-spellcasting-16
    base: adept-spellcasting
    name: "Adept Spellcasting 16"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/adept
        minimum: 15
    effects:
      - on: Adept Highest Spell Level
        type: base
        magnitude: 5
  - id: adept-spellcasting-17
    base: adept-spellcasting
    name: "Adept Spellcasting 17"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/adept
        minimum: 16
    effects:
      - on: Adept Spells per Day (5th)
        type: base
        magnitude: 1
  - id: adept-spellcasting-18
    base: adept-spellcasting
    name: "Adept Spellcasting 18"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/adept
        minimum: 17
  - id: adept-spellcasting-19
    base: adept-spellcasting
    name: "Adept Spellcasting 19"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/adept
        minimum: 18
    effects:
      - on: Adept Spells per Day (4th)
        type: base
        magnitude: 3
      - on: Adept Spells per Day (5th)
        type: base
        magnitude: 2
  - id: adept-spellcasting-20
    base: adept-spellcasting
    name: "Adept Spellcasting 20"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/adept
        minimum: 19
  - id: adept-level-0
    name: "Adept"
    tags: [class-level, class-level/adept, level-slot, abstract, unique]
    decks: [adept-features, adept-spellcasting-level]
  - id: adept-level-1
    base: adept-level-0
    name: "Adept 1"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/adept
        maximum: 0
        as-of: levels
    decks:
      - id: adept-features
        cards: [will-good-bonus]
      - id: adept-class-skills
        name: "Class Skills"
        cards: [class-skill-fieldcraft, class-skill-knowledge-all, class-skill-medicine, class-skill-mysticism]
      - id: proficiencies
        name: "Proficiencies"
        cards: [simple-weapon-proficiency]
  - id: adept-level-2
    base: adept-level-0
    name: "Adept 2"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/adept
        minimum: 1
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/adept
        maximum: 1
        as-of: levels
    decks:
      - id: adept-features
        cards: [adept-summon-familiar]
  - id: adept-level-3
    base: adept-level-0
    name: "Adept 3"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/adept
        minimum: 2
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/adept
        maximum: 2
        as-of: levels
  - id: adept-level-4
    base: adept-level-0
    name: "Adept 4"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/adept
        minimum: 3
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/adept
        maximum: 3
        as-of: levels
  - id: adept-level-5
    base: adept-level-0
    name: "Adept 5"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/adept
        minimum: 4
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/adept
        maximum: 4
        as-of: levels
  - id: adept-level-6
    base: adept-level-0
    name: "Adept 6"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/adept
        minimum: 5
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/adept
        maximum: 5
        as-of: levels
  - id: adept-level-7
    base: adept-level-0
    name: "Adept 7"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/adept
        minimum: 6
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/adept
        maximum: 6
        as-of: levels
  - id: adept-level-8
    base: adept-level-0
    name: "Adept 8"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/adept
        minimum: 7
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/adept
        maximum: 7
        as-of: levels
  - id: adept-level-9
    base: adept-level-0
    name: "Adept 9"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/adept
        minimum: 8
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/adept
        maximum: 8
        as-of: levels
  - id: adept-level-10
    base: adept-level-0
    name: "Adept 10"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/adept
        minimum: 9
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/adept
        maximum: 9
        as-of: levels
  - id: adept-level-11
    base: adept-level-0
    name: "Adept 11"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/adept
        minimum: 10
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/adept
        maximum: 10
        as-of: levels
  - id: adept-level-12
    base: adept-level-0
    name: "Adept 12"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/adept
        minimum: 11
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/adept
        maximum: 11
        as-of: levels
  - id: adept-level-13
    base: adept-level-0
    name: "Adept 13"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/adept
        minimum: 12
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/adept
        maximum: 12
        as-of: levels
  - id: adept-level-14
    base: adept-level-0
    name: "Adept 14"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/adept
        minimum: 13
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/adept
        maximum: 13
        as-of: levels
  - id: adept-level-15
    base: adept-level-0
    name: "Adept 15"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/adept
        minimum: 14
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/adept
        maximum: 14
        as-of: levels
  - id: adept-level-16
    base: adept-level-0
    name: "Adept 16"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/adept
        minimum: 15
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/adept
        maximum: 15
        as-of: levels
  - id: adept-level-17
    base: adept-level-0
    name: "Adept 17"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/adept
        minimum: 16
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/adept
        maximum: 16
        as-of: levels
  - id: adept-level-18
    base: adept-level-0
    name: "Adept 18"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/adept
        minimum: 17
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/adept
        maximum: 17
        as-of: levels
  - id: adept-level-19
    base: adept-level-0
    name: "Adept 19"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/adept
        minimum: 18
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/adept
        maximum: 18
        as-of: levels
  - id: adept-level-20
    base: adept-level-0
    name: "Adept 20"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/adept
        minimum: 19
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/adept
        maximum: 19
        as-of: levels
  - id: adept-level-point
    name: "Adept Level +1"
    on: Adept Level
    type: levels
    magnitude: 1
  - id: query-adept-level
    name: "Adept Level"
    tags: [query]
    steps:
      - add-value: Adept Level
        sum-of: [levels]
  - id: adept-summon-familiar
    name: "Summon Familiar"
    tags: [familiar]
  - id: adept-spells-0
    name: "Adept Spells (0)"
    tags: [action]
    decks:
      - id: adept-prepared-0
        name: "Prepared (0)"
        capacity:
          - tag: spell-level/adept-0
            value: query-spells-per-day
            query-params:
              class: spellcasting/adept
              ability-for: spellcasting-ability-for/adept
              spells-per-day: Adept Spells per Day (0)
              highest-spell-level: Adept Highest Spell Level
              spell-level: 0
    do:
      - id: cast
        cast: adept-prepared-0
        spell-levels:
          - level: 0
            tag: spell-level/adept-0
        caster-level: query-adept-caster-level
        query-params:
          class: spellcasting/adept
          ability-for: spellcasting-ability-for/adept
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-adept
            minimum: 0
  - id: adept-spells-1
    name: "Adept Spells (1st)"
    tags: [action]
    decks:
      - id: adept-prepared-1
        name: "Prepared (1st)"
        capacity:
          - tag: [spell-level/adept-0, spell-level/adept-1]
            value: query-spells-per-day
            query-params:
              class: spellcasting/adept
              ability-for: spellcasting-ability-for/adept
              spells-per-day: Adept Spells per Day (1st)
              highest-spell-level: Adept Highest Spell Level
              spell-level: 1
    do:
      - id: cast
        cast: adept-prepared-1
        spell-levels:
          - level: 0
            tag: spell-level/adept-0
          - level: 1
            tag: spell-level/adept-1
        caster-level: query-adept-caster-level
        query-params:
          class: spellcasting/adept
          ability-for: spellcasting-ability-for/adept
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-adept
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
  - id: adept-spells-2
    name: "Adept Spells (2nd)"
    tags: [action]
    decks:
      - id: adept-prepared-2
        name: "Prepared (2nd)"
        capacity:
          - tag: [spell-level/adept-0, spell-level/adept-1, spell-level/adept-2]
            value: query-spells-per-day
            query-params:
              class: spellcasting/adept
              ability-for: spellcasting-ability-for/adept
              spells-per-day: Adept Spells per Day (2nd)
              highest-spell-level: Adept Highest Spell Level
              spell-level: 2
    do:
      - id: cast
        cast: adept-prepared-2
        spell-levels:
          - level: 0
            tag: spell-level/adept-0
          - level: 1
            tag: spell-level/adept-1
          - level: 2
            tag: spell-level/adept-2
        caster-level: query-adept-caster-level
        query-params:
          class: spellcasting/adept
          ability-for: spellcasting-ability-for/adept
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-adept
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
  - id: adept-spells-3
    name: "Adept Spells (3rd)"
    tags: [action]
    decks:
      - id: adept-prepared-3
        name: "Prepared (3rd)"
        capacity:
          - tag: [spell-level/adept-0, spell-level/adept-1, spell-level/adept-2, spell-level/adept-3]
            value: query-spells-per-day
            query-params:
              class: spellcasting/adept
              ability-for: spellcasting-ability-for/adept
              spells-per-day: Adept Spells per Day (3rd)
              highest-spell-level: Adept Highest Spell Level
              spell-level: 3
    do:
      - id: cast
        cast: adept-prepared-3
        spell-levels:
          - level: 0
            tag: spell-level/adept-0
          - level: 1
            tag: spell-level/adept-1
          - level: 2
            tag: spell-level/adept-2
          - level: 3
            tag: spell-level/adept-3
        caster-level: query-adept-caster-level
        query-params:
          class: spellcasting/adept
          ability-for: spellcasting-ability-for/adept
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-adept
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
  - id: adept-spells-4
    name: "Adept Spells (4th)"
    tags: [action]
    decks:
      - id: adept-prepared-4
        name: "Prepared (4th)"
        capacity:
          - tag: [spell-level/adept-0, spell-level/adept-1, spell-level/adept-2, spell-level/adept-3, spell-level/adept-4]
            value: query-spells-per-day
            query-params:
              class: spellcasting/adept
              ability-for: spellcasting-ability-for/adept
              spells-per-day: Adept Spells per Day (4th)
              highest-spell-level: Adept Highest Spell Level
              spell-level: 4
    do:
      - id: cast
        cast: adept-prepared-4
        spell-levels:
          - level: 0
            tag: spell-level/adept-0
          - level: 1
            tag: spell-level/adept-1
          - level: 2
            tag: spell-level/adept-2
          - level: 3
            tag: spell-level/adept-3
          - level: 4
            tag: spell-level/adept-4
        caster-level: query-adept-caster-level
        query-params:
          class: spellcasting/adept
          ability-for: spellcasting-ability-for/adept
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-adept
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
  - id: adept-spells-5
    name: "Adept Spells (5th)"
    tags: [action]
    decks:
      - id: adept-prepared-5
        name: "Prepared (5th)"
        capacity:
          - tag: [spell-level/adept-0, spell-level/adept-1, spell-level/adept-2, spell-level/adept-3, spell-level/adept-4, spell-level/adept-5]
            value: query-spells-per-day
            query-params:
              class: spellcasting/adept
              ability-for: spellcasting-ability-for/adept
              spells-per-day: Adept Spells per Day (5th)
              highest-spell-level: Adept Highest Spell Level
              spell-level: 5
    do:
      - id: cast
        cast: adept-prepared-5
        spell-levels:
          - level: 0
            tag: spell-level/adept-0
          - level: 1
            tag: spell-level/adept-1
          - level: 2
            tag: spell-level/adept-2
          - level: 3
            tag: spell-level/adept-3
          - level: 4
            tag: spell-level/adept-4
          - level: 5
            tag: spell-level/adept-5
        caster-level: query-adept-caster-level
        query-params:
          class: spellcasting/adept
          ability-for: spellcasting-ability-for/adept
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-adept
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
---

# Adept

_NPC class_

![[rangoric-art/pictures/class-default.png|300]]

- **Hit Die** d6
- **[[rangoric-srd/rules/Base Attack Bonus|Attack Bonus]]** 1/2
- **[[rangoric-srd/rules/Saving Throws|Good Saves]]** Will
- **Skill Points** 2 + Int

## Class Skills

The adept’s class skills (and the key ability for each skill) are [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] (Wis), all [[rangoric-srd/skills/Knowledge|Knowledge skills]] (Int), [[rangoric-srd/skills/Medicine|Medicine]] (Int), and [[rangoric-srd/skills/Mysticism|Mysticism]] (Int).

**Table: The Adept**

| NPC Level | Special         | Spells per Day: 0 | Spells per Day: 1st | Spells per Day: 2nd | Spells per Day: 3rd | Spells per Day: 4th | Spells per Day: 5th |
| --------- | --------------- | ----------------- | ------------------- | ------------------- | ------------------- | ------------------- | ------------------- |
| 1st       |                 | 3                 | 1                   | —                   | —                   | —                   | —                   |
| 2nd       | Summon familiar | 3                 | 1                   | —                   | —                   | —                   | —                   |
| 3rd       |                 | 3                 | 2                   | —                   | —                   | —                   | —                   |
| 4th       |                 | 3                 | 2                   | 0                   | —                   | —                   | —                   |
| 5th       |                 | 3                 | 2                   | 1                   | —                   | —                   | —                   |
| 6th       |                 | 3                 | 2                   | 1                   | —                   | —                   | —                   |
| 7th       |                 | 3                 | 3                   | 2                   | —                   | —                   | —                   |
| 8th       |                 | 3                 | 3                   | 2                   | 0                   | —                   | —                   |
| 9th       |                 | 3                 | 3                   | 2                   | 1                   | —                   | —                   |
| 10th      |                 | 3                 | 3                   | 2                   | 1                   | —                   | —                   |
| 11th      |                 | 3                 | 3                   | 3                   | 2                   | —                   | —                   |
| 12th      |                 | 3                 | 3                   | 3                   | 2                   | 0                   | —                   |
| 13th      |                 | 3                 | 3                   | 3                   | 2                   | 1                   | —                   |
| 14th      |                 | 3                 | 3                   | 3                   | 2                   | 1                   | —                   |
| 15th      |                 | 3                 | 3                   | 3                   | 3                   | 2                   | —                   |
| 16th      |                 | 3                 | 3                   | 3                   | 3                   | 2                   | 0                   |
| 17th      |                 | 3                 | 3                   | 3                   | 3                   | 2                   | 1                   |
| 18th      |                 | 3                 | 3                   | 3                   | 3                   | 2                   | 1                   |
| 19th      |                 | 3                 | 3                   | 3                   | 3                   | 3                   | 2                   |
| 20th      |                 | 3                 | 3                   | 3                   | 3                   | 3                   | 2                   |

## Class Features

All of the following are class features of the adept NPC class.

**Weapon and Armor Proficiency**: Adepts are skilled with all simple weapons. Adepts are not proficient with any type of armor nor with shields.

**Spells**: An adept casts divine spells which are drawn from the adept spell list (see below). Like a cleric, an adept must choose and prepare her spells in advance. Unlike a cleric, an adept cannot spontaneously cast cure or inflict spells.

To prepare or cast a spell, an adept must have a Wisdom score equal to at least 10 + the spell level. The attack bonus of an adept’s spell is the spell level + the adept’s Wisdom modifier.

Adepts, unlike wizards, do not acquire their spells from books or scrolls, nor do they prepare them through study. Instead, they meditate or pray for their spells, receiving them as divine inspiration or through their own strength of faith. Each adept must choose a time each day at which she must spend an hour in quiet contemplation or supplication to regain her daily allotment of spells. Time spent resting has no effect on whether an adept can prepare spells.

Like other spellcasters, an adept can cast only a certain number of spells of each spell level per day. Her base daily spell allotment is given on Table: The Adept. In addition, she receives bonus spells per day if she has a high Wisdom score.

When Table: The Adept indicates that the adept gets 0 spells per day of a given spell level, she gains only the bonus spells she would be entitled to based on her Wisdom score for that spell level.

Each adept has a particular holy symbol (as a divine focus) depending on the adept’s magical tradition.

**Summon Familiar**: At 2nd level, an adept can call a [[rangoric-srd/class-options/familiars/Familiars#^getting-a-familiar|familiar]], just as a wizard can.

## Adept Spell List

Adepts choose their spells from the following list.

0 Level: create water, cure minor wounds, detect magic, ghost sound, guidance, light, mending, purify food and drink, read magic, stabilize, touch of fatigue.

1st Level: bless, burning hands, cause fear, command, comprehend languages, cure light wounds, detect chaos, detect evil, detect good, detect law, endure elements, obscuring mist, protection from chaos, protection from evil, protection from good, protection from law, sleep.

2nd Level: aid, animal trance, bear’s endurance, bull’s strength, cat’s grace, cure moderate wounds, darkness, delay poison, enemy’s heart, invisibility, mirror image, resist energy, scorching ray, see invisibility, web.

3rd Level: animate dead, bestow curse, contagion, continual flame, cure serious wounds, daylight, deeper darkness, lightning bolt, neutralize poison, remove curse, remove disease, tongues.

4th Level: cure critical wounds, minor creation, polymorph, restoration, stoneskin, wall of fire.

5th Level: baleful polymorph, break enchantment, commune, heal, major creation, raise dead, true seeing, wall of stone.
