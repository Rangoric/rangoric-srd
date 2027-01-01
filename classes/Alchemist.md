---
srd-type: "class"
section: "Classes"
alignment: "Any"
hit-die: "d8"
bab: medium
fort: good
ref: good
will: poor
skill-points: "4 + Int modifier"
status: draft
pi-review: 2026-11-15
kind: "Class"
image: "[[rangoric-art/pictures/class-default.png]]"
cssclasses: [srd-card, srd-class]
decks:
  - id: alchemist-spellcasting-level
    name: "Spellcasting"
    capacity:
      - tag: spellcasting/alchemist
        value: 1
  - id: alchemist-features
    name: "Class Features"
    cards: [hit-die-d8, bab-medium, fortitude-good, reflex-good, will-poor, skill-points-4, alchemist-level-point]
  - id: alchemist-discovery-2
    name: "Discovery"
    capacity:
      - tag: option-type/discovery
        value: 1
      - tag: discovery-level/3
        value: 0
      - tag: discovery-level/4
        value: 0
      - tag: discovery-level/6
        value: 0
      - tag: discovery-level/8
        value: 0
      - tag: discovery-level/10
        value: 0
      - tag: discovery-level/12
        value: 0
      - tag: discovery-level/14
        value: 0
      - tag: discovery-level/16
        value: 0
  - id: alchemist-discovery-4
    name: "Discovery"
    capacity:
      - tag: option-type/discovery
        value: 1
      - tag: discovery-level/6
        value: 0
      - tag: discovery-level/8
        value: 0
      - tag: discovery-level/10
        value: 0
      - tag: discovery-level/12
        value: 0
      - tag: discovery-level/14
        value: 0
      - tag: discovery-level/16
        value: 0
  - id: alchemist-discovery-6
    name: "Discovery"
    capacity:
      - tag: option-type/discovery
        value: 1
      - tag: discovery-level/8
        value: 0
      - tag: discovery-level/10
        value: 0
      - tag: discovery-level/12
        value: 0
      - tag: discovery-level/14
        value: 0
      - tag: discovery-level/16
        value: 0
  - id: alchemist-discovery-8
    name: "Discovery"
    capacity:
      - tag: option-type/discovery
        value: 1
      - tag: discovery-level/10
        value: 0
      - tag: discovery-level/12
        value: 0
      - tag: discovery-level/14
        value: 0
      - tag: discovery-level/16
        value: 0
  - id: alchemist-discovery-10
    name: "Discovery"
    capacity:
      - tag: option-type/discovery
        value: 1
      - tag: discovery-level/12
        value: 0
      - tag: discovery-level/14
        value: 0
      - tag: discovery-level/16
        value: 0
  - id: alchemist-discovery-12
    name: "Discovery"
    capacity:
      - tag: option-type/discovery
        value: 1
      - tag: discovery-level/14
        value: 0
      - tag: discovery-level/16
        value: 0
  - id: alchemist-discovery-14
    name: "Discovery"
    capacity:
      - tag: option-type/discovery
        value: 1
      - tag: discovery-level/16
        value: 0
  - id: alchemist-discovery-16
    name: "Discovery"
    capacity:
      - tag: option-type/discovery
        value: 1
  - id: alchemist-discovery-18
    name: "Discovery"
    capacity:
      - tag: option-type/discovery
        value: 1
