---
srd-type: "class"
section: "Classes"
alignment: "Within one step of his deity’s"
hit-die: "d8"
bab: medium
fort: good
ref: poor
will: good
skill-points: "2 + Int modifier"
status: draft
pi-review: 2026-11-10
kind: "Class"
image: "[[rangoric-art/pictures/class-warpriest.png]]"
cssclasses: [srd-card, srd-class]
decks:
  - id: warpriest-spellcasting-level
    name: "Spellcasting"
    capacity:
      - tag: spellcasting/warpriest
        value: 1
  - id: warpriest-features
    name: "Class Features"
    cards: [hit-die-d8, bab-medium, fortitude-good, reflex-poor, will-good, skill-points-2, warpriest-level-point]
  - id: warpriest-bonus-feat
    name: "Bonus Feat"
    capacity:
      - tag: fighter-bonus
        value: 1
  - id: warpriest-spell-levels
    name: "Spell Levels"
    cards: [warpriest-spells-0, warpriest-spells-1, warpriest-spells-2, warpriest-spells-3, warpriest-spells-4, warpriest-spells-5, warpriest-spells-6]
cards:
  - id: warpriest-bonus-languages
    name: "Bonus Languages"
    effects:
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-abyssal
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-celestial
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-infernal
  - id: warpriest-spellcasting
    name: "Warpriest Spellcasting"
    tags: [spellcasting, spellcasting/warpriest, spellcasting-ability/wisdom, spell-type/divine, unique, abstract]
    effects:
      - on: Warpriest Caster Level
        type: levels
        magnitude: 1
      - override: query-warpriest-caster-level
      - override: query-warpriest-caster-level-for
      - override: query-warpriest-casts-spell-level
      - override: query-warpriest-on-spell-list
  - id: query-warpriest-caster-level
    name: "Warpriest Caster Level"
    tags: [query]
    overrides: query-caster-level
    steps:
      - add-value: [Warpriest Caster Level, Caster Level]
        best-of: [alchemical, competence, enhancement, inherent, insight, luck, morale, profane, sacred, trait]
        sum-of: [levels, ancestry, circumstance, untyped, penalty]
      - add-query: query-negative-level-penalty
      - at-least: 0
  - id: query-warpriest-caster-level-for
    name: "Warpriest Caster Level For"
    tags: [query]
    overrides: query-caster-level-for
    params: [casting]
    steps:
      - count-cards-by-tags: [spellcasting/warpriest, $casting]
      - at-most: 1
      - multiply-query: query-warpriest-caster-level
  - id: query-warpriest-casts-spell-level
    name: "Warpriest Casts Spell Level"
    tags: [query]
    overrides: query-casts-spell-level
    params: [casting, spell-level]
    steps:
      - count-cards-by-tags: [spellcasting/warpriest, $casting]
      - at-most: 1
      - multiply-query: query-spell-level-reached
        query-params:
          highest-spell-level: Warpriest Highest Spell Level
          lowest-spell-level: 0
          spell-level: $spell-level
      - multiply-query: query-spell-level-score-met
        query-params:
          class: spellcasting/warpriest
          ability-for: spellcasting-ability-for/warpriest
          spell-level: $spell-level
  - id: query-warpriest-on-spell-list
    name: "Warpriest On Spell List"
    tags: [query]
    overrides: query-on-spell-list
    params: [casting]
    steps:
      - count-subject-tags: spell-level/cleric-0
      - count-subject-tags: spell-level/cleric-1
      - count-subject-tags: spell-level/cleric-2
      - count-subject-tags: spell-level/cleric-3
      - count-subject-tags: spell-level/cleric-4
      - count-subject-tags: spell-level/cleric-5
      - count-subject-tags: spell-level/cleric-6
      - at-most: 1
      - multiply-query: query-casts-as
        query-params:
          class: spellcasting/warpriest
          casting: $casting
  - id: warpriest-spellcasting-1
    base: warpriest-spellcasting
    name: "Warpriest Spellcasting 1"
    decks: [warpriest-spell-levels]
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/warpriest
        minimum: 1
    effects:
      - on: Warpriest Highest Spell Level
        type: base
        magnitude: 1
      - on: Warpriest Spells per Day (0)
        type: base
        magnitude: 3
      - on: Warpriest Spells per Day (1st)
        type: base
        magnitude: 1
  - id: warpriest-spellcasting-2
    base: warpriest-spellcasting
    name: "Warpriest Spellcasting 2"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/warpriest
        minimum: 1
    effects:
      - on: Warpriest Spells per Day (0)
        type: base
        magnitude: 4
      - on: Warpriest Spells per Day (1st)
        type: base
        magnitude: 2
  - id: warpriest-spellcasting-3
    base: warpriest-spellcasting
    name: "Warpriest Spellcasting 3"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/warpriest
        minimum: 2
    effects:
      - on: Warpriest Spells per Day (1st)
        type: base
        magnitude: 3
  - id: warpriest-spellcasting-4
    base: warpriest-spellcasting
    name: "Warpriest Spellcasting 4"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/warpriest
        minimum: 3
    effects:
      - on: Warpriest Highest Spell Level
        type: base
        magnitude: 2
      - on: Warpriest Spells per Day (2nd)
        type: base
        magnitude: 1
  - id: warpriest-spellcasting-5
    base: warpriest-spellcasting
    name: "Warpriest Spellcasting 5"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/warpriest
        minimum: 4
    effects:
      - on: Warpriest Spells per Day (1st)
        type: base
        magnitude: 4
      - on: Warpriest Spells per Day (2nd)
        type: base
        magnitude: 2
  - id: warpriest-spellcasting-6
    base: warpriest-spellcasting
    name: "Warpriest Spellcasting 6"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/warpriest
        minimum: 5
    effects:
      - on: Warpriest Spells per Day (0)
        type: base
        magnitude: 5
      - on: Warpriest Spells per Day (2nd)
        type: base
        magnitude: 3
  - id: warpriest-spellcasting-7
    base: warpriest-spellcasting
    name: "Warpriest Spellcasting 7"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/warpriest
        minimum: 6
    effects:
      - on: Warpriest Highest Spell Level
        type: base
        magnitude: 3
      - on: Warpriest Spells per Day (3rd)
        type: base
        magnitude: 1
  - id: warpriest-spellcasting-8
    base: warpriest-spellcasting
    name: "Warpriest Spellcasting 8"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/warpriest
        minimum: 7
    effects:
      - on: Warpriest Spells per Day (2nd)
        type: base
        magnitude: 4
      - on: Warpriest Spells per Day (3rd)
        type: base
        magnitude: 2
  - id: warpriest-spellcasting-9
    base: warpriest-spellcasting
    name: "Warpriest Spellcasting 9"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/warpriest
        minimum: 8
    effects:
      - on: Warpriest Spells per Day (1st)
        type: base
        magnitude: 5
      - on: Warpriest Spells per Day (3rd)
        type: base
        magnitude: 3
  - id: warpriest-spellcasting-10
    base: warpriest-spellcasting
    name: "Warpriest Spellcasting 10"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/warpriest
        minimum: 9
    effects:
      - on: Warpriest Highest Spell Level
        type: base
        magnitude: 4
      - on: Warpriest Spells per Day (4th)
        type: base
        magnitude: 1
  - id: warpriest-spellcasting-11
    base: warpriest-spellcasting
    name: "Warpriest Spellcasting 11"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/warpriest
        minimum: 10
    effects:
      - on: Warpriest Spells per Day (3rd)
        type: base
        magnitude: 4
      - on: Warpriest Spells per Day (4th)
        type: base
        magnitude: 2
  - id: warpriest-spellcasting-12
    base: warpriest-spellcasting
    name: "Warpriest Spellcasting 12"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/warpriest
        minimum: 11
    effects:
      - on: Warpriest Spells per Day (2nd)
        type: base
        magnitude: 5
      - on: Warpriest Spells per Day (4th)
        type: base
        magnitude: 3
  - id: warpriest-spellcasting-13
    base: warpriest-spellcasting
    name: "Warpriest Spellcasting 13"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/warpriest
        minimum: 12
    effects:
      - on: Warpriest Highest Spell Level
        type: base
        magnitude: 5
      - on: Warpriest Spells per Day (5th)
        type: base
        magnitude: 1
  - id: warpriest-spellcasting-14
    base: warpriest-spellcasting
    name: "Warpriest Spellcasting 14"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/warpriest
        minimum: 13
    effects:
      - on: Warpriest Spells per Day (4th)
        type: base
        magnitude: 4
      - on: Warpriest Spells per Day (5th)
        type: base
        magnitude: 2
  - id: warpriest-spellcasting-15
    base: warpriest-spellcasting
    name: "Warpriest Spellcasting 15"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/warpriest
        minimum: 14
    effects:
      - on: Warpriest Spells per Day (3rd)
        type: base
        magnitude: 5
      - on: Warpriest Spells per Day (5th)
        type: base
        magnitude: 3
  - id: warpriest-spellcasting-16
    base: warpriest-spellcasting
    name: "Warpriest Spellcasting 16"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/warpriest
        minimum: 15
    effects:
      - on: Warpriest Highest Spell Level
        type: base
        magnitude: 6
      - on: Warpriest Spells per Day (6th)
        type: base
        magnitude: 1
  - id: warpriest-spellcasting-17
    base: warpriest-spellcasting
    name: "Warpriest Spellcasting 17"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/warpriest
        minimum: 16
    effects:
      - on: Warpriest Spells per Day (5th)
        type: base
        magnitude: 4
      - on: Warpriest Spells per Day (6th)
        type: base
        magnitude: 2
  - id: warpriest-spellcasting-18
    base: warpriest-spellcasting
    name: "Warpriest Spellcasting 18"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/warpriest
        minimum: 17
    effects:
      - on: Warpriest Spells per Day (4th)
        type: base
        magnitude: 5
      - on: Warpriest Spells per Day (6th)
        type: base
        magnitude: 3
  - id: warpriest-spellcasting-19
    base: warpriest-spellcasting
    name: "Warpriest Spellcasting 19"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/warpriest
        minimum: 18
    effects:
      - on: Warpriest Spells per Day (5th)
        type: base
        magnitude: 5
      - on: Warpriest Spells per Day (6th)
        type: base
        magnitude: 4
  - id: warpriest-spellcasting-20
    base: warpriest-spellcasting
    name: "Warpriest Spellcasting 20"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/warpriest
        minimum: 19
    effects:
      - on: Warpriest Spells per Day (6th)
        type: base
        magnitude: 5
  - id: warpriest-level-0
    name: "Warpriest"
    tags: [class-level, class-level/warpriest, level-slot, abstract, unique]
    decks: [warpriest-features, warpriest-spellcasting-level]
  - id: warpriest-level-1
    base: warpriest-level-0
    name: "Warpriest 1"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/warpriest
        maximum: 0
        as-of: levels
    decks:
      - id: warpriest-features
        cards: [fortitude-good-bonus, will-good-bonus, warpriest-bonus-languages, warpriest-aura, warpriest-blessings, warpriest-favored-weapon, warpriest-orisons, warpriest-sacred-weapon, warpriest-spontaneous-casting]
      - id: warpriest-focus-weapon-feat
        name: "Focus Weapon"
        granted: true
        cards: [weapon-focus]
      - id: warpriest-class-skills
        name: "Class Skills"
        cards: [class-skill-arcana, class-skill-athletics, class-skill-engineering, class-skill-fieldcraft, class-skill-intimidation, class-skill-medicine, class-skill-mysticism, class-skill-persuasion, class-skill-sense-motive, class-skill-theology]
      - id: proficiencies
        name: "Proficiencies"
        cards: [simple-weapon-proficiency, martial-weapon-proficiency, armor-proficiency-light, armor-proficiency-medium, armor-proficiency-heavy, shield-proficiency]
  - id: warpriest-level-2
    base: warpriest-level-0
    name: "Warpriest 2"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/warpriest
        minimum: 1
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/warpriest
        maximum: 1
        as-of: levels
    decks:
      - id: warpriest-features
        cards: [warpriest-fervor]
  - id: warpriest-level-3
    base: warpriest-level-0
    name: "Warpriest 3"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/warpriest
        minimum: 2
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/warpriest
        maximum: 2
        as-of: levels
    decks:
      - warpriest-bonus-feat
  - id: warpriest-level-4
    base: warpriest-level-0
    name: "Warpriest 4"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/warpriest
        minimum: 3
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/warpriest
        maximum: 3
        as-of: levels
    decks:
      - id: warpriest-features
        cards: [warpriest-channel-energy, warpriest-sacred-weapon-enhancement]
  - id: warpriest-level-5
    base: warpriest-level-0
    name: "Warpriest 5"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/warpriest
        minimum: 4
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/warpriest
        maximum: 4
        as-of: levels
  - id: warpriest-level-6
    base: warpriest-level-0
    name: "Warpriest 6"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/warpriest
        minimum: 5
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/warpriest
        maximum: 5
        as-of: levels
    decks:
      - warpriest-bonus-feat
  - id: warpriest-level-7
    base: warpriest-level-0
    name: "Warpriest 7"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/warpriest
        minimum: 6
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/warpriest
        maximum: 6
        as-of: levels
    decks:
      - id: warpriest-features
        cards: [warpriest-sacred-armor]
  - id: warpriest-level-8
    base: warpriest-level-0
    name: "Warpriest 8"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/warpriest
        minimum: 7
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/warpriest
        maximum: 7
        as-of: levels
  - id: warpriest-level-9
    base: warpriest-level-0
    name: "Warpriest 9"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/warpriest
        minimum: 8
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/warpriest
        maximum: 8
        as-of: levels
    decks:
      - warpriest-bonus-feat
  - id: warpriest-level-10
    base: warpriest-level-0
    name: "Warpriest 10"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/warpriest
        minimum: 9
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/warpriest
        maximum: 9
        as-of: levels
  - id: warpriest-level-11
    base: warpriest-level-0
    name: "Warpriest 11"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/warpriest
        minimum: 10
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/warpriest
        maximum: 10
        as-of: levels
  - id: warpriest-level-12
    base: warpriest-level-0
    name: "Warpriest 12"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/warpriest
        minimum: 11
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/warpriest
        maximum: 11
        as-of: levels
    decks:
      - warpriest-bonus-feat
  - id: warpriest-level-13
    base: warpriest-level-0
    name: "Warpriest 13"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/warpriest
        minimum: 12
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/warpriest
        maximum: 12
        as-of: levels
  - id: warpriest-level-14
    base: warpriest-level-0
    name: "Warpriest 14"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/warpriest
        minimum: 13
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/warpriest
        maximum: 13
        as-of: levels
  - id: warpriest-level-15
    base: warpriest-level-0
    name: "Warpriest 15"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/warpriest
        minimum: 14
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/warpriest
        maximum: 14
        as-of: levels
    decks:
      - warpriest-bonus-feat
  - id: warpriest-level-16
    base: warpriest-level-0
    name: "Warpriest 16"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/warpriest
        minimum: 15
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/warpriest
        maximum: 15
        as-of: levels
  - id: warpriest-level-17
    base: warpriest-level-0
    name: "Warpriest 17"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/warpriest
        minimum: 16
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/warpriest
        maximum: 16
        as-of: levels
  - id: warpriest-level-18
    base: warpriest-level-0
    name: "Warpriest 18"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/warpriest
        minimum: 17
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/warpriest
        maximum: 17
        as-of: levels
    decks:
      - warpriest-bonus-feat
  - id: warpriest-level-19
    base: warpriest-level-0
    name: "Warpriest 19"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/warpriest
        minimum: 18
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/warpriest
        maximum: 18
        as-of: levels
  - id: warpriest-level-20
    base: warpriest-level-0
    name: "Warpriest 20"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/warpriest
        minimum: 19
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/warpriest
        maximum: 19
        as-of: levels
    decks:
      - id: warpriest-features
        cards: [warpriest-aspect-of-war]
  - id: warpriest-level-point
    name: "Warpriest Level +1"
    on: Warpriest Level
    type: levels
    magnitude: 1
  - id: query-warpriest-level
    name: "Warpriest Level"
    tags: [query]
    steps:
      - add-value: Warpriest Level
        sum-of: [levels]
  - id: warpriest-aura
    name: "Aura"
  - id: warpriest-blessings
    name: "Blessings"
    scalars:
      - id: uses-spent
        max: query-warpriest-blessing-uses
    decks:
      - id: warpriest-blessings-chosen
        name: "Blessings"
        capacity:
          - tag: option-type/blessing
            value: 2
  - id: query-warpriest-blessing-uses
    name: "Blessing Uses"
    tags: [query]
    steps:
      - add-query: query-warpriest-level
      - divide: 2
      - add: 3
  - id: query-warpriest-major-blessing
    name: "Major Blessing from 10th Level"
    tags: [query]
    steps:
      - add-query: query-warpriest-level
      - subtract: 9
      - at-least: 0
      - at-most: 1
  - id: warpriest-favored-weapon
    name: "Favored Weapon"
    pick-tags: [weapon]
    effects:
      - on: Proficient
        type: base
        magnitude: 1
        for: pick
      - on: Favored Weapon
        type: base
        magnitude: 1
        for: pick
  - id: query-favored-weapon
    name: "Favored Weapon"
    tags: [query]
    steps:
      - add-value: Favored Weapon
        best-of: [base]
  - id: warpriest-orisons
    name: "Orisons"
  - id: warpriest-sacred-weapon
    name: "Sacred Weapon"
    effects:
      - on: Base Damage
        die-count: 1
        die-sides: 6
        for-query: query-warpriest-sacred-weapon
      - on: Base Damage
        die-count: 1
        die-sides: 8
        for-query: query-warpriest-sacred-weapon
        conditional-when-query: query-warpriest-level
        conditional-minimum: 5
      - on: Base Damage
        die-count: 1
        die-sides: 10
        for-query: query-warpriest-sacred-weapon
        conditional-when-query: query-warpriest-level
        conditional-minimum: 10
      - on: Base Damage
        die-count: 2
        die-sides: 6
        for-query: query-warpriest-sacred-weapon
        conditional-when-query: query-warpriest-level
        conditional-minimum: 15
      - on: Base Damage
        die-count: 2
        die-sides: 8
        for-query: query-warpriest-sacred-weapon
        conditional-when-query: query-warpriest-level
        conditional-minimum: 20
  - id: query-warpriest-sacred-weapon
    name: "Sacred Weapon"
    tags: [query]
    steps:
      - add-query: query-weapon-focus
      - add-query: query-favored-weapon
      - at-most: 1
  - id: warpriest-spontaneous-casting
    name: "Spontaneous Casting"
    decks:
      - id: warpriest-spontaneous-casting-kind
        name: "Cure or Inflict"
        capacity:
          - tag: warpriest-choice/spontaneous-casting
            value: 1
  - id: warpriest-spontaneous-cure
    name: "Cure Spells"
    tags: [warpriest-choice/spontaneous-casting]
  - id: warpriest-spontaneous-inflict
    name: "Inflict Spells"
    tags: [warpriest-choice/spontaneous-casting]
  - id: warpriest-fervor
    name: "Fervor"
    scalars:
      - id: uses-spent
        max: query-warpriest-fervor-uses
    decks:
      - id: warpriest-fervor-kind
        name: "Energy"
        capacity:
          - tag: warpriest-choice/fervor
            value: 1
  - id: query-warpriest-fervor-uses
    name: "Fervor Uses"
    tags: [query]
    steps:
      - add-query: query-warpriest-level
      - divide: 2
      - add-query: query-wisdom-modifier
      - at-least: 0
  - id: query-warpriest-fervor-dice
    name: "Fervor Dice"
    tags: [query]
    steps:
      - add-query: query-warpriest-level
      - add: 1
      - divide: 3
  - id: warpriest-fervor-positive
    name: "Fervor: Positive Energy"
    short-name: "Positive Energy"
    tags: [warpriest-choice/fervor]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: warpriest-spontaneous-cure
        minimum: 1
    decks:
      - id: actions
        name: "Actions"
        cards: [warpriest-fervor-heal-living, warpriest-fervor-heal-living-self]
  - id: warpriest-fervor-negative
    name: "Fervor: Negative Energy"
    short-name: "Negative Energy"
    tags: [warpriest-choice/fervor]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: warpriest-spontaneous-inflict
        minimum: 1
    decks:
      - id: actions
        name: "Actions"
        cards: [warpriest-fervor-heal-undead, warpriest-fervor-heal-undead-self]
  - id: warpriest-fervor-heal-living
    name: "Fervor: Heal the Living"
    tags: [action]
    action-type: standard
    target: other # never the warpriest himself: healing himself is the swift card below
    target-prerequisites:
      - query: query-channel-living
        minimum: 1
    do:
      - id: dice
        roll: query-warpriest-fervor-dice
        die-sides: 6
    apply:
      - heal: dice
    recoil:
      - spend: uses-spent
        of: warpriest-fervor
  - id: warpriest-fervor-heal-undead
    name: "Fervor: Heal Undead"
    tags: [action]
    action-type: standard
    target: other # never the warpriest himself (an undead one): healing himself is the swift card below
    target-prerequisites:
      - query: query-channel-undead
        minimum: 1
    do:
      - id: dice
        roll: query-warpriest-fervor-dice
        die-sides: 6
    apply:
      - heal: dice
    recoil:
      - spend: uses-spent
        of: warpriest-fervor
  - id: warpriest-fervor-heal-living-self
    base: warpriest-fervor-heal-living
    name: "Fervor: Heal Yourself"
    action-type: swift # a swift action when the warpriest targets himself
    target: self
  - id: warpriest-fervor-heal-undead-self
    base: warpriest-fervor-heal-undead
    name: "Fervor: Heal Yourself (Undead)"
    action-type: swift # an evil warpriest who is himself undead
    target: self
  - id: warpriest-channel-energy
    name: "Channel Energy"
    decks:
      - id: warpriest-channel-energy-kind
        name: "Energy"
        capacity:
          - tag: channel-energy-kind/warpriest
            value: 1
  - id: warpriest-channel-positive-energy
    base: channel-positive-energy
    name: "Channel Positive Energy"
    tags: [channel-energy-kind/warpriest]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: warpriest-spontaneous-cure
        minimum: 1
    scalars:
      - id: uses-spent
        max: query-warpriest-channel-uses
    decks:
      - id: actions
        name: "Actions"
        cards: [warpriest-channel-positive-energy-heal, warpriest-channel-positive-energy-harm, warpriest-channel-positive-energy-heal-fervor, warpriest-channel-positive-energy-harm-fervor]
  - id: warpriest-channel-positive-energy-heal
    name: "Channel Positive Energy: Heal the Living"
    tags: [action]
    action-type: standard
    target: area
    actor-may-be-target: true
    target-prerequisites:
      - query: query-channel-living
        minimum: 1
    do:
      - id: dice
        roll: query-warpriest-fervor-dice
        die-sides: 6
    apply:
      - heal: dice
    recoil:
      - spend: uses-spent
        of: warpriest-channel-positive-energy
  - id: warpriest-channel-positive-energy-harm
    name: "Channel Positive Energy: Harm Undead"
    tags: [action]
    action-type: standard
    target: area
    actor-may-be-target: true
    target-prerequisites:
      - query: query-channel-undead
        minimum: 1
    do:
      - id: dice
        roll: query-warpriest-fervor-dice
        die-sides: 6
        damage-types: positive-energy
      - id: will
        attack-defense: query-will
        attack-query: query-warpriest-channel-attack
    apply:
      - damage: dice
        half-on-miss: will
    recoil:
      - spend: uses-spent
        of: warpriest-channel-positive-energy
  - id: warpriest-channel-positive-energy-heal-fervor
    name: "Channel Positive Energy: Heal the Living (Fervor)"
    tags: [action]
    action-type: standard
    target: area
    actor-may-be-target: true
    target-prerequisites:
      - query: query-channel-living
        minimum: 1
    do:
      - id: dice
        roll: query-warpriest-fervor-dice
        die-sides: 6
    apply:
      - heal: dice
    recoil:
      - spend: uses-spent
        of: warpriest-fervor
        amount: 2
  - id: warpriest-channel-positive-energy-harm-fervor
    name: "Channel Positive Energy: Harm Undead (Fervor)"
    tags: [action]
    action-type: standard
    target: area
    actor-may-be-target: true
    target-prerequisites:
      - query: query-channel-undead
        minimum: 1
    do:
      - id: dice
        roll: query-warpriest-fervor-dice
        die-sides: 6
        damage-types: positive-energy
      - id: will
        attack-defense: query-will
        attack-query: query-warpriest-channel-attack
    apply:
      - damage: dice
        half-on-miss: will
    recoil:
      - spend: uses-spent
        of: warpriest-fervor
        amount: 2
  - id: warpriest-channel-negative-energy
    base: channel-negative-energy
    name: "Channel Negative Energy"
    tags: [channel-energy-kind/warpriest]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: warpriest-spontaneous-inflict
        minimum: 1
    scalars:
      - id: uses-spent
        max: query-warpriest-channel-uses
    decks:
      - id: actions
        name: "Actions"
        cards: [warpriest-channel-negative-energy-harm, warpriest-channel-negative-energy-heal, warpriest-channel-negative-energy-harm-fervor, warpriest-channel-negative-energy-heal-fervor]
  - id: warpriest-channel-negative-energy-harm
    name: "Channel Negative Energy: Harm the Living"
    tags: [action]
    action-type: standard
    target: area
    actor-may-be-target: true
    target-prerequisites:
      - query: query-channel-living
        minimum: 1
    do:
      - id: dice
        roll: query-warpriest-fervor-dice
        die-sides: 6
        damage-types: negative-energy
      - id: will
        attack-defense: query-will
        attack-query: query-warpriest-channel-attack
    apply:
      - damage: dice
        half-on-miss: will
    recoil:
      - spend: uses-spent
        of: warpriest-channel-negative-energy
  - id: warpriest-channel-negative-energy-heal
    name: "Channel Negative Energy: Heal Undead"
    tags: [action]
    action-type: standard
    target: area
    actor-may-be-target: true
    target-prerequisites:
      - query: query-channel-undead
        minimum: 1
    do:
      - id: dice
        roll: query-warpriest-fervor-dice
        die-sides: 6
    apply:
      - heal: dice
    recoil:
      - spend: uses-spent
        of: warpriest-channel-negative-energy
  - id: warpriest-channel-negative-energy-harm-fervor
    name: "Channel Negative Energy: Harm the Living (Fervor)"
    tags: [action]
    action-type: standard
    target: area
    actor-may-be-target: true
    target-prerequisites:
      - query: query-channel-living
        minimum: 1
    do:
      - id: dice
        roll: query-warpriest-fervor-dice
        die-sides: 6
        damage-types: negative-energy
      - id: will
        attack-defense: query-will
        attack-query: query-warpriest-channel-attack
    apply:
      - damage: dice
        half-on-miss: will
    recoil:
      - spend: uses-spent
        of: warpriest-fervor
        amount: 2
  - id: warpriest-channel-negative-energy-heal-fervor
    name: "Channel Negative Energy: Heal Undead (Fervor)"
    tags: [action]
    action-type: standard
    target: area
    actor-may-be-target: true
    target-prerequisites:
      - query: query-channel-undead
        minimum: 1
    do:
      - id: dice
        roll: query-warpriest-fervor-dice
        die-sides: 6
    apply:
      - heal: dice
    recoil:
      - spend: uses-spent
        of: warpriest-fervor
        amount: 2
  - id: query-warpriest-channel-uses
    name: "Warpriest Channel Energy Uses"
    tags: [query]
    steps:
      - add-value: Channel Energy Uses
        sum-of: [untyped]
      - at-least: 0
  - id: query-warpriest-channel-attack
    name: "Warpriest Channel Energy Attack"
    tags: [query]
    steps:
      - add-query: query-warpriest-level
      - divide: 2
      - add-query: query-wisdom-modifier
      - add-value: Channel Energy Attack
        sum-of: [untyped]
  - id: warpriest-sacred-weapon-enhancement
    name: "Sacred Weapon Enhancement"
    scalars:
      - id: rounds-spent
        max: query-warpriest-level
  - id: warpriest-sacred-armor
    name: "Sacred Armor"
    scalars:
      - id: minutes-spent
        max: query-warpriest-level
  - id: warpriest-aspect-of-war
    name: "Aspect of War"
  - id: warpriest-spells-0
    name: "Warpriest Spells (0)"
    tags: [action]
    decks:
      - id: warpriest-prepared-0
        name: "Prepared (0)"
        capacity:
          - tag: spell-level/cleric-0
            value: query-spells-per-day
            query-params:
              class: spellcasting/warpriest
              ability-for: spellcasting-ability-for/warpriest
              spells-per-day: Warpriest Spells per Day (0)
              highest-spell-level: Warpriest Highest Spell Level
              spell-level: 0
    do:
      - id: cast
        cast: warpriest-prepared-0
        spell-levels:
          - level: 0
            tag: spell-level/cleric-0
        caster-level: query-warpriest-caster-level
        query-params:
          class: spellcasting/warpriest
          ability-for: spellcasting-ability-for/warpriest
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
  - id: warpriest-spells-1
    name: "Warpriest Spells (1st)"
    tags: [action]
    decks:
      - id: warpriest-prepared-1
        name: "Prepared (1st)"
        capacity:
          - tag: [spell-level/cleric-0, spell-level/cleric-1]
            value: query-spells-per-day
            query-params:
              class: spellcasting/warpriest
              ability-for: spellcasting-ability-for/warpriest
              spells-per-day: Warpriest Spells per Day (1st)
              highest-spell-level: Warpriest Highest Spell Level
              spell-level: 1
    do:
      - id: cast
        cast: warpriest-prepared-1
        spell-levels:
          - level: 0
            tag: spell-level/cleric-0
          - level: 1
            tag: spell-level/cleric-1
        caster-level: query-warpriest-caster-level
        query-params:
          class: spellcasting/warpriest
          ability-for: spellcasting-ability-for/warpriest
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
  - id: warpriest-spells-2
    name: "Warpriest Spells (2nd)"
    tags: [action]
    decks:
      - id: warpriest-prepared-2
        name: "Prepared (2nd)"
        capacity:
          - tag: [spell-level/cleric-0, spell-level/cleric-1, spell-level/cleric-2]
            value: query-spells-per-day
            query-params:
              class: spellcasting/warpriest
              ability-for: spellcasting-ability-for/warpriest
              spells-per-day: Warpriest Spells per Day (2nd)
              highest-spell-level: Warpriest Highest Spell Level
              spell-level: 2
    do:
      - id: cast
        cast: warpriest-prepared-2
        spell-levels:
          - level: 0
            tag: spell-level/cleric-0
          - level: 1
            tag: spell-level/cleric-1
          - level: 2
            tag: spell-level/cleric-2
        caster-level: query-warpriest-caster-level
        query-params:
          class: spellcasting/warpriest
          ability-for: spellcasting-ability-for/warpriest
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
  - id: warpriest-spells-3
    name: "Warpriest Spells (3rd)"
    tags: [action]
    decks:
      - id: warpriest-prepared-3
        name: "Prepared (3rd)"
        capacity:
          - tag: [spell-level/cleric-0, spell-level/cleric-1, spell-level/cleric-2, spell-level/cleric-3]
            value: query-spells-per-day
            query-params:
              class: spellcasting/warpriest
              ability-for: spellcasting-ability-for/warpriest
              spells-per-day: Warpriest Spells per Day (3rd)
              highest-spell-level: Warpriest Highest Spell Level
              spell-level: 3
    do:
      - id: cast
        cast: warpriest-prepared-3
        spell-levels:
          - level: 0
            tag: spell-level/cleric-0
          - level: 1
            tag: spell-level/cleric-1
          - level: 2
            tag: spell-level/cleric-2
          - level: 3
            tag: spell-level/cleric-3
        caster-level: query-warpriest-caster-level
        query-params:
          class: spellcasting/warpriest
          ability-for: spellcasting-ability-for/warpriest
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
  - id: warpriest-spells-4
    name: "Warpriest Spells (4th)"
    tags: [action]
    decks:
      - id: warpriest-prepared-4
        name: "Prepared (4th)"
        capacity:
          - tag: [spell-level/cleric-0, spell-level/cleric-1, spell-level/cleric-2, spell-level/cleric-3, spell-level/cleric-4]
            value: query-spells-per-day
            query-params:
              class: spellcasting/warpriest
              ability-for: spellcasting-ability-for/warpriest
              spells-per-day: Warpriest Spells per Day (4th)
              highest-spell-level: Warpriest Highest Spell Level
              spell-level: 4
    do:
      - id: cast
        cast: warpriest-prepared-4
        spell-levels:
          - level: 0
            tag: spell-level/cleric-0
          - level: 1
            tag: spell-level/cleric-1
          - level: 2
            tag: spell-level/cleric-2
          - level: 3
            tag: spell-level/cleric-3
          - level: 4
            tag: spell-level/cleric-4
        caster-level: query-warpriest-caster-level
        query-params:
          class: spellcasting/warpriest
          ability-for: spellcasting-ability-for/warpriest
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
  - id: warpriest-spells-5
    name: "Warpriest Spells (5th)"
    tags: [action]
    decks:
      - id: warpriest-prepared-5
        name: "Prepared (5th)"
        capacity:
          - tag: [spell-level/cleric-0, spell-level/cleric-1, spell-level/cleric-2, spell-level/cleric-3, spell-level/cleric-4, spell-level/cleric-5]
            value: query-spells-per-day
            query-params:
              class: spellcasting/warpriest
              ability-for: spellcasting-ability-for/warpriest
              spells-per-day: Warpriest Spells per Day (5th)
              highest-spell-level: Warpriest Highest Spell Level
              spell-level: 5
    do:
      - id: cast
        cast: warpriest-prepared-5
        spell-levels:
          - level: 0
            tag: spell-level/cleric-0
          - level: 1
            tag: spell-level/cleric-1
          - level: 2
            tag: spell-level/cleric-2
          - level: 3
            tag: spell-level/cleric-3
          - level: 4
            tag: spell-level/cleric-4
          - level: 5
            tag: spell-level/cleric-5
        caster-level: query-warpriest-caster-level
        query-params:
          class: spellcasting/warpriest
          ability-for: spellcasting-ability-for/warpriest
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
  - id: warpriest-spells-6
    name: "Warpriest Spells (6th)"
    tags: [action]
    decks:
      - id: warpriest-prepared-6
        name: "Prepared (6th)"
        capacity:
          - tag: [spell-level/cleric-0, spell-level/cleric-1, spell-level/cleric-2, spell-level/cleric-3, spell-level/cleric-4, spell-level/cleric-5, spell-level/cleric-6]
            value: query-spells-per-day
            query-params:
              class: spellcasting/warpriest
              ability-for: spellcasting-ability-for/warpriest
              spells-per-day: Warpriest Spells per Day (6th)
              highest-spell-level: Warpriest Highest Spell Level
              spell-level: 6
    do:
      - id: cast
        cast: warpriest-prepared-6
        spell-levels:
          - level: 0
            tag: spell-level/cleric-0
          - level: 1
            tag: spell-level/cleric-1
          - level: 2
            tag: spell-level/cleric-2
          - level: 3
            tag: spell-level/cleric-3
          - level: 4
            tag: spell-level/cleric-4
          - level: 5
            tag: spell-level/cleric-5
          - level: 6
            tag: spell-level/cleric-6
        caster-level: query-warpriest-caster-level
        query-params:
          class: spellcasting/warpriest
          ability-for: spellcasting-ability-for/warpriest
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
---

