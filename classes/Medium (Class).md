---
srd-type: "class"
section: "Classes"
aliases:
  - "Medium"
alignment: "Any"
hit-die: "d8"
bab: medium
fort: poor
ref: poor
will: good
skill-points: "4 + Int modifier"
status: draft
pi-review: 2026-11-17
kind: "Class"
image: "[[rangoric-art/pictures/class-default.png]]"
cssclasses: [srd-card, srd-class]
decks:
  - id: medium-spellcasting-level
    name: "Spellcasting"
    capacity:
      - tag: spellcasting/medium
        value: 1
  - id: medium-features
    name: "Class Features"
    cards: [hit-die-d8, bab-medium, fortitude-poor, reflex-poor, will-good, skill-points-4, medium-level-point]
  - id: medium-spirit
    name: "Spirit"
    capacity:
      - tag: option-type/medium-spirit
        value: 1
  - id: medium-spirit-power-intermediate
    name: "Intermediate Spirit Power"
    capacity:
      - tag: medium-spirit-power/intermediate
        value: query-medium-spirit-power-6
  - id: medium-spirit-power-greater
    name: "Greater Spirit Power"
    capacity:
      - tag: medium-spirit-power/greater
        value: query-medium-spirit-power-11
  - id: medium-spirit-power-supreme
    name: "Supreme Spirit Power"
    capacity:
      - tag: medium-spirit-power/supreme
        value: query-medium-spirit-power-17
  - id: medium-spell-levels
    name: "Spell Levels"
    cards: [medium-spells-0, medium-spells-1, medium-spells-2, medium-spells-3, medium-spells-4]
