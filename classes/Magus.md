---
srd-type: "class"
section: "Classes"
alignment: "Any"
hit-die: "d8"
bab: medium
fort: good
ref: poor
will: good
skill-points: "2 + Int modifier"
status: draft
pi-review: 2026-11-10
kind: "Class"
image: "[[rangoric-art/pictures/class-default.png]]"
cssclasses: [srd-card, srd-class]
decks:
  - id: magus-spellcasting-level
    name: "Spellcasting"
    capacity:
      - tag: spellcasting/magus
        value: 1
  - id: magus-features
    name: "Class Features"
    cards: [hit-die-d8, bab-medium, fortitude-good, reflex-poor, will-good, skill-points-2, magus-level-point]
  - id: magus-arcana-3
    name: "Magus Arcana"
    capacity:
      - tag: option-type/magus-arcana
        value: 1
      - tag: magus-arcana-level/6
        value: 0
      - tag: magus-arcana-level/9
        value: 0
      - tag: magus-arcana-level/12
        value: 0
      - tag: magus-arcana-level/15
        value: 0
  - id: magus-arcana-6
    name: "Magus Arcana"
    capacity:
      - tag: option-type/magus-arcana
        value: 1
      - tag: magus-arcana-level/9
        value: 0
      - tag: magus-arcana-level/12
        value: 0
      - tag: magus-arcana-level/15
        value: 0
  - id: magus-arcana-9
    name: "Magus Arcana"
    capacity:
      - tag: option-type/magus-arcana
        value: 1
      - tag: magus-arcana-level/12
        value: 0
      - tag: magus-arcana-level/15
        value: 0
  - id: magus-arcana-12
    name: "Magus Arcana"
    capacity:
      - tag: option-type/magus-arcana
        value: 1
      - tag: magus-arcana-level/15
        value: 0
  - id: magus-arcana-15
    name: "Magus Arcana"
    capacity:
      - tag: option-type/magus-arcana
        value: 1
  - id: magus-arcana-18
    name: "Magus Arcana"
    capacity:
      - tag: option-type/magus-arcana
        value: 1
  - id: magus-bonus-feat
    name: "Bonus Feat"
    capacity:
      - tag: magus-bonus
        value: 1
  - id: magus-spell-levels
    name: "Spell Levels"
    cards: [magus-spells-0, magus-spells-1, magus-spells-2, magus-spells-3, magus-spells-4, magus-spells-5, magus-spells-6]
  - id: magus-starting-spells
    name: "Starting Spells"
    capacity:
      - tag: spell-level/magus-1
        value: query-starting-spells
        as-of: levels
  - id: magus-spells-gained-1
    name: "Spells Gained (to 1st)"
    capacity:
      - tag: [spell-level/magus-0, spell-level/magus-1]
        value: 2
  - id: magus-spells-gained-2
    name: "Spells Gained (to 2nd)"
    capacity:
      - tag: [spell-level/magus-0, spell-level/magus-1, spell-level/magus-2]
        value: 2
  - id: magus-spells-gained-3
    name: "Spells Gained (to 3rd)"
    capacity:
      - tag: [spell-level/magus-0, spell-level/magus-1, spell-level/magus-2, spell-level/magus-3]
        value: 2
  - id: magus-spells-gained-4
    name: "Spells Gained (to 4th)"
    capacity:
      - tag: [spell-level/magus-0, spell-level/magus-1, spell-level/magus-2, spell-level/magus-3, spell-level/magus-4]
        value: 2
  - id: magus-spells-gained-5
    name: "Spells Gained (to 5th)"
    capacity:
      - tag: [spell-level/magus-0, spell-level/magus-1, spell-level/magus-2, spell-level/magus-3, spell-level/magus-4, spell-level/magus-5]
        value: 2
  - id: magus-spells-gained-6
    name: "Spells Gained (to 6th)"
    capacity:
      - tag: [spell-level/magus-0, spell-level/magus-1, spell-level/magus-2, spell-level/magus-3, spell-level/magus-4, spell-level/magus-5, spell-level/magus-6]
        value: 2
