---
srd-type: "class"
section: "Classes"
alignment: "Any"
hit-die: "d8"
bab: medium
fort: poor
ref: good
will: good
skill-points: "6 + Int modifier"
status: draft
pi-review: 2026-11-17
decks:
  - id: mesmerist-spellcasting-level
    name: "Spellcasting"
    capacity:
      - tag: spellcasting/mesmerist
        value: 1
  - id: mesmerist-features
    name: "Class Features"
    cards: [hit-die-d8, bab-medium, fortitude-poor, reflex-good, will-good, skill-points-6, mesmerist-level-point]
  - id: mesmerist-trick-slot
    name: "Mesmerist Trick"
    capacity:
      - tag: option-type/mesmerist-trick
        value: 1
      - tag: mesmerist-trick-level/12
        value: 0
  - id: mesmerist-masterful-trick-slot
    name: "Trick or Masterful Trick"
    capacity:
      - tag: option-type/mesmerist-trick
        value: 1
  - id: mesmerist-bold-stare
    name: "Bold Stare"
    capacity:
      - tag: option-type/bold-stare
        value: 1
  - id: mesmerist-spell-levels
    name: "Spell Levels"
    cards: [mesmerist-spells-0, mesmerist-spells-1, mesmerist-spells-2, mesmerist-spells-3, mesmerist-spells-4, mesmerist-spells-5, mesmerist-spells-6]
