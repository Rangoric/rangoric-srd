---
srd-type: "class"
section: "Classes"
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
image: "[[rangoric-art/pictures/class-occultist.png]]"
cssclasses: [srd-card, srd-class]
decks:
  - id: occultist-spellcasting-level
    name: "Spellcasting"
    capacity:
      - tag: spellcasting/occultist
        value: 1
  - id: occultist-features
    name: "Class Features"
    cards: [hit-die-d8, bab-medium, fortitude-good, reflex-poor, will-good, skill-points-4, occultist-level-point]
  - id: occultist-implement-schools-1
    name: "Implement Schools"
    capacity:
      - tag: option-type/implement-school
        value: 2
  - id: occultist-implement-school
    name: "Implement School"
    capacity:
      - tag: option-type/implement-school
        value: 1
  - id: occultist-focus-power-1
    name: "Focus Power"
    capacity:
      - tag: option-type/focus-power
        value: 1
      - tag: focus-power-level/3
        value: 0
      - tag: focus-power-level/5
        value: 0
      - tag: focus-power-level/7
        value: 0
      - tag: focus-power-level/9
        value: 0
      - tag: focus-power-level/11
        value: 0
  - id: occultist-focus-power-3
    name: "Focus Power"
    capacity:
      - tag: option-type/focus-power
        value: 1
      - tag: focus-power-level/5
        value: 0
      - tag: focus-power-level/7
        value: 0
      - tag: focus-power-level/9
        value: 0
      - tag: focus-power-level/11
        value: 0
  - id: occultist-focus-power-5
    name: "Focus Power"
    capacity:
      - tag: option-type/focus-power
        value: 1
      - tag: focus-power-level/7
        value: 0
      - tag: focus-power-level/9
        value: 0
      - tag: focus-power-level/11
        value: 0
  - id: occultist-focus-power-7
    name: "Focus Power"
    capacity:
      - tag: option-type/focus-power
        value: 1
      - tag: focus-power-level/9
        value: 0
      - tag: focus-power-level/11
        value: 0
  - id: occultist-focus-power-9
    name: "Focus Power"
    capacity:
      - tag: option-type/focus-power
        value: 1
      - tag: focus-power-level/11
        value: 0
  - id: occultist-focus-power-11
    name: "Focus Power"
    capacity:
      - tag: option-type/focus-power
        value: 1