# Warpriest

_Class_

![[rangoric-art/pictures/class-warpriest.png|300]]

- **Hit Die** d8
- **[[rangoric-srd/rules/Base Attack Bonus|Attack Bonus]]** 3/4
- **[[rangoric-srd/rules/Saving Throws|Good Saves]]** Fortitude, Will
- **Skill Points** 2 + Int
- **Alignment** Within one step of his deity’s

Capable of calling upon the power of the gods in the form of blessings and spells, warpriests blend divine magic with martial skill. They are unflinching bastions of their faith, shouting gospel as they pummel foes into submission, and never shy away from a challenge to their beliefs. While clerics might be subtle and use diplomacy to accomplish their aims, warpriests aren’t above using violence whenever the situation warrants it. In many faiths, warpriests form the core of the church’s martial forces—reclaiming lost relics, rescuing captured clergy, and defending the church’s tenets from all challenges.

**Role**: Warpriests can serve as capable healers or spellcasters, calling upon their divine powers from the center of the fight, where their armor and martial skills are put to the test.

**Parent Classes**: [[rangoric-srd/classes/Cleric|cleric]] and [[rangoric-srd/classes/Fighter|fighter]].

**Alignment**: A warpriest’s alignment must be within one step of his deity’s, along either the law/chaos axis or the good/evil axis.