cards:
  - id: mesmerist-spellcasting
    name: "Mesmerist Spellcasting"
    tags: [spellcasting, spellcasting/mesmerist, spellcasting-ability/charisma, spell-type/psychic, unique, abstract]
    effects:
      - on: Mesmerist Caster Level
        type: levels
        magnitude: 1
      - override: query-mesmerist-caster-level
      - override: query-mesmerist-caster-level-for
      - override: query-mesmerist-casts-spell-level
      - override: query-mesmerist-on-spell-list
  - id: query-mesmerist-caster-level
    name: "Mesmerist Caster Level"
    tags: [query]
    overrides: query-caster-level
    steps:
      - add-value: [Mesmerist Caster Level, Caster Level]
        best-of: [alchemical, competence, enhancement, inherent, insight, luck, morale, profane, sacred, trait]
        sum-of: [levels, ancestry, circumstance, untyped, penalty]
      - add-query: query-negative-level-penalty
      - at-least: 0
  - id: query-mesmerist-caster-level-for
    name: "Mesmerist Caster Level For"
    tags: [query]
    overrides: query-caster-level-for
    params: [casting]
    steps:
      - count-cards-by-tags: [spellcasting/mesmerist, $casting]
      - at-most: 1
      - multiply-query: query-mesmerist-caster-level
  - id: query-mesmerist-casts-spell-level
    name: "Mesmerist Casts Spell Level"
    tags: [query]
    overrides: query-casts-spell-level
    params: [casting, spell-level]
    steps:
      - count-cards-by-tags: [spellcasting/mesmerist, $casting]
      - at-most: 1
      - multiply-query: query-spell-level-reached
        query-params:
          highest-spell-level: Mesmerist Highest Spell Level
          lowest-spell-level: 0
          spell-level: $spell-level
      - multiply-query: query-spell-level-score-met
        query-params:
          class: spellcasting/mesmerist
          ability-for: spellcasting-ability-for/mesmerist
          spell-level: $spell-level
  - id: query-mesmerist-on-spell-list
    name: "Mesmerist On Spell List"
    tags: [query]
    overrides: query-on-spell-list
    params: [casting]
    steps:
      - count-subject-tags: spell-level/mesmerist-0
      - count-subject-tags: spell-level/mesmerist-1
      - count-subject-tags: spell-level/mesmerist-2
      - count-subject-tags: spell-level/mesmerist-3
      - count-subject-tags: spell-level/mesmerist-4
      - count-subject-tags: spell-level/mesmerist-5
      - count-subject-tags: spell-level/mesmerist-6
      - at-most: 1
      - multiply-query: query-casts-as
        query-params:
          class: spellcasting/mesmerist
          casting: $casting
  - id: mesmerist-spellcasting-1
    base: mesmerist-spellcasting
    name: "Mesmerist Spellcasting 1"
    decks: [mesmerist-spell-levels]
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/mesmerist
        minimum: 1
    effects:
      - on: Mesmerist Highest Spell Level
        type: base
        magnitude: 1
      - on: Mesmerist Spells per Day (1st)
        type: base
        magnitude: 1
      - on: Mesmerist Spells Known (0)
        type: base
        magnitude: 4
      - on: Mesmerist Spells Known (1st)
        type: base
        magnitude: 2
  - id: mesmerist-spellcasting-2
    base: mesmerist-spellcasting
    name: "Mesmerist Spellcasting 2"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/mesmerist
        minimum: 1
    effects:
      - on: Mesmerist Spells per Day (1st)
        type: base
        magnitude: 2
      - on: Mesmerist Spells Known (0)
        type: base
        magnitude: 5
      - on: Mesmerist Spells Known (1st)
        type: base
        magnitude: 3
  - id: mesmerist-spellcasting-3
    base: mesmerist-spellcasting
    name: "Mesmerist Spellcasting 3"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/mesmerist
        minimum: 2
    effects:
      - on: Mesmerist Spells per Day (1st)
        type: base
        magnitude: 3
      - on: Mesmerist Spells Known (0)
        type: base
        magnitude: 6
      - on: Mesmerist Spells Known (1st)
        type: base
        magnitude: 4
  - id: mesmerist-spellcasting-4
    base: mesmerist-spellcasting
    name: "Mesmerist Spellcasting 4"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/mesmerist
        minimum: 3
    effects:
      - on: Mesmerist Highest Spell Level
        type: base
        magnitude: 2
      - on: Mesmerist Spells per Day (2nd)
        type: base
        magnitude: 1
      - on: Mesmerist Spells Known (2nd)
        type: base
        magnitude: 2
  - id: mesmerist-spellcasting-5
    base: mesmerist-spellcasting
    name: "Mesmerist Spellcasting 5"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/mesmerist
        minimum: 4
    effects:
      - on: Mesmerist Spells per Day (1st)
        type: base
        magnitude: 4
      - on: Mesmerist Spells per Day (2nd)
        type: base
        magnitude: 2
      - on: Mesmerist Spells Known (2nd)
        type: base
        magnitude: 3
  - id: mesmerist-spellcasting-6
    base: mesmerist-spellcasting
    name: "Mesmerist Spellcasting 6"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/mesmerist
        minimum: 5
    effects:
      - on: Mesmerist Spells per Day (2nd)
        type: base
        magnitude: 3
      - on: Mesmerist Spells Known (2nd)
        type: base
        magnitude: 4
  - id: mesmerist-spellcasting-7
    base: mesmerist-spellcasting
    name: "Mesmerist Spellcasting 7"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/mesmerist
        minimum: 6
    effects:
      - on: Mesmerist Highest Spell Level
        type: base
        magnitude: 3
      - on: Mesmerist Spells per Day (3rd)
        type: base
        magnitude: 1
      - on: Mesmerist Spells Known (1st)
        type: base
        magnitude: 5
      - on: Mesmerist Spells Known (3rd)
        type: base
        magnitude: 2
  - id: mesmerist-spellcasting-8
    base: mesmerist-spellcasting
    name: "Mesmerist Spellcasting 8"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/mesmerist
        minimum: 7
    effects:
      - on: Mesmerist Spells per Day (2nd)
        type: base
        magnitude: 4
      - on: Mesmerist Spells per Day (3rd)
        type: base
        magnitude: 2
      - on: Mesmerist Spells Known (3rd)
        type: base
        magnitude: 3
  - id: mesmerist-spellcasting-9
    base: mesmerist-spellcasting
    name: "Mesmerist Spellcasting 9"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/mesmerist
        minimum: 8
    effects:
      - on: Mesmerist Spells per Day (1st)
        type: base
        magnitude: 5
      - on: Mesmerist Spells per Day (3rd)
        type: base
        magnitude: 3
      - on: Mesmerist Spells Known (3rd)
        type: base
        magnitude: 4
  - id: mesmerist-spellcasting-10
    base: mesmerist-spellcasting
    name: "Mesmerist Spellcasting 10"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/mesmerist
        minimum: 9
    effects:
      - on: Mesmerist Highest Spell Level
        type: base
        magnitude: 4
      - on: Mesmerist Spells per Day (4th)
        type: base
        magnitude: 1
      - on: Mesmerist Spells Known (2nd)
        type: base
        magnitude: 5
      - on: Mesmerist Spells Known (4th)
        type: base
        magnitude: 2
  - id: mesmerist-spellcasting-11
    base: mesmerist-spellcasting
    name: "Mesmerist Spellcasting 11"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/mesmerist
        minimum: 10
    effects:
      - on: Mesmerist Spells per Day (3rd)
        type: base
        magnitude: 4
      - on: Mesmerist Spells per Day (4th)
        type: base
        magnitude: 2
      - on: Mesmerist Spells Known (1st)
        type: base
        magnitude: 6
      - on: Mesmerist Spells Known (4th)
        type: base
        magnitude: 3
  - id: mesmerist-spellcasting-12
    base: mesmerist-spellcasting
    name: "Mesmerist Spellcasting 12"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/mesmerist
        minimum: 11
    effects:
      - on: Mesmerist Spells per Day (2nd)
        type: base
        magnitude: 5
      - on: Mesmerist Spells per Day (4th)
        type: base
        magnitude: 3
      - on: Mesmerist Spells Known (4th)
        type: base
        magnitude: 4
  - id: mesmerist-spellcasting-13
    base: mesmerist-spellcasting
    name: "Mesmerist Spellcasting 13"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/mesmerist
        minimum: 12
    effects:
      - on: Mesmerist Highest Spell Level
        type: base
        magnitude: 5
      - on: Mesmerist Spells per Day (5th)
        type: base
        magnitude: 1
      - on: Mesmerist Spells Known (3rd)
        type: base
        magnitude: 5
      - on: Mesmerist Spells Known (5th)
        type: base
        magnitude: 2
  - id: mesmerist-spellcasting-14
    base: mesmerist-spellcasting
    name: "Mesmerist Spellcasting 14"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/mesmerist
        minimum: 13
    effects:
      - on: Mesmerist Spells per Day (4th)
        type: base
        magnitude: 4
      - on: Mesmerist Spells per Day (5th)
        type: base
        magnitude: 2
      - on: Mesmerist Spells Known (2nd)
        type: base
        magnitude: 6
      - on: Mesmerist Spells Known (5th)
        type: base
        magnitude: 3
  - id: mesmerist-spellcasting-15
    base: mesmerist-spellcasting
    name: "Mesmerist Spellcasting 15"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/mesmerist
        minimum: 14
    effects:
      - on: Mesmerist Spells per Day (3rd)
        type: base
        magnitude: 5
      - on: Mesmerist Spells per Day (5th)
        type: base
        magnitude: 3
      - on: Mesmerist Spells Known (5th)
        type: base
        magnitude: 4
  - id: mesmerist-spellcasting-16
    base: mesmerist-spellcasting
    name: "Mesmerist Spellcasting 16"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/mesmerist
        minimum: 15
    effects:
      - on: Mesmerist Highest Spell Level
        type: base
        magnitude: 6
      - on: Mesmerist Spells per Day (6th)
        type: base
        magnitude: 1
      - on: Mesmerist Spells Known (4th)
        type: base
        magnitude: 5
      - on: Mesmerist Spells Known (6th)
        type: base
        magnitude: 2
  - id: mesmerist-spellcasting-17
    base: mesmerist-spellcasting
    name: "Mesmerist Spellcasting 17"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/mesmerist
        minimum: 16
    effects:
      - on: Mesmerist Spells per Day (5th)
        type: base
        magnitude: 4
      - on: Mesmerist Spells per Day (6th)
        type: base
        magnitude: 2
      - on: Mesmerist Spells Known (3rd)
        type: base
        magnitude: 6
      - on: Mesmerist Spells Known (6th)
        type: base
        magnitude: 3
  - id: mesmerist-spellcasting-18
    base: mesmerist-spellcasting
    name: "Mesmerist Spellcasting 18"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/mesmerist
        minimum: 17
    effects:
      - on: Mesmerist Spells per Day (4th)
        type: base
        magnitude: 5
      - on: Mesmerist Spells per Day (6th)
        type: base
        magnitude: 3
      - on: Mesmerist Spells Known (6th)
        type: base
        magnitude: 4
  - id: mesmerist-spellcasting-19
    base: mesmerist-spellcasting
    name: "Mesmerist Spellcasting 19"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/mesmerist
        minimum: 18
    effects:
      - on: Mesmerist Spells per Day (5th)
        type: base
        magnitude: 5
      - on: Mesmerist Spells per Day (6th)
        type: base
        magnitude: 4
      - on: Mesmerist Spells Known (5th)
        type: base
        magnitude: 5
  - id: mesmerist-spellcasting-20
    base: mesmerist-spellcasting
    name: "Mesmerist Spellcasting 20"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/mesmerist
        minimum: 19
    effects:
      - on: Mesmerist Spells per Day (6th)
        type: base
        magnitude: 5
      - on: Mesmerist Spells Known (4th)
        type: base
        magnitude: 6
      - on: Mesmerist Spells Known (6th)
        type: base
        magnitude: 5
  - id: mesmerist-level-0
    name: "Mesmerist"
    tags: [class-level, class-level/mesmerist, level-slot, abstract, unique]
    decks: [mesmerist-features, mesmerist-spellcasting-level]
  - id: mesmerist-level-1
    base: mesmerist-level-0
    name: "Mesmerist 1"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/mesmerist
        maximum: 0
        as-of: levels
    decks:
      - id: mesmerist-features
        cards: [reflex-good-bonus, will-good-bonus, mesmerist-consummate-liar, mesmerist-hypnotic-stare, mesmerist-knacks, mesmerist-tricks, mesmerist-painful-stare]
      - id: mesmerist-class-skills
        name: "Class Skills"
        cards: [class-skill-arcana, class-skill-deception, class-skill-dungeoneering, class-skill-emulation, class-skill-escape-artist, class-skill-imitation, class-skill-intimidation, class-skill-investigation, class-skill-mysticism, class-skill-perception, class-skill-persuasion, class-skill-sense-motive, class-skill-sleight-of-hand, class-skill-society, class-skill-stealth, class-skill-theology]
      - id: proficiencies
        name: "Proficiencies"
        cards: [simple-weapon-proficiency, weapon-proficiency-hand-crossbow, weapon-proficiency-sap, weapon-proficiency-sword-cane, weapon-proficiency-whip, armor-proficiency-light]
      - mesmerist-trick-slot
  - id: mesmerist-level-2
    base: mesmerist-level-0
    name: "Mesmerist 2"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/mesmerist
        minimum: 1
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/mesmerist
        maximum: 1
        as-of: levels
    decks:
      - mesmerist-trick-slot
      - id: mesmerist-features
        cards: [mesmerist-towering-ego]
  - id: mesmerist-level-3
    base: mesmerist-level-0
    name: "Mesmerist 3"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/mesmerist
        minimum: 2
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/mesmerist
        maximum: 2
        as-of: levels
    decks:
      - mesmerist-bold-stare
      - id: mesmerist-features
        cards: [mesmerist-touch-treatment]
  - id: mesmerist-level-4
    base: mesmerist-level-0
    name: "Mesmerist 4"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/mesmerist
        minimum: 3
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/mesmerist
        maximum: 3
        as-of: levels
    decks:
      - mesmerist-trick-slot
  - id: mesmerist-level-5
    base: mesmerist-level-0
    name: "Mesmerist 5"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/mesmerist
        minimum: 4
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/mesmerist
        maximum: 4
        as-of: levels
    decks:
      - id: mesmerist-features
        cards: [mesmerist-manifold-tricks, mesmerist-mental-potency]
  - id: mesmerist-level-6
    base: mesmerist-level-0
    name: "Mesmerist 6"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/mesmerist
        minimum: 5
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/mesmerist
        maximum: 5
        as-of: levels
    decks:
      - mesmerist-trick-slot
  - id: mesmerist-level-7
    base: mesmerist-level-0
    name: "Mesmerist 7"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/mesmerist
        minimum: 6
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/mesmerist
        maximum: 6
        as-of: levels
    decks:
      - mesmerist-bold-stare
  - id: mesmerist-level-8
    base: mesmerist-level-0
    name: "Mesmerist 8"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/mesmerist
        minimum: 7
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/mesmerist
        maximum: 7
        as-of: levels
    decks:
      - mesmerist-trick-slot
  - id: mesmerist-level-9
    base: mesmerist-level-0
    name: "Mesmerist 9"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/mesmerist
        minimum: 8
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/mesmerist
        maximum: 8
        as-of: levels
  - id: mesmerist-level-10
    base: mesmerist-level-0
    name: "Mesmerist 10"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/mesmerist
        minimum: 9
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/mesmerist
        maximum: 9
        as-of: levels
    decks:
      - mesmerist-trick-slot
  - id: mesmerist-level-11
    base: mesmerist-level-0
    name: "Mesmerist 11"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/mesmerist
        minimum: 10
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/mesmerist
        maximum: 10
        as-of: levels
    decks:
      - mesmerist-bold-stare
      - id: mesmerist-features
        cards: [mesmerist-glib-lie]
  - id: mesmerist-level-12
    base: mesmerist-level-0
    name: "Mesmerist 12"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/mesmerist
        minimum: 11
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/mesmerist
        maximum: 11
        as-of: levels
    decks:
      - mesmerist-masterful-trick-slot
      - id: mesmerist-features
        cards: [mesmerist-masterful-tricks]
  - id: mesmerist-level-13
    base: mesmerist-level-0
    name: "Mesmerist 13"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/mesmerist
        minimum: 12
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/mesmerist
        maximum: 12
        as-of: levels
  - id: mesmerist-level-14
    base: mesmerist-level-0
    name: "Mesmerist 14"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/mesmerist
        minimum: 13
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/mesmerist
        maximum: 13
        as-of: levels
    decks:
      - mesmerist-masterful-trick-slot
  - id: mesmerist-level-15
    base: mesmerist-level-0
    name: "Mesmerist 15"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/mesmerist
        minimum: 14
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/mesmerist
        maximum: 14
        as-of: levels
    decks:
      - mesmerist-bold-stare
  - id: mesmerist-level-16
    base: mesmerist-level-0
    name: "Mesmerist 16"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/mesmerist
        minimum: 15
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/mesmerist
        maximum: 15
        as-of: levels
    decks:
      - mesmerist-masterful-trick-slot
  - id: mesmerist-level-17
    base: mesmerist-level-0
    name: "Mesmerist 17"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/mesmerist
        minimum: 16
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/mesmerist
        maximum: 16
        as-of: levels
  - id: mesmerist-level-18
    base: mesmerist-level-0
    name: "Mesmerist 18"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/mesmerist
        minimum: 17
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/mesmerist
        maximum: 17
        as-of: levels
    decks:
      - mesmerist-masterful-trick-slot
  - id: mesmerist-level-19
    base: mesmerist-level-0
    name: "Mesmerist 19"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/mesmerist
        minimum: 18
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/mesmerist
        maximum: 18
        as-of: levels
    decks:
      - mesmerist-bold-stare
  - id: mesmerist-level-20
    base: mesmerist-level-0
    name: "Mesmerist 20"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/mesmerist
        minimum: 19
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/mesmerist
        maximum: 19
        as-of: levels
    decks:
      - mesmerist-masterful-trick-slot
      - id: mesmerist-features
        cards: [mesmerist-rule-minds]
  - id: mesmerist-level-point
    name: "Mesmerist Level +1"
    on: Mesmerist Level
    type: levels
    magnitude: 1
  - id: query-mesmerist-level
    name: "Mesmerist Level"
    tags: [query]
    steps:
      - add-value: Mesmerist Level
        sum-of: [levels]
  - id: mesmerist-consummate-liar
    name: "Consummate Liar"
    effects:
      - on: Deception
        type: untyped
        magnitude: 1
        conditional-when-query: query-mesmerist-level
        conditional-minimum: 1
      - on: Deception
        type: untyped
        magnitude: 1
        conditional-when-query: query-mesmerist-level
        conditional-minimum: 4
      - on: Deception
        type: untyped
        magnitude: 1
        conditional-when-query: query-mesmerist-level
        conditional-minimum: 6
      - on: Deception
        type: untyped
        magnitude: 1
        conditional-when-query: query-mesmerist-level
        conditional-minimum: 8
      - on: Deception
        type: untyped
        magnitude: 1
        conditional-when-query: query-mesmerist-level
        conditional-minimum: 10
      - on: Deception
        type: untyped
        magnitude: 1
        conditional-when-query: query-mesmerist-level
        conditional-minimum: 12
      - on: Deception
        type: untyped
        magnitude: 1
        conditional-when-query: query-mesmerist-level
        conditional-minimum: 14
      - on: Deception
        type: untyped
        magnitude: 1
        conditional-when-query: query-mesmerist-level
        conditional-minimum: 16
      - on: Deception
        type: untyped
        magnitude: 1
        conditional-when-query: query-mesmerist-level
        conditional-minimum: 18
      - on: Deception
        type: untyped
        magnitude: 1
        conditional-when-query: query-mesmerist-level
        conditional-minimum: 20
  - id: mesmerist-hypnotic-stare
    name: "Hypnotic Stare"
  - id: mesmerist-knacks
    name: "Knacks"
  - id: mesmerist-tricks
    name: "Mesmerist Tricks"
    tags: [mesmerist-trick-pool]
    scalars:
      - id: uses-spent
        max: query-mesmerist-tricks-per-day
  - id: mesmerist-painful-stare
    name: "Painful Stare"
  - id: mesmerist-towering-ego
    name: "Towering Ego"
    on: Charisma To Will
    type: base
    magnitude: 1
  - id: mesmerist-touch-treatment
    name: "Touch Treatment"
    tags: [touch-treatment-pool]
    scalars:
      - id: uses-spent
        max: query-mesmerist-touch-treatment-uses
  - id: mesmerist-manifold-tricks
    name: "Manifold Tricks"
  - id: mesmerist-mental-potency
    name: "Mental Potency"
  - id: mesmerist-glib-lie
    name: "Glib Lie"
  - id: mesmerist-masterful-tricks
    name: "Masterful Tricks"
  - id: mesmerist-rule-minds
    name: "Rule Minds"
  - id: query-charisma-to-will
    name: "Charisma Bonus to Will Defense"
    tags: [query]
    steps:
      - add-query: query-charisma-bonus
      - multiply-value: Charisma To Will
        best-of: [base]
  - id: query-mesmerist-tricks-per-day
    name: "Mesmerist Tricks per Day"
    tags: [query]
    steps:
      - add-query: query-mesmerist-level
      - divide: 2
      - at-least: 1
      - add-query: query-charisma-bonus
      - add-value: Mesmerist Trick Uses
        sum-of: [untyped]
  - id: query-mesmerist-trick-pool
    name: "Mesmerist Trick Pools"
    tags: [query]
    steps:
      - count-cards-by-tags: mesmerist-trick-pool
  - id: query-mesmerist-touch-treatment-uses
    name: "Touch Treatment Uses per Day"
    tags: [query]
    steps:
      - add: 3
      - add-query: query-charisma-modifier
      - add-value: Touch Treatment Uses
        sum-of: [untyped]
      - at-least: 0
  - id: query-touch-treatment-pool
    name: "Touch Treatment Pools"
    tags: [query]
    steps:
      - count-cards-by-tags: touch-treatment-pool
  - id: mesmerist-spells-0
    name: "Mesmerist Spells (0)"
    tags: [action]
    decks:
      - id: mesmerist-known-0
        name: "Known (0)"
        capacity:
          - tag: spell-level/mesmerist-0
            value: query-spells-known
            query-params:
              spells-known: Mesmerist Spells Known (0)
    do:
      - id: cast
        cast: mesmerist-known-0
        spell-levels:
          - level: 0
            tag: spell-level/mesmerist-0
        caster-level: query-mesmerist-caster-level
        query-params:
          class: spellcasting/mesmerist
          ability-for: spellcasting-ability-for/mesmerist
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
  - id: mesmerist-spells-1
    name: "Mesmerist Spells (1st)"
    tags: [action]
    decks:
      - id: mesmerist-known-1
        name: "Known (1st)"
        capacity:
          - tag: spell-level/mesmerist-1
            value: query-spells-known
            query-params:
              spells-known: Mesmerist Spells Known (1st)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/mesmerist
          ability-for: spellcasting-ability-for/mesmerist
          spells-per-day: Mesmerist Spells per Day (1st)
          highest-spell-level: Mesmerist Highest Spell Level
          spell-level: 1
    do:
      - id: cast
        cast: [mesmerist-known-0, mesmerist-known-1]
        spell-levels:
          - level: 0
            tag: spell-level/mesmerist-0
          - level: 1
            tag: spell-level/mesmerist-1
        caster-level: query-mesmerist-caster-level
        query-params:
          class: spellcasting/mesmerist
          ability-for: spellcasting-ability-for/mesmerist
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: spent
  - id: mesmerist-spells-2
    name: "Mesmerist Spells (2nd)"
    tags: [action]
    decks:
      - id: mesmerist-known-2
        name: "Known (2nd)"
        capacity:
          - tag: spell-level/mesmerist-2
            value: query-spells-known
            query-params:
              spells-known: Mesmerist Spells Known (2nd)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/mesmerist
          ability-for: spellcasting-ability-for/mesmerist
          spells-per-day: Mesmerist Spells per Day (2nd)
          highest-spell-level: Mesmerist Highest Spell Level
          spell-level: 2
    do:
      - id: cast
        cast: [mesmerist-known-0, mesmerist-known-1, mesmerist-known-2]
        spell-levels:
          - level: 0
            tag: spell-level/mesmerist-0
          - level: 1
            tag: spell-level/mesmerist-1
          - level: 2
            tag: spell-level/mesmerist-2
        caster-level: query-mesmerist-caster-level
        query-params:
          class: spellcasting/mesmerist
          ability-for: spellcasting-ability-for/mesmerist
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: spent
  - id: mesmerist-spells-3
    name: "Mesmerist Spells (3rd)"
    tags: [action]
    decks:
      - id: mesmerist-known-3
        name: "Known (3rd)"
        capacity:
          - tag: spell-level/mesmerist-3
            value: query-spells-known
            query-params:
              spells-known: Mesmerist Spells Known (3rd)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/mesmerist
          ability-for: spellcasting-ability-for/mesmerist
          spells-per-day: Mesmerist Spells per Day (3rd)
          highest-spell-level: Mesmerist Highest Spell Level
          spell-level: 3
    do:
      - id: cast
        cast: [mesmerist-known-0, mesmerist-known-1, mesmerist-known-2, mesmerist-known-3]
        spell-levels:
          - level: 0
            tag: spell-level/mesmerist-0
          - level: 1
            tag: spell-level/mesmerist-1
          - level: 2
            tag: spell-level/mesmerist-2
          - level: 3
            tag: spell-level/mesmerist-3
        caster-level: query-mesmerist-caster-level
        query-params:
          class: spellcasting/mesmerist
          ability-for: spellcasting-ability-for/mesmerist
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: spent
  - id: mesmerist-spells-4
    name: "Mesmerist Spells (4th)"
    tags: [action]
    decks:
      - id: mesmerist-known-4
        name: "Known (4th)"
        capacity:
          - tag: spell-level/mesmerist-4
            value: query-spells-known
            query-params:
              spells-known: Mesmerist Spells Known (4th)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/mesmerist
          ability-for: spellcasting-ability-for/mesmerist
          spells-per-day: Mesmerist Spells per Day (4th)
          highest-spell-level: Mesmerist Highest Spell Level
          spell-level: 4
    do:
      - id: cast
        cast: [mesmerist-known-0, mesmerist-known-1, mesmerist-known-2, mesmerist-known-3, mesmerist-known-4]
        spell-levels:
          - level: 0
            tag: spell-level/mesmerist-0
          - level: 1
            tag: spell-level/mesmerist-1
          - level: 2
            tag: spell-level/mesmerist-2
          - level: 3
            tag: spell-level/mesmerist-3
          - level: 4
            tag: spell-level/mesmerist-4
        caster-level: query-mesmerist-caster-level
        query-params:
          class: spellcasting/mesmerist
          ability-for: spellcasting-ability-for/mesmerist
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: spent
  - id: mesmerist-spells-5
    name: "Mesmerist Spells (5th)"
    tags: [action]
    decks:
      - id: mesmerist-known-5
        name: "Known (5th)"
        capacity:
          - tag: spell-level/mesmerist-5
            value: query-spells-known
            query-params:
              spells-known: Mesmerist Spells Known (5th)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/mesmerist
          ability-for: spellcasting-ability-for/mesmerist
          spells-per-day: Mesmerist Spells per Day (5th)
          highest-spell-level: Mesmerist Highest Spell Level
          spell-level: 5
    do:
      - id: cast
        cast: [mesmerist-known-0, mesmerist-known-1, mesmerist-known-2, mesmerist-known-3, mesmerist-known-4, mesmerist-known-5]
        spell-levels:
          - level: 0
            tag: spell-level/mesmerist-0
          - level: 1
            tag: spell-level/mesmerist-1
          - level: 2
            tag: spell-level/mesmerist-2
          - level: 3
            tag: spell-level/mesmerist-3
          - level: 4
            tag: spell-level/mesmerist-4
          - level: 5
            tag: spell-level/mesmerist-5
        caster-level: query-mesmerist-caster-level
        query-params:
          class: spellcasting/mesmerist
          ability-for: spellcasting-ability-for/mesmerist
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: spent
  - id: mesmerist-spells-6
    name: "Mesmerist Spells (6th)"
    tags: [action]
    decks:
      - id: mesmerist-known-6
        name: "Known (6th)"
        capacity:
          - tag: spell-level/mesmerist-6
            value: query-spells-known
            query-params:
              spells-known: Mesmerist Spells Known (6th)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/mesmerist
          ability-for: spellcasting-ability-for/mesmerist
          spells-per-day: Mesmerist Spells per Day (6th)
          highest-spell-level: Mesmerist Highest Spell Level
          spell-level: 6
    do:
      - id: cast
        cast: [mesmerist-known-0, mesmerist-known-1, mesmerist-known-2, mesmerist-known-3, mesmerist-known-4, mesmerist-known-5, mesmerist-known-6]
        spell-levels:
          - level: 0
            tag: spell-level/mesmerist-0
          - level: 1
            tag: spell-level/mesmerist-1
          - level: 2
            tag: spell-level/mesmerist-2
          - level: 3
            tag: spell-level/mesmerist-3
          - level: 4
            tag: spell-level/mesmerist-4
          - level: 5
            tag: spell-level/mesmerist-5
          - level: 6
            tag: spell-level/mesmerist-6
        caster-level: query-mesmerist-caster-level
        query-params:
          class: spellcasting/mesmerist
          ability-for: spellcasting-ability-for/mesmerist
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: spent
---