cards:
  - id: occultist-spellcasting
    name: "Occultist Spellcasting"
    tags: [spellcasting, spellcasting/occultist, spellcasting-ability/intelligence, spell-type/psychic, unique, abstract]
    effects:
      - on: Occultist Caster Level
        type: levels
        magnitude: 1
      - override: query-occultist-caster-level
      - override: query-occultist-caster-level-for
      - override: query-occultist-casts-spell-level
      - override: query-occultist-on-spell-list
  - id: query-occultist-caster-level
    name: "Occultist Caster Level"
    tags: [query]
    overrides: query-caster-level
    steps:
      - add-value: [Occultist Caster Level, Caster Level]
        best-of: [alchemical, competence, enhancement, inherent, insight, luck, morale, profane, sacred, trait]
        sum-of: [levels, ancestry, circumstance, untyped, penalty]
      - add-query: query-negative-level-penalty
      - at-least: 0
  - id: query-occultist-caster-level-for
    name: "Occultist Caster Level For"
    tags: [query]
    overrides: query-caster-level-for
    params: [casting]
    steps:
      - count-cards-by-tags: [spellcasting/occultist, $casting]
      - at-most: 1
      - multiply-query: query-occultist-caster-level
  - id: query-occultist-casts-spell-level
    name: "Occultist Casts Spell Level"
    tags: [query]
    overrides: query-casts-spell-level
    params: [casting, spell-level]
    steps:
      - count-cards-by-tags: [spellcasting/occultist, $casting]
      - at-most: 1
      - multiply-query: query-spell-level-reached
        query-params:
          highest-spell-level: Occultist Highest Spell Level
          lowest-spell-level: 0
          spell-level: $spell-level
      - multiply-query: query-spell-level-score-met
        query-params:
          class: spellcasting/occultist
          ability-for: spellcasting-ability-for/occultist
          spell-level: $spell-level
  - id: query-occultist-on-spell-list
    name: "Occultist On Spell List"
    tags: [query]
    overrides: query-on-spell-list
    params: [casting]
    steps:
      - count-subject-tags: spell-level/occultist-0
      - count-subject-tags: spell-level/occultist-1
      - count-subject-tags: spell-level/occultist-2
      - count-subject-tags: spell-level/occultist-3
      - count-subject-tags: spell-level/occultist-4
      - count-subject-tags: spell-level/occultist-5
      - count-subject-tags: spell-level/occultist-6
      - at-most: 1
      - multiply-query: query-casts-as
        query-params:
          class: spellcasting/occultist
          casting: $casting
  - id: occultist-spellcasting-1
    base: occultist-spellcasting
    name: "Occultist Spellcasting 1"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/occultist
        minimum: 1
    effects:
      - on: Occultist Highest Spell Level
        type: base
        magnitude: 1
      - on: Occultist Spells per Day (1st)
        type: base
        magnitude: 1
  - id: occultist-spellcasting-2
    base: occultist-spellcasting
    name: "Occultist Spellcasting 2"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/occultist
        minimum: 1
    effects:
      - on: Occultist Spells per Day (1st)
        type: base
        magnitude: 2
  - id: occultist-spellcasting-3
    base: occultist-spellcasting
    name: "Occultist Spellcasting 3"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/occultist
        minimum: 2
    effects:
      - on: Occultist Spells per Day (1st)
        type: base
        magnitude: 3
  - id: occultist-spellcasting-4
    base: occultist-spellcasting
    name: "Occultist Spellcasting 4"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/occultist
        minimum: 3
    effects:
      - on: Occultist Highest Spell Level
        type: base
        magnitude: 2
      - on: Occultist Spells per Day (2nd)
        type: base
        magnitude: 1
  - id: occultist-spellcasting-5
    base: occultist-spellcasting
    name: "Occultist Spellcasting 5"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/occultist
        minimum: 4
    effects:
      - on: Occultist Spells per Day (1st)
        type: base
        magnitude: 4
      - on: Occultist Spells per Day (2nd)
        type: base
        magnitude: 2
  - id: occultist-spellcasting-6
    base: occultist-spellcasting
    name: "Occultist Spellcasting 6"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/occultist
        minimum: 5
    effects:
      - on: Occultist Spells per Day (2nd)
        type: base
        magnitude: 3
  - id: occultist-spellcasting-7
    base: occultist-spellcasting
    name: "Occultist Spellcasting 7"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/occultist
        minimum: 6
    effects:
      - on: Occultist Highest Spell Level
        type: base
        magnitude: 3
      - on: Occultist Spells per Day (3rd)
        type: base
        magnitude: 1
  - id: occultist-spellcasting-8
    base: occultist-spellcasting
    name: "Occultist Spellcasting 8"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/occultist
        minimum: 7
    effects:
      - on: Occultist Spells per Day (2nd)
        type: base
        magnitude: 4
      - on: Occultist Spells per Day (3rd)
        type: base
        magnitude: 2
  - id: occultist-spellcasting-9
    base: occultist-spellcasting
    name: "Occultist Spellcasting 9"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/occultist
        minimum: 8
    effects:
      - on: Occultist Spells per Day (1st)
        type: base
        magnitude: 5
      - on: Occultist Spells per Day (3rd)
        type: base
        magnitude: 3
  - id: occultist-spellcasting-10
    base: occultist-spellcasting
    name: "Occultist Spellcasting 10"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/occultist
        minimum: 9
    effects:
      - on: Occultist Highest Spell Level
        type: base
        magnitude: 4
      - on: Occultist Spells per Day (4th)
        type: base
        magnitude: 1
  - id: occultist-spellcasting-11
    base: occultist-spellcasting
    name: "Occultist Spellcasting 11"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/occultist
        minimum: 10
    effects:
      - on: Occultist Spells per Day (3rd)
        type: base
        magnitude: 4
      - on: Occultist Spells per Day (4th)
        type: base
        magnitude: 2
  - id: occultist-spellcasting-12
    base: occultist-spellcasting
    name: "Occultist Spellcasting 12"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/occultist
        minimum: 11
    effects:
      - on: Occultist Spells per Day (2nd)
        type: base
        magnitude: 5
      - on: Occultist Spells per Day (4th)
        type: base
        magnitude: 3
  - id: occultist-spellcasting-13
    base: occultist-spellcasting
    name: "Occultist Spellcasting 13"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/occultist
        minimum: 12
    effects:
      - on: Occultist Highest Spell Level
        type: base
        magnitude: 5
      - on: Occultist Spells per Day (5th)
        type: base
        magnitude: 1
  - id: occultist-spellcasting-14
    base: occultist-spellcasting
    name: "Occultist Spellcasting 14"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/occultist
        minimum: 13
    effects:
      - on: Occultist Spells per Day (4th)
        type: base
        magnitude: 4
      - on: Occultist Spells per Day (5th)
        type: base
        magnitude: 2
  - id: occultist-spellcasting-15
    base: occultist-spellcasting
    name: "Occultist Spellcasting 15"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/occultist
        minimum: 14
    effects:
      - on: Occultist Spells per Day (3rd)
        type: base
        magnitude: 5
      - on: Occultist Spells per Day (5th)
        type: base
        magnitude: 3
  - id: occultist-spellcasting-16
    base: occultist-spellcasting
    name: "Occultist Spellcasting 16"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/occultist
        minimum: 15
    effects:
      - on: Occultist Highest Spell Level
        type: base
        magnitude: 6
      - on: Occultist Spells per Day (6th)
        type: base
        magnitude: 1
  - id: occultist-spellcasting-17
    base: occultist-spellcasting
    name: "Occultist Spellcasting 17"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/occultist
        minimum: 16
    effects:
      - on: Occultist Spells per Day (5th)
        type: base
        magnitude: 4
      - on: Occultist Spells per Day (6th)
        type: base
        magnitude: 2
  - id: occultist-spellcasting-18
    base: occultist-spellcasting
    name: "Occultist Spellcasting 18"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/occultist
        minimum: 17
    effects:
      - on: Occultist Spells per Day (4th)
        type: base
        magnitude: 5
      - on: Occultist Spells per Day (6th)
        type: base
        magnitude: 3
  - id: occultist-spellcasting-19
    base: occultist-spellcasting
    name: "Occultist Spellcasting 19"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/occultist
        minimum: 18
    effects:
      - on: Occultist Spells per Day (5th)
        type: base
        magnitude: 5
      - on: Occultist Spells per Day (6th)
        type: base
        magnitude: 4
  - id: occultist-spellcasting-20
    base: occultist-spellcasting
    name: "Occultist Spellcasting 20"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/occultist
        minimum: 19
    effects:
      - on: Occultist Spells per Day (6th)
        type: base
        magnitude: 5
  - id: occultist-level-0
    name: "Occultist"
    tags: [class-level, class-level/occultist, level-slot, abstract, unique]
    decks: [occultist-features, occultist-spellcasting-level]
  - id: occultist-level-1
    base: occultist-level-0
    name: "Occultist 1"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/occultist
        maximum: 0
        as-of: levels
    decks:
      - id: occultist-features
        cards: [fortitude-good-bonus, will-good-bonus, occultist-focus-powers, occultist-implements, occultist-knacks, occultist-mental-focus]
      - id: occultist-class-skills
        name: "Class Skills"
        cards: [class-skill-acrobatics, class-skill-arcana, class-skill-emulation, class-skill-engineering, class-skill-imitation, class-skill-investigation, class-skill-mysticism, class-skill-perception, class-skill-persuasion, class-skill-sense-motive, class-skill-sleight-of-hand, class-skill-society, class-skill-theology]
      - id: proficiencies
        name: "Proficiencies"
        cards: [simple-weapon-proficiency, martial-weapon-proficiency, armor-proficiency-light, armor-proficiency-medium, shield-proficiency]
      - occultist-implement-schools-1
      - occultist-focus-power-1
  - id: occultist-level-2
    base: occultist-level-0
    name: "Occultist 2"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/occultist
        minimum: 1
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/occultist
        maximum: 1
        as-of: levels
    decks:
      - occultist-implement-school
      - id: occultist-features
        cards: [occultist-magic-item-skill, occultist-object-reading]
  - id: occultist-level-3
    base: occultist-level-0
    name: "Occultist 3"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/occultist
        minimum: 2
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/occultist
        maximum: 2
        as-of: levels
    decks:
      - occultist-focus-power-3
  - id: occultist-level-4
    base: occultist-level-0
    name: "Occultist 4"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/occultist
        minimum: 3
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/occultist
        maximum: 3
        as-of: levels
    decks:
      - id: occultist-features
        cards: [occultist-shift-focus]
  - id: occultist-level-5
    base: occultist-level-0
    name: "Occultist 5"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/occultist
        minimum: 4
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/occultist
        maximum: 4
        as-of: levels
    decks:
      - occultist-focus-power-5
      - id: occultist-features
        cards: [occultist-aura-sight]
  - id: occultist-level-6
    base: occultist-level-0
    name: "Occultist 6"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/occultist
        minimum: 5
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/occultist
        maximum: 5
        as-of: levels
    decks:
      - occultist-implement-school
  - id: occultist-level-7
    base: occultist-level-0
    name: "Occultist 7"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/occultist
        minimum: 6
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/occultist
        maximum: 6
        as-of: levels
    decks:
      - occultist-focus-power-7
  - id: occultist-level-8
    base: occultist-level-0
    name: "Occultist 8"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/occultist
        minimum: 7
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/occultist
        maximum: 7
        as-of: levels
    decks:
      - id: occultist-features
        cards: [occultist-magic-circles, occultist-outside-contact]
  - id: occultist-level-9
    base: occultist-level-0
    name: "Occultist 9"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/occultist
        minimum: 8
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/occultist
        maximum: 8
        as-of: levels
    decks:
      - occultist-focus-power-9
  - id: occultist-level-10
    base: occultist-level-0
    name: "Occultist 10"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/occultist
        minimum: 9
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/occultist
        maximum: 9
        as-of: levels
    decks:
      - occultist-implement-school
  - id: occultist-level-11
    base: occultist-level-0
    name: "Occultist 11"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/occultist
        minimum: 10
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/occultist
        maximum: 10
        as-of: levels
    decks:
      - occultist-focus-power-11
  - id: occultist-level-12
    base: occultist-level-0
    name: "Occultist 12"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/occultist
        minimum: 11
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/occultist
        maximum: 11
        as-of: levels
    decks:
      - id: occultist-features
        cards: [occultist-binding-circles]
  - id: occultist-level-13
    base: occultist-level-0
    name: "Occultist 13"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/occultist
        minimum: 12
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/occultist
        maximum: 12
        as-of: levels
    decks:
      - occultist-focus-power-11
  - id: occultist-level-14
    base: occultist-level-0
    name: "Occultist 14"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/occultist
        minimum: 13
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/occultist
        maximum: 13
        as-of: levels
    decks:
      - occultist-implement-school
  - id: occultist-level-15
    base: occultist-level-0
    name: "Occultist 15"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/occultist
        minimum: 14
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/occultist
        maximum: 14
        as-of: levels
    decks:
      - occultist-focus-power-11
  - id: occultist-level-16
    base: occultist-level-0
    name: "Occultist 16"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/occultist
        minimum: 15
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/occultist
        maximum: 15
        as-of: levels
    decks:
      - id: occultist-features
        cards: [occultist-fast-circles]
  - id: occultist-level-17
    base: occultist-level-0
    name: "Occultist 17"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/occultist
        minimum: 16
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/occultist
        maximum: 16
        as-of: levels
    decks:
      - occultist-focus-power-11
  - id: occultist-level-18
    base: occultist-level-0
    name: "Occultist 18"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/occultist
        minimum: 17
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/occultist
        maximum: 17
        as-of: levels
    decks:
      - occultist-implement-school
  - id: occultist-level-19
    base: occultist-level-0
    name: "Occultist 19"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/occultist
        minimum: 18
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/occultist
        maximum: 18
        as-of: levels
    decks:
      - occultist-focus-power-11
  - id: occultist-level-20
    base: occultist-level-0
    name: "Occultist 20"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/occultist
        minimum: 19
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/occultist
        maximum: 19
        as-of: levels
    decks:
      - id: occultist-features
        cards: [occultist-implement-mastery]
  - id: occultist-level-point
    name: "Occultist Level +1"
    on: Occultist Level
    type: levels
    magnitude: 1
  - id: query-occultist-level
    name: "Occultist Level"
    tags: [query]
    steps:
      - add-value: Occultist Level
        sum-of: [levels]
  - id: occultist-focus-powers
    name: "Focus Powers"
  - id: occultist-implements
    name: "Implements"
  - id: occultist-knacks
    name: "Knacks"
  - id: occultist-mental-focus
    name: "Mental Focus"
    tags: [mental-focus-pool]
    scalars:
      - id: points-spent
        max: query-occultist-mental-focus
  - id: occultist-magic-item-skill
    name: "Magic Item Skill"
    effects:
      - on: Emulation
        type: untyped
        magnitude: 1
        conditional-when-query: query-occultist-level
        conditional-minimum: 2
      - on: Emulation
        type: untyped
        magnitude: 1
        conditional-when-query: query-occultist-level
        conditional-minimum: 4
      - on: Emulation
        type: untyped
        magnitude: 1
        conditional-when-query: query-occultist-level
        conditional-minimum: 6
      - on: Emulation
        type: untyped
        magnitude: 1
        conditional-when-query: query-occultist-level
        conditional-minimum: 8
      - on: Emulation
        type: untyped
        magnitude: 1
        conditional-when-query: query-occultist-level
        conditional-minimum: 10
      - on: Emulation
        type: untyped
        magnitude: 1
        conditional-when-query: query-occultist-level
        conditional-minimum: 12
      - on: Emulation
        type: untyped
        magnitude: 1
        conditional-when-query: query-occultist-level
        conditional-minimum: 14
      - on: Emulation
        type: untyped
        magnitude: 1
        conditional-when-query: query-occultist-level
        conditional-minimum: 16
      - on: Emulation
        type: untyped
        magnitude: 1
        conditional-when-query: query-occultist-level
        conditional-minimum: 18
      - on: Emulation
        type: untyped
        magnitude: 1
        conditional-when-query: query-occultist-level
        conditional-minimum: 20
  - id: occultist-object-reading
    name: "Object Reading"
  - id: occultist-shift-focus
    name: "Shift Focus"
  - id: occultist-aura-sight
    name: "Aura Sight"
  - id: occultist-magic-circles
    name: "Magic Circles"
  - id: occultist-outside-contact
    name: "Outside Contact"
  - id: occultist-binding-circles
    name: "Binding Circles"
  - id: occultist-fast-circles
    name: "Fast Circles"
  - id: occultist-implement-mastery
    name: "Implement Mastery"
    on: Mental Focus Points
    type: untyped
    magnitude: 4
    for: occultist-mental-focus
  - id: query-occultist-mental-focus
    name: "Mental Focus Points"
    tags: [query]
    steps:
      - add-query: query-occultist-level
      - add-query: query-intelligence-modifier
      - add-value: Mental Focus Points
        sum-of: [untyped]
      - at-least: 0
  - id: query-mental-focus-pool
    name: "Mental Focus Pools"
    tags: [query]
    steps:
      - count-cards-by-tags: mental-focus-pool