cards:
  - id: alchemist-spellcasting
    name: "Alchemist Spellcasting"
    tags: [spellcasting, spellcasting/alchemist, spellcasting-ability/intelligence, unique, abstract]
    effects:
      - on: Alchemist Caster Level
        type: levels
        magnitude: 1
      - override: query-alchemist-caster-level
      - override: query-alchemist-caster-level-for
      - override: query-alchemist-casts-spell-level
      - override: query-alchemist-on-spell-list
  - id: query-alchemist-caster-level
    name: "Alchemist Caster Level"
    tags: [query]
    overrides: query-caster-level
    steps:
      - add-value: Alchemist Caster Level
        best-of: [alchemical, competence, enhancement, inherent, insight, luck, morale, profane, sacred, trait]
        sum-of: [levels, ancestry, circumstance, untyped, penalty]
      - add-query: query-negative-level-penalty
      - at-least: 0
  - id: query-alchemist-caster-level-for
    name: "Alchemist Caster Level For"
    tags: [query]
    overrides: query-caster-level-for
    params: [casting]
    steps:
      - count-cards-by-tags: [spellcasting/alchemist, $casting]
      - at-most: 1
      - multiply-query: query-alchemist-caster-level
  - id: query-alchemist-casts-spell-level
    name: "Alchemist Casts Spell Level"
    tags: [query]
    overrides: query-casts-spell-level
    params: [casting, spell-level]
    steps:
      - count-cards-by-tags: [spellcasting/alchemist, $casting]
      - at-most: 1
      - multiply-query: query-spell-level-reached
        query-params:
          highest-spell-level: Alchemist Highest Spell Level
          lowest-spell-level: 1
          spell-level: $spell-level
      - multiply-query: query-spell-level-score-met
        query-params:
          class: spellcasting/alchemist
          ability-for: spellcasting-ability-for/alchemist
          spell-level: $spell-level
  - id: query-alchemist-on-spell-list
    name: "Alchemist On Spell List"
    tags: [query]
    overrides: query-on-spell-list
    params: [casting]
    steps:
      - count-subject-tags: spell-level/alchemist-1
      - count-subject-tags: spell-level/alchemist-2
      - count-subject-tags: spell-level/alchemist-3
      - count-subject-tags: spell-level/alchemist-4
      - count-subject-tags: spell-level/alchemist-5
      - count-subject-tags: spell-level/alchemist-6
      - at-most: 1
      - multiply-query: query-casts-as
        query-params:
          class: spellcasting/alchemist
          casting: $casting
  - id: alchemist-spellcasting-1
    base: alchemist-spellcasting
    name: "Alchemist Spellcasting 1"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/alchemist
        minimum: 1
    effects:
      - on: Alchemist Highest Spell Level
        type: base
        magnitude: 1
      - on: Alchemist Extracts per Day (1st)
        type: base
        magnitude: 1
  - id: alchemist-spellcasting-2
    base: alchemist-spellcasting
    name: "Alchemist Spellcasting 2"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/alchemist
        minimum: 1
    effects:
      - on: Alchemist Extracts per Day (1st)
        type: base
        magnitude: 2
  - id: alchemist-spellcasting-3
    base: alchemist-spellcasting
    name: "Alchemist Spellcasting 3"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/alchemist
        minimum: 2
    effects:
      - on: Alchemist Extracts per Day (1st)
        type: base
        magnitude: 3
  - id: alchemist-spellcasting-4
    base: alchemist-spellcasting
    name: "Alchemist Spellcasting 4"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/alchemist
        minimum: 3
    effects:
      - on: Alchemist Highest Spell Level
        type: base
        magnitude: 2
      - on: Alchemist Extracts per Day (2nd)
        type: base
        magnitude: 1
  - id: alchemist-spellcasting-5
    base: alchemist-spellcasting
    name: "Alchemist Spellcasting 5"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/alchemist
        minimum: 4
    effects:
      - on: Alchemist Extracts per Day (1st)
        type: base
        magnitude: 4
      - on: Alchemist Extracts per Day (2nd)
        type: base
        magnitude: 2
  - id: alchemist-spellcasting-6
    base: alchemist-spellcasting
    name: "Alchemist Spellcasting 6"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/alchemist
        minimum: 5
    effects:
      - on: Alchemist Extracts per Day (2nd)
        type: base
        magnitude: 3
  - id: alchemist-spellcasting-7
    base: alchemist-spellcasting
    name: "Alchemist Spellcasting 7"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/alchemist
        minimum: 6
    effects:
      - on: Alchemist Highest Spell Level
        type: base
        magnitude: 3
      - on: Alchemist Extracts per Day (3rd)
        type: base
        magnitude: 1
  - id: alchemist-spellcasting-8
    base: alchemist-spellcasting
    name: "Alchemist Spellcasting 8"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/alchemist
        minimum: 7
    effects:
      - on: Alchemist Extracts per Day (2nd)
        type: base
        magnitude: 4
      - on: Alchemist Extracts per Day (3rd)
        type: base
        magnitude: 2
  - id: alchemist-spellcasting-9
    base: alchemist-spellcasting
    name: "Alchemist Spellcasting 9"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/alchemist
        minimum: 8
    effects:
      - on: Alchemist Extracts per Day (1st)
        type: base
        magnitude: 5
      - on: Alchemist Extracts per Day (3rd)
        type: base
        magnitude: 3
  - id: alchemist-spellcasting-10
    base: alchemist-spellcasting
    name: "Alchemist Spellcasting 10"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/alchemist
        minimum: 9
    effects:
      - on: Alchemist Highest Spell Level
        type: base
        magnitude: 4
      - on: Alchemist Extracts per Day (4th)
        type: base
        magnitude: 1
  - id: alchemist-spellcasting-11
    base: alchemist-spellcasting
    name: "Alchemist Spellcasting 11"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/alchemist
        minimum: 10
    effects:
      - on: Alchemist Extracts per Day (3rd)
        type: base
        magnitude: 4
      - on: Alchemist Extracts per Day (4th)
        type: base
        magnitude: 2
  - id: alchemist-spellcasting-12
    base: alchemist-spellcasting
    name: "Alchemist Spellcasting 12"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/alchemist
        minimum: 11
    effects:
      - on: Alchemist Extracts per Day (2nd)
        type: base
        magnitude: 5
      - on: Alchemist Extracts per Day (4th)
        type: base
        magnitude: 3
  - id: alchemist-spellcasting-13
    base: alchemist-spellcasting
    name: "Alchemist Spellcasting 13"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/alchemist
        minimum: 12
    effects:
      - on: Alchemist Highest Spell Level
        type: base
        magnitude: 5
      - on: Alchemist Extracts per Day (5th)
        type: base
        magnitude: 1
  - id: alchemist-spellcasting-14
    base: alchemist-spellcasting
    name: "Alchemist Spellcasting 14"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/alchemist
        minimum: 13
    effects:
      - on: Alchemist Extracts per Day (4th)
        type: base
        magnitude: 4
      - on: Alchemist Extracts per Day (5th)
        type: base
        magnitude: 2
  - id: alchemist-spellcasting-15
    base: alchemist-spellcasting
    name: "Alchemist Spellcasting 15"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/alchemist
        minimum: 14
    effects:
      - on: Alchemist Extracts per Day (3rd)
        type: base
        magnitude: 5
      - on: Alchemist Extracts per Day (5th)
        type: base
        magnitude: 3
  - id: alchemist-spellcasting-16
    base: alchemist-spellcasting
    name: "Alchemist Spellcasting 16"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/alchemist
        minimum: 15
    effects:
      - on: Alchemist Highest Spell Level
        type: base
        magnitude: 6
      - on: Alchemist Extracts per Day (6th)
        type: base
        magnitude: 1
  - id: alchemist-spellcasting-17
    base: alchemist-spellcasting
    name: "Alchemist Spellcasting 17"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/alchemist
        minimum: 16
    effects:
      - on: Alchemist Extracts per Day (5th)
        type: base
        magnitude: 4
      - on: Alchemist Extracts per Day (6th)
        type: base
        magnitude: 2
  - id: alchemist-spellcasting-18
    base: alchemist-spellcasting
    name: "Alchemist Spellcasting 18"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/alchemist
        minimum: 17
    effects:
      - on: Alchemist Extracts per Day (4th)
        type: base
        magnitude: 5
      - on: Alchemist Extracts per Day (6th)
        type: base
        magnitude: 3
  - id: alchemist-spellcasting-19
    base: alchemist-spellcasting
    name: "Alchemist Spellcasting 19"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/alchemist
        minimum: 18
    effects:
      - on: Alchemist Extracts per Day (5th)
        type: base
        magnitude: 5
      - on: Alchemist Extracts per Day (6th)
        type: base
        magnitude: 4
  - id: alchemist-spellcasting-20
    base: alchemist-spellcasting
    name: "Alchemist Spellcasting 20"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/alchemist
        minimum: 19
    effects:
      - on: Alchemist Extracts per Day (6th)
        type: base
        magnitude: 5
  - id: alchemist-level-0
    name: "Alchemist"
    tags: [class-level, class-level/alchemist, level-slot, abstract, unique]
    decks: [alchemist-features, alchemist-spellcasting-level]
  - id: alchemist-level-1
    base: alchemist-level-0
    name: "Alchemist 1"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/alchemist
        maximum: 0
        as-of: levels
    decks:
      - id: alchemist-features
        cards: [fortitude-good-bonus, reflex-good-bonus, alchemist-alchemy, alchemist-bomb, alchemist-bomb-die, alchemist-brew-potion, alchemist-mutagen, alchemist-throw-anything]
      - id: alchemist-brew-potion-feat
        name: "Brew Potion"
        granted: true
        cards: [brew-potion]
      - id: alchemist-class-skills
        name: "Class Skills"
        cards: [class-skill-acrobatics, class-skill-alchemy, class-skill-arcana, class-skill-emulation, class-skill-engineering, class-skill-fieldcraft, class-skill-investigation, class-skill-medicine, class-skill-mysticism, class-skill-nature, class-skill-perception, class-skill-sleight-of-hand]
      - id: proficiencies
        name: "Proficiencies"
        cards: [simple-weapon-proficiency, armor-proficiency-light]
      - id: alchemist-throw-anything-feat
        name: "Throw Anything"
        granted: true # its cards need no prerequisites; its starting cards come even when already held
        cards: [throw-anything]
  - id: alchemist-level-2
    base: alchemist-level-0
    name: "Alchemist 2"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/alchemist
        minimum: 1
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/alchemist
        maximum: 1
        as-of: levels
    decks:
      - alchemist-discovery-2
      - id: alchemist-features
        cards: [alchemist-poison-resistance, alchemist-poison-use]
  - id: alchemist-level-3
    base: alchemist-level-0
    name: "Alchemist 3"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/alchemist
        minimum: 2
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/alchemist
        maximum: 2
        as-of: levels
    decks:
      - id: alchemist-features
        cards: [alchemist-bomb-die, alchemist-swift-alchemy]
  - id: alchemist-level-4
    base: alchemist-level-0
    name: "Alchemist 4"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/alchemist
        minimum: 3
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/alchemist
        maximum: 3
        as-of: levels
    decks:
      - alchemist-discovery-4
  - id: alchemist-level-5
    base: alchemist-level-0
    name: "Alchemist 5"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/alchemist
        minimum: 4
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/alchemist
        maximum: 4
        as-of: levels
    decks:
      - id: alchemist-features
        cards: [alchemist-bomb-die]
  - id: alchemist-level-6
    base: alchemist-level-0
    name: "Alchemist 6"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/alchemist
        minimum: 5
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/alchemist
        maximum: 5
        as-of: levels
    decks:
      - alchemist-discovery-6
      - id: alchemist-features
        cards: [alchemist-swift-poisoning]
  - id: alchemist-level-7
    base: alchemist-level-0
    name: "Alchemist 7"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/alchemist
        minimum: 6
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/alchemist
        maximum: 6
        as-of: levels
    decks:
      - id: alchemist-features
        cards: [alchemist-bomb-die]
  - id: alchemist-level-8
    base: alchemist-level-0
    name: "Alchemist 8"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/alchemist
        minimum: 7
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/alchemist
        maximum: 7
        as-of: levels
    decks:
      - alchemist-discovery-8
  - id: alchemist-level-9
    base: alchemist-level-0
    name: "Alchemist 9"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/alchemist
        minimum: 8
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/alchemist
        maximum: 8
        as-of: levels
    decks:
      - id: alchemist-features
        cards: [alchemist-bomb-die]
  - id: alchemist-level-10
    base: alchemist-level-0
    name: "Alchemist 10"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/alchemist
        minimum: 9
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/alchemist
        maximum: 9
        as-of: levels
    decks:
      - alchemist-discovery-10
      - id: alchemist-features
        cards: [alchemist-poison-immunity]
  - id: alchemist-level-11
    base: alchemist-level-0
    name: "Alchemist 11"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/alchemist
        minimum: 10
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/alchemist
        maximum: 10
        as-of: levels
    decks:
      - id: alchemist-features
        cards: [alchemist-bomb-die]
  - id: alchemist-level-12
    base: alchemist-level-0
    name: "Alchemist 12"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/alchemist
        minimum: 11
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/alchemist
        maximum: 11
        as-of: levels
    decks:
      - alchemist-discovery-12
  - id: alchemist-level-13
    base: alchemist-level-0
    name: "Alchemist 13"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/alchemist
        minimum: 12
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/alchemist
        maximum: 12
        as-of: levels
    decks:
      - id: alchemist-features
        cards: [alchemist-bomb-die]
  - id: alchemist-level-14
    base: alchemist-level-0
    name: "Alchemist 14"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/alchemist
        minimum: 13
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/alchemist
        maximum: 13
        as-of: levels
    decks:
      - alchemist-discovery-14
      - id: alchemist-features
        cards: [alchemist-persistent-mutagen]
  - id: alchemist-level-15
    base: alchemist-level-0
    name: "Alchemist 15"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/alchemist
        minimum: 14
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/alchemist
        maximum: 14
        as-of: levels
    decks:
      - id: alchemist-features
        cards: [alchemist-bomb-die]
  - id: alchemist-level-16
    base: alchemist-level-0
    name: "Alchemist 16"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/alchemist
        minimum: 15
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/alchemist
        maximum: 15
        as-of: levels
    decks:
      - alchemist-discovery-16
  - id: alchemist-level-17
    base: alchemist-level-0
    name: "Alchemist 17"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/alchemist
        minimum: 16
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/alchemist
        maximum: 16
        as-of: levels
    decks:
      - id: alchemist-features
        cards: [alchemist-bomb-die]
  - id: alchemist-level-18
    base: alchemist-level-0
    name: "Alchemist 18"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/alchemist
        minimum: 17
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/alchemist
        maximum: 17
        as-of: levels
    decks:
      - alchemist-discovery-18
      - id: alchemist-features
        cards: [alchemist-instant-alchemy]
  - id: alchemist-level-19
    base: alchemist-level-0
    name: "Alchemist 19"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/alchemist
        minimum: 18
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/alchemist
        maximum: 18
        as-of: levels
    decks:
      - id: alchemist-features
        cards: [alchemist-bomb-die]
  - id: alchemist-level-20
    base: alchemist-level-0
    name: "Alchemist 20"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/alchemist
        minimum: 19
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/alchemist
        maximum: 19
        as-of: levels
    decks:
      - id: alchemist-features
        cards: [alchemist-grand-discovery]
  - id: alchemist-level-point
    name: "Alchemist Level +1"
    on: Alchemist Level
    type: levels
    magnitude: 1
  - id: query-alchemist-level
    name: "Alchemist Level"
    tags: [query]
    steps:
      - add-value: Alchemist Level
        sum-of: [levels]
  - id: alchemist-alchemy
    name: "Alchemy"
    effects:
      - on: Alchemy to make alchemical items
        type: competence
        magnitude: 1
        conditional-when-query: query-alchemist-level
        conditional-minimum: 1
      - on: Alchemy to make alchemical items
        type: competence
        magnitude: 2
        conditional-when-query: query-alchemist-level
        conditional-minimum: 2
      - on: Alchemy to make alchemical items
        type: competence
        magnitude: 3
        conditional-when-query: query-alchemist-level
        conditional-minimum: 3
      - on: Alchemy to make alchemical items
        type: competence
        magnitude: 4
        conditional-when-query: query-alchemist-level
        conditional-minimum: 4
      - on: Alchemy to make alchemical items
        type: competence
        magnitude: 5
        conditional-when-query: query-alchemist-level
        conditional-minimum: 5
      - on: Alchemy to make alchemical items
        type: competence
        magnitude: 6
        conditional-when-query: query-alchemist-level
        conditional-minimum: 6
      - on: Alchemy to make alchemical items
        type: competence
        magnitude: 7
        conditional-when-query: query-alchemist-level
        conditional-minimum: 7
      - on: Alchemy to make alchemical items
        type: competence
        magnitude: 8
        conditional-when-query: query-alchemist-level
        conditional-minimum: 8
      - on: Alchemy to make alchemical items
        type: competence
        magnitude: 9
        conditional-when-query: query-alchemist-level
        conditional-minimum: 9
      - on: Alchemy to make alchemical items
        type: competence
        magnitude: 10
        conditional-when-query: query-alchemist-level
        conditional-minimum: 10
      - on: Alchemy to make alchemical items
        type: competence
        magnitude: 11
        conditional-when-query: query-alchemist-level
        conditional-minimum: 11
      - on: Alchemy to make alchemical items
        type: competence
        magnitude: 12
        conditional-when-query: query-alchemist-level
        conditional-minimum: 12
      - on: Alchemy to make alchemical items
        type: competence
        magnitude: 13
        conditional-when-query: query-alchemist-level
        conditional-minimum: 13
      - on: Alchemy to make alchemical items
        type: competence
        magnitude: 14
        conditional-when-query: query-alchemist-level
        conditional-minimum: 14
      - on: Alchemy to make alchemical items
        type: competence
        magnitude: 15
        conditional-when-query: query-alchemist-level
        conditional-minimum: 15
      - on: Alchemy to make alchemical items
        type: competence
        magnitude: 16
        conditional-when-query: query-alchemist-level
        conditional-minimum: 16
      - on: Alchemy to make alchemical items
        type: competence
        magnitude: 17
        conditional-when-query: query-alchemist-level
        conditional-minimum: 17
      - on: Alchemy to make alchemical items
        type: competence
        magnitude: 18
        conditional-when-query: query-alchemist-level
        conditional-minimum: 18
      - on: Alchemy to make alchemical items
        type: competence
        magnitude: 19
        conditional-when-query: query-alchemist-level
        conditional-minimum: 19
      - on: Alchemy to make alchemical items
        type: competence
        magnitude: 20
        conditional-when-query: query-alchemist-level
        conditional-minimum: 20
  - id: alchemist-brew-potion
    name: "Brew Potion"
  - id: alchemist-bomb
    name: "Bomb"
    tags: [bomb-pool]
    scalars:
      - id: uses-spent
        max: query-alchemist-bombs
  - id: query-alchemist-bombs
    name: "Bombs per Day"
    tags: [query]
    steps:
      - add-query: query-alchemist-level
      - add-query: query-intelligence-modifier
      - add-value: Bombs per Day
        sum-of: [untyped]
      - at-least: 0
  - id: query-bomb-pool
    name: "Bombs"
    tags: [query]
    steps:
      - count-cards-by-tags: bomb-pool
  - id: alchemist-bomb-die
    name: "Bomb +1d6"
    on: Bomb Dice
    type: levels
    magnitude: 1
  - id: query-bomb-dice
    name: "Bomb Dice"
    tags: [query]
    steps:
      - add-value: Bomb Dice
        sum-of: [levels]
  - id: alchemist-mutagen
    name: "Mutagen"
  - id: alchemist-throw-anything
    name: "Throw Anything"
  - id: alchemist-poison-resistance
    name: "Poison Resistance"
  - id: alchemist-poison-use
    name: "Poison Use"
    tags: [poison-use/class]
  - id: alchemist-swift-alchemy
    name: "Swift Alchemy"
  - id: alchemist-swift-poisoning
    name: "Swift Poisoning"
  - id: alchemist-poison-immunity
    name: "Poison Immunity"
    on: Poison Immunity
    type: base
    magnitude: 1
  - id: alchemist-persistent-mutagen
    name: "Persistent Mutagen"
  - id: alchemist-instant-alchemy
    name: "Instant Alchemy"
  - id: alchemist-grand-discovery
    name: "Grand Discovery"
    decks:
      - id: alchemist-grand-discovery-discoveries
        name: "Discoveries"
        capacity:
          - tag: option-type/discovery
            value: 2
      - id: alchemist-grand-discovery-grand
        name: "Grand Discovery"
        capacity:
          - tag: option-type/grand-discovery
            value: 1
  - id: query-discovery-level
    name: "Alchemist Level for Discoveries"
    tags: [query]
    steps:
      - add-query: query-alchemist-level
      - add-query: query-investigator-level
  - id: query-discovery-level-3
    name: "Discoveries of 3rd Level"
    tags: [query]
    steps:
      - add-query: query-discovery-level
      - subtract: 2
      - at-least: 0
      - at-most: 1
  - id: query-discovery-level-4
    name: "Discoveries of 4th Level"
    tags: [query]
    steps:
      - add-query: query-discovery-level
      - subtract: 3
      - at-least: 0
      - at-most: 1
  - id: query-discovery-level-6
    name: "Discoveries of 6th Level"
    tags: [query]
    steps:
      - add-query: query-discovery-level
      - subtract: 5
      - at-least: 0
      - at-most: 1
  - id: query-discovery-level-8
    name: "Discoveries of 8th Level"
    tags: [query]
    steps:
      - add-query: query-discovery-level
      - subtract: 7
      - at-least: 0
      - at-most: 1
  - id: query-discovery-level-10
    name: "Discoveries of 10th Level"
    tags: [query]
    steps:
      - add-query: query-discovery-level
      - subtract: 9
      - at-least: 0
      - at-most: 1
  - id: query-discovery-level-12
    name: "Discoveries of 12th Level"
    tags: [query]
    steps:
      - add-query: query-discovery-level
      - subtract: 11
      - at-least: 0
      - at-most: 1
  - id: query-discovery-level-14
    name: "Discoveries of 14th Level"
    tags: [query]
    steps:
      - add-query: query-discovery-level
      - subtract: 13
      - at-least: 0
      - at-most: 1
  - id: query-discovery-level-16
    name: "Discoveries of 16th Level"
    tags: [query]
    steps:
      - add-query: query-discovery-level
      - subtract: 15
      - at-least: 0
      - at-most: 1