## Class Skills

The warpriest’s class skills (and the key ability for each skill) are [[rangoric-srd/skills/Arcana|Arcana]] (Int), [[rangoric-srd/skills/Athletics|Athletics]] (Str), [[rangoric-srd/skills/Engineering|Engineering]] (Int), [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] (Wis), [[rangoric-srd/skills/Intimidation|Intimidation]] (Cha), [[rangoric-srd/skills/Medicine|Medicine]] (Int), [[rangoric-srd/skills/Mysticism|Mysticism]] (Int), [[rangoric-srd/skills/Persuasion|Persuasion]] (Cha), [[rangoric-srd/skills/Sense Motive|Sense Motive]] (Wis), and [[rangoric-srd/skills/Theology|Theology]] (Int).

**Table: The Warpriest** ^table-the-warpriest

| Level | Special                                                       | Sacred Weapon Damage\* | Spells per Day: 0 | Spells per Day: 1st | Spells per Day: 2nd | Spells per Day: 3rd | Spells per Day: 4th | Spells per Day: 5th | Spells per Day: 6th |
| ----- | ------------------------------------------------------------- | ---------------------- | ----------------- | ------------------- | ------------------- | ------------------- | ------------------- | ------------------- | ------------------- |
| 1st   | Aura, blessings (minor), focus weapon, orisons, sacred weapon | 1d6                    | 3                 | 1                   | —                   | —                   | —                   | —                   | —                   |
| 2nd   | Fervor 1d6                                                    | 1d6                    | 4                 | 2                   | —                   | —                   | —                   | —                   | —                   |
| 3rd   | Bonus feat                                                    | 1d6                    | 4                 | 3                   | —                   | —                   | —                   | —                   | —                   |
| 4th   | Channel energy, sacred weapon +1                              | 1d6                    | 4                 | 3                   | 1                   | —                   | —                   | —                   | —                   |
| 5th   | Fervor 2d6                                                    | 1d8                    | 4                 | 4                   | 2                   | —                   | —                   | —                   | —                   |
| 6th   | Bonus feat                                                    | 1d8                    | 5                 | 4                   | 3                   | —                   | —                   | —                   | —                   |
| 7th   | Sacred armor +1                                               | 1d8                    | 5                 | 4                   | 3                   | 1                   | —                   | —                   | —                   |
| 8th   | Fervor 3d6, sacred weapon +2                                  | 1d8                    | 5                 | 4                   | 4                   | 2                   | —                   | —                   | —                   |
| 9th   | Bonus feat                                                    | 1d8                    | 5                 | 5                   | 4                   | 3                   | —                   | —                   | —                   |
| 10th  | Blessings (major), sacred armor +2                            | 1d10                   | 5                 | 5                   | 4                   | 3                   | 1                   | —                   | —                   |
| 11th  | Fervor 4d6                                                    | 1d10                   | 5                 | 5                   | 4                   | 4                   | 2                   | —                   | —                   |
| 12th  | Bonus feat, sacred weapon +3                                  | 1d10                   | 5                 | 5                   | 5                   | 4                   | 3                   | —                   | —                   |
| 13th  | Sacred armor +3                                               | 1d10                   | 5                 | 5                   | 5                   | 4                   | 3                   | 1                   | —                   |
| 14th  | Fervor 5d6                                                    | 1d10                   | 5                 | 5                   | 5                   | 4                   | 4                   | 2                   | —                   |
| 15th  | Bonus feat                                                    | 2d6                    | 5                 | 5                   | 5                   | 5                   | 4                   | 3                   | —                   |
| 16th  | Sacred armor +4, sacred weapon +4                             | 2d6                    | 5                 | 5                   | 5                   | 5                   | 4                   | 3                   | 1                   |
| 17th  | Fervor 6d6                                                    | 2d6                    | 5                 | 5                   | 5                   | 5                   | 4                   | 4                   | 2                   |
| 18th  | Bonus feat                                                    | 2d6                    | 5                 | 5                   | 5                   | 5                   | 5                   | 4                   | 3                   |
| 19th  | Sacred armor +5                                               | 2d6                    | 5                 | 5                   | 5                   | 5                   | 5                   | 5                   | 4                   |
| 20th  | Aspect of war, fervor 7d6, sacred weapon +5                   | 2d8                    | 5                 | 5                   | 5                   | 5                   | 5                   | 5                   | 5                   |