## Character Classes

### Mesmerist

Experts at charm and deceit, mesmerists compel others to heed their words and bend to their will. Psychic powers, primarily those of enchantment and illusion, give mesmerists the tools they need to manipulate others—usually for their own personal gain. The very gaze of a mesmerist can hypnotize someone into following his whims. Mesmerists frequently form cults of personality around themselves, and they develop skills and contingency plans in case their ploys are discovered. They draw their [[rangoric-srd/spells/Magic Overview#Psychic Magic|psychic magic]] from the Astral Plane, and many consider their minds to be conduits to enigmatic spaces others can’t comprehend.

**Role**: Mesmerists wield power over lesser minds, suppressing foes’ wills to weaken them. Priding themselves on their trickery and inventiveness, they also support their allies—and often themselves—with magical tricks, most of which offer protection. Their limited healing ability primarily provides temporary hit points, so mesmerists aren’t the strongest primary healers, but they can easily remove conditions that typically affect the mind.

**Alignment**: Any.

**Hit Die**: d8.

**[[rangoric-srd/rules/Base Attack Bonus|Base Attack Bonus]]**: Medium (3/4 per level).

**[[rangoric-srd/rules/Saving Throws|Saving Throws]]**: Good Reflex and Will, poor Fortitude.

###### Class Skills

The mesmerist’s class skills (and the key ability for each skill) are [[rangoric-srd/skills/Arcana|Arcana]] (Int), [[rangoric-srd/skills/Deception|Deception]] (Cha), [[rangoric-srd/skills/Dungeoneering|Dungeoneering]] (Int), [[rangoric-srd/skills/Emulation|Emulation]] (Cha), [[rangoric-srd/skills/Escape Artist|Escape Artist]] (Dex), [[rangoric-srd/skills/Imitation|Imitation]] (Cha), [[rangoric-srd/skills/Intimidation|Intimidation]] (Cha), [[rangoric-srd/skills/Investigation|Investigation]] (Int), [[rangoric-srd/skills/Mysticism|Mysticism]] (Int), [[rangoric-srd/skills/Perception|Perception]] (Wis), [[rangoric-srd/skills/Persuasion|Persuasion]] (Cha), [[rangoric-srd/skills/Sense Motive|Sense Motive]] (Wis), [[rangoric-srd/skills/Sleight of Hand|Sleight of Hand]] (Dex), [[rangoric-srd/skills/Society|Society]] (Int), [[rangoric-srd/skills/Stealth|Stealth]] (Dex), and [[rangoric-srd/skills/Theology|Theology]] (Int).

**Skill Points at Each Level**: 6 + Int modifier.

**Table: The Mesmerist** ^table-the-mesmerist

| Level | Special                                                                 | Spells per Day: 1st | Spells per Day: 2nd | Spells per Day: 3rd | Spells per Day: 4th | Spells per Day: 5th | Spells per Day: 6th |
| ----- | ----------------------------------------------------------------------- | ------------------- | ------------------- | ------------------- | ------------------- | ------------------- | ------------------- |
| 1st   | Consummate liar, hypnotic stare, knacks, mesmerist trick, painful stare | 1                   | —                   | —                   | —                   | —                   | —                   |
| 2nd   | Mesmerist trick, towering ego                                           | 2                   | —                   | —                   | —                   | —                   | —                   |
| 3rd   | Bold stare, touch treatment (minor)                                     | 3                   | —                   | —                   | —                   | —                   | —                   |
| 4th   | Mesmerist trick                                                         | 3                   | 1                   | —                   | —                   | —                   | —                   |
| 5th   | Manifold tricks (2), mental potency                                     | 4                   | 2                   | —                   | —                   | —                   | —                   |
| 6th   | Mesmerist trick, touch treatment (moderate)                             | 4                   | 3                   | —                   | —                   | —                   | —                   |
| 7th   | Bold stare                                                              | 4                   | 3                   | 1                   | —                   | —                   | —                   |
| 8th   | Hypnotic stare (–3), mesmerist trick                                    | 4                   | 4                   | 2                   | —                   | —                   | —                   |
| 9th   | Manifold tricks (3)                                                     | 5                   | 4                   | 3                   | —                   | —                   | —                   |
| 10th  | Mesmerist trick, touch treatment (greater)                              | 5                   | 4                   | 3                   | 1                   | —                   | —                   |
| 11th  | Bold stare, glib lie                                                    | 5                   | 4                   | 4                   | 2                   | —                   | —                   |
| 12th  | Masterful tricks, mesmerist trick                                       | 5                   | 5                   | 4                   | 3                   | —                   | —                   |
| 13th  | Manifold tricks (4)                                                     | 5                   | 5                   | 4                   | 3                   | 1                   | —                   |
| 14th  | Mesmerist trick, touch treatment (break enchantment)                    | 5                   | 5                   | 4                   | 4                   | 2                   | —                   |
| 15th  | Bold stare                                                              | 5                   | 5                   | 5                   | 4                   | 3                   | —                   |
| 16th  | Mesmerist trick                                                         | 5                   | 5                   | 5                   | 4                   | 3                   | 1                   |
| 17th  | Manifold tricks (5)                                                     | 5                   | 5                   | 5                   | 4                   | 4                   | 2                   |
| 18th  | Mesmerist trick                                                         | 5                   | 5                   | 5                   | 5                   | 4                   | 3                   |
| 19th  | Bold stare                                                              | 5                   | 5                   | 5                   | 5                   | 5                   | 4                   |
| 20th  | Mesmerist trick, rule minds                                             | 5                   | 5                   | 5                   | 5                   | 5                   | 5                   |

**Table: Mesmerist Spells Known** ^table-mesmerist-spells-known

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

All of the following are class features of the mesmerist.

**Weapon and Armor Proficiency**: A mesmerist is proficient with all simple weapons, plus the [[rangoric-srd/equipment/weapons/Hand Crossbow|hand crossbow]], [[rangoric-srd/equipment/weapons/Sap|sap]], [[rangoric-srd/equipment/weapons/Sword Cane|sword cane]], and [[rangoric-srd/equipment/weapons/Whip|whip]]. He is proficient with light armor, but not with shields. ^mesmerist-proficiency

**Spells**: A mesmerist casts [[rangoric-srd/spells/Magic Overview#Psychic Magic|psychic spells]] drawn from the [[rangoric-srd/spells/Mesmerist Spell List|mesmerist spell list]]. He can cast any spell he knows without preparing it ahead of time. To learn or cast a spell, a mesmerist must have a Charisma score equal to at least 10 + the spell’s level. The attack bonus of a mesmerist’s spell is equal to the spell’s level + the mesmerist’s Charisma modifier. ^mesmerist-spells

A mesmerist can cast only a certain number of spells of each spell level per day. His base daily spell allotment is given on [[rangoric-srd/classes/Mesmerist#^table-the-mesmerist|Table: The Mesmerist]]. In addition, he receives bonus spells per day if he has a high Charisma score.

The mesmerist’s selection of spells is limited. A mesmerist begins play knowing four 0-level spells and two 1st-level spells of the mesmerist’s choice. At each new mesmerist level, he learns one or more new spells, as indicated on [[rangoric-srd/classes/Mesmerist#^table-mesmerist-spells-known|Table: Mesmerist Spells Known]]. Unlike a mesmerist’s spells per day, the number of spells a mesmerist knows isn’t affected by his Charisma score; the numbers on Table: Mesmerist Spells Known are fixed.

At 5th level and every 3 levels thereafter, a mesmerist can choose to learn a new spell in place of one he already knows. In effect, the mesmerist loses the old spell in exchange for the new one. The new spell’s level must be the same as that of the spell being exchanged, and it must be at least 1 level lower than the highest-level mesmerist spell the mesmerist can cast. A mesmerist can swap only a single spell at any given level, and must choose whether or not to swap the spell at the same time that he gains new spells known for the level.

A mesmerist need not prepare his spells in advance. He can cast any mesmerist spell he knows at any time, assuming he has not yet used up his allotment of spells per day for the spell’s level.

**Consummate Liar**: A mesmerist adds 1/2 his mesmerist level (minimum 1) as a bonus on all [[rangoric-srd/skills/Deception|Deception]] checks. In addition, the mesmerist qualifies for the [[rangoric-srd/feats/Improved Feint|Improved Feint]] and [[rangoric-srd/feats/Greater Feint|Greater Feint]] feats, even if he doesn’t have [[rangoric-srd/feats/Combat Expertise|Combat Expertise]] or an Intelligence score of at least 13. He can also ignore Combat Expertise and an Intelligence score of 13 as prerequisites for other feats that require Improved Feint or Greater Feint. ^mesmerist-consummate-liar

**Hypnotic Stare (Su)**: A mesmerist can focus his stare on one creature within 30 feet as a swift action. That creature takes a –2 penalty on Will Defense. This penalty changes to –3 at 8th level. A mesmerist can maintain his stare against only one opponent at a time; it remains in effect until the mesmerist stares at a new target, the opponent dies, the opponent moves farther than 30 feet away, or the mesmerist falls unconscious or dies. The mesmerist can remove the memory of his stare from the target’s mind; the creature doesn’t remember that it was affected (nor does it realize that it is currently being affected) unless the mesmerist allows it. The hypnotic stare is a psychic effect, and relies more on the mesmerist’s focus than the target’s perception of his stare. It can’t be avoided in the same ways a gaze attack can. The mesmerist can use this ability even while blinded, but must succeed at a DC 20 [[rangoric-srd/rules/Concentration (Check)|concentration check]] to do so. Staring at a creature requires the mesmerist’s focus, so if he uses a gaze attack or similar ability, he must target the subject of his hypnotic stare or voluntarily end the stare. The penalties from multiple mesmerists’ stares don’t stack, nor do they stack with penalties from witches’ [[rangoric-srd/class-options/hexes/Evil Eye (Hex)|evil eye]] hexes. This is a mind-affecting effect. ^mesmerist-hypnotic-stare

**Knacks**: Mesmerists learn a number of knacks, or 0-level spells, as noted on Table: Mesmerist Spells Known. These spells are cast like any other spells, but they do not consume any slots and can be used again. Knacks cast using other spell slots (due to metamagic feats, for example) consume spell slots as normal. ^mesmerist-knacks

**Mesmerist Tricks (Su)**: A mesmerist can create hypnotic bonds with his allies, implanting magical suggestions in their minds that he can later activate. Each day, he can implant a number of these tricks equal to 1/2 his mesmerist level (minimum 1) plus his Charisma bonus (if any). He can have only one trick implanted at a given time, and implanting a new trick ends the previous one (the mesmerist still loses the use of this ability he spent on the previous trick). ^mesmerist-tricks

To implant a trick, the mesmerist must take a standard action and either touch a willing creature or implant the trick in himself. A creature can be the subject of only one mesmerist trick at a time. The mesmerist can activate the trick as a free action when a triggering condition is met (as defined in the trick’s description), even if it isn’t his turn. The subject must be within medium range (100 feet + 10 feet per level) for the mesmerist to trigger the trick. The mesmerist monitors for the trick’s triggering condition through a subtle telepathic connection, so he doesn’t need line of sight to trigger it—but anything that blocks telepathic contact prevents him from triggering tricks. An implanted trick lasts until the next time the mesmerist regains his spells.

Once triggered, a trick is no longer implanted, and can’t be triggered again until the mesmerist implants the trick again. The duration of the effect caused by triggering a trick is either instantaneous or appears in the trick’s entry. The attack bonus of any mesmerist trick or masterful trick that attacks a defense is 1/2 the mesmerist’s level + the mesmerist’s Charisma modifier, and the DC of any skill check it calls for is 10 + that bonus.

The mesmerist knows one trick at 1st level, and learns another trick at 2nd level and every 2 levels thereafter (to a maximum of 11 tricks at 20th level). Each daily use of mesmerist tricks can be used to implant any trick the mesmerist knows. Unless specifically noted in the mesmerist trick’s description, a mesmerist can’t choose a particular trick more than once. The tricks are in [[rangoric-srd/class-options/mesmerist-tricks/Mesmerist Tricks|Mesmerist Tricks]]:

![[rangoric-srd/class-options/mesmerist-tricks/Astounding Avoidance (Mesmerist Trick)]]

![[rangoric-srd/class-options/mesmerist-tricks/Compel Alacrity (Mesmerist Trick)]]

![[rangoric-srd/class-options/mesmerist-tricks/False Flanker (Mesmerist Trick)]]

![[rangoric-srd/class-options/mesmerist-tricks/Fearsome Guise (Mesmerist Trick)]]

![[rangoric-srd/class-options/mesmerist-tricks/Gift of Will (Mesmerist Trick)]]

![[rangoric-srd/class-options/mesmerist-tricks/Levitation Buffer (Mesmerist Trick)]]

![[rangoric-srd/class-options/mesmerist-tricks/Linked Reaction (Mesmerist Trick)]]

![[rangoric-srd/class-options/mesmerist-tricks/Mask Misery (Mesmerist Trick)]]

![[rangoric-srd/class-options/mesmerist-tricks/Meek Facade (Mesmerist Trick)]]

![[rangoric-srd/class-options/mesmerist-tricks/Mesmeric Mirror (Mesmerist Trick)]]

![[rangoric-srd/class-options/mesmerist-tricks/Mesmeric Pantomime (Mesmerist Trick)]]

![[rangoric-srd/class-options/mesmerist-tricks/Misdirection (Mesmerist Trick)]]

![[rangoric-srd/class-options/mesmerist-tricks/Psychosomatic Surge (Mesmerist Trick)]]

![[rangoric-srd/class-options/mesmerist-tricks/Reflection of Weakness (Mesmerist Trick)]]

![[rangoric-srd/class-options/mesmerist-tricks/Shadow Splinter (Mesmerist Trick)]]

![[rangoric-srd/class-options/mesmerist-tricks/Spectral Smoke (Mesmerist Trick)]]

![[rangoric-srd/class-options/mesmerist-tricks/Vanish Arrow (Mesmerist Trick)]]

**Painful Stare (Su)**: When an attack that deals damage hits the target of a mesmerist’s hypnotic stare, the mesmerist can cause the target to take an amount of additional damage equal to 1/2 the mesmerist’s class level (minimum 1). The mesmerist can use this ability as a free action, and can use it even if it isn’t his turn. If the mesmerist uses this ability to increase his own damage, the additional damage increases by 1d6 points for every 3 class levels the mesmerist possesses. This damage is precision damage and is not multiplied on a critical hit. A mesmerist can trigger this ability only once per round, but a single creature can take damage from multiple mesmerists’ painful stares in a round. [[rangoric-srd/feats/Feats Overview#^stare-feats|Stare feats]] add effects to it. ^mesmerist-painful-stare

**Towering Ego (Su)**: At 2nd level, a mesmerist gains a bonus equal to his Charisma bonus (minimum 0) on Will Defense. If the mesmerist is under any effect that would prevent him from providing the [[rangoric-srd/spells/Magic Overview#^emotion-component|emotion component]] of psychic spells, he loses this bonus on defenses. ^mesmerist-towering-ego

**Bold Stare (Su)**: At 3rd level and every 4 levels thereafter, a mesmerist’s hypnotic stare imposes a further effect upon its target. The mesmerist chooses one option each time he gains a new bold stare improvement, and the choice can’t be changed later. The mesmerist can’t choose the same bold stare improvement more than once unless otherwise noted. All of the mesmerist’s bold stare improvements affect the target as long as it is affected by the mesmerist’s hypnotic stare. The improvements are in [[rangoric-srd/class-options/bold-stares/Bold Stares|Bold Stares]]: ^mesmerist-bold-stare

![[rangoric-srd/class-options/bold-stares/Allure (Bold Stare)]]

![[rangoric-srd/class-options/bold-stares/Disorientation (Bold Stare)]]

![[rangoric-srd/class-options/bold-stares/Psychic Inception (Bold Stare)]]

![[rangoric-srd/class-options/bold-stares/Sapped Magic (Bold Stare)]]

![[rangoric-srd/class-options/bold-stares/Sluggishness (Bold Stare)]]

![[rangoric-srd/class-options/bold-stares/Susceptibility (Bold Stare)]]

![[rangoric-srd/class-options/bold-stares/Timidity (Bold Stare)]]

**Touch Treatment (Su)**: At 3rd level, the mesmerist can help allies shake off harmful conditions—especially those that affect their minds—by channeling psychic energy through his healing hands. He can use touch treatment a number of times per day equal to 3 + his Charisma modifier. Using the ability is a standard action (or a swift action if the mesmerist uses it on himself), and the mesmerist must be able to touch his target. He can remove one condition from one target each time he uses this ability. At 3rd level, he can remove any condition on the minor conditions list. At 6th level, he can remove any condition on the minor or moderate conditions list, and at 10th level, he can remove any condition on the minor, moderate, or greater conditions list. ^mesmerist-touch-treatment

- **Minor Conditions**: [[rangoric-srd/rules/Special Abilities and Conditions#^fascinated|fascinated]], [[rangoric-srd/rules/Special Abilities and Conditions#^shaken|shaken]].
- **Moderate Conditions**: [[rangoric-srd/rules/Special Abilities and Conditions#^confused|confused]], [[rangoric-srd/rules/Special Abilities and Conditions#^dazed|dazed]], [[rangoric-srd/rules/Special Abilities and Conditions#^frightened|frightened]], [[rangoric-srd/rules/Special Abilities and Conditions#^sickened|sickened]].
- **Greater Conditions**: [[rangoric-srd/rules/Special Abilities and Conditions#^cowering|cowering]], [[rangoric-srd/rules/Special Abilities and Conditions#^nauseated|nauseated]], [[rangoric-srd/rules/Special Abilities and Conditions#^panicked|panicked]], [[rangoric-srd/rules/Special Abilities and Conditions#^stunned|stunned]].

At 14th level, the mesmerist can instead expend one use of touch treatment to replicate the effects of _[[rangoric-srd/spells/Break Enchantment|break enchantment]]_. This targets only one creature the mesmerist is touching and follows all other restrictions of touch treatment.

**Manifold Tricks (Su)**: At 5th level, the mesmerist can have two tricks implanted at a time. The number of concurrent tricks increases by one for every 4 mesmerist levels he possesses beyond 5th. Each creature can still be the subject of only one trick at a time. If the mesmerist implants a new trick while he already has his maximum number of concurrent tricks implanted, he must choose one implanted trick to dismiss without triggering (the dismissed trick still expends a daily use of the mesmerist’s tricks). ^mesmerist-manifold-tricks

**Mental Potency (Ex)**: At 5th level, the mesmerist can affect more powerful creatures or a greater number of creatures than normal with his mental effects. Both the HD limit and the total number of HD affected with each enchantment or illusion spell he casts increase by 1. For enchantment and illusion spells he casts that target a number of creatures greater than one, the number of creatures affected also increases by one (so a spell that targets one creature per level would be affected, but a spell that targets only one creature would not be). For example, a 5th-level mesmerist could affect 5 HD worth of creatures with _[[rangoric-srd/spells/Sleep|sleep]]_, affect 2d4+1 HD worth of creatures with _[[rangoric-srd/spells/Hypnotism|hypnotism]]_, and change the categories for _[[rangoric-srd/spells/Color Spray|color spray]]_ to “3 HD or fewer,” “4 or 5 HD,” and “6 or more HD.” The number of additional HD or creatures increases by an additional 1 for every 5 levels beyond 5th, to a maximum increase of 4 at 20th level. ^mesmerist-mental-potency

**Glib Lie (Su)**: At 11th level, a mesmerist can deceive truth-detecting magic. A creature using this sort of magic against the mesmerist must succeed at a [[rangoric-srd/rules/Concentration (Check)|caster level check]] against a DC of 15 + the mesmerist’s class level to succeed (as if the mesmerist were under the effect of a _[[rangoric-srd/spells/Glibness|glibness]]_ spell); failure means the magic doesn’t detect the mesmerist’s lies or force him to speak only the truth. This ability does not give the mesmerist the _glibness_ spell’s bonus on Deception checks. ^mesmerist-glib-lie

**Masterful Tricks (Su)**: At 12th level, a mesmerist can choose one of the following masterful tricks in place of a mesmerist trick. He gains an additional masterful trick every 2 levels thereafter. Using a masterful trick consumes two uses of the mesmerist trick class feature instead of one. ^mesmerist-masterful-tricks

![[rangoric-srd/class-options/mesmerist-tricks/Avian Escape (Mesmerist Trick)]]

![[rangoric-srd/class-options/mesmerist-tricks/Cursed Sanction (Mesmerist Trick)]]

![[rangoric-srd/class-options/mesmerist-tricks/Faked Death (Mesmerist Trick)]]

![[rangoric-srd/class-options/mesmerist-tricks/Free in Body (Mesmerist Trick)]]

![[rangoric-srd/class-options/mesmerist-tricks/Greater Mask Misery (Mesmerist Trick)]]

![[rangoric-srd/class-options/mesmerist-tricks/Mental Fallback (Mesmerist Trick)]]

![[rangoric-srd/class-options/mesmerist-tricks/Spatial Switch (Mesmerist Trick)]]

![[rangoric-srd/class-options/mesmerist-tricks/Spell Anticipation (Mesmerist Trick)]]

![[rangoric-srd/class-options/mesmerist-tricks/Vision of Blood (Mesmerist Trick)]]

**Rule Minds (Su)**: At 20th level, a mesmerist can permanently mentally enslave a creature. When the mesmerist successfully affects the target of his hypnotic stare with an enchantment spell that attacks a defense, he can make the spell attack that creature’s Will a second time, with the same attack bonus. The attack bonus is reduced by 5 if the creature isn’t a humanoid. If the attack hits, the creature becomes a permanent thrall to the mesmerist (as _[[rangoric-srd/spells/Dominate Monster|dominate monster]]_) until the mesmerist dies. If it misses, the creature can’t be affected by rule minds again for 24 hours. A mesmerist can have only one creature enthralled at a time. If he enthralls a new creature, the previous one is set free but is unaware that it was enthralled by the mesmerist. ^mesmerist-rule-minds

**Archetypes**: A mesmerist can take one or more [[rangoric-srd/class-options/archetypes/Archetypes|archetypes]], which replace some of the class features above with others. The mesmerist’s archetypes, with what each replaces: ^mesmerist-archetypes

![[rangoric-srd/class-options/archetypes/Archetypes Index.base#Mesmerist]]