---

# Alchemist

_Class_

![[rangoric-art/pictures/class-default.png|300]]

- **Hit Die** d8
- **[[rangoric-srd/rules/Base Attack Bonus|Attack Bonus]]** 3/4
- **[[rangoric-srd/rules/Saving Throws|Good Saves]]** Fortitude, Reflex
- **Skill Points** 4 + Int
- **Alignment** Any

Whether secreted away in a smoky basement laboratory or gleefully experimenting in a well-respected school of magic, the alchemist is often regarded as being just as unstable, unpredictable, and dangerous as the concoctions he brews. While some creators of alchemical items content themselves with sedentary lives as merchants, providing tindertwigs and smokesticks, the true alchemist answers a deeper calling. Rather than cast magic like a spellcaster, the alchemist captures his own magic potential within liquids and extracts he creates, infusing his chemicals with virulent power to grant him impressive skill with poisons, explosives, and all manner of self-transformative magic.

**Role**: The alchemist's reputation is not softened by his exuberance (some would say dangerous recklessness) in perfecting his magical extracts and potion-like creations, infusing these substances with magic siphoned from his aura and using his own body as experimental stock. Nor is it mollified by the alchemist's almost gleeful passion for building explosive bombs and discovering strange new poisons and methods for their use. These traits, while making him a liability and risk for most civilized organizations and institutions of higher learning, seem to fit quite well with most adventuring groups.