cards:
  - id: magus-spellcasting
    name: "Magus Spellcasting"
    tags: [spellcasting, spellcasting/magus, spellcasting-ability/intelligence, spell-type/arcane, unique, abstract]
    effects:
      - on: Magus Caster Level
        type: levels
        magnitude: 1
      - override: query-magus-caster-level
      - override: query-magus-caster-level-for
      - override: query-magus-casts-spell-level
      - override: query-magus-on-spell-list
  - id: query-magus-caster-level
    name: "Magus Caster Level"
    tags: [query]
    overrides: query-caster-level
    steps:
      - add-value: [Magus Caster Level, Caster Level]
        best-of: [alchemical, competence, enhancement, inherent, insight, luck, morale, profane, sacred, trait]
        sum-of: [levels, ancestry, circumstance, untyped, penalty]
      - add-query: query-negative-level-penalty
      - at-least: 0
  - id: query-magus-caster-level-for
    name: "Magus Caster Level For"
    tags: [query]
    overrides: query-caster-level-for
    params: [casting]
    steps:
      - count-cards-by-tags: [spellcasting/magus, $casting]
      - at-most: 1
      - multiply-query: query-magus-caster-level
  - id: query-magus-casts-spell-level
    name: "Magus Casts Spell Level"
    tags: [query]
    overrides: query-casts-spell-level
    params: [casting, spell-level]
    steps:
      - count-cards-by-tags: [spellcasting/magus, $casting]
      - at-most: 1
      - multiply-query: query-spell-level-reached
        query-params:
          highest-spell-level: Magus Highest Spell Level
          lowest-spell-level: 0
          spell-level: $spell-level
      - multiply-query: query-spell-level-score-met
        query-params:
          class: spellcasting/magus
          ability-for: spellcasting-ability-for/magus
          spell-level: $spell-level
  - id: query-magus-on-spell-list
    name: "Magus On Spell List"
    tags: [query]
    overrides: query-on-spell-list
    params: [casting]
    steps:
      - count-subject-tags: spell-level/magus-0
      - count-subject-tags: spell-level/magus-1
      - count-subject-tags: spell-level/magus-2
      - count-subject-tags: spell-level/magus-3
      - count-subject-tags: spell-level/magus-4
      - count-subject-tags: spell-level/magus-5
      - count-subject-tags: spell-level/magus-6
      - at-most: 1
      - multiply-query: query-casts-as
        query-params:
          class: spellcasting/magus
          casting: $casting
  - id: magus-spellcasting-1
    base: magus-spellcasting
    name: "Magus Spellcasting 1"
    decks: [magus-spell-levels]
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/magus
        minimum: 1
    effects:
      - on: Magus Highest Spell Level
        type: base
        magnitude: 1
      - on: Magus Spells per Day (0)
        type: base
        magnitude: 3
      - on: Magus Spells per Day (1st)
        type: base
        magnitude: 1
  - id: magus-spellcasting-2
    base: magus-spellcasting
    name: "Magus Spellcasting 2"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/magus
        minimum: 1
    effects:
      - on: Magus Spells per Day (0)
        type: base
        magnitude: 4
      - on: Magus Spells per Day (1st)
        type: base
        magnitude: 2
  - id: magus-spellcasting-3
    base: magus-spellcasting
    name: "Magus Spellcasting 3"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/magus
        minimum: 2
    effects:
      - on: Magus Spells per Day (1st)
        type: base
        magnitude: 3
  - id: magus-spellcasting-4
    base: magus-spellcasting
    name: "Magus Spellcasting 4"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/magus
        minimum: 3
    effects:
      - on: Magus Highest Spell Level
        type: base
        magnitude: 2
      - on: Magus Spells per Day (2nd)
        type: base
        magnitude: 1
  - id: magus-spellcasting-5
    base: magus-spellcasting
    name: "Magus Spellcasting 5"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/magus
        minimum: 4
    effects:
      - on: Magus Spells per Day (1st)
        type: base
        magnitude: 4
      - on: Magus Spells per Day (2nd)
        type: base
        magnitude: 2
  - id: magus-spellcasting-6
    base: magus-spellcasting
    name: "Magus Spellcasting 6"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/magus
        minimum: 5
    effects:
      - on: Magus Spells per Day (0)
        type: base
        magnitude: 5
      - on: Magus Spells per Day (2nd)
        type: base
        magnitude: 3
  - id: magus-spellcasting-7
    base: magus-spellcasting
    name: "Magus Spellcasting 7"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/magus
        minimum: 6
    effects:
      - on: Magus Highest Spell Level
        type: base
        magnitude: 3
      - on: Magus Spells per Day (3rd)
        type: base
        magnitude: 1
  - id: magus-spellcasting-8
    base: magus-spellcasting
    name: "Magus Spellcasting 8"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/magus
        minimum: 7
    effects:
      - on: Magus Spells per Day (2nd)
        type: base
        magnitude: 4
      - on: Magus Spells per Day (3rd)
        type: base
        magnitude: 2
  - id: magus-spellcasting-9
    base: magus-spellcasting
    name: "Magus Spellcasting 9"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/magus
        minimum: 8
    effects:
      - on: Magus Spells per Day (1st)
        type: base
        magnitude: 5
      - on: Magus Spells per Day (3rd)
        type: base
        magnitude: 3
  - id: magus-spellcasting-10
    base: magus-spellcasting
    name: "Magus Spellcasting 10"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/magus
        minimum: 9
    effects:
      - on: Magus Highest Spell Level
        type: base
        magnitude: 4
      - on: Magus Spells per Day (4th)
        type: base
        magnitude: 1
  - id: magus-spellcasting-11
    base: magus-spellcasting
    name: "Magus Spellcasting 11"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/magus
        minimum: 10
    effects:
      - on: Magus Spells per Day (3rd)
        type: base
        magnitude: 4
      - on: Magus Spells per Day (4th)
        type: base
        magnitude: 2
  - id: magus-spellcasting-12
    base: magus-spellcasting
    name: "Magus Spellcasting 12"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/magus
        minimum: 11
    effects:
      - on: Magus Spells per Day (2nd)
        type: base
        magnitude: 5
      - on: Magus Spells per Day (4th)
        type: base
        magnitude: 3
  - id: magus-spellcasting-13
    base: magus-spellcasting
    name: "Magus Spellcasting 13"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/magus
        minimum: 12
    effects:
      - on: Magus Highest Spell Level
        type: base
        magnitude: 5
      - on: Magus Spells per Day (5th)
        type: base
        magnitude: 1
  - id: magus-spellcasting-14
    base: magus-spellcasting
    name: "Magus Spellcasting 14"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/magus
        minimum: 13
    effects:
      - on: Magus Spells per Day (4th)
        type: base
        magnitude: 4
      - on: Magus Spells per Day (5th)
        type: base
        magnitude: 2
  - id: magus-spellcasting-15
    base: magus-spellcasting
    name: "Magus Spellcasting 15"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/magus
        minimum: 14
    effects:
      - on: Magus Spells per Day (3rd)
        type: base
        magnitude: 5
      - on: Magus Spells per Day (5th)
        type: base
        magnitude: 3
  - id: magus-spellcasting-16
    base: magus-spellcasting
    name: "Magus Spellcasting 16"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/magus
        minimum: 15
    effects:
      - on: Magus Highest Spell Level
        type: base
        magnitude: 6
      - on: Magus Spells per Day (6th)
        type: base
        magnitude: 1
  - id: magus-spellcasting-17
    base: magus-spellcasting
    name: "Magus Spellcasting 17"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/magus
        minimum: 16
    effects:
      - on: Magus Spells per Day (5th)
        type: base
        magnitude: 4
      - on: Magus Spells per Day (6th)
        type: base
        magnitude: 2
  - id: magus-spellcasting-18
    base: magus-spellcasting
    name: "Magus Spellcasting 18"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/magus
        minimum: 17
    effects:
      - on: Magus Spells per Day (4th)
        type: base
        magnitude: 5
      - on: Magus Spells per Day (6th)
        type: base
        magnitude: 3
  - id: magus-spellcasting-19
    base: magus-spellcasting
    name: "Magus Spellcasting 19"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/magus
        minimum: 18
    effects:
      - on: Magus Spells per Day (5th)
        type: base
        magnitude: 5
      - on: Magus Spells per Day (6th)
        type: base
        magnitude: 4
  - id: magus-spellcasting-20
    base: magus-spellcasting
    name: "Magus Spellcasting 20"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/magus
        minimum: 19
    effects:
      - on: Magus Spells per Day (6th)
        type: base
        magnitude: 5
  - id: magus-level-0
    name: "Magus"
    tags: [class-level, class-level/magus, level-slot, abstract, unique]
    decks: [magus-features, magus-spellcasting-level]
  - id: magus-level-1
    base: magus-level-0
    name: "Magus 1"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/magus
        maximum: 0
        as-of: levels
    decks:
      - id: magus-features
        cards: [fortitude-good-bonus, will-good-bonus, magus-arcane-pool, magus-cantrips, magus-spell-combat, magus-spellbooks]
      - id: magus-class-skills
        name: "Class Skills"
        cards: [class-skill-acrobatics, class-skill-arcana, class-skill-athletics, class-skill-dungeoneering, class-skill-emulation, class-skill-intimidation, class-skill-mysticism, class-skill-theology]
      - id: proficiencies
        name: "Proficiencies"
        cards: [simple-weapon-proficiency, martial-weapon-proficiency, armor-proficiency-light]
      - magus-starting-spells
  - id: magus-level-2
    base: magus-level-0
    name: "Magus 2"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/magus
        minimum: 1
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/magus
        maximum: 1
        as-of: levels
    decks:
      - id: magus-features
        cards: [magus-spellstrike]
      - magus-spells-gained-1
  - id: magus-level-3
    base: magus-level-0
    name: "Magus 3"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/magus
        minimum: 2
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/magus
        maximum: 2
        as-of: levels
    decks:
      - magus-arcana-3
      - magus-spells-gained-1
  - id: magus-level-4
    base: magus-level-0
    name: "Magus 4"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/magus
        minimum: 3
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/magus
        maximum: 3
        as-of: levels
    decks:
      - id: magus-features
        cards: [magus-spell-recall]
      - magus-spells-gained-2
  - id: magus-level-5
    base: magus-level-0
    name: "Magus 5"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/magus
        minimum: 4
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/magus
        maximum: 4
        as-of: levels
    decks:
      - magus-bonus-feat
      - magus-spells-gained-2
  - id: magus-level-6
    base: magus-level-0
    name: "Magus 6"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/magus
        minimum: 5
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/magus
        maximum: 5
        as-of: levels
    decks:
      - magus-arcana-6
      - magus-spells-gained-2
  - id: magus-level-7
    base: magus-level-0
    name: "Magus 7"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/magus
        minimum: 6
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/magus
        maximum: 6
        as-of: levels
    decks:
      - id: magus-features
        cards: [magus-knowledge-pool, magus-medium-armor]
      - magus-spells-gained-3
  - id: magus-level-8
    base: magus-level-0
    name: "Magus 8"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/magus
        minimum: 7
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/magus
        maximum: 7
        as-of: levels
    decks:
      - id: magus-features
        cards: [magus-improved-spell-combat]
      - magus-spells-gained-3
  - id: magus-level-9
    base: magus-level-0
    name: "Magus 9"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/magus
        minimum: 8
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/magus
        maximum: 8
        as-of: levels
    decks:
      - magus-arcana-9
      - magus-spells-gained-3
  - id: magus-level-10
    base: magus-level-0
    name: "Magus 10"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/magus
        minimum: 9
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/magus
        maximum: 9
        as-of: levels
    decks:
      - id: magus-features
        cards: [magus-fighter-training]
      - magus-spells-gained-4
  - id: magus-level-11
    base: magus-level-0
    name: "Magus 11"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/magus
        minimum: 10
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/magus
        maximum: 10
        as-of: levels
    decks:
      - magus-bonus-feat
      - id: magus-features
        cards: [magus-improved-spell-recall]
      - magus-spells-gained-4
  - id: magus-level-12
    base: magus-level-0
    name: "Magus 12"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/magus
        minimum: 11
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/magus
        maximum: 11
        as-of: levels
    decks:
      - magus-arcana-12
      - magus-spells-gained-4
  - id: magus-level-13
    base: magus-level-0
    name: "Magus 13"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/magus
        minimum: 12
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/magus
        maximum: 12
        as-of: levels
    decks:
      - id: magus-features
        cards: [magus-heavy-armor]
      - magus-spells-gained-5
  - id: magus-level-14
    base: magus-level-0
    name: "Magus 14"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/magus
        minimum: 13
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/magus
        maximum: 13
        as-of: levels
    decks:
      - id: magus-features
        cards: [magus-greater-spell-combat]
      - magus-spells-gained-5
  - id: magus-level-15
    base: magus-level-0
    name: "Magus 15"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/magus
        minimum: 14
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/magus
        maximum: 14
        as-of: levels
    decks:
      - magus-arcana-15
      - magus-spells-gained-5
  - id: magus-level-16
    base: magus-level-0
    name: "Magus 16"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/magus
        minimum: 15
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/magus
        maximum: 15
        as-of: levels
    decks:
      - id: magus-features
        cards: [magus-counterstrike]
      - magus-spells-gained-6
  - id: magus-level-17
    base: magus-level-0
    name: "Magus 17"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/magus
        minimum: 16
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/magus
        maximum: 16
        as-of: levels
    decks:
      - magus-bonus-feat
      - magus-spells-gained-6
  - id: magus-level-18
    base: magus-level-0
    name: "Magus 18"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/magus
        minimum: 17
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/magus
        maximum: 17
        as-of: levels
    decks:
      - magus-arcana-18
      - magus-spells-gained-6
  - id: magus-level-19
    base: magus-level-0
    name: "Magus 19"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/magus
        minimum: 18
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/magus
        maximum: 18
        as-of: levels
    decks:
      - id: magus-features
        cards: [magus-greater-spell-access]
      - magus-spells-gained-6
  - id: magus-level-20
    base: magus-level-0
    name: "Magus 20"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/magus
        minimum: 19
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/magus
        maximum: 19
        as-of: levels
    decks:
      - id: magus-features
        cards: [magus-true-magus]
      - magus-spells-gained-6
  - id: magus-level-point
    name: "Magus Level +1"
    on: Magus Level
    type: levels
    magnitude: 1
  - id: query-magus-level
    name: "Magus Level"
    tags: [query]
    steps:
      - add-value: Magus Level
        sum-of: [levels]
  - id: magus-arcane-pool
    name: "Arcane Pool"
    tags: [arcane-pool]
    scalars:
      - id: points-spent
        max: query-magus-arcane-pool-points
  - id: query-magus-arcane-pool-points
    name: "Arcane Pool Points"
    tags: [query]
    steps:
      - add-query: query-magus-level
      - divide: 2
      - at-least: 1
      - add-query: query-intelligence-modifier
      - add-value: Arcane Pool Points
        sum-of: [untyped]
      - at-least: 0
  - id: query-arcane-pool
    name: "Arcane Pool"
    tags: [query]
    steps:
      - count-cards-by-tags: arcane-pool
  - id: magus-cantrips
    name: "Cantrips"
  - id: magus-spell-combat
    name: "Spell Combat"
  - id: magus-spellbooks
    name: "Spellbooks"
    decks:
      - id: recorded-spells # prepared from memory, with no spellbook at hand
        name: "From Memory"
        cards: [spell-read-magic]
  - id: magus-spellstrike
    name: "Spellstrike"
  - id: magus-spell-recall
    name: "Spell Recall"
  - id: magus-knowledge-pool
    name: "Knowledge Pool"
  - id: magus-medium-armor
    name: "Medium Armor"
    decks:
      - id: magus-medium-armor-proficiencies
        name: "Proficiencies"
        cards: [armor-proficiency-medium]
  - id: magus-improved-spell-combat
    name: "Improved Spell Combat"
  - id: magus-fighter-training
    name: "Fighter Training"
  - id: magus-improved-spell-recall
    name: "Improved Spell Recall"
  - id: magus-heavy-armor
    name: "Heavy Armor"
    decks:
      - id: magus-heavy-armor-proficiencies
        name: "Proficiencies"
        cards: [armor-proficiency-heavy]
  - id: magus-greater-spell-combat
    name: "Greater Spell Combat"
  - id: magus-counterstrike
    name: "Counterstrike"
    on: Defensive Casting Provokes
    type: base
    magnitude: 1
  - id: magus-greater-spell-access
    name: "Greater Spell Access"
  - id: magus-true-magus
    name: "True Magus"
  - id: query-magus-arcane-deed-3
    name: "Arcane Deed: 3rd-Level Deeds"
    tags: [query]
    steps:
      - add-query: query-magus-level
      - subtract: 2
      - at-least: 0
      - at-most: 1
  - id: query-magus-arcane-deed-7
    name: "Arcane Deed: 7th-Level Deeds"
    tags: [query]
    steps:
      - add-query: query-magus-level
      - subtract: 6
      - at-least: 0
      - at-most: 1
  - id: query-magus-arcane-deed-11
    name: "Arcane Deed: 11th-Level Deeds"
    tags: [query]
    steps:
      - add-query: query-magus-level
      - subtract: 10
      - at-least: 0
      - at-most: 1
  - id: query-magus-arcane-deed-15
    name: "Arcane Deed: 15th-Level Deeds"
    tags: [query]
    steps:
      - add-query: query-magus-level
      - subtract: 14
      - at-least: 0
      - at-most: 1
  - id: query-magus-arcane-deed-19
    name: "Arcane Deed: 19th-Level Deeds"
    tags: [query]
    steps:
      - add-query: query-magus-level
      - subtract: 18
      - at-least: 0
      - at-most: 1
  - id: magus-spells-0
    name: "Magus Spells (0)"
    tags: [action]
    decks:
      - id: magus-prepared-0
        name: "Prepared (0)"
        capacity:
          - tag: spell-level/magus-0
            from-query: query-spellbooks-at-hand
            from-deck: recorded-spells
            value: query-spells-per-day
            query-params:
              class: spellcasting/magus
              ability-for: spellcasting-ability-for/magus
              spells-per-day: Magus Spells per Day (0)
              highest-spell-level: Magus Highest Spell Level
              spell-level: 0
    do:
      - id: cast
        cast: magus-prepared-0
        spell-levels:
          - level: 0
            tag: spell-level/magus-0
        caster-level: query-magus-caster-level
        query-params:
          class: spellcasting/magus
          ability-for: spellcasting-ability-for/magus
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
  - id: magus-spells-1
    name: "Magus Spells (1st)"
    tags: [action]
    decks:
      - id: magus-prepared-1
        name: "Prepared (1st)"
        capacity:
          - tag: [spell-level/magus-0, spell-level/magus-1]
            from-query: query-spellbooks-at-hand
            from-deck: recorded-spells
            value: query-spells-per-day
            query-params:
              class: spellcasting/magus
              ability-for: spellcasting-ability-for/magus
              spells-per-day: Magus Spells per Day (1st)
              highest-spell-level: Magus Highest Spell Level
              spell-level: 1
    do:
      - id: cast
        cast: magus-prepared-1
        spell-levels:
          - level: 0
            tag: spell-level/magus-0
          - level: 1
            tag: spell-level/magus-1
        caster-level: query-magus-caster-level
        query-params:
          class: spellcasting/magus
          ability-for: spellcasting-ability-for/magus
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
  - id: magus-spells-2
    name: "Magus Spells (2nd)"
    tags: [action]
    decks:
      - id: magus-prepared-2
        name: "Prepared (2nd)"
        capacity:
          - tag: [spell-level/magus-0, spell-level/magus-1, spell-level/magus-2]
            from-query: query-spellbooks-at-hand
            from-deck: recorded-spells
            value: query-spells-per-day
            query-params:
              class: spellcasting/magus
              ability-for: spellcasting-ability-for/magus
              spells-per-day: Magus Spells per Day (2nd)
              highest-spell-level: Magus Highest Spell Level
              spell-level: 2
    do:
      - id: cast
        cast: magus-prepared-2
        spell-levels:
          - level: 0
            tag: spell-level/magus-0
          - level: 1
            tag: spell-level/magus-1
          - level: 2
            tag: spell-level/magus-2
        caster-level: query-magus-caster-level
        query-params:
          class: spellcasting/magus
          ability-for: spellcasting-ability-for/magus
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
  - id: magus-spells-3
    name: "Magus Spells (3rd)"
    tags: [action]
    decks:
      - id: magus-prepared-3
        name: "Prepared (3rd)"
        capacity:
          - tag: [spell-level/magus-0, spell-level/magus-1, spell-level/magus-2, spell-level/magus-3]
            from-query: query-spellbooks-at-hand
            from-deck: recorded-spells
            value: query-spells-per-day
            query-params:
              class: spellcasting/magus
              ability-for: spellcasting-ability-for/magus
              spells-per-day: Magus Spells per Day (3rd)
              highest-spell-level: Magus Highest Spell Level
              spell-level: 3
    do:
      - id: cast
        cast: magus-prepared-3
        spell-levels:
          - level: 0
            tag: spell-level/magus-0
          - level: 1
            tag: spell-level/magus-1
          - level: 2
            tag: spell-level/magus-2
          - level: 3
            tag: spell-level/magus-3
        caster-level: query-magus-caster-level
        query-params:
          class: spellcasting/magus
          ability-for: spellcasting-ability-for/magus
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
  - id: magus-spells-4
    name: "Magus Spells (4th)"
    tags: [action]
    decks:
      - id: magus-prepared-4
        name: "Prepared (4th)"
        capacity:
          - tag: [spell-level/magus-0, spell-level/magus-1, spell-level/magus-2, spell-level/magus-3, spell-level/magus-4]
            from-query: query-spellbooks-at-hand
            from-deck: recorded-spells
            value: query-spells-per-day
            query-params:
              class: spellcasting/magus
              ability-for: spellcasting-ability-for/magus
              spells-per-day: Magus Spells per Day (4th)
              highest-spell-level: Magus Highest Spell Level
              spell-level: 4
    do:
      - id: cast
        cast: magus-prepared-4
        spell-levels:
          - level: 0
            tag: spell-level/magus-0
          - level: 1
            tag: spell-level/magus-1
          - level: 2
            tag: spell-level/magus-2
          - level: 3
            tag: spell-level/magus-3
          - level: 4
            tag: spell-level/magus-4
        caster-level: query-magus-caster-level
        query-params:
          class: spellcasting/magus
          ability-for: spellcasting-ability-for/magus
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
  - id: magus-spells-5
    name: "Magus Spells (5th)"
    tags: [action]
    decks:
      - id: magus-prepared-5
        name: "Prepared (5th)"
        capacity:
          - tag: [spell-level/magus-0, spell-level/magus-1, spell-level/magus-2, spell-level/magus-3, spell-level/magus-4, spell-level/magus-5]
            from-query: query-spellbooks-at-hand
            from-deck: recorded-spells
            value: query-spells-per-day
            query-params:
              class: spellcasting/magus
              ability-for: spellcasting-ability-for/magus
              spells-per-day: Magus Spells per Day (5th)
              highest-spell-level: Magus Highest Spell Level
              spell-level: 5
    do:
      - id: cast
        cast: magus-prepared-5
        spell-levels:
          - level: 0
            tag: spell-level/magus-0
          - level: 1
            tag: spell-level/magus-1
          - level: 2
            tag: spell-level/magus-2
          - level: 3
            tag: spell-level/magus-3
          - level: 4
            tag: spell-level/magus-4
          - level: 5
            tag: spell-level/magus-5
        caster-level: query-magus-caster-level
        query-params:
          class: spellcasting/magus
          ability-for: spellcasting-ability-for/magus
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
  - id: magus-spells-6
    name: "Magus Spells (6th)"
    tags: [action]
    decks:
      - id: magus-prepared-6
        name: "Prepared (6th)"
        capacity:
          - tag: [spell-level/magus-0, spell-level/magus-1, spell-level/magus-2, spell-level/magus-3, spell-level/magus-4, spell-level/magus-5, spell-level/magus-6]
            from-query: query-spellbooks-at-hand
            from-deck: recorded-spells
            value: query-spells-per-day
            query-params:
              class: spellcasting/magus
              ability-for: spellcasting-ability-for/magus
              spells-per-day: Magus Spells per Day (6th)
              highest-spell-level: Magus Highest Spell Level
              spell-level: 6
    do:
      - id: cast
        cast: magus-prepared-6
        spell-levels:
          - level: 0
            tag: spell-level/magus-0
          - level: 1
            tag: spell-level/magus-1
          - level: 2
            tag: spell-level/magus-2
          - level: 3
            tag: spell-level/magus-3
          - level: 4
            tag: spell-level/magus-4
          - level: 5
            tag: spell-level/magus-5
          - level: 6
            tag: spell-level/magus-6
        caster-level: query-magus-caster-level
        query-params:
          class: spellcasting/magus
          ability-for: spellcasting-ability-for/magus
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
---