cards:
  - id: medium-spellcasting
    name: "Medium Spellcasting"
    tags: [spellcasting, spellcasting/medium, spellcasting-ability/charisma, spell-type/psychic, unique, abstract]
    effects:
      - on: Medium Caster Level
        type: levels
        magnitude: 1
      - override: query-medium-caster-level
      - override: query-medium-caster-level-for
      - override: query-medium-casts-spell-level
      - override: query-medium-on-spell-list
  - id: query-medium-caster-level
    name: "Medium Caster Level"
    tags: [query]
    overrides: query-caster-level
    steps:
      - add-value: [Medium Caster Level, Caster Level]
        best-of: [alchemical, competence, enhancement, inherent, insight, luck, morale, profane, sacred, trait]
        sum-of: [levels, ancestry, circumstance, untyped, penalty]
      - add-query: query-negative-level-penalty
      - at-least: 0
  - id: query-caster-level-to-spare-medium # the caster level a cast has, less the one whose row first lists the spell's level (knacks at 1, then 4, 7, 10 and 13); below 0 it is too low
    name: "Caster Level to Spare (Medium)"
    tags: [query]
    params: [caster-level, spell-level]
    steps:
      - add: $spell-level
      - multiply: 3
      - add: 1
      - multiply: -1
      - add: $caster-level
  - id: query-medium-caster-level-for
    name: "Medium Caster Level For"
    tags: [query]
    overrides: query-caster-level-for
    params: [casting]
    steps:
      - count-cards-by-tags: [spellcasting/medium, $casting]
      - at-most: 1
      - multiply-query: query-medium-caster-level
  - id: query-medium-casts-spell-level
    name: "Medium Casts Spell Level"
    tags: [query]
    overrides: query-casts-spell-level
    params: [casting, spell-level]
    steps:
      - count-cards-by-tags: [spellcasting/medium, $casting]
      - at-most: 1
      - multiply-query: query-spell-level-reached
        query-params:
          highest-spell-level: Medium Highest Spell Level
          lowest-spell-level: 0
          spell-level: $spell-level
      - multiply-query: query-spell-level-score-met
        query-params:
          class: spellcasting/medium
          ability-for: spellcasting-ability-for/medium
          spell-level: $spell-level
  - id: query-medium-on-spell-list
    name: "Medium On Spell List"
    tags: [query]
    overrides: query-on-spell-list
    params: [casting]
    steps:
      - count-subject-tags: spell-level/medium-0
      - count-subject-tags: spell-level/medium-1
      - count-subject-tags: spell-level/medium-2
      - count-subject-tags: spell-level/medium-3
      - count-subject-tags: spell-level/medium-4
      - at-most: 1
      - multiply-query: query-casts-as
        query-params:
          class: spellcasting/medium
          casting: $casting
  - id: medium-spellcasting-1
    base: medium-spellcasting
    name: "Medium Spellcasting 1"
    decks: [medium-spell-levels]
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/medium
        minimum: 1
    effects:
      - on: Medium Spells Known (0)
        type: base
        magnitude: 2
  - id: medium-spellcasting-2
    base: medium-spellcasting
    name: "Medium Spellcasting 2"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/medium
        minimum: 1
    effects:
      - on: Medium Spells Known (0)
        type: base
        magnitude: 3
  - id: medium-spellcasting-3
    base: medium-spellcasting
    name: "Medium Spellcasting 3"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/medium
        minimum: 2
    effects:
      - on: Medium Spells Known (0)
        type: base
        magnitude: 4
  - id: medium-spellcasting-4
    base: medium-spellcasting
    name: "Medium Spellcasting 4"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/medium
        minimum: 3
    effects:
      - on: Medium Highest Spell Level
        type: base
        magnitude: 1
      - on: Medium Spells per Day (1st)
        type: base
        magnitude: 1
      - on: Medium Spells Known (1st)
        type: base
        magnitude: 2
  - id: medium-spellcasting-5
    base: medium-spellcasting
    name: "Medium Spellcasting 5"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/medium
        minimum: 4
    effects:
      - on: Medium Spells Known (0)
        type: base
        magnitude: 5
      - on: Medium Spells Known (1st)
        type: base
        magnitude: 3
  - id: medium-spellcasting-6
    base: medium-spellcasting
    name: "Medium Spellcasting 6"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/medium
        minimum: 5
    effects:
      - on: Medium Spells Known (1st)
        type: base
        magnitude: 4
  - id: medium-spellcasting-7
    base: medium-spellcasting
    name: "Medium Spellcasting 7"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/medium
        minimum: 6
    effects:
      - on: Medium Highest Spell Level
        type: base
        magnitude: 2
      - on: Medium Spells per Day (2nd)
        type: base
        magnitude: 1
      - on: Medium Spells Known (0)
        type: base
        magnitude: 6
      - on: Medium Spells Known (2nd)
        type: base
        magnitude: 2
  - id: medium-spellcasting-8
    base: medium-spellcasting
    name: "Medium Spellcasting 8"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/medium
        minimum: 7
    effects:
      - on: Medium Spells Known (2nd)
        type: base
        magnitude: 3
  - id: medium-spellcasting-9
    base: medium-spellcasting
    name: "Medium Spellcasting 9"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/medium
        minimum: 8
    effects:
      - on: Medium Spells per Day (1st)
        type: base
        magnitude: 2
      - on: Medium Spells Known (1st)
        type: base
        magnitude: 5
      - on: Medium Spells Known (2nd)
        type: base
        magnitude: 4
  - id: medium-spellcasting-10
    base: medium-spellcasting
    name: "Medium Spellcasting 10"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/medium
        minimum: 9
    effects:
      - on: Medium Highest Spell Level
        type: base
        magnitude: 3
      - on: Medium Spells per Day (3rd)
        type: base
        magnitude: 1
      - on: Medium Spells Known (3rd)
        type: base
        magnitude: 2
  - id: medium-spellcasting-11
    base: medium-spellcasting
    name: "Medium Spellcasting 11"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/medium
        minimum: 10
    effects:
      - on: Medium Spells Known (3rd)
        type: base
        magnitude: 3
  - id: medium-spellcasting-12
    base: medium-spellcasting
    name: "Medium Spellcasting 12"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/medium
        minimum: 11
    effects:
      - on: Medium Spells per Day (2nd)
        type: base
        magnitude: 2
      - on: Medium Spells Known (1st)
        type: base
        magnitude: 6
      - on: Medium Spells Known (2nd)
        type: base
        magnitude: 5
      - on: Medium Spells Known (3rd)
        type: base
        magnitude: 4
  - id: medium-spellcasting-13
    base: medium-spellcasting
    name: "Medium Spellcasting 13"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/medium
        minimum: 12
    effects:
      - on: Medium Highest Spell Level
        type: base
        magnitude: 4
      - on: Medium Spells per Day (1st)
        type: base
        magnitude: 3
      - on: Medium Spells per Day (4th)
        type: base
        magnitude: 1
      - on: Medium Spells Known (4th)
        type: base
        magnitude: 2
  - id: medium-spellcasting-14
    base: medium-spellcasting
    name: "Medium Spellcasting 14"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/medium
        minimum: 13
    effects:
      - on: Medium Spells Known (4th)
        type: base
        magnitude: 3
  - id: medium-spellcasting-15
    base: medium-spellcasting
    name: "Medium Spellcasting 15"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/medium
        minimum: 14
    effects:
      - on: Medium Spells per Day (3rd)
        type: base
        magnitude: 2
      - on: Medium Spells Known (2nd)
        type: base
        magnitude: 6
      - on: Medium Spells Known (3rd)
        type: base
        magnitude: 5
      - on: Medium Spells Known (4th)
        type: base
        magnitude: 4
  - id: medium-spellcasting-16
    base: medium-spellcasting
    name: "Medium Spellcasting 16"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/medium
        minimum: 15
    effects:
      - on: Medium Spells per Day (2nd)
        type: base
        magnitude: 3
  - id: medium-spellcasting-17
    base: medium-spellcasting
    name: "Medium Spellcasting 17"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/medium
        minimum: 16
    effects:
      - on: Medium Spells per Day (1st)
        type: base
        magnitude: 4
  - id: medium-spellcasting-18
    base: medium-spellcasting
    name: "Medium Spellcasting 18"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/medium
        minimum: 17
    effects:
      - on: Medium Spells per Day (4th)
        type: base
        magnitude: 2
      - on: Medium Spells Known (3rd)
        type: base
        magnitude: 6
      - on: Medium Spells Known (4th)
        type: base
        magnitude: 5
  - id: medium-spellcasting-19
    base: medium-spellcasting
    name: "Medium Spellcasting 19"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/medium
        minimum: 18
    effects:
      - on: Medium Spells per Day (3rd)
        type: base
        magnitude: 3
  - id: medium-spellcasting-20
    base: medium-spellcasting
    name: "Medium Spellcasting 20"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/medium
        minimum: 19
    effects:
      - on: Medium Spells per Day (2nd)
        type: base
        magnitude: 4
  - id: medium-level-0
    name: "Medium"
    tags: [class-level, class-level/medium, level-slot, abstract, unique]
    decks: [medium-features, medium-spellcasting-level]
  - id: medium-level-1
    base: medium-level-0
    name: "Medium 1"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/medium
        maximum: 0
        as-of: levels
    decks:
      - id: medium-features
        cards: [will-good-bonus, medium-knacks, medium-spirit-bonus-1, medium-spirit-surge-1d6]
      - id: medium-class-skills
        name: "Class Skills"
        cards: [class-skill-acrobatics, class-skill-arcana, class-skill-deception, class-skill-emulation, class-skill-intimidation, class-skill-investigation, class-skill-medicine, class-skill-mysticism, class-skill-perception, class-skill-persuasion, class-skill-sense-motive, class-skill-theology]
      - id: proficiencies
        name: "Proficiencies"
        cards: [simple-weapon-proficiency, armor-proficiency-light, armor-proficiency-medium]
      - medium-spirit
  - id: medium-level-2
    base: medium-level-0
    name: "Medium 2"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/medium
        minimum: 1
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/medium
        maximum: 1
        as-of: levels
    decks:
      - id: medium-features
        cards: [medium-shared-seance, medium-taboo]
  - id: medium-level-3
    base: medium-level-0
    name: "Medium 3"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/medium
        minimum: 2
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/medium
        maximum: 2
        as-of: levels
    decks:
      - id: medium-features
        cards: [medium-haunt-channeler]
  - id: medium-level-4
    base: medium-level-0
    name: "Medium 4"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/medium
        minimum: 3
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/medium
        maximum: 3
        as-of: levels
    decks:
      - id: medium-features
        cards: [medium-spirit-bonus-2]
  - id: medium-level-5
    base: medium-level-0
    name: "Medium 5"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/medium
        minimum: 4
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/medium
        maximum: 4
        as-of: levels
    decks:
      - id: medium-features
        cards: [medium-location-channel]
  - id: medium-level-6
    base: medium-level-0
    name: "Medium 6"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/medium
        minimum: 5
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/medium
        maximum: 5
        as-of: levels
  - id: medium-level-7
    base: medium-level-0
    name: "Medium 7"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/medium
        minimum: 6
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/medium
        maximum: 6
        as-of: levels
    decks:
      - id: medium-features
        cards: [medium-connection-channel]
  - id: medium-level-8
    base: medium-level-0
    name: "Medium 8"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/medium
        minimum: 7
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/medium
        maximum: 7
        as-of: levels
    decks:
      - id: medium-features
        cards: [medium-spirit-bonus-3]
  - id: medium-level-9
    base: medium-level-0
    name: "Medium 9"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/medium
        minimum: 8
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/medium
        maximum: 8
        as-of: levels
    decks:
      - id: medium-features
        cards: [medium-propitiation]
  - id: medium-level-10
    base: medium-level-0
    name: "Medium 10"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/medium
        minimum: 9
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/medium
        maximum: 9
        as-of: levels
    decks:
      - id: medium-features
        cards: [medium-spirit-surge-1d8]
  - id: medium-level-11
    base: medium-level-0
    name: "Medium 11"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/medium
        minimum: 10
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/medium
        maximum: 10
        as-of: levels
  - id: medium-level-12
    base: medium-level-0
    name: "Medium 12"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/medium
        minimum: 11
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/medium
        maximum: 11
        as-of: levels
    decks:
      - id: medium-features
        cards: [medium-spirit-bonus-4]
  - id: medium-level-13
    base: medium-level-0
    name: "Medium 13"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/medium
        minimum: 12
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/medium
        maximum: 12
        as-of: levels
    decks:
      - id: medium-features
        cards: [medium-ask-the-spirits]
  - id: medium-level-14
    base: medium-level-0
    name: "Medium 14"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/medium
        minimum: 13
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/medium
        maximum: 13
        as-of: levels
    decks:
      - id: medium-features
        cards: [medium-astral-journey]
  - id: medium-level-15
    base: medium-level-0
    name: "Medium 15"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/medium
        minimum: 14
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/medium
        maximum: 14
        as-of: levels
    decks:
      - id: medium-features
        cards: [medium-trance-of-three]
  - id: medium-level-16
    base: medium-level-0
    name: "Medium 16"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/medium
        minimum: 15
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/medium
        maximum: 15
        as-of: levels
    decks:
      - id: medium-features
        cards: [medium-spirit-bonus-5]
  - id: medium-level-17
    base: medium-level-0
    name: "Medium 17"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/medium
        minimum: 16
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/medium
        maximum: 16
        as-of: levels
  - id: medium-level-18
    base: medium-level-0
    name: "Medium 18"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/medium
        minimum: 17
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/medium
        maximum: 17
        as-of: levels
    decks:
      - id: medium-features
        cards: [medium-spacious-soul]
  - id: medium-level-19
    base: medium-level-0
    name: "Medium 19"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/medium
        minimum: 18
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/medium
        maximum: 18
        as-of: levels
    decks:
      - id: medium-features
        cards: [medium-spirit-mastery]
  - id: medium-level-20
    base: medium-level-0
    name: "Medium 20"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/medium
        minimum: 19
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/medium
        maximum: 19
        as-of: levels
    decks:
      - id: medium-features
        cards: [medium-astral-beacon, medium-spirit-bonus-6, medium-spirit-surge-1d10]
  - id: medium-level-point
    name: "Medium Level +1"
    on: Medium Level
    type: levels
    magnitude: 1
  - id: query-medium-level
    name: "Medium Level"
    tags: [query]
    steps:
      - add-value: Medium Level
        sum-of: [levels]
  - id: medium-knacks
    name: "Knacks"
  - id: medium-shared-seance
    name: "Shared Seance"
  - id: medium-taboo
    name: "Taboo"
  - id: medium-haunt-channeler
    name: "Haunt Channeler"
  - id: medium-location-channel
    name: "Location Channel"
  - id: medium-connection-channel
    name: "Connection Channel"
  - id: medium-propitiation
    name: "Propitiation"
  - id: medium-ask-the-spirits
    name: "Ask the Spirits"
  - id: medium-astral-journey
    name: "Astral Journey"
  - id: medium-trance-of-three
    name: "Trance of Three"
  - id: medium-spacious-soul
    name: "Spacious Soul"
  - id: medium-spirit-mastery
    name: "Spirit Mastery"
  - id: medium-astral-beacon
    name: "Astral Beacon"
  - id: medium-spirit-bonus-1
    name: "Spirit Bonus +1"
  - id: medium-spirit-bonus-2
    name: "Spirit Bonus +2"
  - id: medium-spirit-bonus-3
    name: "Spirit Bonus +3"
  - id: medium-spirit-bonus-4
    name: "Spirit Bonus +4"
  - id: medium-spirit-bonus-5
    name: "Spirit Bonus +5"
  - id: medium-spirit-bonus-6
    name: "Spirit Bonus +6"
  - id: medium-spirit-surge-1d6
    name: "Spirit Surge 1d6"
  - id: medium-spirit-surge-1d8
    name: "Spirit Surge 1d8"
  - id: medium-spirit-surge-1d10
    name: "Spirit Surge 1d10"
  - id: query-medium-spirit-power-6
    name: "Spirit Power from 6th Level"
    tags: [query]
    steps:
      - add-query: query-medium-level
      - subtract: 5
      - at-least: 0
      - at-most: 1
  - id: query-medium-spirit-power-11
    name: "Spirit Power from 11th Level"
    tags: [query]
    steps:
      - add-query: query-medium-level
      - subtract: 10
      - at-least: 0
      - at-most: 1
  - id: query-medium-spirit-power-17
    name: "Spirit Power from 17th Level"
    tags: [query]
    steps:
      - add-query: query-medium-level
      - subtract: 16
      - at-least: 0
      - at-most: 1
  - id: medium-spells-0
    name: "Medium Spells (0)"
    tags: [action]
    decks:
      - id: medium-known-0
        name: "Known (0)"
        capacity:
          - tag: spell-level/medium-0
            value: query-spells-known
            query-params:
              spells-known: Medium Spells Known (0)
    do:
      - id: cast
        cast: medium-known-0
        spell-levels:
          - level: 0
            tag: spell-level/medium-0
        caster-level: query-medium-caster-level
        query-params:
          class: spellcasting/medium
          ability-for: spellcasting-ability-for/medium
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-medium
            minimum: 0
  - id: medium-spells-1
    name: "Medium Spells (1st)"
    tags: [action]
    decks:
      - id: medium-known-1
        name: "Known (1st)"
        capacity:
          - tag: spell-level/medium-1
            value: query-spells-known
            query-params:
              spells-known: Medium Spells Known (1st)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/medium
          ability-for: spellcasting-ability-for/medium
          spells-per-day: Medium Spells per Day (1st)
          highest-spell-level: Medium Highest Spell Level
          spell-level: 1
    do:
      - id: cast
        cast: [medium-known-0, medium-known-1]
        spell-levels:
          - level: 0
            tag: spell-level/medium-0
          - level: 1
            tag: spell-level/medium-1
        caster-level: query-medium-caster-level
        query-params:
          class: spellcasting/medium
          ability-for: spellcasting-ability-for/medium
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-medium
            minimum: 0
    recoil:
      - spend: spent
  - id: medium-spells-2
    name: "Medium Spells (2nd)"
    tags: [action]
    decks:
      - id: medium-known-2
        name: "Known (2nd)"
        capacity:
          - tag: spell-level/medium-2
            value: query-spells-known
            query-params:
              spells-known: Medium Spells Known (2nd)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/medium
          ability-for: spellcasting-ability-for/medium
          spells-per-day: Medium Spells per Day (2nd)
          highest-spell-level: Medium Highest Spell Level
          spell-level: 2
    do:
      - id: cast
        cast: [medium-known-0, medium-known-1, medium-known-2]
        spell-levels:
          - level: 0
            tag: spell-level/medium-0
          - level: 1
            tag: spell-level/medium-1
          - level: 2
            tag: spell-level/medium-2
        caster-level: query-medium-caster-level
        query-params:
          class: spellcasting/medium
          ability-for: spellcasting-ability-for/medium
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-medium
            minimum: 0
    recoil:
      - spend: spent
  - id: medium-spells-3
    name: "Medium Spells (3rd)"
    tags: [action]
    decks:
      - id: medium-known-3
        name: "Known (3rd)"
        capacity:
          - tag: spell-level/medium-3
            value: query-spells-known
            query-params:
              spells-known: Medium Spells Known (3rd)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/medium
          ability-for: spellcasting-ability-for/medium
          spells-per-day: Medium Spells per Day (3rd)
          highest-spell-level: Medium Highest Spell Level
          spell-level: 3
    do:
      - id: cast
        cast: [medium-known-0, medium-known-1, medium-known-2, medium-known-3]
        spell-levels:
          - level: 0
            tag: spell-level/medium-0
          - level: 1
            tag: spell-level/medium-1
          - level: 2
            tag: spell-level/medium-2
          - level: 3
            tag: spell-level/medium-3
        caster-level: query-medium-caster-level
        query-params:
          class: spellcasting/medium
          ability-for: spellcasting-ability-for/medium
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-medium
            minimum: 0
    recoil:
      - spend: spent
  - id: medium-spells-4
    name: "Medium Spells (4th)"
    tags: [action]
    decks:
      - id: medium-known-4
        name: "Known (4th)"
        capacity:
          - tag: spell-level/medium-4
            value: query-spells-known
            query-params:
              spells-known: Medium Spells Known (4th)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/medium
          ability-for: spellcasting-ability-for/medium
          spells-per-day: Medium Spells per Day (4th)
          highest-spell-level: Medium Highest Spell Level
          spell-level: 4
    do:
      - id: cast
        cast: [medium-known-0, medium-known-1, medium-known-2, medium-known-3, medium-known-4]
        spell-levels:
          - level: 0
            tag: spell-level/medium-0
          - level: 1
            tag: spell-level/medium-1
          - level: 2
            tag: spell-level/medium-2
          - level: 3
            tag: spell-level/medium-3
          - level: 4
            tag: spell-level/medium-4
        caster-level: query-medium-caster-level
        query-params:
          class: spellcasting/medium
          ability-for: spellcasting-ability-for/medium
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-medium
            minimum: 0
    recoil:
      - spend: spent