## Class Skills

The alchemist’s class skills (and the key ability for each skill) are [[rangoric-srd/skills/Acrobatics|Acrobatics]] (Dex), [[rangoric-srd/skills/Alchemy|Alchemy]] (Int), [[rangoric-srd/skills/Arcana|Arcana]] (Int), [[rangoric-srd/skills/Emulation|Emulation]] (Cha), [[rangoric-srd/skills/Engineering|Engineering]] (Int), [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] (Wis), [[rangoric-srd/skills/Investigation|Investigation]] (Int), [[rangoric-srd/skills/Medicine|Medicine]] (Int), [[rangoric-srd/skills/Mysticism|Mysticism]] (Int), [[rangoric-srd/skills/Nature|Nature]] (Int), [[rangoric-srd/skills/Perception|Perception]] (Wis), and [[rangoric-srd/skills/Sleight of Hand|Sleight of Hand]] (Dex).

**Table: The Alchemist** ^table-the-alchemist

| Level | Special                                                 | Extracts per Day: 1st | Extracts per Day: 2nd | Extracts per Day: 3rd | Extracts per Day: 4th | Extracts per Day: 5th | Extracts per Day: 6th |
| ----- | ------------------------------------------------------- | --------------------- | --------------------- | --------------------- | --------------------- | --------------------- | --------------------- |
| 1st   | Alchemy, bomb 1d6, Brew Potion, mutagen, Throw Anything | 1                     | —                     | —                     | —                     | —                     | —                     |
| 2nd   | Discovery, poison resistance +2, poison use             | 2                     | —                     | —                     | —                     | —                     | —                     |
| 3rd   | Bomb 2d6, swift alchemy                                 | 3                     | —                     | —                     | —                     | —                     | —                     |
| 4th   | Discovery                                               | 3                     | 1                     | —                     | —                     | —                     | —                     |
| 5th   | Bomb 3d6, poison resistance +4                          | 4                     | 2                     | —                     | —                     | —                     | —                     |
| 6th   | Discovery, swift poisoning                              | 4                     | 3                     | —                     | —                     | —                     | —                     |
| 7th   | Bomb 4d6                                                | 4                     | 3                     | 1                     | —                     | —                     | —                     |
| 8th   | Discovery, poison resistance +6                         | 4                     | 4                     | 2                     | —                     | —                     | —                     |
| 9th   | Bomb 5d6                                                | 5                     | 4                     | 3                     | —                     | —                     | —                     |
| 10th  | Discovery, poison immunity                              | 5                     | 4                     | 3                     | 1                     | —                     | —                     |
| 11th  | Bomb 6d6                                                | 5                     | 4                     | 4                     | 2                     | —                     | —                     |
| 12th  | Discovery                                               | 5                     | 5                     | 4                     | 3                     | —                     | —                     |
| 13th  | Bomb 7d6                                                | 5                     | 5                     | 4                     | 3                     | 1                     | —                     |
| 14th  | Discovery, persistent mutagen                           | 5                     | 5                     | 4                     | 4                     | 2                     | —                     |
| 15th  | Bomb 8d6                                                | 5                     | 5                     | 5                     | 4                     | 3                     | —                     |
| 16th  | Discovery                                               | 5                     | 5                     | 5                     | 4                     | 3                     | 1                     |
| 17th  | Bomb 9d6                                                | 5                     | 5                     | 5                     | 4                     | 4                     | 2                     |
| 18th  | Discovery, instant alchemy                              | 5                     | 5                     | 5                     | 5                     | 4                     | 3                     |
| 19th  | Bomb 10d6                                               | 5                     | 5                     | 5                     | 5                     | 5                     | 4                     |
| 20th  | Grand discovery                                         | 5                     | 5                     | 5                     | 5                     | 5                     | 5                     |

