---
srd-type: "class"
section: "Classes"
aliases:
  - "Spiritualist"
alignment: "Any"
hit-die: "d8"
bab: medium
fort: good
ref: poor
will: good
skill-points: "4 + Int modifier"
status: draft
pi-review: 2026-11-17
kind: "Class"
image: "[[rangoric-art/pictures/class-default.png]]"
cssclasses: [srd-card, srd-class]
decks:
  - id: spiritualist-spellcasting-level
    name: "Spellcasting"
    capacity:
      - tag: spellcasting/spiritualist
        value: 1
  - id: spiritualist-features
    name: "Class Features"
    cards: [hit-die-d8, bab-medium, fortitude-good, reflex-poor, will-good, skill-points-4, spiritualist-level-point]
  - id: spiritualist-emotional-focus
    name: "Emotional Focus"
    capacity:
      - tag: option-type/emotional-focus
        value: 1
  - id: spiritualist-spell-levels
    name: "Spell Levels"
    cards: [spiritualist-spells-0, spiritualist-spells-1, spiritualist-spells-2, spiritualist-spells-3, spiritualist-spells-4, spiritualist-spells-5, spiritualist-spells-6]
cards:
  - id: spiritualist-spellcasting
    name: "Spiritualist Spellcasting"
    tags: [spellcasting, spellcasting/spiritualist, spellcasting-ability/wisdom, spell-type/psychic, unique, abstract]
    effects:
      - on: Spiritualist Caster Level
        type: levels
        magnitude: 1
      - override: query-spiritualist-caster-level
      - override: query-spiritualist-caster-level-for
      - override: query-spiritualist-casts-spell-level
      - override: query-spiritualist-on-spell-list
  - id: query-spiritualist-caster-level
    name: "Spiritualist Caster Level"
    tags: [query]
    overrides: query-caster-level
    steps:
      - add-value: [Spiritualist Caster Level, Caster Level]
        best-of: [alchemical, competence, enhancement, inherent, insight, luck, morale, profane, sacred, trait]
        sum-of: [levels, ancestry, circumstance, untyped, penalty]
      - add-query: query-negative-level-penalty
      - at-least: 0
  - id: query-spiritualist-caster-level-for
    name: "Spiritualist Caster Level For"
    tags: [query]
    overrides: query-caster-level-for
    params: [casting]
    steps:
      - count-cards-by-tags: [spellcasting/spiritualist, $casting]
      - at-most: 1
      - multiply-query: query-spiritualist-caster-level
  - id: query-spiritualist-casts-spell-level
    name: "Spiritualist Casts Spell Level"
    tags: [query]
    overrides: query-casts-spell-level
    params: [casting, spell-level]
    steps:
      - count-cards-by-tags: [spellcasting/spiritualist, $casting]
      - at-most: 1
      - multiply-query: query-spell-level-reached
        query-params:
          highest-spell-level: Spiritualist Highest Spell Level
          lowest-spell-level: 0
          spell-level: $spell-level
      - multiply-query: query-spell-level-score-met
        query-params:
          class: spellcasting/spiritualist
          ability-for: spellcasting-ability-for/spiritualist
          spell-level: $spell-level
  - id: query-spiritualist-on-spell-list
    name: "Spiritualist On Spell List"
    tags: [query]
    overrides: query-on-spell-list
    params: [casting]
    steps:
      - count-subject-tags: spell-level/spiritualist-0
      - count-subject-tags: spell-level/spiritualist-1
      - count-subject-tags: spell-level/spiritualist-2
      - count-subject-tags: spell-level/spiritualist-3
      - count-subject-tags: spell-level/spiritualist-4
      - count-subject-tags: spell-level/spiritualist-5
      - count-subject-tags: spell-level/spiritualist-6
      - at-most: 1
      - multiply-query: query-casts-as
        query-params:
          class: spellcasting/spiritualist
          casting: $casting
  - id: spiritualist-spellcasting-1
    base: spiritualist-spellcasting
    name: "Spiritualist Spellcasting 1"
    decks: [spiritualist-spell-levels]
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/spiritualist
        minimum: 1
    effects:
      - on: Spiritualist Highest Spell Level
        type: base
        magnitude: 1
      - on: Spiritualist Spells per Day (1st)
        type: base
        magnitude: 1
      - on: Spiritualist Spells Known (0)
        type: base
        magnitude: 4
      - on: Spiritualist Spells Known (1st)
        type: base
        magnitude: 2
  - id: spiritualist-spellcasting-2
    base: spiritualist-spellcasting
    name: "Spiritualist Spellcasting 2"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/spiritualist
        minimum: 1
    effects:
      - on: Spiritualist Spells per Day (1st)
        type: base
        magnitude: 2
      - on: Spiritualist Spells Known (0)
        type: base
        magnitude: 5
      - on: Spiritualist Spells Known (1st)
        type: base
        magnitude: 3
  - id: spiritualist-spellcasting-3
    base: spiritualist-spellcasting
    name: "Spiritualist Spellcasting 3"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/spiritualist
        minimum: 2
    effects:
      - on: Spiritualist Spells per Day (1st)
        type: base
        magnitude: 3
      - on: Spiritualist Spells Known (0)
        type: base
        magnitude: 6
      - on: Spiritualist Spells Known (1st)
        type: base
        magnitude: 4
  - id: spiritualist-spellcasting-4
    base: spiritualist-spellcasting
    name: "Spiritualist Spellcasting 4"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/spiritualist
        minimum: 3
    effects:
      - on: Spiritualist Highest Spell Level
        type: base
        magnitude: 2
      - on: Spiritualist Spells per Day (2nd)
        type: base
        magnitude: 1
      - on: Spiritualist Spells Known (2nd)
        type: base
        magnitude: 2
  - id: spiritualist-spellcasting-5
    base: spiritualist-spellcasting
    name: "Spiritualist Spellcasting 5"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/spiritualist
        minimum: 4
    effects:
      - on: Spiritualist Spells per Day (1st)
        type: base
        magnitude: 4
      - on: Spiritualist Spells per Day (2nd)
        type: base
        magnitude: 2
      - on: Spiritualist Spells Known (2nd)
        type: base
        magnitude: 3
  - id: spiritualist-spellcasting-6
    base: spiritualist-spellcasting
    name: "Spiritualist Spellcasting 6"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/spiritualist
        minimum: 5
    effects:
      - on: Spiritualist Spells per Day (2nd)
        type: base
        magnitude: 3
      - on: Spiritualist Spells Known (2nd)
        type: base
        magnitude: 4
  - id: spiritualist-spellcasting-7
    base: spiritualist-spellcasting
    name: "Spiritualist Spellcasting 7"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/spiritualist
        minimum: 6
    effects:
      - on: Spiritualist Highest Spell Level
        type: base
        magnitude: 3
      - on: Spiritualist Spells per Day (3rd)
        type: base
        magnitude: 1
      - on: Spiritualist Spells Known (1st)
        type: base
        magnitude: 5
      - on: Spiritualist Spells Known (3rd)
        type: base
        magnitude: 2
  - id: spiritualist-spellcasting-8
    base: spiritualist-spellcasting
    name: "Spiritualist Spellcasting 8"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/spiritualist
        minimum: 7
    effects:
      - on: Spiritualist Spells per Day (2nd)
        type: base
        magnitude: 4
      - on: Spiritualist Spells per Day (3rd)
        type: base
        magnitude: 2
      - on: Spiritualist Spells Known (3rd)
        type: base
        magnitude: 3
  - id: spiritualist-spellcasting-9
    base: spiritualist-spellcasting
    name: "Spiritualist Spellcasting 9"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/spiritualist
        minimum: 8
    effects:
      - on: Spiritualist Spells per Day (1st)
        type: base
        magnitude: 5
      - on: Spiritualist Spells per Day (3rd)
        type: base
        magnitude: 3
      - on: Spiritualist Spells Known (3rd)
        type: base
        magnitude: 4
  - id: spiritualist-spellcasting-10
    base: spiritualist-spellcasting
    name: "Spiritualist Spellcasting 10"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/spiritualist
        minimum: 9
    effects:
      - on: Spiritualist Highest Spell Level
        type: base
        magnitude: 4
      - on: Spiritualist Spells per Day (4th)
        type: base
        magnitude: 1
      - on: Spiritualist Spells Known (2nd)
        type: base
        magnitude: 5
      - on: Spiritualist Spells Known (4th)
        type: base
        magnitude: 2
  - id: spiritualist-spellcasting-11
    base: spiritualist-spellcasting
    name: "Spiritualist Spellcasting 11"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/spiritualist
        minimum: 10
    effects:
      - on: Spiritualist Spells per Day (3rd)
        type: base
        magnitude: 4
      - on: Spiritualist Spells per Day (4th)
        type: base
        magnitude: 2
      - on: Spiritualist Spells Known (1st)
        type: base
        magnitude: 6
      - on: Spiritualist Spells Known (4th)
        type: base
        magnitude: 3
  - id: spiritualist-spellcasting-12
    base: spiritualist-spellcasting
    name: "Spiritualist Spellcasting 12"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/spiritualist
        minimum: 11
    effects:
      - on: Spiritualist Spells per Day (2nd)
        type: base
        magnitude: 5
      - on: Spiritualist Spells per Day (4th)
        type: base
        magnitude: 3
      - on: Spiritualist Spells Known (4th)
        type: base
        magnitude: 4
  - id: spiritualist-spellcasting-13
    base: spiritualist-spellcasting
    name: "Spiritualist Spellcasting 13"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/spiritualist
        minimum: 12
    effects:
      - on: Spiritualist Highest Spell Level
        type: base
        magnitude: 5
      - on: Spiritualist Spells per Day (5th)
        type: base
        magnitude: 1
      - on: Spiritualist Spells Known (3rd)
        type: base
        magnitude: 5
      - on: Spiritualist Spells Known (5th)
        type: base
        magnitude: 2
  - id: spiritualist-spellcasting-14
    base: spiritualist-spellcasting
    name: "Spiritualist Spellcasting 14"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/spiritualist
        minimum: 13
    effects:
      - on: Spiritualist Spells per Day (4th)
        type: base
        magnitude: 4
      - on: Spiritualist Spells per Day (5th)
        type: base
        magnitude: 2
      - on: Spiritualist Spells Known (2nd)
        type: base
        magnitude: 6
      - on: Spiritualist Spells Known (5th)
        type: base
        magnitude: 3
  - id: spiritualist-spellcasting-15
    base: spiritualist-spellcasting
    name: "Spiritualist Spellcasting 15"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/spiritualist
        minimum: 14
    effects:
      - on: Spiritualist Spells per Day (3rd)
        type: base
        magnitude: 5
      - on: Spiritualist Spells per Day (5th)
        type: base
        magnitude: 3
      - on: Spiritualist Spells Known (5th)
        type: base
        magnitude: 4
  - id: spiritualist-spellcasting-16
    base: spiritualist-spellcasting
    name: "Spiritualist Spellcasting 16"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/spiritualist
        minimum: 15
    effects:
      - on: Spiritualist Highest Spell Level
        type: base
        magnitude: 6
      - on: Spiritualist Spells per Day (6th)
        type: base
        magnitude: 1
      - on: Spiritualist Spells Known (4th)
        type: base
        magnitude: 5
      - on: Spiritualist Spells Known (6th)
        type: base
        magnitude: 2
  - id: spiritualist-spellcasting-17
    base: spiritualist-spellcasting
    name: "Spiritualist Spellcasting 17"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/spiritualist
        minimum: 16
    effects:
      - on: Spiritualist Spells per Day (5th)
        type: base
        magnitude: 4
      - on: Spiritualist Spells per Day (6th)
        type: base
        magnitude: 2
      - on: Spiritualist Spells Known (3rd)
        type: base
        magnitude: 6
      - on: Spiritualist Spells Known (6th)
        type: base
        magnitude: 3
  - id: spiritualist-spellcasting-18
    base: spiritualist-spellcasting
    name: "Spiritualist Spellcasting 18"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/spiritualist
        minimum: 17
    effects:
      - on: Spiritualist Spells per Day (4th)
        type: base
        magnitude: 5
      - on: Spiritualist Spells per Day (6th)
        type: base
        magnitude: 3
      - on: Spiritualist Spells Known (6th)
        type: base
        magnitude: 4
  - id: spiritualist-spellcasting-19
    base: spiritualist-spellcasting
    name: "Spiritualist Spellcasting 19"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/spiritualist
        minimum: 18
    effects:
      - on: Spiritualist Spells per Day (5th)
        type: base
        magnitude: 5
      - on: Spiritualist Spells per Day (6th)
        type: base
        magnitude: 4
      - on: Spiritualist Spells Known (5th)
        type: base
        magnitude: 5
  - id: spiritualist-spellcasting-20
    base: spiritualist-spellcasting
    name: "Spiritualist Spellcasting 20"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/spiritualist
        minimum: 19
    effects:
      - on: Spiritualist Spells per Day (6th)
        type: base
        magnitude: 5
      - on: Spiritualist Spells Known (4th)
        type: base
        magnitude: 6
      - on: Spiritualist Spells Known (6th)
        type: base
        magnitude: 5
  - id: spiritualist-level-0
    name: "Spiritualist"
    tags: [class-level, class-level/spiritualist, level-slot, abstract, unique]
    decks: [spiritualist-features, spiritualist-spellcasting-level]
  - id: spiritualist-level-1
    base: spiritualist-level-0
    name: "Spiritualist 1"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/spiritualist
        maximum: 0
        as-of: levels
    decks:
      - id: spiritualist-features
        cards: [fortitude-good-bonus, will-good-bonus, spiritualist-etheric-tether, spiritualist-knacks, spiritualist-phantom, spiritualist-shared-consciousness]
      - id: spiritualist-class-skills
        name: "Class Skills"
        cards: [class-skill-acrobatics, class-skill-deception, class-skill-emulation, class-skill-engineering, class-skill-fieldcraft, class-skill-intimidation, class-skill-knowledge-all, class-skill-medicine, class-skill-mysticism, class-skill-sense-motive]
      - id: proficiencies
        name: "Proficiencies"
        cards: [simple-weapon-proficiency, weapon-proficiency-kukri, weapon-proficiency-sap, weapon-proficiency-scythe, armor-proficiency-light]
      - spiritualist-emotional-focus
  - id: spiritualist-level-2
    base: spiritualist-level-0
    name: "Spiritualist 2"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/spiritualist
        minimum: 1
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/spiritualist
        maximum: 1
        as-of: levels
    decks:
      - id: spiritualist-features
        cards: [spiritualist-bonded-senses]
  - id: spiritualist-level-3
    base: spiritualist-level-0
    name: "Spiritualist 3"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/spiritualist
        minimum: 2
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/spiritualist
        maximum: 2
        as-of: levels
    decks:
      - id: spiritualist-features
        cards: [spiritualist-bonded-manifestation]
  - id: spiritualist-level-4
    base: spiritualist-level-0
    name: "Spiritualist 4"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/spiritualist
        minimum: 3
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/spiritualist
        maximum: 3
        as-of: levels
    decks:
      - id: spiritualist-features
        cards: [spiritualist-spiritual-interference]
  - id: spiritualist-level-5
    base: spiritualist-level-0
    name: "Spiritualist 5"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/spiritualist
        minimum: 4
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/spiritualist
        maximum: 4
        as-of: levels
    decks:
      - id: spiritualist-features
        cards: [spiritualist-detect-undead]
  - id: spiritualist-level-6
    base: spiritualist-level-0
    name: "Spiritualist 6"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/spiritualist
        minimum: 5
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/spiritualist
        maximum: 5
        as-of: levels
    decks:
      - id: spiritualist-features
        cards: [spiritualist-phantom-recall]
  - id: spiritualist-level-7
    base: spiritualist-level-0
    name: "Spiritualist 7"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/spiritualist
        minimum: 6
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/spiritualist
        maximum: 6
        as-of: levels
    decks:
      - id: spiritualist-features
        cards: [spiritualist-calm-spirit]
  - id: spiritualist-level-8
    base: spiritualist-level-0
    name: "Spiritualist 8"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/spiritualist
        minimum: 7
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/spiritualist
        maximum: 7
        as-of: levels
  - id: spiritualist-level-9
    base: spiritualist-level-0
    name: "Spiritualist 9"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/spiritualist
        minimum: 8
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/spiritualist
        maximum: 8
        as-of: levels
    decks:
      - id: spiritualist-features
        cards: [spiritualist-see-invisibility]
  - id: spiritualist-level-10
    base: spiritualist-level-0
    name: "Spiritualist 10"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/spiritualist
        minimum: 9
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/spiritualist
        maximum: 9
        as-of: levels
    decks:
      - id: spiritualist-features
        cards: [spiritualist-fused-consciousness]
  - id: spiritualist-level-11
    base: spiritualist-level-0
    name: "Spiritualist 11"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/spiritualist
        minimum: 10
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/spiritualist
        maximum: 10
        as-of: levels
  - id: spiritualist-level-12
    base: spiritualist-level-0
    name: "Spiritualist 12"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/spiritualist
        minimum: 11
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/spiritualist
        maximum: 11
        as-of: levels
    decks:
      - id: spiritualist-features
        cards: [spiritualist-greater-spiritual-interference]
  - id: spiritualist-level-13
    base: spiritualist-level-0
    name: "Spiritualist 13"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/spiritualist
        minimum: 12
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/spiritualist
        maximum: 12
        as-of: levels
  - id: spiritualist-level-14
    base: spiritualist-level-0
    name: "Spiritualist 14"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/spiritualist
        minimum: 13
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/spiritualist
        maximum: 13
        as-of: levels
    decks:
      - id: spiritualist-features
        cards: [spiritualist-spiritual-bond]
  - id: spiritualist-level-15
    base: spiritualist-level-0
    name: "Spiritualist 15"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/spiritualist
        minimum: 14
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/spiritualist
        maximum: 14
        as-of: levels
  - id: spiritualist-level-16
    base: spiritualist-level-0
    name: "Spiritualist 16"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/spiritualist
        minimum: 15
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/spiritualist
        maximum: 15
        as-of: levels
    decks:
      - id: spiritualist-features
        cards: [spiritualist-call-spirit]
  - id: spiritualist-level-17
    base: spiritualist-level-0
    name: "Spiritualist 17"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/spiritualist
        minimum: 16
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/spiritualist
        maximum: 16
        as-of: levels
    decks:
      - id: spiritualist-features
        cards: [spiritualist-dual-bond]
  - id: spiritualist-level-18
    base: spiritualist-level-0
    name: "Spiritualist 18"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/spiritualist
        minimum: 17
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/spiritualist
        maximum: 17
        as-of: levels
  - id: spiritualist-level-19
    base: spiritualist-level-0
    name: "Spiritualist 19"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/spiritualist
        minimum: 18
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/spiritualist
        maximum: 18
        as-of: levels
  - id: spiritualist-level-20
    base: spiritualist-level-0
    name: "Spiritualist 20"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/spiritualist
        minimum: 19
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/spiritualist
        maximum: 19
        as-of: levels
    decks:
      - id: spiritualist-features
        cards: [spiritualist-empowered-consciousness]
  - id: spiritualist-level-point
    name: "Spiritualist Level +1"
    on: Spiritualist Level
    type: levels
    magnitude: 1
  - id: query-spiritualist-level
    name: "Spiritualist Level"
    tags: [query]
    steps:
      - add-value: Spiritualist Level
        sum-of: [levels]
  - id: spiritualist-etheric-tether
    name: "Etheric Tether"
  - id: spiritualist-knacks
    name: "Knacks"
  - id: spiritualist-phantom
    name: "Phantom"
  - id: spiritualist-shared-consciousness
    name: "Shared Consciousness"
  - id: spiritualist-bonded-senses
    name: "Bonded Senses"
    scalars:
      - id: rounds-spent
        max: query-spiritualist-level
  - id: spiritualist-bonded-manifestation
    name: "Bonded Manifestation"
    on: Bonded Manifestation Rounds per Level
    type: base
    magnitude: 1
    scalars:
      - id: rounds-spent
        max: query-spiritualist-bonded-manifestation-rounds
  - id: spiritualist-spiritual-interference
    name: "Spiritual Interference"
  - id: spiritualist-detect-undead
    name: "Detect Undead"
  - id: spiritualist-phantom-recall
    name: "Phantom Recall"
    scalars:
      - id: uses-spent
        max: query-spiritualist-phantom-recall-uses
  - id: spiritualist-calm-spirit
    name: "Calm Spirit"
    scalars:
      - id: uses-spent
        max: query-spiritualist-calm-spirit-uses
  - id: spiritualist-see-invisibility
    name: "See Invisibility"
  - id: spiritualist-fused-consciousness
    name: "Fused Consciousness"
  - id: spiritualist-greater-spiritual-interference
    name: "Greater Spiritual Interference"
  - id: spiritualist-spiritual-bond
    name: "Spiritual Bond"
  - id: spiritualist-call-spirit
    name: "Call Spirit"
  - id: spiritualist-dual-bond
    name: "Dual Bond"
    on: Bonded Manifestation Rounds per Level
    type: base
    magnitude: 2
  - id: spiritualist-empowered-consciousness
    name: "Empowered Consciousness"
  - id: query-spiritualist-bonded-manifestation-rounds
    name: "Bonded Manifestation Rounds per Day"
    tags: [query]
    steps:
      - add-query: query-spiritualist-level
      - multiply-value: Bonded Manifestation Rounds per Level
        best-of: [base]
      - add: 3
  - id: query-spiritualist-phantom-recall-uses
    name: "Phantom Recall Uses"
    tags: [query]
    steps:
      - add-query: query-spiritualist-level
      - subtract: 2
      - divide: 4
  - id: query-spiritualist-calm-spirit-uses
    name: "Calm Spirit Uses"
    tags: [query]
    steps:
      - add-query: query-spiritualist-level
      - subtract: 3
      - divide: 4
      - at-most: 4
  - id: spiritualist-spells-0
    name: "Spiritualist Spells (0)"
    tags: [action]
    decks:
      - id: spiritualist-known-0
        name: "Known (0)"
        capacity:
          - tag: spell-level/spiritualist-0
            value: query-spells-known
            query-params:
              spells-known: Spiritualist Spells Known (0)
    do:
      - id: cast
        cast: spiritualist-known-0
        spell-levels:
          - level: 0
            tag: spell-level/spiritualist-0
        caster-level: query-spiritualist-caster-level
        query-params:
          class: spellcasting/spiritualist
          ability-for: spellcasting-ability-for/spiritualist
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
  - id: spiritualist-spells-1
    name: "Spiritualist Spells (1st)"
    tags: [action]
    decks:
      - id: spiritualist-known-1
        name: "Known (1st)"
        capacity:
          - tag: spell-level/spiritualist-1
            value: query-spells-known
            query-params:
              spells-known: Spiritualist Spells Known (1st)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/spiritualist
          ability-for: spellcasting-ability-for/spiritualist
          spells-per-day: Spiritualist Spells per Day (1st)
          highest-spell-level: Spiritualist Highest Spell Level
          spell-level: 1
    do:
      - id: cast
        cast: [spiritualist-known-0, spiritualist-known-1]
        spell-levels:
          - level: 0
            tag: spell-level/spiritualist-0
          - level: 1
            tag: spell-level/spiritualist-1
        caster-level: query-spiritualist-caster-level
        query-params:
          class: spellcasting/spiritualist
          ability-for: spellcasting-ability-for/spiritualist
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: spent
  - id: spiritualist-spells-2
    name: "Spiritualist Spells (2nd)"
    tags: [action]
    decks:
      - id: spiritualist-known-2
        name: "Known (2nd)"
        capacity:
          - tag: spell-level/spiritualist-2
            value: query-spells-known
            query-params:
              spells-known: Spiritualist Spells Known (2nd)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/spiritualist
          ability-for: spellcasting-ability-for/spiritualist
          spells-per-day: Spiritualist Spells per Day (2nd)
          highest-spell-level: Spiritualist Highest Spell Level
          spell-level: 2
    do:
      - id: cast
        cast: [spiritualist-known-0, spiritualist-known-1, spiritualist-known-2]
        spell-levels:
          - level: 0
            tag: spell-level/spiritualist-0
          - level: 1
            tag: spell-level/spiritualist-1
          - level: 2
            tag: spell-level/spiritualist-2
        caster-level: query-spiritualist-caster-level
        query-params:
          class: spellcasting/spiritualist
          ability-for: spellcasting-ability-for/spiritualist
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: spent
  - id: spiritualist-spells-3
    name: "Spiritualist Spells (3rd)"
    tags: [action]
    decks:
      - id: spiritualist-known-3
        name: "Known (3rd)"
        capacity:
          - tag: spell-level/spiritualist-3
            value: query-spells-known
            query-params:
              spells-known: Spiritualist Spells Known (3rd)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/spiritualist
          ability-for: spellcasting-ability-for/spiritualist
          spells-per-day: Spiritualist Spells per Day (3rd)
          highest-spell-level: Spiritualist Highest Spell Level
          spell-level: 3
    do:
      - id: cast
        cast: [spiritualist-known-0, spiritualist-known-1, spiritualist-known-2, spiritualist-known-3]
        spell-levels:
          - level: 0
            tag: spell-level/spiritualist-0
          - level: 1
            tag: spell-level/spiritualist-1
          - level: 2
            tag: spell-level/spiritualist-2
          - level: 3
            tag: spell-level/spiritualist-3
        caster-level: query-spiritualist-caster-level
        query-params:
          class: spellcasting/spiritualist
          ability-for: spellcasting-ability-for/spiritualist
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: spent
  - id: spiritualist-spells-4
    name: "Spiritualist Spells (4th)"
    tags: [action]
    decks:
      - id: spiritualist-known-4
        name: "Known (4th)"
        capacity:
          - tag: spell-level/spiritualist-4
            value: query-spells-known
            query-params:
              spells-known: Spiritualist Spells Known (4th)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/spiritualist
          ability-for: spellcasting-ability-for/spiritualist
          spells-per-day: Spiritualist Spells per Day (4th)
          highest-spell-level: Spiritualist Highest Spell Level
          spell-level: 4
    do:
      - id: cast
        cast: [spiritualist-known-0, spiritualist-known-1, spiritualist-known-2, spiritualist-known-3, spiritualist-known-4]
        spell-levels:
          - level: 0
            tag: spell-level/spiritualist-0
          - level: 1
            tag: spell-level/spiritualist-1
          - level: 2
            tag: spell-level/spiritualist-2
          - level: 3
            tag: spell-level/spiritualist-3
          - level: 4
            tag: spell-level/spiritualist-4
        caster-level: query-spiritualist-caster-level
        query-params:
          class: spellcasting/spiritualist
          ability-for: spellcasting-ability-for/spiritualist
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: spent
  - id: spiritualist-spells-5
    name: "Spiritualist Spells (5th)"
    tags: [action]
    decks:
      - id: spiritualist-known-5
        name: "Known (5th)"
        capacity:
          - tag: spell-level/spiritualist-5
            value: query-spells-known
            query-params:
              spells-known: Spiritualist Spells Known (5th)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/spiritualist
          ability-for: spellcasting-ability-for/spiritualist
          spells-per-day: Spiritualist Spells per Day (5th)
          highest-spell-level: Spiritualist Highest Spell Level
          spell-level: 5
    do:
      - id: cast
        cast: [spiritualist-known-0, spiritualist-known-1, spiritualist-known-2, spiritualist-known-3, spiritualist-known-4, spiritualist-known-5]
        spell-levels:
          - level: 0
            tag: spell-level/spiritualist-0
          - level: 1
            tag: spell-level/spiritualist-1
          - level: 2
            tag: spell-level/spiritualist-2
          - level: 3
            tag: spell-level/spiritualist-3
          - level: 4
            tag: spell-level/spiritualist-4
          - level: 5
            tag: spell-level/spiritualist-5
        caster-level: query-spiritualist-caster-level
        query-params:
          class: spellcasting/spiritualist
          ability-for: spellcasting-ability-for/spiritualist
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: spent
  - id: spiritualist-spells-6
    name: "Spiritualist Spells (6th)"
    tags: [action]
    decks:
      - id: spiritualist-known-6
        name: "Known (6th)"
        capacity:
          - tag: spell-level/spiritualist-6
            value: query-spells-known
            query-params:
              spells-known: Spiritualist Spells Known (6th)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/spiritualist
          ability-for: spellcasting-ability-for/spiritualist
          spells-per-day: Spiritualist Spells per Day (6th)
          highest-spell-level: Spiritualist Highest Spell Level
          spell-level: 6
    do:
      - id: cast
        cast: [spiritualist-known-0, spiritualist-known-1, spiritualist-known-2, spiritualist-known-3, spiritualist-known-4, spiritualist-known-5, spiritualist-known-6]
        spell-levels:
          - level: 0
            tag: spell-level/spiritualist-0
          - level: 1
            tag: spell-level/spiritualist-1
          - level: 2
            tag: spell-level/spiritualist-2
          - level: 3
            tag: spell-level/spiritualist-3
          - level: 4
            tag: spell-level/spiritualist-4
          - level: 5
            tag: spell-level/spiritualist-5
          - level: 6
            tag: spell-level/spiritualist-6
        caster-level: query-spiritualist-caster-level
        query-params:
          class: spellcasting/spiritualist
          ability-for: spellcasting-ability-for/spiritualist
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: spent
---