# Magus

_Class_

![[rangoric-art/pictures/class-default.png|300]]

- **Hit Die** d8
- **[[rangoric-srd/rules/Base Attack Bonus|Attack Bonus]]** 3/4
- **[[rangoric-srd/rules/Saving Throws|Good Saves]]** Fortitude, Will
- **Skill Points** 2 + Int
- **Alignment** Any

There are those who spend their lives poring over ancient tomes and texts, unlocking the power of magic, and there are those who spend their time perfecting the use of individual weapons, becoming masters without equal. The magus is at once a student of both philosophies, blending magical ability and martial prowess into something entirely unique, a discipline in which both spell and steel are used to devastating effect. As he grows in power, the magus unlocks powerful forms of arcana that allow him to merge his talents further, and at the pinnacle of his art, the magus becomes a blur of steel and magic, a force that few foes would dare to stand against.

**Role**: Magi spend much of their time traveling the world, learning whatever martial or arcane secrets they can find. They might spend months learning a new sword-fighting style from a master warrior, while simultaneously moonlighting in the local library, poring through tomes of ancient lore. Most who take this path dabble in all sorts of lore, picking up anything that might aid them in their search for perfection.

## Class Skills

The magus’s class skills (and the key ability for each skill) are [[rangoric-srd/skills/Acrobatics|Acrobatics]] (Dex), [[rangoric-srd/skills/Arcana|Arcana]] (Int), [[rangoric-srd/skills/Athletics|Athletics]] (Str), [[rangoric-srd/skills/Dungeoneering|Dungeoneering]] (Int), [[rangoric-srd/skills/Emulation|Emulation]] (Cha), [[rangoric-srd/skills/Intimidation|Intimidation]] (Cha), [[rangoric-srd/skills/Mysticism|Mysticism]] (Int), and [[rangoric-srd/skills/Theology|Theology]] (Int).