## Class Features

All of the following are class features of the alchemist.

**Weapon and Armor Proficiency**: Alchemists are proficient with all simple weapons and bombs. They are also proficient with light armor, but not with shields. ^alchemist-proficiency

**Alchemy (Su)**: Alchemists are not only masters of creating mundane alchemical substances such as alchemist’s fire and smokesticks, but also of fashioning magical potion-like extracts in which they can store spell effects. In effect, an alchemist prepares his spells by mixing ingredients into a number of extracts, and then “casts” his spells by drinking the extract. When an alchemist creates an extract or bomb, he infuses the concoction with a tiny fraction of his own magical power—this enables the creation of powerful effects, but also binds the effects to the creator. ^alchemist-alchemy

When using [[rangoric-srd/skills/Alchemy|Alchemy]] to create an alchemical item, an alchemist gains a competence bonus equal to his class level on the Alchemy check. In addition, an alchemist can use Alchemy to identify potions as if using _[[rangoric-srd/spells/Detect Magic|detect magic]]_. He must hold the potion for 1 round to make such a check. ^alchemist-alchemy-2

An alchemist can create three special types of magical items—extracts, bombs, and mutagens. Bombs are explosive splash weapons, and mutagens are transformative elixirs that the alchemist drinks to enhance his physical abilities—both of these are detailed in their own sections below. ^alchemist-alchemy-3