---

# Occultist

_Class_

![[rangoric-art/pictures/class-occultist.png|300]]

- **Hit Die** d8
- **[[rangoric-srd/rules/Base Attack Bonus|Attack Bonus]]** 3/4
- **[[rangoric-srd/rules/Saving Throws|Good Saves]]** Fortitude, Will
- **Skill Points** 4 + Int
- **Alignment** Any

The occultist focuses on the world around him, grounded in the powers that flow throughout his environment. He studies the magic that infuses everything, from psychic resonances left in everyday items to powerful incantations that fuel the mightiest spells.

The occultist channels his [[rangoric-srd/spells/Magic Overview#Psychic Magic|psychic]] might through implements—items that allow him to focus his power and produce incredible effects. For him, implements are more than simple tools. They are a repository of history and a tie to the events of the past. The occultist uses these implements to influence and change the present, adding his legend to theirs. Though some of these implements might be magic items in their own right, most of them are merely of historical or personal significance to the occultist.

**Role**: Occultists are always eager to travel in the company of adventurers, explorers, and archaeologists, as those three groups of people have a knack for finding items with rich histories and great significance.

## Class Skills

The occultist’s class skills (and the key ability for each skill) are [[rangoric-srd/skills/Acrobatics|Acrobatics]] (Dex), [[rangoric-srd/skills/Arcana|Arcana]] (Int), [[rangoric-srd/skills/Emulation|Emulation]] (Cha), [[rangoric-srd/skills/Engineering|Engineering]] (Int), [[rangoric-srd/skills/Imitation|Imitation]] (Cha), [[rangoric-srd/skills/Investigation|Investigation]] (Int), [[rangoric-srd/skills/Mysticism|Mysticism]] (Int), [[rangoric-srd/skills/Perception|Perception]] (Wis), [[rangoric-srd/skills/Persuasion|Persuasion]] (Cha), [[rangoric-srd/skills/Sense Motive|Sense Motive]] (Wis), [[rangoric-srd/skills/Sleight of Hand|Sleight of Hand]] (Dex), [[rangoric-srd/skills/Society|Society]] (Int), and [[rangoric-srd/skills/Theology|Theology]] (Int).

**Table: The Occultist** ^table-the-occultist

| Level | Special                                          | Spells per Day: 1st | Spells per Day: 2nd | Spells per Day: 3rd | Spells per Day: 4th | Spells per Day: 5th | Spells per Day: 6th |
| ----- | ------------------------------------------------ | ------------------- | ------------------- | ------------------- | ------------------- | ------------------- | ------------------- |
| 1st   | Focus powers, implements 2, knacks, mental focus | 1                   | —                   | —                   | —                   | —                   | —                   |
| 2nd   | Implements 3, magic item skill, object reading   | 2                   | —                   | —                   | —                   | —                   | —                   |
| 3rd   | Focus power                                      | 3                   | —                   | —                   | —                   | —                   | —                   |
| 4th   | Shift focus                                      | 3                   | 1                   | —                   | —                   | —                   | —                   |
| 5th   | Aura sight, focus power                          | 4                   | 2                   | —                   | —                   | —                   | —                   |
| 6th   | Implements 4                                     | 4                   | 3                   | —                   | —                   | —                   | —                   |
| 7th   | Focus power                                      | 4                   | 3                   | 1                   | —                   | —                   | —                   |
| 8th   | Magic circles, outside contact 1                 | 4                   | 4                   | 2                   | —                   | —                   | —                   |
| 9th   | Focus power                                      | 5                   | 4                   | 3                   | —                   | —                   | —                   |
| 10th  | Implements 5                                     | 5                   | 4                   | 3                   | 1                   | —                   | —                   |
| 11th  | Focus power                                      | 5                   | 4                   | 4                   | 2                   | —                   | —                   |
| 12th  | Binding circles, outside contact 2               | 5                   | 5                   | 4                   | 3                   | —                   | —                   |
| 13th  | Focus power                                      | 5                   | 5                   | 4                   | 3                   | 1                   | —                   |
| 14th  | Implements 6                                     | 5                   | 5                   | 4                   | 4                   | 2                   | —                   |
| 15th  | Focus power                                      | 5                   | 5                   | 5                   | 4                   | 3                   | —                   |
| 16th  | Fast circles, outside contact 3                  | 5                   | 5                   | 5                   | 4                   | 3                   | 1                   |
| 17th  | Focus power                                      | 5                   | 5                   | 5                   | 4                   | 4                   | 2                   |
| 18th  | Implements 7                                     | 5                   | 5                   | 5                   | 5                   | 4                   | 3                   |
| 19th  | Focus power                                      | 5                   | 5                   | 5                   | 5                   | 5                   | 4                   |
| 20th  | Implement mastery, outside contact 4             | 5                   | 5                   | 5                   | 5                   | 5                   | 5                   |

## Class Features

All of the following are class features of the occultist.

**Weapon and Armor Proficiency**: An occultist is proficient with all simple and martial weapons, light armor, medium armor, and shields (except tower shields). ^occultist-proficiency

**Spells**: An occultist casts [[rangoric-srd/spells/Magic Overview#Psychic Magic|psychic spells]] drawn from the [[rangoric-srd/spells/Occultist Spell List|occultist spell list]], limited by the implement schools he knows. He can cast any spell he knows without preparing it ahead of time. Every occultist spell has an implement component (see [[rangoric-srd/classes/Occultist#^occultist-implements|Implements]]). To learn or cast a spell, an occultist must have an Intelligence score equal to at least 10 + the spell’s level. The attack bonus of an occultist’s spell equals the spell’s level + the occultist’s Intelligence modifier. ^occultist-spells

An occultist can cast only a certain number of spells of each spell level per day. His base daily spell allotment is given on [[rangoric-srd/classes/Occultist#^table-the-occultist|Table: The Occultist]]. In addition, he gains bonus spells per day if he has a high Intelligence score.

The occultist’s selection of spells is limited. For each implement school he learns to use, he can add one spell of each level he can cast to his list of spells known, chosen from that school’s spell list. If he selects the same implement school multiple times, he adds one spell of each level from that school’s list for each time he has selected that school. When the occultist learns to cast a new level of spells, he immediately adds one spell of that level to his list of spells known from each implement school he knows (plus any extra spells from schools he has selected multiple times).

At 5th level and every 3 occultist levels thereafter (8th, 11th, and so on), an occultist can choose to learn a new spell in place of one he already knows. In effect, the occultist loses the old spell in exchange for the new one. The new spell’s level must be the same as that of the spell being exchanged, and it must be at least 1 level lower than the highest-level occultist spell the occultist can cast. The spell learned must come from the same list of spells provided by the implement school of the spell lost. An occultist can swap only a single spell at any given level, and must choose whether or not to swap the spell at the same time that he gains new spells known for that level.

An occultist need not prepare his spells in advance. He can cast any spell he knows at any time, assuming he has not yet used up his allotment of spells per day for the spell’s level.

**Focus Powers (Su)**: At 1st level, an occultist learns the base focus power from both of his two implement schools (see [[rangoric-srd/classes/Occultist#^occultist-implements|Implements]] below) and can select one more focus power from the list of those available to him through those schools. Whenever the occultist learns a new implement school, he gains the base power of that school. In addition, at 3rd level and every 2 levels thereafter, he learns a new focus power selected from the options granted by all of the implement schools he knows. The occultist can use focus powers only by expending mental focus (see [[rangoric-srd/classes/Occultist#^occultist-mental-focus|Mental Focus]]). The focus powers are in [[rangoric-srd/class-options/focus-powers/Focus Powers|Focus Powers]], by school. ^occultist-focus-powers

Unless otherwise noted, the attack bonus of a focus power against a defense equals 1/2 the occultist’s level + the occultist’s Intelligence modifier. The occultist can’t select a focus power more than once. Some focus powers require him to reach a specific occultist level before he can choose them.

**Implements (Su)**: At 1st level, an occultist learns to use two implement schools. At 2nd level and every 4 occultist levels thereafter, the occultist learns to use one additional implement school, to a maximum of seven schools at 18th level. Each implement school adds one spell per spell level of that [[rangoric-srd/spells/Schools of Magic|school of magic]] to the occultist’s spell list. No spells from any other school are considered to be on the occultist’s spell list until he selects the associated implement school. He can’t use [[rangoric-srd/magic-items/Magic Item Basics#Using Items|spell trigger or spell completion]] magic items from unknown schools without succeeding at the appropriate [[rangoric-srd/skills/Emulation|Emulation]] check. An occultist can select an implement school more than once in order to learn additional spells from the associated school. ^occultist-implements

Each implement school is represented by a small list of objects. Every day, the occultist selects one item from that school’s list to be his implement for the day for each implement school he knows. The occultist needs only one such item to cast spells of the corresponding school, unless he selected that implement school multiple times, in which case he needs one item for each set of spells gained from that school. Implements don’t need to be magic items, and nonmagical implements don’t take up a magic item slot even if they’re worn. Implements that are not magic items are often of some historical value or of personal significance to the occultist, such as the finger bone of a saint, the broken scepter of a long-dead king, the skull of a mentor’s familiar, or the glass eye of an uncanny ancestor. An [[rangoric-srd/equipment/gear/Occultist's Implement|occultist’s implement]] can be bought as gear.

Whenever an occultist casts a spell, he must have the corresponding implement in his possession and present the implement to the target or toward the area of effect. This act is part of casting the spell and doesn’t require any additional action. If the occultist lacks the corresponding implement, he can attempt to cast the spell, but must succeed at a [[rangoric-srd/rules/Concentration (Check)|concentration check]] (DC = 20 + the spell’s level) to do so. Spells cast by an occultist without the appropriate implement are always treated as if they were cast at the minimum caster level for the spell in question (caster level 1st for a 1st-level spell, caster level 4th for a 2nd-level spell, and so on).

Each implement school also grants a base focus power. This power is added to the list of focus powers possessed by the occultist (see [[rangoric-srd/classes/Occultist#^occultist-mental-focus|Mental Focus]] below). In addition, each implement school grants access to a number of other focus powers that the occultist can select from using his mental focus class feature.

The implement schools, each with its implements, resonant power, base focus power and focus powers, are [[rangoric-srd/class-options/implement-schools/Abjuration Implements|Abjuration]], [[rangoric-srd/class-options/implement-schools/Conjuration Implements|Conjuration]], [[rangoric-srd/class-options/implement-schools/Divination Implements|Divination]], [[rangoric-srd/class-options/implement-schools/Enchantment Implements|Enchantment]], [[rangoric-srd/class-options/implement-schools/Evocation Implements|Evocation]], [[rangoric-srd/class-options/implement-schools/Illusion Implements|Illusion]], [[rangoric-srd/class-options/implement-schools/Necromancy Implements|Necromancy]], and [[rangoric-srd/class-options/implement-schools/Transmutation Implements|Transmutation]] (overview in [[rangoric-srd/class-options/implement-schools/Implement Schools|Implement Schools]]).

**Knacks**: An occultist learns one knack, or 0-level psychic spell, each time he selects an implement school (including when he again selects a school that he has already learned to use). These spells are cast like any other spell, but they can be cast any number of times per day. Knacks cast using any other spell slots because of metamagic feats applied to them, for example, consume spell slots as normal. ^occultist-knacks

**Mental Focus (Su)**: An occultist can invest a portion of his mental focus into his chosen implements for the day, allowing him to utilize a variety of abilities depending on the implements and the amount of mental focus invested in them. An occultist has a number of points of mental focus equal to his occultist level + his Intelligence modifier; these points refresh each day. He can divide this mental focus between his implements in any way he desires. If an implement is lost or destroyed, the focus invested in it is lost as well, though the occultist still refreshes those points of focus normally. ^occultist-mental-focus

Once mental focus is invested inside an implement, the implement gains the resonant power of its implement school, and the occultist can expend the mental focus stored in the implement to activate the associated focus powers he knows. If a resonant power grants a bonus that varies based on the amount of mental focus invested in the implement, the bonus is determined when the focus is invested, and is not reduced or altered by expending the mental focus invested in the item. Once all of the mental focus in an implement has been expended, it loses its resonant power until mental focus is once again invested in the implement.

The implement grants its resonant power to whoever possesses it; the occultist can lend the implement to an ally to assist that ally, but if he does so, he has difficulty casting that implement’s spells (see [[rangoric-srd/classes/Occultist#^occultist-implements|Implements]]) and can’t expend that implement’s focus on focus powers until he retrieves the implement or refreshes his focus.

The occultist refreshes his mental focus once each day after receiving at least 8 hours of sleep. After refreshing his mental focus, the occultist must spend 1 hour preparing his implements and investing them with this power. Mental focus that is not used before the next time the occultist refreshes his focus is lost.

The occultist can choose to save generic mental focus inside his own body instead of investing all of it, but expending this focus comes at a higher cost. Any focus power the occultist activates with generic focus costs twice as much mental focus to use (and to maintain, if applicable). The occultist can expend his generic focus through an appropriate implement on any focus power he knows, but an implement he didn’t invest any focus in at the start of the day grants no resonant power.

**Magic Item Skill (Ex)**: At 2nd level, an occultist’s knowledge of magic items grants him a bonus when attempting to use them. He gains a bonus on all [[rangoric-srd/skills/Emulation|Emulation]] checks equal to 1/2 his occultist level. ^occultist-magic-item-skill

**Object Reading (Su)**: At 2nd level, an occultist learns how to read information from items he examines. Examining an item in this way requires him to spend 1 minute handling the item. If the item is a magic item, the occultist learns its properties and command word as if he had successfully examined the item using _[[rangoric-srd/spells/Detect Magic|detect magic]]_ and succeeded at a Mysticism check. This ability does not reveal whether the item is cursed unless the occultist’s class level is equal to or greater than the caster level of the item. If the item has any historical significance, the occultist learns one piece of information about its past (as determined by the GM). Finally, if the item was last used no longer than 1 day ago per the occultist’s class level, the occultist learns one piece of information about the last creature to use the item. This information might be a glimpse of the creature’s appearance, a brief vision of what it saw while using the item, or perhaps its emotional state when it last used the item. The GM determines what information is gained in this way. This functions like the [[rangoric-srd/skills/Appraise#Psychometry|psychometry]] occult skill unlock, but doesn’t require a skill check and can be used at will. ^occultist-object-reading

**Shift Focus (Su)**: At 4th level, an occultist gains the ability to shift his mental focus from one implement to another, though some of the focus is lost along the way. Shifting mental focus removes a number of points of mental focus from one implement and adds the same number – 1 to another implement; this takes 1 minute of quiet contemplation while touching both implements. The occultist can shift his mental focus only from one implement to another implement; he can’t shift generic focus into an implement. Unlike expending focus normally, this shift can reduce the effect of a resonant power in the implement from which the mental focus was taken. It does not, however, add to the resonant power of the implement to which the focus is added. ^occultist-shift-focus

**Aura Sight (Su)**: At 5th level, the occultist can read the [[rangoric-srd/rules/Auras|auras]] of creatures around him as a standard action. This functions as the _[[rangoric-srd/spells/Aura Sight|aura sight]]_ spell with a duration of 1 round. ^occultist-aura-sight

**Magic Circles (Su)**: At 8th level, an occultist learns how to draw magic circles. To draw a circle, he must have chalk, salt, blood, powdered silver, or some other appropriate substance at hand (although he can press a magic circle into a softer surface such as dirt or clay). Drawing a circle takes 1 minute and requires the occultist to expend 1 point of mental focus (either generic focus or focus from any one of his implements). Once completed, this circle functions as a permanent _magic circle against_ any alignment of the occultist’s choosing (_[[rangoric-srd/spells/Magic Circle against Chaos|chaos]]_, _[[rangoric-srd/spells/Magic Circle against Evil|evil]]_, _[[rangoric-srd/spells/Magic Circle against Good|good]]_, or _[[rangoric-srd/spells/Magic Circle against Law|law]]_). The circle can’t be against a component of the occultist’s alignment (if he is lawful good, for example, it can’t be a _magic circle against good_ or _law_). The circle remains until its form is physically broken (for example, if the lines are smeared or the salt is scattered). Only a living creature can break the circle; environmental effects can’t break it. An occultist can have only one circle created in this way at a time. If he creates a second circle, the first one loses all its magic powers. This type of magic circle can’t normally be focused inward to bind an outsider. ^occultist-magic-circles

**Outside Contact (Su)**: At 8th level, the occultist learns the true name of one particular outsider. This outsider can have no more than 3 Hit Dice. Whenever the occultist creates a magic circle, he can expend 1 additional point of mental focus to focus the circle inward and lure that outsider to the circle (similar to using _[[rangoric-srd/spells/Planar Binding, Lesser|lesser planar binding]]_). The outsider is bound for up to 10 minutes. During this time, the occultist can bargain with the outsider for one piece of information. This requires a payment of at least 20 gp (or items of at least that value that are of interest to the outsider). The bargaining requires the occultist to attempt a [[rangoric-srd/skills/Persuasion|Persuasion]] or [[rangoric-srd/skills/Intimidation|Intimidation]] check opposed by the outsider’s [[rangoric-srd/skills/Sense Motive|Sense Motive]] check. Succeeding at the check by 5 or more reduces this cost to 10 gp. Failure increases the price to 30 gp, whereas failure by 5 or more allows the outsider to escape without giving any information (or receiving payment). The information gained can be anything that might be learned through a divination spell. The information is always correct but is frequently cryptic. It typically takes the outsider 1d3 hours to gather the information, at which point it returns of its own accord to deliver the information as promised. The outsider always resents being used in this way, even if the occultist and the outsider share an alignment component. After the occultist bargains with the outsider, the magic circle loses all power and the outsider is sent back to its home plane. ^occultist-outside-contact

At 12th level and every 4 levels thereafter, the occultist learns to contact one additional outsider of the same type or a different type. Although he can call only one outsider in this way at a time, the occultist can ask such an outsider one additional question per calling for every 4 occultist levels he possesses beyond 8th (to a maximum of four questions at 20th level), all for the same bargaining price. The questions must be in some way related to one another.

At 16th level, in lieu of asking questions, the occultist can demand that the outsider deliver a message to any one friendly creature that the occultist knows personally. The occultist can also task the outsider to deliver one object weighing no more than 1 pound. Either of these demands requires an opposed check as described above. Delivery typically takes 1d4 hours, but this period is reduced to 1d6 minutes if the recipient is within 1 mile of the occultist (or even less if the recipient is within sight). The occultist must be able to accurately describe the recipient in both name and appearance. This ability can’t be used to deliver anything to a location, or to enemies or creatures that are unfriendly to the occultist.

**Binding Circles (Su)**: At 12th level, whenever the occultist creates a magic circle he can expend 1 additional point of mental focus to make it a binding circle. A binding circle is invisible and counts as a [[rangoric-srd/rules/Traps|trap]]. If a living creature of the corresponding alignment steps inside it, the trap triggers and binds the creature inside the circle. While it can move freely within the circle, it can’t leave the circle, make attacks against targets outside the circle, cast spells that cross the circle’s boundary (the circle blocks line of effect from the inside), or use any ability that would allow it to leave the circle or disturb the circle in any way. When the circle traps a creature in this way, the circle attacks its Reflex, its attack bonus 1/2 the occultist’s level + the occultist’s Intelligence modifier, and on a miss the creature dives out of the circle before the magic takes hold. A creature that can see the circle gains a +4 bonus on its Reflex Defense against this attack. If the attack hits, the creature must remain in the circle, although at the end of each hour of imprisonment the circle attacks its Will with the same attack bonus, and it escapes on a miss. A binding circle can be spotted with a successful [[rangoric-srd/skills/Investigation|Investigation]] check (DC = 25 + 1/2 the occultist’s level). It can also be disarmed using [[rangoric-srd/skills/Engineering|Engineering]], with the same DC. Anything crossing the boundary of the circle from the outside, such as a weapon, spell effect, or special ability, immediately breaks the circle and frees the creature trapped inside. ^occultist-binding-circles

**Fast Circles (Su)**: At 16th level, the occultist learns to draw magic circles very quickly. He can draw a magic circle as a full action, but any circle drawn in this way has a duration of 1 minute per occultist level (unless it’s drawn in conjunction with the outside contact class feature, in which case it lasts for 10 minutes as normal). If he draws a binding circle in this way, its duration is 1 round per occultist level. ^occultist-fast-circles

**Implement Mastery (Su)**: At 20th level, an occultist learns to master one of his implements. He selects one implement school. Whenever he uses a focus power from an implement of that school, the attack bonus of any of its effects against defenses increases by 4 and he treats his occultist level as 4 higher when determining the effects and duration of that power. In addition, the occultist gains 4 extra points of mental focus, but these points must always be invested in implements of the mastered school. He can’t save these points or expend them for any ability other than the focus powers of those implements. The hardness of each of the occultist’s implements of the mastered school increases by an additional 20 as long as the item has at least 1 point of mental focus stored within. ^occultist-implement-mastery

**Archetypes**: An occultist can take one or more [[rangoric-srd/class-options/archetypes/Archetypes|archetypes]], which replace some of the class features above with others. The occultist’s archetypes, with what each replaces: ^occultist-archetypes

![[rangoric-srd/class-options/archetypes/Archetypes Index.base#Occultist]]