**Table: The Magus** ^table-the-magus

| Level | Special                             | Spells per Day: 0 | Spells per Day: 1st | Spells per Day: 2nd | Spells per Day: 3rd | Spells per Day: 4th | Spells per Day: 5th | Spells per Day: 6th |
| ----- | ----------------------------------- | ----------------- | ------------------- | ------------------- | ------------------- | ------------------- | ------------------- | ------------------- |
| 1st   | Arcane pool, cantrips, spell combat | 3                 | 1                   | —                   | —                   | —                   | —                   | —                   |
| 2nd   | Spellstrike                         | 4                 | 2                   | —                   | —                   | —                   | —                   | —                   |
| 3rd   | Magus arcana                        | 4                 | 3                   | —                   | —                   | —                   | —                   | —                   |
| 4th   | Spell recall                        | 4                 | 3                   | 1                   | —                   | —                   | —                   | —                   |
| 5th   | Bonus feat                          | 4                 | 4                   | 2                   | —                   | —                   | —                   | —                   |
| 6th   | Magus arcana                        | 5                 | 4                   | 3                   | —                   | —                   | —                   | —                   |
| 7th   | Knowledge pool, medium armor        | 5                 | 4                   | 3                   | 1                   | —                   | —                   | —                   |
| 8th   | Improved spell combat               | 5                 | 4                   | 4                   | 2                   | —                   | —                   | —                   |
| 9th   | Magus arcana                        | 5                 | 5                   | 4                   | 3                   | —                   | —                   | —                   |
| 10th  | Fighter training                    | 5                 | 5                   | 4                   | 3                   | 1                   | —                   | —                   |
| 11th  | Bonus feat, improved spell recall   | 5                 | 5                   | 4                   | 4                   | 2                   | —                   | —                   |
| 12th  | Magus arcana                        | 5                 | 5                   | 5                   | 4                   | 3                   | —                   | —                   |
| 13th  | Heavy armor                         | 5                 | 5                   | 5                   | 4                   | 3                   | 1                   | —                   |
| 14th  | Greater spell combat                | 5                 | 5                   | 5                   | 4                   | 4                   | 2                   | —                   |
| 15th  | Magus arcana                        | 5                 | 5                   | 5                   | 5                   | 4                   | 3                   | —                   |
| 16th  | Counterstrike                       | 5                 | 5                   | 5                   | 5                   | 4                   | 3                   | 1                   |
| 17th  | Bonus feat                          | 5                 | 5                   | 5                   | 5                   | 4                   | 4                   | 2                   |
| 18th  | Magus arcana                        | 5                 | 5                   | 5                   | 5                   | 5                   | 4                   | 3                   |
| 19th  | Greater spell access                | 5                 | 5                   | 5                   | 5                   | 5                   | 5                   | 4                   |
| 20th  | True magus                          | 5                 | 5                   | 5                   | 5                   | 5                   | 5                   | 5                   |