# Spiritualist

_Class_

![[rangoric-art/pictures/class-default.png|300]]

- **Hit Die** d8
- **[[rangoric-srd/rules/Base Attack Bonus|Attack Bonus]]** 3/4
- **[[rangoric-srd/rules/Saving Throws|Good Saves]]** Fortitude, Will
- **Skill Points** 4 + Int
- **Alignment** Any

Becoming a spiritualist is not a calling—it’s a phenomenon. When a creature dies, its spirit flees its body and begins the next stage of its existence. Debilitating emotional attachments during life and other psychic corruptions cause some spirits to drift into the Ethereal Plane and descend toward the Negative Energy Plane. Some of these spirits are able to escape the pull of undeath and make their way back to the Material Plane, seeking refuge in a psychically attuned mind. Such a fusing of consciousnesses creates a spiritualist—the master of a single powerful phantom whom the spiritualist can manifest to do her bidding. Spiritualists cast [[rangoric-srd/spells/Magic Overview#Psychic Magic|psychic magic]].

**Role**: The spiritualist seeks the occult and esoteric truth about life, death, and the passage beyond, using her phantom as a guide and tool. The connection with her phantom allows her to harness the powers of life and death, thought and nightmare, shadow and revelation.

## Class Skills

The spiritualist’s class skills (and the key ability for each skill) are [[rangoric-srd/skills/Acrobatics|Acrobatics]] (Dex), [[rangoric-srd/skills/Deception|Deception]] (Cha), [[rangoric-srd/skills/Emulation|Emulation]] (Cha), [[rangoric-srd/skills/Engineering|Engineering]] (Int), [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] (Wis), [[rangoric-srd/skills/Intimidation|Intimidation]] (Cha), all [[rangoric-srd/skills/Knowledge|Knowledge skills]] (Int), [[rangoric-srd/skills/Medicine|Medicine]] (Wis), [[rangoric-srd/skills/Mysticism|Mysticism]] (Int), and [[rangoric-srd/skills/Sense Motive|Sense Motive]] (Wis).

**Table: The Spiritualist** ^table-the-spiritualist

| Level | Special                                               | Spells per Day: 1st | Spells per Day: 2nd | Spells per Day: 3rd | Spells per Day: 4th | Spells per Day: 5th | Spells per Day: 6th |
| ----- | ----------------------------------------------------- | ------------------- | ------------------- | ------------------- | ------------------- | ------------------- | ------------------- |
| 1st   | Etheric tether, knacks, phantom, shared consciousness | 1                   | —                   | —                   | —                   | —                   | —                   |
| 2nd   | Bonded senses                                         | 2                   | —                   | —                   | —                   | —                   | —                   |
| 3rd   | Bonded manifestation                                  | 3                   | —                   | —                   | —                   | —                   | —                   |
| 4th   | Spiritual interference                                | 3                   | 1                   | —                   | —                   | —                   | —                   |
| 5th   | Detect undead                                         | 4                   | 2                   | —                   | —                   | —                   | —                   |
| 6th   | Phantom recall 1/day                                  | 4                   | 3                   | —                   | —                   | —                   | —                   |
| 7th   | Calm spirit 1/day                                     | 4                   | 3                   | 1                   | —                   | —                   | —                   |
| 8th   | Bonded manifestation increase                         | 4                   | 4                   | 2                   | —                   | —                   | —                   |
| 9th   | See invisibility                                      | 5                   | 4                   | 3                   | —                   | —                   | —                   |
| 10th  | Fused consciousness, phantom recall 2/day             | 5                   | 4                   | 3                   | 1                   | —                   | —                   |
| 11th  | Calm spirit 2/day                                     | 5                   | 4                   | 4                   | 2                   | —                   | —                   |
| 12th  | Greater spiritual interference                        | 5                   | 5                   | 4                   | 3                   | —                   | —                   |
| 13th  | Bonded manifestation increase                         | 5                   | 5                   | 4                   | 3                   | 1                   | —                   |
| 14th  | Phantom recall 3/day, spiritual bond                  | 5                   | 5                   | 4                   | 4                   | 2                   | —                   |
| 15th  | Calm spirit 3/day                                     | 5                   | 5                   | 5                   | 4                   | 3                   | —                   |
| 16th  | Call spirit                                           | 5                   | 5                   | 5                   | 4                   | 3                   | 1                   |
| 17th  | Dual bond                                             | 5                   | 5                   | 5                   | 4                   | 4                   | 2                   |
| 18th  | Bonded manifestation increase, phantom recall 4/day   | 5                   | 5                   | 5                   | 5                   | 4                   | 3                   |
| 19th  | Calm spirit 4/day                                     | 5                   | 5                   | 5                   | 5                   | 5                   | 4                   |
| 20th  | Empowered consciousness                               | 5                   | 5                   | 5                   | 5                   | 5                   | 5                   |

**Table: Spiritualist Spells Known** ^table-spiritualist-spells-known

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

All of the following are class features of the spiritualist.

**Weapon and Armor Proficiency**: A spiritualist is proficient with all simple weapons, [[rangoric-srd/equipment/weapons/Kukri|kukris]], [[rangoric-srd/equipment/weapons/Sap|saps]], and [[rangoric-srd/equipment/weapons/Scythe|scythes]], as well as with light armor. ^spiritualist-proficiency

**Spells**: A spiritualist casts [[rangoric-srd/spells/Magic Overview#Psychic Magic|psychic spells]] drawn from the [[rangoric-srd/spells/Spiritualist Spell List|spiritualist spell list]]. She can cast any spell she knows without preparing it ahead of time, assuming she has not yet used up her allotment of spells per day for the spell’s level. To learn or cast a spell, a spiritualist must have a Wisdom score equal to at least 10 + the spell level. The attack bonus of a spiritualist’s spell equals the spell level + the spiritualist’s Wisdom modifier. ^spiritualist-spells

A spiritualist can cast only a certain number of spells of each spell level per day. Her base daily spell allotment is given on [[rangoric-srd/classes/Spiritualist (Class)#^table-the-spiritualist|Table: The Spiritualist]]. In addition, she receives bonus spells per day if she has a high Wisdom score.

A spiritualist’s selection of spells is limited. A spiritualist begins play knowing four 0-level spells and two 1st-level spells of the spiritualist’s choice. At each new spiritualist level, she learns one or more new spells as indicated on [[rangoric-srd/classes/Spiritualist (Class)#^table-spiritualist-spells-known|Table: Spiritualist Spells Known]]. Unlike her number of spells per day, the number of spells a spiritualist knows isn’t affected by her Wisdom score; the numbers on Table: Spiritualist Spells Known are fixed.

Upon reaching 5th level, and at every third spiritualist level thereafter (8th, 11th, and so on), a spiritualist can learn a single new spell in place of one she already knows. In effect, the spiritualist loses the old spell in exchange for the new one. The new spell’s level must be the same as that of the spell being exchanged, and it must be at least 1 level lower than the highest-level spiritualist spell she can cast. A spiritualist can swap out only a single spell at any given level and must choose whether or not to swap the spell at the same time that she gains new spells known for the level.

**Knacks**: A spiritualist learns a number of knacks, or 0-level psychic spells, as noted on Table: Spiritualist Spells Known under Spells Known. These spells are cast like any other spell, but they can be cast any number of times per day. Knacks prepared using another spell slot, because of metamagic feats applied to them, for example, consume spell slots as normal. ^spiritualist-knacks

**Phantom**: A spiritualist begins play with the aid of a powerful and versatile spirit entity called a phantom. The phantom forms a link with the spiritualist, who forever after can either harbor the creature within her consciousness or manifest it as an ectoplasmic or incorporeal entity. A phantom has the same alignment as the spiritualist, and it can speak all the languages its master can. A spiritualist can harbor her phantom in her consciousness (see [[rangoric-srd/classes/Spiritualist (Class)#^spiritualist-shared-consciousness|shared consciousness]]), manifest it partially (see [[rangoric-srd/classes/Spiritualist (Class)#^spiritualist-bonded-manifestation|bonded manifestation]]), or fully manifest it. A fully manifested phantom is treated as a summoned creature from the Ethereal Plane, except it is not sent back to the Ethereal Plane until it is reduced to a negative amount of hit points equal to or greater than its Constitution score. ^spiritualist-phantom

A spiritualist can fully manifest her phantom through a ritual that takes 1 minute to perform. When the phantom is fully manifested, the spiritualist can change the form of the phantom’s manifestation (either from ectoplasmic to incorporeal or vice versa) as a full action that provokes attacks of opportunity. When the phantom manifests, its hit points are unchanged from the last time it manifested, unless the phantom was slain and returned to the Ethereal Plane; in this case, the phantom manifests with half its maximum number of hit points. The phantom does not heal naturally, and can be healed only with magic or by being tended to with the [[rangoric-srd/skills/Medicine#Restoring Hit Points|Medicine]] skill while fully manifested in ectoplasmic form. The phantom stays fully manifested until it is either returned to the spiritualist’s consciousness (a standard action) or banished to the Ethereal Plane. If the phantom is banished to the Ethereal Plane, it can’t return to the spiritualist’s consciousness or manifest again for 24 hours.

While fully manifested, a phantom can’t be returned to the Ethereal Plane by means of _[[rangoric-srd/spells/Dispel Magic|dispel magic]]_, but spells such as _[[rangoric-srd/spells/Dismissal|dismissal]]_ and _[[rangoric-srd/spells/Banishment|banishment]]_ work normally. Whenever the spiritualist is unconscious or asleep, the phantom immediately returns to the spiritualist’s consciousness. If the spiritualist dies, the phantom is returned to the Ethereal Plane, and can’t return to the spiritualist’s consciousness until 24 hours after the spiritualist is brought back to life. A phantom can’t be dismissed or banished (by a spell or any other similar effect) while it resides in the spiritualist’s consciousness, as the phantom is protected from such effects by the power of the spiritualist’s psyche.

Fully manifested phantoms can wear armor and use items (though not wield weapons) appropriate to their forms. Any items worn, carried, or held by a phantom are dropped when the phantom returns to the spiritualist’s consciousness, and must be retrieved and donned anew if the phantom wishes to use them when it fully manifests in the future.

Phantoms are self-involved, even jealous, creatures that do not play well with other summoned companions. A phantom refuses to manifest (either fully or as part of a bonded manifestation) in the presence of an [[rangoric-srd/classes/Summoner#^summoner-eidolon|eidolon]] or [[rangoric-srd/prestige-classes/Shadowdancer|shadow]] summoned by the phantom’s master. Furthermore, if a phantom is manifested when such a creature is summoned, it immediately retreats into its spiritualist’s consciousness, and will not manifest again until the eidolon or shadow is dismissed.

A fully manifested phantom’s abilities, feats, Hit Dice, saving throws, and skills are tied to the spiritualist’s class level and increase as the spiritualist gains levels. The phantom’s rules are under [[rangoric-srd/classes/Spiritualist (Class)#^spiritualist-phantoms|Phantoms]] below, and its emotional focuses in [[rangoric-srd/class-options/emotional-focuses/Emotional Focuses|Emotional Focuses]].

**Shared Consciousness (Su)**: At 1st level, while a phantom is confined in a spiritualist’s consciousness (but not while it’s fully manifested or banished to the Ethereal Plane), it grants the spiritualist the [[rangoric-srd/feats/Skill Focus|Skill Focus]] feat in two skills determined by the phantom’s emotional focus, unless the spiritualist already has Skill Focus in those skills. It also grants a +4 bonus on defenses against all mind-affecting effects; at 12th level, this bonus increases to +8. ^spiritualist-shared-consciousness

Lastly, once per day, when a mind-affecting effect hits the spiritualist’s defense, as an immediate action she can shunt that effect into the phantom’s section of her consciousness instead. When she does so, she is not affected by the mind-affecting effect, but for the normal duration of that effect, the spiritualist loses the bonuses on defenses against mind-affecting effects and the Skill Focus effects granted by her phantom, and can’t use this ability to shunt a mind-affecting effect into the phantom’s consciousness or manifest her phantom in any way. When a mind-affecting effect is shunted into the phantom’s consciousness, spells such as _[[rangoric-srd/spells/Dispel Magic|dispel magic]]_ and _[[rangoric-srd/spells/Break Enchantment|break enchantment]]_ can be cast on the spiritualist to end the effect’s duration as if the spiritualist were affected by the mind-affecting effect.

**Etheric Tether (Su)**: At 1st level, a spiritualist can force the phantom to manifest in an area around her by pushing the phantom’s consciousness though the veil of ethereal essence, allowing it to fully manifest in either ectoplasmic or incorporeal form. Whenever her manifested phantom takes enough damage to send it back to the Ethereal Plane, as a reaction to the damage, the spiritualist can sacrifice any number of her hit points without using an action. Each hit point sacrificed in this way prevents 1 point of damage dealt to the phantom. This can prevent the phantom from being sent back to the Ethereal Plane. ^spiritualist-etheric-tether

This tether is limited. When the phantom is fully manifested, it and the spiritualist must remain within 50 feet of one another for the phantom’s manifestation to stay stable with little to no concentration on the part of the spiritualist. The spiritualist can stretch the limited tether, but only when the phantom is in ectoplasmic form. When a spiritualist starts her turn and her ectoplasmic phantom is more than 50 feet away from her (but closer than 100 feet), the spiritualist must concentrate on the link as a full action that provokes attacks of opportunity or the ectoplasmic phantom immediately returns to the Ethereal Plane and cannot be summoned from that plane for 24 hours. This concentration can be interrupted as if it were a spell ([[rangoric-srd/rules/Concentration (Check)|concentration]]). Treat this effect’s spell level as equal to 1 + 1 per 10 feet farther than 50 feet that the phantom is from the spiritualist (maximum spell level 6th). If the tether is interrupted or the check fails, the phantom immediately snaps back into the consciousness of its spiritualist master.

If the ectoplasmic phantom is ever more than 100 feet away from its spiritualist, or the incorporeal phantom is ever 50 feet away from the spiritualist or outside of line of effect from the spiritualist for more than 1 round per spiritualist level the spiritualist possesses, the tether is automatically broken; the phantom immediately returns to the Ethereal Plane and can’t be summoned from that plane for 24 hours.

**Bonded Senses (Su)**: At 2nd level, as a standard action, a spiritualist can share the senses of her manifested phantom, hearing, seeing, smelling, tasting, and feeling everything her phantom does. She can use this ability a number of rounds per day equal to her spiritualist level, but those rounds do not need to be consecutive. There is no maximum range for this effect, but the phantom and the spiritualist must be on the same plane. The spiritualist can end this effect as a free action. ^spiritualist-bonded-senses

**Bonded Manifestation (Su)**: At 3rd level, as a swift action, a spiritualist can pull on the consciousness of her phantom and the substance of the Ethereal Plane to partially manifest aspects of both in her own body. When she does, she uses this bonded manifestation to enhance her own abilities while the phantom is still bound to her consciousness. For the spiritualist to use this ability, the phantom must be confined in the spiritualist’s consciousness; it can’t be manifested in any other way. ^spiritualist-bonded-manifestation

During a bonded manifestation, the phantom can’t be damaged, dismissed, or banished. A spiritualist can use bonded manifestation a number of rounds per day equal to 3 + her spiritualist level. The rounds need not be consecutive. She can dismiss the effects of a bonded manifestation as a free action, but even if she dismisses a bonded manifestation on the same round that she used it, it counts as 1 round of use.

When a spiritualist uses this ability, she must choose either ectoplasmic or incorporeal form. When she makes this choice, she gains all of the abilities based on the form she chooses and her spiritualist level.

- **Ectoplasmic Bonded Manifestation**: When a spiritualist uses this ability and chooses ectoplasmic form, she gains an ectoplasmic shield that protects her without restricting her movement or actions. She gains a +4 shield bonus to Armor Class; this bonus applies to incorporeal touch attacks. The ectoplasmic shield has no armor check penalty or arcane spell failure chance. At 8th level, the spiritualist also sprouts a pair of ectoplasmic tendrils from her body. Once per round as either a swift or a standard action (spiritualist’s choice), the spiritualist can use one or both tendrils to attack creatures within her melee reach (using the attack bonus and damage dice of her ectoplasmic manifested phantom) or to manipulate objects. She can even use that action to have one tendril make an attack and the other manipulate an object, as long as that object can be manipulated with one hand. At 13th level, the phantom’s ectoplasm clings to the spiritualist like a suit of armor. This grants the spiritualist a +6 armor bonus to AC without imposing an armor check penalty, an arcane spell failure chance, or any reduction in speed. At 18th level, the spiritualist can take a full action to attack all creatures within her melee reach with her tendrils (using the attack bonus and damage dice of her ectoplasmic manifested phantom). When she does, she [[rangoric-srd/rules/Basics#Fortune and Misfortune|rolls the attack roll twice, takes the better of the two results]], and uses that as her attack roll result against all creatures within her melee reach. If the better attack roll threatens a critical hit, the spiritualist chooses one target that she hit to confirm the critical hit against. The other attacks that hit are considered normal hits rather than critical threats.
- **Incorporeal Bonded Manifestation**: When a spiritualist uses this ability and chooses incorporeal form, she becomes shrouded in a haze of insubstantial mist, granting her [[rangoric-srd/combat/Combat Modifiers#Concealment|concealment]] against ranged attacks. At 8th level, the spiritualist can better affect incorporeal creatures with melee attacks; her unarmed strikes and melee weapon attacks are treated as if they had the [[rangoric-srd/magic-items/weapon-abilities/Ghost Touch (Weapon Special Ability)|ghost touch]] magic weapon special ability. At 13th level, the spiritualist can take a standard action to become [[rangoric-srd/rules/conditions/Invisibility (Condition)|invisible]] (as the _[[rangoric-srd/spells/Invisibility|invisibility]]_ spell) until the start of her next turn. At 18th level, the spiritualist gains the [[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^incorporeal|incorporeal subtype]] and a fly speed of 30 feet (good) while using this form of bonded manifestation.

**Spiritual Interference (Ex or Su)**: At 4th level, whenever a spiritualist is within the reach of her ectoplasmic manifested phantom, she gains a +2 shield bonus to her Armor Class and a +2 circumstance bonus on her defenses. She doesn’t gain these bonuses when the ectoplasmic manifested phantom is [[rangoric-srd/rules/conditions/Grappled (Condition)|grappled]], [[rangoric-srd/rules/conditions/Helpless (Condition)|helpless]], or [[rangoric-srd/rules/conditions/Unconscious (Condition)|unconscious]]. A spiritualist within 30 feet of her incorporeally manifested phantom receives a +2 circumstance bonus on defenses against mind-affecting effects. This bonus is a supernatural ability and does not apply if the phantom is unconscious. ^spiritualist-spiritual-interference

**Detect Undead (Sp)**: At 5th level, a spiritualist’s connection with the Ethereal Plane becomes so strong that she can use _[[rangoric-srd/spells/Detect Undead|detect undead]]_ at will as a spell-like ability with a caster level equal to her spiritualist level. ^spiritualist-detect-undead

**Phantom Recall (Su)**: At 6th level, as either a swift or an immediate action, a spiritualist can call her manifested phantom to her side or back into her consciousness. This ability functions as _[[rangoric-srd/spells/Dimension Door|dimension door]]_, using the spiritualist’s class level as the caster level. When the spiritualist calls the phantom in this way, the phantom appears adjacent to the spiritualist (or as close as possible, if all adjacent spaces are occupied). ^spiritualist-phantom-recall

When the spiritualist uses this ability to call the phantom back to her consciousness, she can activate bonded manifestation as part of that action, but doing so costs 1 extra round of bonded manifestation.

The spiritualist can use this ability once per day at 6th level, plus one additional time per day for every 4 spiritualist levels she possesses beyond 6th.

**Calm Spirit (Sp)**: At 7th level, a spiritualist gains the ability to use _[[rangoric-srd/spells/Calm Spirit|calm spirit]]_ as a spell-like ability once per day. At 11th level and every 4 levels thereafter, the spiritualist can use this ability an additional time per day (to a maximum of 4 times per day at 19th level). ^spiritualist-calm-spirit

**See Invisibility (Sp)**: At 9th level, a spiritualist gains the ability to see many things normally hidden from sight. She gains the ability to use _[[rangoric-srd/spells/See Invisibility|see invisibility]]_ as a spell-like ability once per day, with a duration of 10 minutes. ^spiritualist-see-invisibility

**Fused Consciousness (Su)**: At 10th level, a spiritualist always gains the benefits of bonded senses when her phantom is manifested. She also gains the Skill Focus feats and the bonus on defenses against mind-affecting effects that her phantom grants through [[rangoric-srd/classes/Spiritualist (Class)#^spiritualist-shared-consciousness|shared consciousness]], even when her phantom is manifested. Lastly, she can shunt the effect of a mind-affecting effect into the consciousness of her phantom as the shared consciousness ability even when the phantom is manifested, but doing so causes the phantom to immediately retreat back into the spiritualist’s consciousness. ^spiritualist-fused-consciousness

**Greater Spiritual Interference (Ex or Su)**: At 12th level, whenever allies are within the phantom’s reach, as long as the manifested phantom is in ectoplasmic form, each ally gains a +2 shield bonus to its Armor Class and a +2 circumstance bonus on its defenses. For the spiritualist, these bonuses increase to +4. The spiritualist and allies within range don’t gain this bonus if the manifested phantom is grappled, helpless, or unconscious. While the phantom is incorporeally manifested, allies within 30 feet of the phantom receive a +2 circumstance bonus on defenses against mind-affecting effects. For the spiritualist, this bonus increases to +4. This bonus doesn’t apply if the phantom is unconscious. ^spiritualist-greater-spiritual-interference

**Spiritual Bond (Su)**: At 14th level, a spiritualist’s life force becomes intrinsically linked with the phantom’s spiritual essence. As long as the phantom has 1 or more hit points, when the spiritualist takes damage that would reduce her to fewer than 0 hit points, those points of damage are transferred to the phantom instead. This transfer stops after the phantom takes all the points of damage or the phantom is reduced to a negative amount of hit points equal to its Constitution score. In the latter case, points of damage dealt in excess of this limit are dealt to the spiritualist. This ability affects only effects that deal hit point damage. ^spiritualist-spiritual-bond

**Call Spirit (Sp)**: At 16th level, a spiritualist gains the ability to use _[[rangoric-srd/spells/Call Spirit|call spirit]]_ as a spell-like ability once per day. ^spiritualist-call-spirit

**Dual Bond (Su)**: At 17th level, the spiritualist can use her bonded manifestation ability a number of rounds per day equal to 3 + twice her spiritualist level. ^spiritualist-dual-bond

**Empowered Consciousness (Su)**: At 20th level, while a spiritualist’s phantom is confined in her consciousness, she is immune to mind-affecting effects and spells and effects that involve [[rangoric-srd/rules/Possession (Rules)|possession]], such as _[[rangoric-srd/spells/Magic Jar|magic jar]]_ and _[[rangoric-srd/spells/Possession|possession]]_. ^spiritualist-empowered-consciousness

**Archetypes**: A spiritualist can take one or more [[rangoric-srd/class-options/archetypes/Archetypes|archetypes]], which replace some of the class features above with others. The spiritualist’s archetypes, with what each replaces: ^spiritualist-archetypes

![[rangoric-srd/class-options/archetypes/Archetypes Index.base#Spiritualist]]

### Phantoms

A phantom was once a sentient, living creature that experienced great turmoil in life or during death. The power of its emotional trauma ripped it from the flow of spirits rushing toward the Astral Plane and the fates beyond, pulling it through the Ethereal Plane and toward the Negative Energy Plane. During the descent to nothingness and undeath, the spirit was able to break free, and made its way back to the Material Plane to find shelter within the consciousness of a powerful psychic spellcaster. That fusion created a spiritualist. ^spiritualist-phantoms

Phantoms may retain some of their memories from life, but not many. Some phantoms wish to unburden themselves of their emotional shackles, while others just wish to continue existing while avoiding the corruption of undeath. Others still wish nothing more than to inflict their torment upon the living—taking their revenge on life for the horrors they faced during and after death.

Phantoms are powerful beings, but they are far more emotional than they are rational. Phantoms are still shackled by the emotions that created them, and spiritualists must maintain strong control over their phantoms to keep the phantom’s often-violent emotions in check.

A phantom’s abilities are determined by the spiritualist’s level and the choice of manifestations the spiritualist makes when she performs the manifestation ritual. [[rangoric-srd/classes/Spiritualist (Class)#^table-manifested-phantom-base-statistics|Table: Manifested Phantom’s Base Statistics]] determines many of the base statistics of the phantom. Each phantom possesses an emotional focus that modifies these base statistics and abilities. Phantoms are considered outsiders for the purpose of determining which spells affect them.

**Class Level**: This is the spiritualist’s class level.

**HD**: This is the total number of 10-sided (d10) Hit Dice the phantom possesses, each of which is modified by the phantom’s Constitution, as normal.

**BAB**: This is the phantom’s base attack bonus. A phantom’s base attack bonus is equal to its Hit Dice. Phantoms do not gain additional attacks using their natural weapons at higher base attack bonuses.

**Good/Poor Saves**: These are the phantom’s base saving throw bonuses. A phantom possesses two good saving throws and one poor saving throw, determined by the phantom’s emotional focus.

**Skills**: This lists the phantom’s total skill ranks. A phantom can assign skill ranks to any skills, but it must possess the appropriate appendage to use some skills. Phantoms with Intelligence scores above the base value modify these totals as normal (a phantom gains a number of skill ranks equal to 2 + its Intelligence modifier per Hit Die). A phantom can’t have more ranks in a skill than it has Hit Dice. Phantom skill ranks are set once chosen.

**Feats**: This is the total number of feats possessed by a phantom. A phantom can select any feat it qualifies for, but it must possess the appropriate appendage in order to use some feats. Phantom feats are set once chosen.

**Armor Bonus**: The number noted here is the increase to the phantom’s natural armor bonus when it manifests as an ectoplasmic creature, and its deflection bonus when it manifests as an incorporeal creature. An ectoplasmic or incorporeal manifested phantom can’t wear armor of any kind, as the armor interferes with the spiritualist’s connection with the phantom; a phantom may seem to be wearing armor, but this appearance is just an illusory part of its appearance.

**Dex/Cha Bonus**: Add this bonus to the phantom’s Dexterity and Charisma scores.

**Slam Damage**: Phantoms have two slam natural weapon attacks. Those attacks’ damage is based on the size of the phantom and is sometimes modified by the abilities of the phantom’s emotional focus. [[rangoric-srd/classes/Spiritualist (Class)#^table-manifested-phantom-base-statistics|Table: Manifested Phantom’s Base Statistics]] gives the damage by spiritualist level of the slam attacks made by a Medium phantom. See [[rangoric-srd/classes/Spiritualist (Class)#^table-small-or-large-phantom-slam-damage|Table: Small or Large Phantom Slam Damage]] for the damage of such attacks for Small and Large phantoms. Often, an individual phantom manifests in a form that makes it appear as if it had weapons or other natural attacks. Regardless of their apparent forms, the phantom’s attacks still deal the slam attack damage listed on these tables.

**Special**: This column includes a number of abilities gained by all phantoms as they increase in power. Each of these bonuses is described below.

**Darkvision (Ex)**: The phantom has [[rangoric-srd/rules/Special Abilities and Conditions#Darkvision|darkvision]] out to a range of 60 feet.

**Link (Su)**: A spiritualist and her phantom share a mental link that allows for communication across distances (as long as they are on the same plane). This communication is a free action that can be performed even when it isn’t the spiritualist’s turn, but the spiritualist and the phantom must both be conscious to communicate in this way. This allows the spiritualist to give orders to her phantom at any time. Magic items interfere with a spiritualist’s connection to her phantom; as a result, the spiritualist and her phantom share magic item slots. For example, if the spiritualist is wearing a magic ring, her phantom can wear only one magic ring. In the case of a conflict, the items worn by the spiritualist remain active, and those worn by the phantom become dormant. The phantom must possess the appropriate appendages to utilize a magic item.

**Share Spells (Su)**: The spiritualist can cast a spell with a target of “you” on her phantom (as a spell with a range of touch) instead of on herself. A spiritualist can cast spells from the spiritualist spell list on her phantom even if the spells normally do not affect creatures of the phantom’s type (outsider). This ability does not allow the phantom to share abilities that aren’t spells, even if they function like spells.

**Deliver Touch Spells (Su)**: The phantom can deliver touch spells for the spiritualist when fully manifested in incorporeal or ectoplasmic form. The spiritualist and the phantom need not be in contact to accomplish this, but the phantom must be within 30 feet and the spiritualist must be able to see the phantom. If the spiritualist is 12th level or higher, the phantom can deliver touch spells within 50 feet of the spiritualist. The spiritualist can cast the spell, and then the phantom can deliver the touch as an immediate action. If the touch spell deals damage, the phantom must make the attack roll. The phantom can’t hold the charge of a touch spell cast by the spiritualist using this ability. If the spell is delivered to the phantom, it must touch a target or the spell is lost. If the spell allows you to touch up to six willing targets, the phantom can accomplish this with an immediate action, but all of the willing targets must be within the phantom’s melee reach at the time. ^spiritualist-deliver-touch-spells

**Magic Attacks (Su)**: When the phantom manifests in ectoplasmic form, it treats its slam attacks as if they were magic for the purposes of overcoming [[rangoric-srd/rules/Special Abilities and Conditions#Damage Reduction|damage reduction]]. If the spiritualist is 10th level or higher, all of the phantom’s weapons are treated as the alignment of the phantom for the purpose of overcoming damage reduction. ^spiritualist-magic-attacks

**Ability Score Increase (Ex)**: The phantom adds 1 to one of its ability scores.

**Devotion (Ex)**: The phantom gains a +4 morale bonus on Will Defense against enchantment spells and effects.

**Incorporeal Flight (Su)**: When the phantom manifests in incorporeal form, it has a fly speed of 40 feet (good). ^spiritualist-incorporeal-flight

**Table: Manifested Phantom’s Base Statistics** ^table-manifested-phantom-base-statistics

| Class Level | HD  | BAB | Good Saves | Poor Save | Skills | Feats | Armor Bonus | Dex/Cha Bonus | Slam Damage | Special                        |
| ----------- | --- | --- | ---------- | --------- | ------ | ----- | ----------- | ------------- | ----------- | ------------------------------ |
| 1st         | 1   | +1  | +2         | +0        | 2      | 1     | +0          | +0            | 1d6         | Darkvision, link, share spells |
| 2nd         | 2   | +2  | +3         | +0        | 4      | 1     | +2          | +1            | 1d6         | —                              |
| 3rd         | 3   | +3  | +3         | +1        | 6      | 2     | +2          | +1            | 1d6         | Deliver touch spells (30 ft.)  |
| 4th         | 3   | +3  | +3         | +1        | 6      | 2     | +2          | +1            | 1d6         | Magic attacks                  |
| 5th         | 4   | +4  | +4         | +1        | 8      | 2     | +4          | +2            | 1d8         | Ability score increase         |
| 6th         | 5   | +5  | +4         | +1        | 10     | 3     | +4          | +2            | 1d8         | Devotion                       |
| 7th         | 6   | +6  | +5         | +2        | 12     | 3     | +6          | +2            | 1d8         | —                              |
| 8th         | 6   | +6  | +5         | +2        | 12     | 3     | +6          | +3            | 1d8         | —                              |
| 9th         | 7   | +7  | +5         | +2        | 14     | 4     | +6          | +3            | 1d10        | Incorporeal flight             |
| 10th        | 8   | +8  | +6         | +2        | 16     | 4     | +8          | +4            | 1d10        | Ability score increase         |
| 11th        | 9   | +9  | +6         | +3        | 18     | 5     | +8          | +4            | 1d10        | —                              |
| 12th        | 9   | +9  | +6         | +3        | 18     | 5     | +10         | +5            | 1d10        | Deliver touch spells (50 ft.)  |
| 13th        | 10  | +10 | +7         | +3        | 20     | 5     | +10         | +5            | 2d6         | —                              |
| 14th        | 11  | +11 | +7         | +3        | 22     | 6     | +10         | +5            | 2d6         | —                              |
| 15th        | 12  | +12 | +8         | +4        | 24     | 6     | +12         | +6            | 2d6         | Ability score increase         |
| 16th        | 12  | +12 | +8         | +4        | 24     | 6     | +12         | +6            | 2d6         | —                              |
| 17th        | 13  | +13 | +8         | +4        | 26     | 7     | +14         | +7            | 2d8         | —                              |
| 18th        | 14  | +14 | +9         | +4        | 28     | 7     | +14         | +7            | 2d8         | —                              |
| 19th        | 15  | +15 | +9         | +5        | 30     | 8     | +14         | +7            | 2d8         | —                              |
| 20th        | 15  | +15 | +9         | +5        | 30     | 8     | +16         | +8            | 2d8         | —                              |

The slam damage shown is for Medium phantoms.

**Table: Small or Large Phantom Slam Damage** ^table-small-or-large-phantom-slam-damage

| Level     | Damage (Small Phantom) | Damage (Large Phantom) |
| --------- | ---------------------- | ---------------------- |
| 1st–4th   | 1d4                    | 1d8                    |
| 5th–8th   | 1d6                    | 2d6                    |
| 9th–12th  | 1d8                    | 2d8                    |
| 13th–16th | 1d10                   | 3d6                    |
| 17th–20th | 2d6                    | 3d8                    |

**Phantom Statistics**: A spiritualist’s phantom is typically the same size as the spiritualist. A spiritualist can have a phantom that is one size category smaller than her, and if she is Small or smaller, she can have a phantom one size category larger than her. A phantom is always a humanoid-shaped creature, and looks somewhat like it did in its past life while manifested, though the emotional turmoil of its existence usually warps its appearance in some way. Every phantom has the following base statistics, which are then modified by its size and emotional focus. ^spiritualist-phantom-statistics

**Phantom**: **Type** Outsider (phantom); **Size** As spiritualist or one size category smaller (or one size category larger, if the spiritualist is Small or smaller); **Speed** 30 ft.; **AC** +2 dodge (in incorporeal form) or +2 natural armor (in ectoplasmic form); **Attack** 2 slams (1d6, or 1d4 if size Small); **Ability Scores** Str 12, Dex 14, Con 13, Int 7, Wis 10, Cha 13.

**Phantom Skills**: The following skills are class skills for the phantom: [[rangoric-srd/skills/Acrobatics|Acrobatics]] (Dex), [[rangoric-srd/skills/Deception|Deception]] (Cha), [[rangoric-srd/skills/Intimidation|Intimidation]] (Cha), [[rangoric-srd/skills/Investigation|Investigation]] (Int), [[rangoric-srd/skills/Perception|Perception]] (Wis), [[rangoric-srd/skills/Sense Motive|Sense Motive]] (Wis), [[rangoric-srd/skills/Stealth|Stealth]] (Dex), and [[rangoric-srd/skills/Theology|Theology]] (Int). In addition, at 1st level, the spiritualist can choose one additional skill as a class skill for her phantom. The phantom also gains two class skills based on its emotional focus. The phantom automatically gains bonus ranks in these two skills as the spiritualist increases in level—its number of ranks in these skills is always equal to its number of Hit Dice. ^spiritualist-phantom-skills

**Full Manifestation Forms**: Each time she fully manifests her phantom, the spiritualist must choose whether to manifest the phantom in either ectoplasmic or incorporeal form. The phantom gains the statistics presented on Table: Manifested Phantom’s Base Statistics, modified by the phantom’s emotional focus and by the type of manifestation the spiritualist chooses. ^spiritualist-manifestation-forms

- **Ectoplasmic**: When the spiritualist manifests her phantom in ectoplasmic form, the phantom gains the following abilities.
  - _Damage Reduction_: A phantom manifested in ectoplasmic form has DR 5/slashing. When the spiritualist reaches 5th level, the phantom gains DR 5/magic. At 10th level, the damage reduction increases to 10/magic. At 15th level, it increases to 15/magic, and at 20th level, the damage reduction becomes DR 15/—.
  - _Phase Lurch (Su)_: A phantom in ectoplasmic form has the ability to pass through walls or material obstacles. In order to use this ability, it must begin and end its turn outside whatever wall or obstacle it’s moving through. An ectoplasmic phantom can’t move through corporeal creatures with this ability, and its movement speed is halved while moving through a wall or obstacle. Any surface it moves through is coated with a thin, silvery mucus that lingers for 1 minute.
- **Incorporeal**: When the spiritualist chooses to manifest the phantom in incorporeal form, the phantom appears within 30 feet of the spiritualist as a ghostly apparition. It gains the [[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^incorporeal|incorporeal subtype]], including a deflection bonus to AC equal to its Charisma modifier. Since it isn’t an undead creature, it takes no damage from holy water or positive energy. Unlike other incorporeal creatures, an incorporeal phantom can’t attack corporeal creatures, except to deliver touch-attack spells using the deliver touch spells ability. An incorporeal manifested phantom can make slam attacks against other incorporeal creatures as if it were in ectoplasmic form.

**Emotional Focus**: Each phantom has an emotional focus—a powerful emotion based on some experience in life that keeps it tethered to the Material and Ethereal planes. This emotional focus also grants the phantom abilities that it can use while manifested. The type of each ability and its power are determined by the spiritualist’s level. ^spiritualist-emotional-focus

The emotional focus determines which bonus skill ranks the phantom gains, as well as the skills in which its spiritualist master gains Skill Focus. It also determines the good saving throws of the manifested phantom and the special abilities the phantom gains as it increases in level.

While phantoms tend to appear much as they did in life—at least as they did at the time of death—each emotional focus twists a phantom’s visage, mannerisms, and even personality in its own way. Unlike with most creatures, a phantom’s [[rangoric-srd/rules/Auras#Emotion Aura|emotion aura]] often manifests for all to see, even those without the benefit of spells or abilities. Often phantoms manifest these emotion auras in unique ways, some of which are described in individual emotional focus descriptions.

The emotional focuses are in [[rangoric-srd/class-options/emotional-focuses/Emotional Focuses|Emotional Focuses]], one note each: [[rangoric-srd/class-options/emotional-focuses/Anger (Emotional Focus)|anger]], [[rangoric-srd/class-options/emotional-focuses/Dedication (Emotional Focus)|dedication]], [[rangoric-srd/class-options/emotional-focuses/Despair (Emotional Focus)|despair]], [[rangoric-srd/class-options/emotional-focuses/Fear (Emotional Focus)|fear]], [[rangoric-srd/class-options/emotional-focuses/Hatred (Emotional Focus)|hatred]], [[rangoric-srd/class-options/emotional-focuses/Jealousy (Emotional Focus)|jealousy]], and [[rangoric-srd/class-options/emotional-focuses/Zeal (Emotional Focus)|zeal]].