_\*The values shown are for Medium warpriests. See the [[rangoric-srd/classes/Warpriest#^warpriest-sacred-weapon|sacred weapon]] class feature for Small and Large warpriests._

**Table: Small or Large Warpriest Sacred Weapon Damage** ^table-warpriest-sacred-weapon-damage

| Level     | Damage (Small) | Damage (Large) |
| --------- | -------------- | -------------- |
| 1st–4th   | 1d4            | 1d8            |
| 5th–9th   | 1d6            | 2d6            |
| 10th–14th | 1d8            | 2d8            |
| 15th–19th | 1d10           | 3d6            |
| 20th      | 2d6            | 3d8            |

## Class Features

All of the following are class features of the warpriest.

**Weapon and Armor Proficiencies**: A warpriest is proficient with all simple and martial weapons, as well as the favored weapon of his deity (see [[rangoric-srd/classes/Warpriest#^warpriest-favored-weapon|Favored Weapon]], below), and with all armor (heavy, light, and medium) and shields (except tower shields). If the warpriest’s favored weapon is unarmed strike, the warpriest gains [[rangoric-srd/feats/Improved Unarmed Strike|Improved Unarmed Strike]] as a bonus feat. ^warpriest-weapon-and-armor-proficiencies

**Favored Weapon**: Rangoric’s deities don’t have favored weapons. At 1st level, a warpriest chooses one weapon (or unarmed strike) to stand in for his deity’s favored weapon. For him it is his deity’s favored weapon wherever a rule refers to one, including his proficiencies, [[rangoric-srd/classes/Warpriest#^warpriest-focus-weapon|focus weapon]], and [[rangoric-srd/classes/Warpriest#^warpriest-sacred-weapon|sacred weapon]]. He can change it later through [[rangoric-srd/unearthed-arcana/Campaign Systems/Retraining#Class Feature|retraining]]. ^warpriest-favored-weapon

**Spells**: A warpriest casts divine spells drawn from the [[rangoric-srd/spells/Cleric Spell List|cleric spell list]]. His alignment, however, can restrict him from casting certain spells opposed to his moral or ethical beliefs; see [[rangoric-srd/classes/Warpriest#^warpriest-chaotic-evil-good-and-lawful-spells|Chaotic, Evil, Good, and Lawful Spells]], below. A warpriest must choose and prepare his spells in advance. ^warpriest-spells

A warpriest’s highest level of spells is 6th. Cleric spells of 7th level and above are not on the warpriest class spell list, and a warpriest cannot use spell completion or spell trigger magic items (without making a successful Emulation check) of cleric spells of 7th level or higher.

To prepare or cast a spell, a warpriest must have a Wisdom score equal to at least 10 + the spell’s level. The attack bonus of a warpriest’s spell is the spell’s level + the warpriest’s Wisdom modifier.

Like other spellcasters, a warpriest can cast only a certain number of spells of each spell level per day. His base daily spell allotment is given on [[rangoric-srd/classes/Warpriest#^table-the-warpriest|Table: The Warpriest]]. In addition, he receives bonus spells per day if he has a high Wisdom score.

Warpriests meditate or pray for their spells. Each warpriest must choose a time when he must spend 1 hour each day in quiet contemplation or supplication to regain his daily allotment of spells. A warpriest can prepare and cast any spell on the cleric spell list, provided that he can cast spells of that level, but he must choose which spells to prepare during his daily meditation.

**Aura (Ex)**: A warpriest of a chaotic, evil, good, or lawful deity has a particularly powerful aura (as a cleric) corresponding to the deity’s alignment (see _[[rangoric-srd/spells/Detect Evil|detect evil]]_ for details). ^warpriest-aura

**Blessings (Su)**: A warpriest’s deity influences his alignment, what magic he can perform, his values, and how others see him. Each warpriest can select two [[rangoric-srd/class-options/blessings/Blessings|blessings]] from among those granted by his deity (each deity grants the blessings tied to its domains). A warpriest can select an alignment blessing (Chaos, Evil, Good, or Law) only if his alignment matches that domain. If a warpriest isn’t devoted to a particular deity, he still selects two blessings to represent his spiritual inclinations and abilities, subject to GM approval. The restriction on alignment domains still applies. ^warpriest-blessings

Each blessing grants a minor power at 1st level and a major power at 10th level. A warpriest can call upon the power of his blessings a number of times per day (in any combination) equal to 3 + 1/2 his warpriest level (to a maximum of 13 times per day at 20th level). Each time he calls upon any one of his blessings, it counts against his daily limit. The attack bonus of these blessings is 1/2 the warpriest’s level + the warpriest’s Wisdom modifier.

If a warpriest also has levels in a class that grants cleric [[rangoric-srd/class-options/domains/Domains|domains]], the blessings chosen must match the domains selected by that class. Subject to GM discretion, the warpriest can change his former blessings or domains to make them conform.

The blessings are in [[rangoric-srd/class-options/blessings/Blessings|Blessings]], one note each, and are embedded below. Deities grant blessings of the same name as the domains they grant. Unless otherwise noted, using a blessing is a standard action. If a blessing’s power duplicates a spell effect, the warpriest’s caster level for that power is equal to his warpriest level.

Blessings that affect weapons and armor benefit anyone who wields or wears those items, not just the warpriest.

![[rangoric-srd/class-options/blessings/Air (Blessing)]]

![[rangoric-srd/class-options/blessings/Animal (Blessing)]]

![[rangoric-srd/class-options/blessings/Artifice (Blessing)]]

![[rangoric-srd/class-options/blessings/Chaos (Blessing)]]

![[rangoric-srd/class-options/blessings/Charm (Blessing)]]

![[rangoric-srd/class-options/blessings/Community (Blessing)]]

![[rangoric-srd/class-options/blessings/Darkness (Blessing)]]

![[rangoric-srd/class-options/blessings/Death (Blessing)]]

![[rangoric-srd/class-options/blessings/Destruction (Blessing)]]

![[rangoric-srd/class-options/blessings/Earth (Blessing)]]

![[rangoric-srd/class-options/blessings/Earthquake (Blessing)]]

![[rangoric-srd/class-options/blessings/Evil (Blessing)]]

![[rangoric-srd/class-options/blessings/Fire (Blessing)]]

![[rangoric-srd/class-options/blessings/Flood (Blessing)]]

![[rangoric-srd/class-options/blessings/Glory (Blessing)]]

![[rangoric-srd/class-options/blessings/Good (Blessing)]]

![[rangoric-srd/class-options/blessings/Healing (Blessing)]]

![[rangoric-srd/class-options/blessings/Knowledge (Blessing)]]

![[rangoric-srd/class-options/blessings/Law (Blessing)]]

![[rangoric-srd/class-options/blessings/Liberation (Blessing)]]

![[rangoric-srd/class-options/blessings/Luck (Blessing)]]

![[rangoric-srd/class-options/blessings/Madness (Blessing)]]

![[rangoric-srd/class-options/blessings/Magic (Blessing)]]

![[rangoric-srd/class-options/blessings/Nobility (Blessing)]]

![[rangoric-srd/class-options/blessings/Plant (Blessing)]]

![[rangoric-srd/class-options/blessings/Protection (Blessing)]]

![[rangoric-srd/class-options/blessings/Repose (Blessing)]]

![[rangoric-srd/class-options/blessings/Rune (Blessing)]]

![[rangoric-srd/class-options/blessings/Strength (Blessing)]]

![[rangoric-srd/class-options/blessings/Sun (Blessing)]]

![[rangoric-srd/class-options/blessings/Tornado (Blessing)]]

![[rangoric-srd/class-options/blessings/Travel (Blessing)]]

![[rangoric-srd/class-options/blessings/Trickery (Blessing)]]

![[rangoric-srd/class-options/blessings/War (Blessing)]]

![[rangoric-srd/class-options/blessings/Water (Blessing)]]

![[rangoric-srd/class-options/blessings/Weather (Blessing)]]

![[rangoric-srd/class-options/blessings/Wildfire (Blessing)]]

**Focus Weapon**: At 1st level, a warpriest receives [[rangoric-srd/feats/Weapon Focus|Weapon Focus]] as a bonus feat (he can choose any weapon, not just his deity’s favored weapon). ^warpriest-focus-weapon

**Orisons**: Warpriests can prepare a number of orisons, or 0-level spells, each day as noted on [[rangoric-srd/classes/Warpriest#^table-the-warpriest|Table: The Warpriest]]. These spells are cast as any other spell, but aren’t expended when cast and can be used again. ^warpriest-orisons

**Sacred Weapon (Su)**: At 1st level, weapons wielded by a warpriest are charged with the power of his faith. In addition to the favored weapon of his deity, the warpriest can designate a weapon as a sacred weapon by selecting that weapon with the Weapon Focus feat; if he has multiple Weapon Focus feats, this ability applies to all of them. Whenever the warpriest hits with his sacred weapon, the weapon damage is based on his level and not the weapon type. The damage for Medium warpriests is listed on [[rangoric-srd/classes/Warpriest#^table-the-warpriest|Table: The Warpriest]]; see [[rangoric-srd/classes/Warpriest#^table-warpriest-sacred-weapon-damage|Table: Small or Large Warpriest Sacred Weapon Damage]] for Small and Large warpriests. The warpriest can decide to use the weapon’s base damage instead of the sacred weapon damage—this must be declared before the attack roll is made. (If the weapon’s base damage exceeds the sacred weapon damage, its damage is unchanged.) This increase in damage does not affect any other aspect of the weapon, and doesn’t apply to alchemical items, bombs, or other weapons that only deal energy damage. ^warpriest-sacred-weapon

At 4th level, the warpriest gains the ability to enhance one of his sacred weapons with divine power as a swift action. This power grants the weapon a +1 enhancement bonus. For every 4 levels beyond 4th, this bonus increases by 1 (to a maximum of +5 at 20th level). If the warpriest has more than one sacred weapon, he can enhance another on the following round by using another swift action. The warpriest can use this ability a number of rounds per day equal to his warpriest level, but these rounds need not be consecutive.

These bonuses stack with any existing bonuses the weapon might have, to a maximum of +5. The warpriest can enhance a weapon with any of the following weapon special abilities: _[[rangoric-srd/magic-items/weapon-abilities/Brilliant Energy|brilliant energy]]_, _[[rangoric-srd/magic-items/weapon-abilities/Defending|defending]]_, _[[rangoric-srd/magic-items/weapon-abilities/Disruption|disruption]]_, _[[rangoric-srd/magic-items/weapon-abilities/Flaming|flaming]]_, _[[rangoric-srd/magic-items/weapon-abilities/Frost|frost]]_, _[[rangoric-srd/magic-items/weapon-abilities/Keen|keen]]_, and _[[rangoric-srd/magic-items/weapon-abilities/Shock|shock]]_. In addition, if the warpriest is chaotic, he can add _[[rangoric-srd/magic-items/weapon-abilities/Anarchic|anarchic]]_ and _[[rangoric-srd/magic-items/weapon-abilities/Vicious|vicious]]_. If he is evil, he can add _[[rangoric-srd/magic-items/weapon-abilities/Mighty Cleaving|mighty cleaving]]_ and _[[rangoric-srd/magic-items/weapon-abilities/Unholy|unholy]]_. If he is good, he can add _[[rangoric-srd/magic-items/weapon-abilities/Ghost Touch (Weapon Special Ability)|ghost touch]]_ and _[[rangoric-srd/magic-items/weapon-abilities/Holy|holy]]_. If he is lawful, he can add _[[rangoric-srd/magic-items/weapon-abilities/Axiomatic|axiomatic]]_ and _[[rangoric-srd/magic-items/weapon-abilities/Merciful|merciful]]_. If he is neutral (with no other alignment components), he can add _[[rangoric-srd/magic-items/weapon-abilities/Spell Storing|spell storing]]_ and _[[rangoric-srd/magic-items/weapon-abilities/Thundering|thundering]]_. Adding any of these special abilities replaces an amount of bonus equal to the special ability’s base cost. Duplicate abilities do not stack. The weapon must have at least a +1 enhancement bonus before any other special abilities can be added.

If multiple weapons are enhanced, each one consumes rounds of use individually. The enhancement bonus and special abilities are determined the first time the ability is used each day, and cannot be changed until the next day. These bonuses do not apply if another creature is wielding the weapon, but they continue to be in effect if the weapon otherwise leaves the warpriest’s possession (such as if the weapon is thrown). This ability can be ended as a free action at the start of the warpriest’s turn (that round does not count against the total duration, unless the ability is resumed during the same round). If the warpriest uses this ability on a double weapon, the effects apply to only one end of the weapon.

**Spontaneous Casting**: A good warpriest (or a neutral warpriest of a good deity) can channel stored spell energy into healing spells that he did not prepare ahead of time. The warpriest can expend any prepared spell that isn’t an orison to cast any cure spell of the same spell level or lower. A cure spell is any spell with “cure” in its name. ^warpriest-spontaneous-casting

An evil warpriest (or a neutral warpriest of an evil deity) can’t convert spells to cure spells, but can convert them to inflict spells. An inflict spell is any spell with “inflict” in its name.

A warpriest that is neither good nor evil and whose deity is neither good nor evil chooses whether he can convert spells into either cure spells or inflict spells. Once this choice is made, it cannot be changed. This choice also determines whether the warpriest channels positive or negative energy (see [[rangoric-srd/classes/Warpriest#^warpriest-channel-energy|Channel Energy]], below).

**Chaotic, Evil, Good, and Lawful Spells**: A warpriest cannot cast spells of an alignment opposed to his own or his deity’s (if he has a deity). Spells associated with particular alignments are indicated by the chaotic, evil, good, and lawful descriptors in their spell descriptions. ^warpriest-chaotic-evil-good-and-lawful-spells

**Bonus Languages**: A warpriest’s bonus language options include Abyssal, Celestial, and Infernal. These choices are in addition to the bonus languages available to the character because of his ancestry. ^warpriest-bonus-languages

**Fervor (Su)**: At 2nd level, a warpriest can draw upon the power of his faith to heal wounds or harm foes. He can also use this ability to quickly cast spells that aid in his struggles. This ability can be used a number of times per day equal to 1/2 his warpriest level + his Wisdom modifier. ^warpriest-fervor

By expending one use of this ability, a good warpriest (or one who worships a good deity) can touch a creature to heal it of 1d6 points of damage, plus an additional 1d6 points of damage for every 3 warpriest levels he possesses above 2nd (to a maximum of 7d6 at 20th level). Using this ability is a standard action (unless the warpriest targets himself, in which case it’s a swift action). Alternatively, the warpriest can use this ability to harm an undead creature, dealing the same amount of damage he would otherwise heal with a melee touch attack. Using fervor in this way is a standard action that provokes an attack of opportunity. Undead have no defense against this damage. This counts as positive energy.

An evil warpriest (or one who worships an evil deity) can use this ability to instead deal damage to living creatures with a melee touch attack and heal undead creatures with a touch. This counts as negative energy.

A neutral warpriest who worships a neutral deity (or one who is not devoted to a particular deity) uses this ability as a good warpriest if he chose to spontaneously cast cure spells or as an evil warpriest if he chose to spontaneously cast inflict spells.

As a swift action, a warpriest can expend one use of this ability to cast any one warpriest spell he has prepared. When cast in this way, the spell can target only the warpriest, even if it could normally affect other or multiple targets. Spells cast in this way ignore somatic components and do not provoke attacks of opportunity. The warpriest does not need to have a free hand to cast a spell in this way.

**Bonus Feats**: At 3rd level and every 3 levels thereafter, a warpriest gains a bonus feat in addition to those gained from normal advancement. These bonus feats must be selected from those listed as [[rangoric-srd/feats/Feats Fighter Bonus|combat feats]]. The warpriest must meet the prerequisites for these feats, but he treats his warpriest level as his base attack bonus for these feats (in addition to base attack bonuses gained from other classes and ancestry Hit Dice). Finally, for the purposes of these feats, the warpriest can select feats that have a minimum number of fighter levels as a prerequisite, treating his warpriest level as his fighter level. ^warpriest-bonus-feats

**Channel Energy (Su)**: Starting at 4th level, a warpriest can release a wave of energy ([[rangoric-srd/combat/Combat Special Attacks#Channel Energy|channel energy]]) by channeling the power of his faith through his holy (or unholy) symbol. This energy can be used to deal or heal damage, depending on the type of energy channeled and the creatures targeted. Using this ability is a standard action that expends two uses of his fervor ability and doesn’t provoke an attack of opportunity. The warpriest must present a holy (or unholy) symbol to use this ability. ^warpriest-channel-energy

A good warpriest (or one who worships a good deity) channels positive energy and can choose to heal living creatures or to deal damage to undead creatures. An evil warpriest (or one who worships an evil deity) channels negative energy and can choose to deal damage to living creatures or heal undead creatures. A neutral warpriest who worships a neutral deity (or one who is not devoted to a particular deity) channels positive energy if he chose to spontaneously cast cure spells or negative energy if he chose to spontaneously cast inflict spells.

Channeling energy causes a burst that affects all creatures of one type (either undead or living) in a 30-foot radius centered on the warpriest. The amount of damage dealt or healed is equal to the amount listed in the [[rangoric-srd/classes/Warpriest#^warpriest-fervor|fervor]] ability. Channeled energy that deals damage attacks the Will of each creature, its attack bonus 1/2 the warpriest’s level + the warpriest’s Wisdom modifier, and deals half damage on a miss. Creatures healed by channeled energy cannot exceed their maximum hit point total—all excess healing is lost. A warpriest can choose whether or not to include himself in this effect.

A warpriest can turn undead only by taking the [[rangoric-srd/feats/Turn Undead|Turn Undead]] feat; a warpriest who channels negative energy can command undead only by taking the [[rangoric-srd/feats/Command Undead (Feat)|Command Undead]] feat.

**Sacred Armor (Su)**: At 7th level, the warpriest gains the ability to enhance his armor with divine power as a swift action. This power grants the armor a +1 enhancement bonus. For every 3 levels beyond 7th, this bonus increases by 1 (to a maximum of +5 at 19th level). The warpriest can use this ability a number of minutes per day equal to his warpriest level. This duration must be used in 1-minute increments, but they don’t need to be consecutive. ^warpriest-sacred-armor

These bonuses stack with any existing bonuses the armor might have, to a maximum of +5. The warpriest can enhance armor with any of the following armor special abilities: _energy resistance_ (normal, improved, and greater), _[[rangoric-srd/magic-items/armor-abilities/Fortification|fortification]]_ (heavy, light, or moderate), _[[rangoric-srd/magic-items/armor-abilities/Glamered|glamered]]_, and _[[rangoric-srd/magic-items/armor-abilities/Spell Resistance (Armor Special Ability)|spell resistance]]_ (13, 15, 17, and 19). Adding any of these special abilities replaces an amount of bonus equal to the special ability’s base cost. For this purpose, _[[rangoric-srd/magic-items/armor-abilities/Glamered|glamered]]_ counts as a +1 bonus, _energy resistance_ counts as +2, _improved energy resistance_ counts as +4, and _greater energy resistance_ counts as +5. Duplicate abilities do not stack. The armor must have at least a +1 enhancement bonus before any other special abilities can be added.

The enhancement bonus and armor special abilities are determined the first time the ability is used each day and cannot be changed until the next day. These bonuses apply only while the warpriest is wearing the armor, and end immediately if the armor is removed or leaves the warpriest’s possession. This ability can be ended as a free action at the start of the warpriest’s turn. This ability cannot be applied to a shield.

When the warpriest uses this ability, he can also use his sacred weapon ability as a free action by expending one use of his fervor.

**Aspect of War (Su)**: At 20th level, the warpriest can channel an aspect of war, growing in power and martial ability. After activating this ability, for 1 minute the warpriest treats his level as his base attack bonus, gains [[rangoric-srd/rules/Special Abilities and Conditions#Damage Reduction|DR]] 10/—, and can move at his full normal speed regardless of the armor he is wearing or his encumbrance. In addition, the blessings he calls upon don’t count against his daily limit during this time. ^warpriest-aspect-of-war

**Archetypes**: A warpriest can take one or more [[rangoric-srd/class-options/archetypes/Archetypes|archetypes]], which replace some of the class features above with others. The warpriest’s archetypes, with what each replaces: ^warpriest-archetypes

![[rangoric-srd/class-options/archetypes/Archetypes Index.base#Warpriest]]

**Class Bonuses**: Members of some ancestries gain a [[rangoric-srd/ancestries/PC Ancestries#^class-bonuses|class bonus]] for each level they have in this class. The warpriest’s class bonuses, by ancestry: ^warpriest-class-bonuses

![[rangoric-srd/ancestries/class-bonuses/Class Bonuses.base#Warpriest]]

**Ex-Warpriests**: A warpriest who grossly violates the code of conduct required by his god loses all spells and class features, except for his armor, shield, weapon proficiencies, and bonus feats. He cannot thereafter gain levels as a warpriest of that god until he atones for his deeds (see the _[[rangoric-srd/spells/Atonement|atonement]]_ spell). ^warpriest-ex-warpriests