Extracts are the most varied of the three. In many ways, they behave like spells in potion form, and as such their effects can be dispelled by effects like _[[rangoric-srd/spells/Dispel Magic|dispel magic]]_ using the alchemist’s spellcasting level as the caster level. Unlike potions, though, extracts can have powerful effects and duplicate spells that a potion normally could not. ^alchemist-alchemy-4

An alchemist can create only a certain number of extracts of each level per day. His base daily allotment of extracts is given on [[rangoric-srd/classes/Alchemist#^table-the-alchemist|Table: The Alchemist]]. In addition, he receives bonus extracts per day if he has a high Intelligence score, in the same way a wizard receives bonus spells per day. ^alchemist-alchemy-5

When an alchemist mixes an extract, he infuses the chemicals and reagents in the extract with magic siphoned from his own magical aura. An extract immediately becomes inert if it leaves the alchemist’s possession, reactivating as soon as it returns to his keeping—an alchemist cannot normally pass out his extracts for allies to use (but see the [[rangoric-srd/class-options/discoveries/Infusion (Discovery)|infusion]] discovery). An extract, once created, remains potent for 1 day before losing its magic, so an alchemist must re-prepare his extracts every day. Mixing an extract takes 1 minute of work—most alchemists prepare many extracts at the start of the day or just before going on an adventure, but it’s not uncommon for an alchemist to keep some (or even all) of his daily extract slots open so that he can prepare extracts in the field as needed. ^alchemist-alchemy-6

Although the alchemist doesn’t actually cast spells, he does have a formulae list that determines what extracts he can create. An alchemist can utilize spell-trigger items if the spell appears on his formulae list, but not spell-completion items (unless he uses [[rangoric-srd/skills/Emulation|Emulation]] to do so). An extract is “cast” by drinking it, as if imbibing a potion—the effects of an extract exactly duplicate the spell upon which its formula is based, save that the spell always affects only the drinking alchemist. An alchemist can draw and drink an extract as a standard action. The alchemist uses his alchemist [[rangoric-srd/spells/Magic Overview#^spellcasting-level|spellcasting level]] as the caster level to determine any effect based on caster level. ^alchemist-alchemy-7

Creating extracts consumes raw materials, but the cost of these materials is insignificant—comparable to the valueless material components of most spells. If a spell normally has a costly material component, that component is expended during the consumption of that particular extract. Extracts cannot be made from spells that have focus requirements (alchemist extracts that duplicate divine spells never have a divine focus requirement). ^alchemist-alchemy-8

An alchemist can prepare an extract of any formula he knows. To learn or use an extract, an alchemist must have an Intelligence score equal to at least 10 + the extract’s level. The attack bonus of an alchemist’s extract is the extract level + the alchemist’s Intelligence modifier. ^alchemist-alchemy-9

An alchemist may know any number of formulae. He stores his formulae in a special tome called a formula book. He must refer to this book whenever he prepares an extract but not when he consumes it. An alchemist begins play with two 1st-level formulae of his choice, plus a number of additional formulae equal to his Intelligence modifier. At each new alchemist level, he gains one new formula of any level that he can create. An alchemist can also add formulae to his book just like a wizard adds spells to his spellbook, using the same costs, pages, and time requirements. An alchemist can study a wizard’s spellbook to learn any formula that is equivalent to a spell the spellbook contains. A wizard, however, cannot learn spells from a formula book. An alchemist does not need to decipher arcane writings before copying them. For prerequisites, such as those of feats and prestige classes, an alchemist’s extracts count as spells and his alchemist spellcasting level as his caster level. ^alchemist-alchemy-10

**Bomb (Su)**: In addition to magical extracts, alchemists are adept at swiftly mixing various volatile chemicals and infusing them with their magical reserves to create powerful bombs that they can hurl at their enemies. An alchemist can use a number of bombs each day equal to his class level + his Intelligence modifier. Bombs are unstable, and if not used in the round they are created, they degrade and become inert—their method of creation prevents large volumes of explosive material from being created and stored. In order to create a bomb, the alchemist must use a small vial containing an ounce of liquid catalyst—the alchemist can create this liquid catalyst from small amounts of chemicals from an alchemy lab, and these supplies can be readily refilled in the same manner as a spellcaster’s component pouch. Most alchemists create a number of catalyst vials at the start of the day equal to the total number of bombs they can create in that day—once created, a catalyst vial remains usable by the alchemist for years. ^alchemist-bomb

Drawing the components of, creating, and throwing a bomb requires a standard action that provokes an attack of opportunity. Thrown bombs have a range of 20 feet and use the [[rangoric-srd/combat/Combat Special Attacks#Throw Splash Weapon|Throw Splash Weapon]] special attack. Bombs are considered weapons and can be selected using feats such as [[rangoric-srd/feats/Point Blank Shot|Point-Blank Shot]] and [[rangoric-srd/feats/Weapon Focus|Weapon Focus]]. On a direct hit, an alchemist’s bomb inflicts 1d6 points of fire damage + additional damage equal to the alchemist’s Intelligence modifier. The damage of an alchemist’s bomb increases by 1d6 points at every odd-numbered alchemist level (this bonus damage is not multiplied on a critical hit or by using feats such as [[rangoric-srd/feats/Vital Strike|Vital Strike]]). Splash damage from an alchemist bomb is always equal to the bomb’s minimum damage (so if the bomb would deal 2d6+4 points of fire damage on a direct hit, its splash damage would be 6 points of fire damage). The splash attacks the Reflex of those caught in it, its attack bonus 1/2 the alchemist’s level + the alchemist’s Intelligence modifier, and deals half damage on a miss. ^alchemist-bomb-2

Alchemists can learn new types of bombs as discoveries (see the [[rangoric-srd/classes/Alchemist#^alchemist-discovery|Discovery]] ability) as they level up. An alchemist’s bomb, like an extract, becomes inert if used or carried by anyone else. ^alchemist-bomb-3

**Brew Potion (Ex)**: At 1st level, alchemists receive [[rangoric-srd/feats/Brew Potion|Brew Potion]] as a bonus feat. An alchemist can brew potions of any formulae he knows (up to 3rd level), using his alchemist spellcasting level as his caster level. The spell must be one that can be made into a potion. The alchemist does not need to meet the prerequisites for this feat. ^alchemist-brew-potion

**Mutagen (Su)**: At 1st level, an alchemist discovers how to create a mutagen that he can imbibe in order to heighten his physical prowess at the cost of his personality. It takes 1 hour to brew a dose of mutagen, and once brewed, it remains potent until used. An alchemist can only maintain one dose of mutagen at a time—if he brews a second dose, any existing mutagen becomes inert. As with an extract or bomb, a mutagen that is not in an alchemist’s possession becomes inert until an alchemist picks it up again. ^alchemist-mutagen

When an alchemist brews a mutagen, he selects one physical ability score—either Strength, Dexterity, or Constitution. It’s a standard action to drink a mutagen. Upon being imbibed, the mutagen causes the alchemist to grow bulkier and more bestial, granting him a +2 natural armor bonus and a +4 alchemical bonus to the selected ability score for 10 minutes per alchemist level. In addition, while the mutagen is in effect, the alchemist takes a –2 penalty to one of his mental ability scores. If the mutagen enhances his Strength, it applies a penalty to his Intelligence. If it enhances his Dexterity, it applies a penalty to his Wisdom. If it enhances his Constitution, it applies a penalty to his Charisma. ^alchemist-mutagen-2

A mutagen attacks the Fortitude of a non-alchemist who drinks it, its attack bonus 1/2 the alchemist’s level + the alchemist’s Intelligence modifier, and on a hit the drinker becomes [[rangoric-srd/rules/conditions/Nauseated (Condition)|nauseated]] for 1 hour—a non-alchemist can never gain the benefit of a mutagen, but an alchemist can gain the effects of another alchemist’s mutagen if he drinks it. (Although if the other alchemist creates a different mutagen, the effects of the “stolen” mutagen immediately cease.) The effects of a mutagen do not stack. Whenever an alchemist drinks a mutagen, the effects of any previous mutagen immediately end. ^alchemist-mutagen-3

**Throw Anything (Ex)**: All alchemists gain the [[rangoric-srd/feats/Throw Anything|Throw Anything]] feat as a bonus feat at 1st level. An alchemist adds his Intelligence modifier to damage done with splash weapons, including the splash damage if any. This bonus damage is already included in the bomb class feature. ^alchemist-throw-anything

**Discovery (Su)**: At 2nd level, and then again every 2 levels thereafter (up to 18th level), an alchemist makes an incredible alchemical discovery. Unless otherwise noted, an alchemist cannot select an individual discovery more than once. Some discoveries can only be made if the alchemist has met certain prerequisites first, such as uncovering other discoveries. Discoveries that modify bombs that are marked with an asterisk (\*) do not stack. Only one such discovery can be applied to an individual bomb. The attack bonus of any attack against a defense called for by a discovery is 1/2 the alchemist’s level + the alchemist’s Intelligence modifier. ^alchemist-discovery

The discoveries are listed in [[rangoric-srd/class-options/discoveries/Discoveries|Discoveries]], one note each: 83, grouped by minimum level, 23 of them marked \* as bomb discoveries that don’t stack. A few are open only to one ancestry’s alchemists.

**Poison Resistance (Ex)**: At 2nd level, an alchemist gains a +2 bonus on all defenses against [[rangoric-srd/rules/Afflictions#Poison|poison]]. This bonus increases to +4 at 5th level, and then again to +6 at 8th level. At 10th level, an alchemist becomes completely immune to poison. ^alchemist-poison-resistance

**Poison Use (Ex)**: Starting at 2nd level, an alchemist has [[rangoric-srd/rules/Afflictions#^poison-use|poison use]]. ^alchemist-poison-use

**Swift Alchemy (Ex)**: At 3rd level, an alchemist can create alchemical items with astounding speed. It takes an alchemist half the normal amount of time to create alchemical items, and he can apply poison to a weapon as a move action. ^alchemist-swift-alchemy

**Swift Poisoning (Ex)**: At 6th level, an alchemist can apply a dose of poison to a weapon as a swift action. ^alchemist-swift-poisoning

**Persistent Mutagen (Su)**: At 14th level, the effects of a mutagen last for 1 hour per level. ^alchemist-persistent-mutagen

**Instant Alchemy (Ex)**: At 18th level, an alchemist can create alchemical items with almost supernatural speed. He can create any alchemical item as a full action if he succeeds at the [[rangoric-srd/skills/Alchemy|Alchemy]] check and has the appropriate resources at hand to fund the creation. He can apply poison to a weapon as an immediate action. ^alchemist-instant-alchemy

**Grand Discovery (Su)**: At 20th level, the alchemist makes a grand discovery. He immediately learns two normal discoveries, but also learns a third discovery chosen from the list below, representing a truly astounding alchemical breakthrough of significant import. For many alchemists, the promise of one of these grand discoveries is the primary goal of their experiments and hard work. ^alchemist-grand-discovery

![[rangoric-srd/class-options/discoveries/Awakened Intellect (Grand Discovery)]]

![[rangoric-srd/class-options/discoveries/Eternal Youth (Grand Discovery)]]

![[rangoric-srd/class-options/discoveries/Fast Healing (Grand Discovery)]]

![[rangoric-srd/class-options/discoveries/Philosopher’s Stone (Grand Discovery)]]

![[rangoric-srd/class-options/discoveries/Poison Touch (Grand Discovery)]]

![[rangoric-srd/class-options/discoveries/True Mutagen (Grand Discovery)]]

**Archetypes**: An alchemist can take one or more [[rangoric-srd/class-options/archetypes/Archetypes|archetypes]], which replace some of the class features above with others. The alchemist’s archetypes, with what each replaces: ^alchemist-archetypes

![[rangoric-srd/class-options/archetypes/Archetypes Index.base#Alchemist]]

**Class Bonuses**: Members of some ancestries gain a [[rangoric-srd/ancestries/PC Ancestries#^class-bonuses|class bonus]] for each level they have in this class. The alchemist’s class bonuses, by ancestry: ^alchemist-class-bonuses

![[rangoric-srd/ancestries/class-bonuses/Class Bonuses.base#Alchemist]]

**Alchemist Formulae**: Alchemists gain access to a variety of formulae, allowing them to make extracts of the spells on the [[rangoric-srd/spells/Alchemist Formula List|alchemist formula list]]. ^alchemist-formulae