---

# Medium

_Class_

![[rangoric-art/pictures/class-default.png|300]]

- **Hit Die** d8
- **[[rangoric-srd/rules/Base Attack Bonus|Attack Bonus]]** 3/4
- **[[rangoric-srd/rules/Saving Throws|Good Saves]]** Will
- **Skill Points** 4 + Int
- **Alignment** Any

A medium channels spirits of legend into his own body, gaining their power at the risk of their influence over his mind. Mediums cast [[rangoric-srd/spells/Magic Overview#Psychic Magic|psychic magic]].

**Role**: Mediums are very versatile, filling whatever role the party needs at the moment by channeling the right spirit.

## Class Skills

The medium’s class skills (and the key ability for each skill) are [[rangoric-srd/skills/Acrobatics|Acrobatics]] (Dex), [[rangoric-srd/skills/Arcana|Arcana]] (Int), [[rangoric-srd/skills/Deception|Deception]] (Cha), [[rangoric-srd/skills/Emulation|Emulation]] (Cha), [[rangoric-srd/skills/Intimidation|Intimidation]] (Cha), [[rangoric-srd/skills/Investigation|Investigation]] (Int), [[rangoric-srd/skills/Medicine|Medicine]] (Int), [[rangoric-srd/skills/Mysticism|Mysticism]] (Int), [[rangoric-srd/skills/Perception|Perception]] (Wis), [[rangoric-srd/skills/Persuasion|Persuasion]] (Cha), [[rangoric-srd/skills/Sense Motive|Sense Motive]] (Wis), and [[rangoric-srd/skills/Theology|Theology]] (Int).

**Table: The Medium** ^table-the-medium

| Level | Special                                                                  | Spells per Day: 1st | Spells per Day: 2nd | Spells per Day: 3rd | Spells per Day: 4th |
| ----- | ------------------------------------------------------------------------ | ------------------- | ------------------- | ------------------- | ------------------- |
| 1st   | Knacks, spirit, spirit bonus +1, spirit power (lesser), spirit surge 1d6 | —                   | —                   | —                   | —                   |
| 2nd   | Shared seance, taboo                                                     | —                   | —                   | —                   | —                   |
| 3rd   | Haunt channeler                                                          | —                   | —                   | —                   | —                   |
| 4th   | Spirit bonus +2                                                          | 1                   | —                   | —                   | —                   |
| 5th   | Location channel                                                         | 1                   | —                   | —                   | —                   |
| 6th   | Spirit power (intermediate)                                              | 1                   | —                   | —                   | —                   |
| 7th   | Connection channel                                                       | 1                   | 1                   | —                   | —                   |
| 8th   | Spirit bonus +3                                                          | 1                   | 1                   | —                   | —                   |
| 9th   | Propitiation                                                             | 2                   | 1                   | —                   | —                   |
| 10th  | Spirit surge 1d8                                                         | 2                   | 1                   | 1                   | —                   |
| 11th  | Spirit power (greater)                                                   | 2                   | 1                   | 1                   | —                   |
| 12th  | Spirit bonus +4                                                          | 2                   | 2                   | 1                   | —                   |
| 13th  | Ask the spirits                                                          | 3                   | 2                   | 1                   | 1                   |
| 14th  | Astral journey                                                           | 3                   | 2                   | 1                   | 1                   |
| 15th  | Trance of three                                                          | 3                   | 2                   | 2                   | 1                   |
| 16th  | Spirit bonus +5                                                          | 3                   | 3                   | 2                   | 1                   |
| 17th  | Spirit power (supreme)                                                   | 4                   | 3                   | 2                   | 1                   |
| 18th  | Spacious soul                                                            | 4                   | 3                   | 2                   | 2                   |
| 19th  | Spirit mastery                                                           | 4                   | 3                   | 3                   | 2                   |
| 20th  | Astral beacon, spirit bonus +6, spirit surge 1d10                        | 4                   | 4                   | 3                   | 2                   |

**Table: Medium Spells Known** ^table-medium-spells-known

| Level | Spells Known: 0 | Spells Known: 1st | Spells Known: 2nd | Spells Known: 3rd | Spells Known: 4th |
| ----- | --------------- | ----------------- | ----------------- | ----------------- | ----------------- |
| 1st   | 2               | —                 | —                 | —                 | —                 |
| 2nd   | 3               | —                 | —                 | —                 | —                 |
| 3rd   | 4               | —                 | —                 | —                 | —                 |
| 4th   | 4               | 2                 | —                 | —                 | —                 |
| 5th   | 5               | 3                 | —                 | —                 | —                 |
| 6th   | 5               | 4                 | —                 | —                 | —                 |
| 7th   | 6               | 4                 | 2                 | —                 | —                 |
| 8th   | 6               | 4                 | 3                 | —                 | —                 |
| 9th   | 6               | 5                 | 4                 | —                 | —                 |
| 10th  | 6               | 5                 | 4                 | 2                 | —                 |
| 11th  | 6               | 5                 | 4                 | 3                 | —                 |
| 12th  | 6               | 6                 | 5                 | 4                 | —                 |
| 13th  | 6               | 6                 | 5                 | 4                 | 2                 |
| 14th  | 6               | 6                 | 5                 | 4                 | 3                 |
| 15th  | 6               | 6                 | 6                 | 5                 | 4                 |
| 16th  | 6               | 6                 | 6                 | 5                 | 4                 |
| 17th  | 6               | 6                 | 6                 | 5                 | 4                 |
| 18th  | 6               | 6                 | 6                 | 6                 | 5                 |
| 19th  | 6               | 6                 | 6                 | 6                 | 5                 |
| 20th  | 6               | 6                 | 6                 | 6                 | 5                 |

## Class Features

All of the following are class features of the medium.

**Weapon and Armor Proficiency**: Mediums are proficient with all simple weapons, light armor, and medium armor, but not with shields. ^medium-proficiency

**Spells**: A medium can cast a small number of [[rangoric-srd/spells/Magic Overview#Psychic Magic|psychic spells]] drawn from the [[rangoric-srd/spells/Medium Spell List|medium spell list]]. To learn or cast a spell, a medium must have a Charisma score equal to at least 10 + the spell’s level. He can cast any spell he knows without preparing it ahead of time. The attack bonus of a medium’s spell is equal to the spell level + the medium’s Charisma modifier. ^medium-spells

A medium can cast only a certain number of spells of each level per day. His base daily spell allotment is given on [[rangoric-srd/classes/Medium (Class)#^table-the-medium|Table: The Medium]]. In addition, he receives bonus spells per day if he has a high Charisma score.

The medium’s selection of spells is limited. At 1st level, a medium knows two 0-level spells of his choice. At each new level, the medium learns one or more new spells, as indicated on [[rangoric-srd/classes/Medium (Class)#^table-medium-spells-known|Table: Medium Spells Known]]. Unlike his spells per day, the number of spells a medium knows is not affected by his Charisma score; the numbers on Table: Medium Spells Known are fixed. At 5th level and every 3 levels thereafter, a medium can learn a single new spell in place of one he already knows. The new spell’s level must be the same as that of the spell being exchanged, and he must choose whether to swap the spell at the same time he gains new spells known for the level.

**Knacks**: Mediums learn a number of knacks, or 0-level spells, as noted on Table: Medium Spells Known. These spells are cast like any other spell, but they don’t consume slots and can be used again. ^medium-knacks

**Spirit (Su)**: A medium serves as a vessel to channel spirits—astral echoes of powerful souls from ages past that live on in myth and legend. Each day, a medium can channel a spirit through a ritual known as a seance. Seances take 1 hour to perform and require the medium’s concentration. At the end of a seance, the medium invites a local spirit to inhabit him and serve as his spirit for that day. Each spirit arises from one of six legends, described under [[rangoric-srd/class-options/medium-spirits/Medium Spirits|Medium Spirits]]. Though the medium can choose the legend to which the spirit he channels belongs, he must channel that spirit from an appropriate location. Each spirit has a favored location it usually inhabits, though spirits may also be present at other locations appropriate to their legends; such locations are listed in each legend’s Favored Locations entry. The medium gains the spirit’s listed seance boon and lesser spirit power for 24 hours. The medium also gains the spirit’s intermediate spirit power at 6th level, its greater spirit power at 11th level, and its supreme spirit power at 17th level. After 24 hours, the medium loses contact with the channeled spirit and can perform another seance. ^medium-spirit

A medium can invite his allies to participate in his seance—[[rangoric-srd/classes/Medium (Class)#^medium-shared-seance|shared seance]] and certain spirit powers affect other participants. A character counts as participating so long as she maintains physical contact with another participating character and willfully opens herself to the spirit; unlike the medium, other participating characters can take other actions during this time. Only creatures with an Intelligence score of at least 3 can participate in a seance. ^medium-seance

In addition to granting power to the medium, a channeled spirit can influence the medium. By channeling a spirit, the medium allows the spirit to gain 1 point of influence over him. If the medium loses that 1 point of influence, he loses contact with the spirit, though he is still unable to perform a new seance until the normal 24-hour period has elapsed since his last seance. When the spirit leaves after the 24-hour duration and before the next seance, the spirit’s influence over the medium resets to 0. Certain abilities allow the medium to gain additional power in exchange for allowing the spirit more influence over him. ^medium-influence

When a spirit gains at least 3 points of influence over the medium, the dual impulses housed within the same body cause the medium to meld with his spirit’s consciousness. The resulting muddled sense of self and struggle for control causes the medium to take a –2 penalty on initiative checks as well as a specific additional penalty listed in each spirit’s entry (its influence penalty). However, the spirit’s mental presence grants the medium a +4 bonus against [[rangoric-srd/rules/Possession (Rules)|possession]] effects and a +2 bonus on defenses against mind-affecting effects that are not related to possession.

If a spirit ever attains 5 or more points of influence over the medium, the medium completely loses control to the spirit. He effectively becomes an NPC under the GM’s control until after he awakens the next day with the spirit gone.

During his seance, the medium can choose to channel a weaker spirit to gain its help without incurring as much of its influence. If he does so, he can forgo any number of spirit powers, starting with his most powerful spirit power. For each spirit power he forgoes, the medium can use his [[rangoric-srd/classes/Medium (Class)#^medium-spirit-surge|spirit surge]] ability twice without incurring influence.

**Spirit Bonus (Su)**: When a medium channels a spirit, he gains a bonus on certain checks and to certain statistics, depending on the spirit. A 1st-level medium’s spirit bonus is +1; it increases by 1 at 4th level and every 4 levels thereafter. ^medium-spirit-bonus

**Spirit Surge (Su)**: After failing a d20 roll that was modified by his spirit bonus, a medium can allow his spirit to gain 1 additional point of influence over him in order to add 1d6 to the check’s result without taking an action. This can cause the check to succeed instead of fail. The medium must be conscious and aware to use this ability, and he can use this ability at most once per round. At 10th level, the medium’s spirit surge die increases to 1d8, and at 20th level it increases to 1d10. ^medium-spirit-surge

**Shared Seance (Su)**: At 2nd level, a medium can share his channeled spirit’s aid with his allies. All allies who participate in the medium’s seance gain the channeled spirit’s seance boon for 24 hours. ^medium-shared-seance

**Taboo (Ex)**: At 2nd level, during his daily seance, a medium can accept a taboo in order to appease his spirit. Each spirit lists example taboos, and the GM may allow additional taboos as well. Accepting a taboo allows the medium to use his spirit surge ability twice without incurring influence. The medium can select only a single taboo. The medium is not magically prevented from breaking his taboo, but if he breaks the taboo for any reason, he takes a –2 penalty on attack rolls, damage rolls, ability checks, skill checks, and defenses for 1 hour and his spirit gains 1 point of influence over him. If the medium continues violating the taboo while taking the penalty, the duration of the penalty extends, but the spirit doesn’t gain additional influence over the medium. If a spirit attains 5 points of influence because of a violated taboo, instead of possessing the medium, the spirit leaves the medium’s body entirely, and the medium loses access to his spirit powers, spirit bonus, and spirit surge abilities until the next time he can perform a seance. Banishing a spirit in this way damages the medium’s connection to that spirit’s legend; the medium cannot channel spirits of that legend for 1 week, and the next time the medium channels a spirit of that legend, it starts with 2 points of influence over him instead of 1. ^medium-taboo

**Haunt Channeler (Su)**: At 3rd level, a medium can use his familiarity with spirits to assist him when dealing with haunts. He can always act on the surprise round against a haunt, and his touch funnels a portion of the haunt into himself, dealing 1d6 points of damage to the haunt per 2 medium levels he possesses as if via positive energy and allowing the medium to ask the haunt a single question. The haunt can answer the question however it chooses. Additionally, the medium can forgo his defense against a haunt’s effects (the haunt hits him automatically) to funnel the haunt entirely into himself. If he does so, the medium suffers the haunt’s full effect, but the haunt doesn’t affect anyone else (even if it normally would). The haunt then gains control of the medium’s body for 24 hours. Once per minute, the medium can attempt to end this possession early: the haunt attacks his Will at +10 + 1/2 the medium’s class level, and the possession ends on a miss. ^medium-haunt-channeler

**Location Channel (Sp)**: At 5th level, a medium can perform a special seance at the site of a person’s death—or a location that was precious to that person in life—to call forth that person’s spirit into the medium’s body so his allies can ask it questions. The effects are similar to the spell _[[rangoric-srd/spells/Call Spirit|call spirit]]_, except that the duration is 1 round per medium level and the spirit possesses the medium’s body instead of appearing in a wispy form. The other participants of the seance must ask the questions. Once the medium attempts to call a spirit, he cannot attempt to call the same spirit again for 24 hours. Once per round, the medium can attempt to end the seance early: the spirit attacks his Will at +10 + 1/2 the medium’s class level, and the seance ends on a miss. ^medium-location-channel

**Connection Channel (Sp)**: At 7th level, a medium can use his location channel ability at any location, so long as he possesses some connection to the deceased. If another participant in the seance is more familiar with the deceased than the medium, the medium can substitute that participant’s familiarity in place of his own to determine the DC of the _call spirit_ effect. ^medium-connection-channel

**Propitiation (Su)**: At 9th level, a medium has learned hidden techniques and rites that allow him to mollify his channeled spirit once per day, reducing its influence over him by 1 point (to a minimum of 1 point of influence). The details of the propitiation ritual vary based on the individual spirit, but the process always takes around 10 minutes to perform and it never requires any additional cost (such as an offering of wealth or a live sacrifice). ^medium-propitiation

**Ask the Spirits (Sp)**: At 13th level, a medium can send his consciousness to the [[rangoric-srd/rules/planes/Astral Plane|Astral Plane]] any number of times per day to ask the spirits for advice, as if using _[[rangoric-srd/spells/Contact Other Plane|contact other plane]]_ to contact the Astral Plane. The medium automatically succeeds at the Intelligence check to avoid the possible decrease to his Intelligence and Charisma. ^medium-ask-the-spirits

**Astral Journey (Sp)**: At 14th level, a medium can enter a deep coma in order to project himself onto the Astral Plane as _[[rangoric-srd/spells/Astral Projection|astral projection]]_, except he can project only himself, he can’t enter other planes, and his projected gear has no magical properties. ^medium-astral-journey

**Trance of Three (Su)**: At 15th level, as a swift action, a medium can allow his spirit to gain 1 point of influence over him in order to allow a portion of a legendary spirit from another legend to enter him for 1 round per level, granting him the intermediate spirit power from another legend. If that power has a limited number of uses per day, the medium must keep track of the remaining uses even after the secondary spirit is gone; if the medium calls the secondary spirit again that day, it can grant the remaining uses of that power. If the medium uses an ability that incurs influence, the medium’s primary spirit gains that amount of influence over him, not the secondary spirit. The medium doesn’t gain the benefits of his spirit bonus from the secondary spirit. The medium can end the trance of three early as a free action. ^medium-trance-of-three

**Spacious Soul (Su)**: At 18th level, a medium’s soul is spacious enough to provide a foothold for his fallen allies, if he so chooses. If one of the allies who participated in the medium’s seance that day dies within line of effect and line of sight of the medium, the medium can spend an immediate action to accept that ally’s spirit within him. Since the ally inhabits the portion of the medium’s soul normally reserved for a spirit, this suppresses the medium’s spirit, spirit bonus, and spirit surge abilities as long as the medium maintains this ability. The ally’s spirit and the medium share the medium’s body and can decide each round on the medium’s turn which of them will take the medium’s actions for that round. If they don’t agree on who should act, they attempt opposed Charisma checks to determine who is dominant for the next hour, and the dominant character decides who acts on each round. The ally’s spirit has all the spells and limited-use abilities (such as uses of channel energy, ki, and panache) that it possessed at the time of death, but it is incapable of regaining any abilities, points, spells, or uses of abilities it expends. When the ally’s spirit acts, it uses the ally’s base attack bonus, caster level, and special abilities (such as weapon proficiency), but uses the medium’s physical ability scores. If the ally returns to life, this ability immediately ends. Otherwise, the medium can maintain this ability indefinitely. The medium can end this effect as a standard action, though if the ally is unwilling to depart, the ally’s spirit attacks the medium’s Will, its attack bonus 1/2 the ally’s Hit Dice + the ally’s Charisma modifier, and on a hit the attempt fails and the ally becomes dominant for 24 hours. ^medium-spacious-soul

**Spirit Mastery (Ex)**: At 19th level, the medium becomes a legend among spirits, particularly lesser spirits. He can use his spirit surge ability an additional two times per day without incurring influence, regardless of whether he accepts a taboo or channels a weaker spirit. When channeling a weaker spirit, he can use his spirit surge ability an additional four times per day for each power he forgoes, instead of an additional two times. ^medium-spirit-mastery

**Astral Beacon (Su)**: At 20th level, a medium is an open connection to the Astral Plane and a shining beacon for spirits. As a free action, he can channel spirits of any of the five legends he did not contact via his seance. This ability lasts for 1 round and grants access to the intermediate, greater, and supreme spirit powers of the chosen spirits. Unlike trance of three, astral beacon allows spirits of the chosen legends (for instance, archmage) to gain influence over the medium until 24 hours from when the medium contacted his primary spirit. Also unlike trance of three, if the medium would incur influence by using one of the new spirits’ abilities, that influence is added to the medium’s total influence from that spirit rather than from his primary spirit. ^medium-astral-beacon

**Archetypes**: A medium can take one or more [[rangoric-srd/class-options/archetypes/Archetypes|archetypes]], which replace some of the class features above with others. The medium’s archetypes, with what each replaces: ^medium-archetypes

![[rangoric-srd/class-options/archetypes/Archetypes Index.base#Medium]]

### Spirits

A medium’s spirits are entities from the Astral Plane, echoes of heroes and villains from the distant past. All spirits arise from one of six legends: [[rangoric-srd/class-options/medium-spirits/Archmage Spirit|archmage]], [[rangoric-srd/class-options/medium-spirits/Champion Spirit|champion]], [[rangoric-srd/class-options/medium-spirits/Guardian Spirit|guardian]], [[rangoric-srd/class-options/medium-spirits/Hierophant Spirit|hierophant]], [[rangoric-srd/class-options/medium-spirits/Marshal Spirit|marshal]], or [[rangoric-srd/class-options/medium-spirits/Trickster Spirit|trickster]]. ^medium-spirits

![[rangoric-srd/class-options/medium-spirits/Archmage Spirit]]

![[rangoric-srd/class-options/medium-spirits/Champion Spirit]]

![[rangoric-srd/class-options/medium-spirits/Guardian Spirit]]

![[rangoric-srd/class-options/medium-spirits/Hierophant Spirit]]

![[rangoric-srd/class-options/medium-spirits/Marshal Spirit]]

![[rangoric-srd/class-options/medium-spirits/Trickster Spirit]]