## Class Features

All of the following are class features of the magus.

**Weapon and Armor Proficiency**: A magus is proficient with all simple and martial weapons. A magus is also proficient with light armor. He can cast magus spells while wearing light armor without incurring the normal arcane spell failure chance. Like any other arcane spellcaster, a magus wearing medium armor, heavy armor, or a shield incurs a chance of arcane spell failure if the spell in question has a somatic component. A multiclass magus still incurs the normal arcane spell failure chance for arcane spells received from other classes. ^magus-weapon-and-armor-proficiency

**Spells**: A magus casts arcane spells drawn from the [[rangoric-srd/spells/Magus Spell List|magus spell list]]. A magus must choose and prepare his spells ahead of time. ^magus-spells

To learn, prepare, or cast a spell, the magus must have an Intelligence score equal to at least 10 + the spell level. The attack bonus of a magus’s spell is the spell level + the magus’s Intelligence modifier.

A magus can cast only a certain number of spells of each spell level per day. His base daily spell allotment is given on [[rangoric-srd/classes/Magus#^table-the-magus|Table: The Magus]]. In addition, he receives bonus spells per day if he has a high Intelligence score.

A magus may know any number of spells. He must choose and prepare his spells ahead of time by getting 8 hours of sleep and spending 1 hour studying his spellbook. While studying, the magus decides which spells to prepare.

**Spellbooks**: A magus must study his spellbook each day to prepare his spells. He cannot prepare any spell not recorded in his spellbook except for _[[rangoric-srd/spells/Read Magic|read magic]]_, which all magi can prepare from memory. A magus begins play with a spellbook containing all 0-level magus spells plus three 1st-level magus spells of his choice. The magus also selects a number of additional 1st-level magus spells equal to his Intelligence modifier to add to his spellbook. At each new magus level, he gains two new magus spells of any spell level or levels that he can cast (based on his new magus level) for his spellbook. At any time, a magus can also add spells found in other spellbooks to his own (see [[rangoric-srd/spells/Arcane Magic#Arcane Magical Writings|Arcane Magical Writings]]). ^magus-spellbooks

A magus can learn spells from a [[rangoric-srd/classes/Wizard#^wizard-spellbooks|wizard]]’s spellbook, just as a wizard can from a magus’s spellbook. The spells learned must be on the magus spell list, as normal. An alchemist can learn formulae from a magus’s spellbook, if the spells are also on the alchemist spell list. A magus cannot learn spells from an alchemist.

**Arcane Pool (Su)**: At 1st level, the magus gains a reservoir of mystical arcane energy that he can draw upon to fuel his powers and enhance his weapon. This arcane pool has a number of points equal to 1/2 his magus level (minimum 1) + his Intelligence modifier. The pool refreshes once per day when the magus prepares his spells. ^magus-arcane-pool

At 1st level, a magus can expend 1 point from his arcane pool as a swift action to grant any weapon he is holding a +1 enhancement bonus for 1 minute. For every four levels beyond 1st, the weapon gains another +1 enhancement bonus, to a maximum of +5 at 17th level. These bonuses can be added to the weapon, stacking with existing weapon enhancement to a maximum of +5. Multiple uses of this ability do not stack with themselves.

At 5th level, these bonuses can be used to add any of the following weapon properties: _[[rangoric-srd/magic-items/weapon-abilities/Dancing|dancing]]_, _[[rangoric-srd/magic-items/weapon-abilities/Flaming|flaming]]_, _[[rangoric-srd/magic-items/weapon-abilities/Flaming Burst|flaming burst]]_, _[[rangoric-srd/magic-items/weapon-abilities/Frost|frost]]_, _[[rangoric-srd/magic-items/weapon-abilities/Icy Burst|icy burst]]_, _[[rangoric-srd/magic-items/weapon-abilities/Keen|keen]]_, _[[rangoric-srd/magic-items/weapon-abilities/Shock|shock]]_, _[[rangoric-srd/magic-items/weapon-abilities/Shocking Burst|shocking burst]]_, _[[rangoric-srd/magic-items/weapon-abilities/Speed|speed]]_, or _[[rangoric-srd/magic-items/weapon-abilities/Vorpal|vorpal]]_. Adding these properties consumes an amount of bonus equal to the property’s base price modifier (see [[rangoric-srd/magic-items/Magic Armor and Weapons#Magic Weapon Special Ability Descriptions|Magic Weapon Special Ability Descriptions]]). These properties are added to any the weapon already has, but duplicates do not stack. If the weapon is not magical, at least a +1 enhancement bonus must be added before any other properties can be added. These bonuses and properties are decided when the arcane pool point is spent and cannot be changed until the next time the magus uses this ability. These bonuses do not function if the weapon is wielded by anyone other than the magus.

A magus can only enhance one weapon in this way at one time. If he uses this ability again, the first use immediately ends.

**Cantrips**: A magus can prepare a number of cantrips, or 0-level spells, each day, as noted on [[rangoric-srd/classes/Magus#^table-the-magus|Table: The Magus]] under “Spells per Day.” These spells are cast like any other spell, but they are not expended when cast and may be used again. ^magus-cantrips

**Spell Combat (Ex)**: At 1st level, a magus learns to cast spells and wield his weapons at the same time. This functions much like [[rangoric-srd/combat/Combat Special Attacks#Two-Weapon Fighting|two-weapon fighting]], but the off-hand weapon is a spell that is being cast. To use this ability, the magus must have one hand free (even if the spell being cast does not have somatic components), while wielding a light or one-handed melee weapon in the other hand. As a full action, he can make all of his attacks with his melee weapon at a –2 penalty and can also cast any spell from the magus spell list with a casting time of 1 standard action (any attack roll made as part of this spell also takes this penalty). If he casts this spell defensively, he can decide to take an additional penalty on his attack rolls, up to his Intelligence bonus, and add the same amount as a circumstance bonus on his [[rangoric-srd/rules/Concentration (Check)|concentration check]]. If the check fails, the spell is wasted, but the attacks still take the penalty. A magus can choose to cast the spell first or make the weapon attacks first, but if he has more than one attack, he cannot cast the spell between weapon attacks. ^magus-spell-combat

**Spellstrike (Su)**: At 2nd level, whenever a magus casts a spell with a range of “touch” from the magus spell list, he can deliver the spell through any weapon he is wielding as part of a melee attack. Instead of the free melee touch attack normally allowed to deliver the spell, a magus can make one free melee attack with his weapon (at his highest base attack bonus) as part of casting this spell. If successful, this melee attack deals its normal damage as well as the effects of the spell. If the magus makes this attack in concert with spell combat, this melee attack takes all the penalties accrued by spell combat melee attacks. This attack uses the weapon’s critical range (20, 19–20, or 18–20 and modified by the _[[rangoric-srd/magic-items/weapon-abilities/Keen|keen]]_ weapon property or similar effects), but the spell effect only deals ×2 damage on a successful critical hit, while the weapon damage uses its own critical modifier. ^magus-spellstrike

**Magus Arcana**: As he gains levels, a magus learns arcane secrets tailored to his specific way of blending martial puissance and magical skill. Starting at 3rd level, a magus gains one magus arcana. He gains an additional magus arcana for every three levels of magus attained after 3rd level. The arcana are in [[rangoric-srd/class-options/magus-arcana/Magus Arcana|Magus Arcana]], one note each, and are embedded below, grouped by the level a magus must be to select each. Unless specifically noted in a magus arcana’s description, a magus cannot select a particular magus arcana more than once. Magus arcana that affect spells can only be used to modify spells from the magus spell list unless otherwise noted. ^magus-magus-arcana

**From 3rd level**

![[rangoric-srd/class-options/magus-arcana/Arcane Accuracy (Magus Arcana)]]

![[rangoric-srd/class-options/magus-arcana/Arcane Cloak (Magus Arcana)]]

![[rangoric-srd/class-options/magus-arcana/Arcane Deed (Magus Arcana)]]

![[rangoric-srd/class-options/magus-arcana/Arcane Redoubt (Magus Arcana)]]

![[rangoric-srd/class-options/magus-arcana/Arcane Redoubt, Greater (Magus Arcana)]]

![[rangoric-srd/class-options/magus-arcana/Close Range (Magus Arcana)]]

![[rangoric-srd/class-options/magus-arcana/Concentrate (Magus Arcana)]]

![[rangoric-srd/class-options/magus-arcana/Familiar (Magus Arcana)]]

![[rangoric-srd/class-options/magus-arcana/Flamboyant Arcana (Magus Arcana)]]

![[rangoric-srd/class-options/magus-arcana/Lingering Pain (Magus Arcana)]]

![[rangoric-srd/class-options/magus-arcana/Maneuver Mastery (Magus Arcana)]]

![[rangoric-srd/class-options/magus-arcana/Pool Strike (Magus Arcana)]]

![[rangoric-srd/class-options/magus-arcana/Rod Mastery (Magus Arcana)]]

![[rangoric-srd/class-options/magus-arcana/Rod Wielder (Magus Arcana)]]

![[rangoric-srd/class-options/magus-arcana/Silent Magic (Magus Arcana)]]

![[rangoric-srd/class-options/magus-arcana/Spell Blending (Magus Arcana)]]

![[rangoric-srd/class-options/magus-arcana/Spell Shield (Magus Arcana)]]

![[rangoric-srd/class-options/magus-arcana/Still Magic (Magus Arcana)]]

![[rangoric-srd/class-options/magus-arcana/Wand Mastery (Magus Arcana)]]

![[rangoric-srd/class-options/magus-arcana/Wand Wielder (Magus Arcana)]]

**From 6th level**

![[rangoric-srd/class-options/magus-arcana/Broad Study (Magus Arcana)]]

![[rangoric-srd/class-options/magus-arcana/Disruptive (Magus Arcana)]]

![[rangoric-srd/class-options/magus-arcana/Empowered Magic (Magus Arcana)]]

![[rangoric-srd/class-options/magus-arcana/Enduring Blade (Magus Arcana)]]

![[rangoric-srd/class-options/magus-arcana/Pool Strike, Thunderous (Magus Arcana)]]

![[rangoric-srd/class-options/magus-arcana/Prescient Attack (Magus Arcana)]]

**From 9th level**

![[rangoric-srd/class-options/magus-arcana/Accurate Strike (Magus Arcana)]]

![[rangoric-srd/class-options/magus-arcana/Arcane Edge (Magus Arcana)]]

![[rangoric-srd/class-options/magus-arcana/Dispelling Strike (Magus Arcana)]]

![[rangoric-srd/class-options/magus-arcana/Ghost Blade (Magus Arcana)]]

![[rangoric-srd/class-options/magus-arcana/Hasted Assault (Magus Arcana)]]

![[rangoric-srd/class-options/magus-arcana/Pool Strike, Clinging (Magus Arcana)]]

![[rangoric-srd/class-options/magus-arcana/Prescient Defense (Magus Arcana)]]

![[rangoric-srd/class-options/magus-arcana/Spellbreaker (Magus Arcana)]]

**From 12th level**

![[rangoric-srd/class-options/magus-arcana/Critical Strike (Magus Arcana)]]

![[rangoric-srd/class-options/magus-arcana/Devoted Blade (Magus Arcana)]]

![[rangoric-srd/class-options/magus-arcana/Maximized Magic (Magus Arcana)]]

![[rangoric-srd/class-options/magus-arcana/Pool Strike, Arcing (Magus Arcana)]]

**From 15th level**

![[rangoric-srd/class-options/magus-arcana/Bane Blade (Magus Arcana)]]

![[rangoric-srd/class-options/magus-arcana/Quickened Magic (Magus Arcana)]]

![[rangoric-srd/class-options/magus-arcana/Reflection (Magus Arcana)]]

**Spell Recall (Su)**: At 4th level, the magus learns to use his arcane pool to recall spells he has already cast. With a swift action he can recall any single magus spell that he has already prepared and cast that day by expending a number of points from his arcane pool equal to the spell’s level (minimum 1). The spell is prepared again, just as if it had not been cast. ^magus-spell-recall

**Bonus Feats**: At 5th level, and every six levels thereafter, a magus gains a bonus feat in addition to those gained from normal advancement. These bonus feats must be selected from those listed as [[rangoric-srd/feats/Feats Fighter Bonus|combat]], [[rangoric-srd/feats/Feats Overview#Item Creation Feats|item creation]], or [[rangoric-srd/feats/Feats Overview#Metamagic Feats|metamagic feats]]. He must meet the prerequisites for these feats as normal. ^magus-bonus-feats

**Knowledge Pool (Su)**: At 7th level, when a magus prepares his magus spells, he can decide to expend 1 or more points from his arcane pool, up to his Intelligence bonus. For each point he expends, he can treat any one spell from the magus spell list as if it were in his spellbook and can prepare that spell as normal that day. If he does not cast spells prepared in this way before the next time he prepares spells, he loses those spells. He can also cast spells added in this way using his spell recall ability, but only until he prepares spells again. ^magus-knowledge-pool

**Medium Armor (Ex)**: At 7th level, a magus gains proficiency with medium armor. A magus can cast magus spells while wearing medium armor without incurring the normal arcane spell failure chance. Like any other arcane spellcaster, a magus wearing heavy armor or using a shield incurs a chance of arcane spell failure if the spell in question has a somatic component. ^magus-medium-armor

**Improved Spell Combat (Ex)**: At 8th level, the magus’s ability to cast spells and make melee attacks improves. When using the spell combat ability, the magus receives a +2 circumstance bonus on concentration checks, in addition to any bonus granted by taking an additional penalty on the attack roll. ^magus-improved-spell-combat

**Fighter Training (Ex)**: Starting at 10th level, a magus counts 1/2 his total magus level as his fighter level for the purpose of qualifying for feats. If he has levels in fighter, these levels stack. ^magus-fighter-training

**Improved Spell Recall (Su)**: At 11th level, the magus’s ability to recall spells using his arcane pool becomes more efficient. Whenever he recalls a spell with spell recall, he expends a number of points from his arcane pool equal to 1/2 the spell’s level (minimum 1). Furthermore, instead of recalling a used spell, as a swift action the magus can prepare a spell of the same level that he has in his spellbook. He does so by expending a number of points from his arcane pool equal to the spell’s level (minimum 1). The magus cannot apply metamagic feats to a spell prepared in this way. The magus does not need to reference his spellbook to prepare a spell in this way. ^magus-improved-spell-recall

**Heavy Armor (Ex)**: At 13th level, a magus gains proficiency with heavy armor. A magus can cast magus spells while wearing heavy armor without incurring the normal arcane spell failure chance. Like any other arcane spellcaster, a magus using a shield incurs a chance of arcane spell failure if the spell in question has a somatic component. ^magus-heavy-armor

**Greater Spell Combat (Ex)**: At 14th level, the magus gains the ability to seamlessly cast spells and make melee attacks. Whenever he uses the spell combat ability, his concentration check bonus equals double the amount of the attack penalty taken. ^magus-greater-spell-combat

**Counterstrike (Ex)**: At 16th level, whenever an enemy within reach of the magus successfully casts a spell defensively, that enemy provokes an attack of opportunity from the magus after the spell is complete. This attack of opportunity cannot disrupt the spell. ^magus-counterstrike

**Greater Spell Access (Su)**: At 19th level, the magus gains access to an expanded spell list. He learns and places 14 spells from the [[rangoric-srd/spells/Sorcerer and Wizards Spell List|wizard’s spell list]] into his spellbook as magus spells of their wizard level. He gains two of each of the following wizard spells not on the magus spell list: 0-level, 1st-level, 2nd-level, 3rd-level, 4th-level, 5th-level, and 6th-level. He can ignore the somatic component of these spells, casting them without the normal chance of spell failure. ^magus-greater-spell-access

**True Magus (Su)**: At 20th level, the magus becomes a master of spells and combat. Whenever he uses his spell combat ability, he does not need to make a concentration check to cast the spell defensively. Whenever the magus uses spell combat and his spell targets the same creature as his melee attacks, he can choose to either increase the spell’s attack bonus against defenses by +2, grant himself a +2 circumstance bonus on any checks made to overcome spell resistance, or grant himself a +2 circumstance bonus on all attack rolls made against the target during his turn. ^magus-true-magus

**Archetypes**: A magus can take one or more [[rangoric-srd/class-options/archetypes/Archetypes|archetypes]], which replace some of the class features above with others. The magus’s archetypes, with what each replaces: ^magus-archetypes

![[rangoric-srd/class-options/archetypes/Archetypes Index.base#Magus]]

**Class Bonuses**: Members of some ancestries gain a [[rangoric-srd/ancestries/PC Ancestries#^class-bonuses|class bonus]] for each level they have in this class. The magus’s class bonuses, by ancestry: ^magus-class-bonuses

![[rangoric-srd/ancestries/class-bonuses/Class Bonuses.base#Magus]]
