---
srd-type: "class"
section: "Classes"
alignment: "Any"
hit-die: "d6"
bab: weak
fort: poor
ref: poor
will: good
skill-points: "2 + Int modifier"
status: draft
pi-review: 2026-11-07
kind: "Class"
image: "[[rangoric-art/pictures/class-default.png]]"
cssclasses: [srd-card, srd-class]
decks:
  - id: witch-spellcasting-level
    name: "Spellcasting"
    capacity:
      - tag: spellcasting/witch
        value: 1
  - id: witch-features
    name: "Class Features"
    cards: [hit-die-d6, bab-weak, fortitude-poor, reflex-poor, will-good, skill-points-2, witch-level-point]
  - id: witch-patron
    name: "Patron"
    capacity:
      - tag: option-type/patron
        value: 1
  - id: witch-patron-spell-1
    name: "Patron Spell (1st)"
    capacity:
      - tag: witch-patron-spell/1
        value: 1
  - id: witch-patron-spell-2
    name: "Patron Spell (2nd)"
    capacity:
      - tag: witch-patron-spell/2
        value: 1
  - id: witch-patron-spell-3
    name: "Patron Spell (3rd)"
    capacity:
      - tag: witch-patron-spell/3
        value: 1
  - id: witch-patron-spell-4
    name: "Patron Spell (4th)"
    capacity:
      - tag: witch-patron-spell/4
        value: 1
  - id: witch-patron-spell-5
    name: "Patron Spell (5th)"
    capacity:
      - tag: witch-patron-spell/5
        value: 1
  - id: witch-patron-spell-6
    name: "Patron Spell (6th)"
    capacity:
      - tag: witch-patron-spell/6
        value: 1
  - id: witch-patron-spell-7
    name: "Patron Spell (7th)"
    capacity:
      - tag: witch-patron-spell/7
        value: 1
  - id: witch-patron-spell-8
    name: "Patron Spell (8th)"
    capacity:
      - tag: witch-patron-spell/8
        value: 1
  - id: witch-patron-spell-9
    name: "Patron Spell (9th)"
    capacity:
      - tag: witch-patron-spell/9
        value: 1
  - id: witch-hex-slot
    name: "Hex"
    capacity:
      - tag: witch-hex
        value: 1
      - tag: witch-hex/major
        value: 0
      - tag: witch-hex/grand
        value: 0
  - id: witch-major-hex-slot
    name: "Hex or Major Hex"
    capacity:
      - tag: witch-hex
        value: 1
      - tag: witch-hex/grand
        value: 0
  - id: witch-grand-hex-slot
    name: "Hex, Major Hex or Grand Hex"
    capacity:
      - tag: witch-hex
        value: 1
  - id: witch-spell-levels
    name: "Spell Levels"
    cards: [witch-spells-0, witch-spells-1, witch-spells-2, witch-spells-3, witch-spells-4, witch-spells-5, witch-spells-6, witch-spells-7, witch-spells-8, witch-spells-9]
  - id: witch-starting-spells
    name: "Starting Spells"
    capacity:
      - tag: spell-level/witch-1
        value: query-starting-spells
        as-of: levels
  - id: witch-spells-gained-1
    name: "Spells Gained (to 1st)"
    capacity:
      - tag: [spell-level/witch-0, spell-level/witch-1]
        value: 2
  - id: witch-spells-gained-2
    name: "Spells Gained (to 2nd)"
    capacity:
      - tag: [spell-level/witch-0, spell-level/witch-1, spell-level/witch-2]
        value: 2
  - id: witch-spells-gained-3
    name: "Spells Gained (to 3rd)"
    capacity:
      - tag: [spell-level/witch-0, spell-level/witch-1, spell-level/witch-2, spell-level/witch-3]
        value: 2
  - id: witch-spells-gained-4
    name: "Spells Gained (to 4th)"
    capacity:
      - tag: [spell-level/witch-0, spell-level/witch-1, spell-level/witch-2, spell-level/witch-3, spell-level/witch-4]
        value: 2
  - id: witch-spells-gained-5
    name: "Spells Gained (to 5th)"
    capacity:
      - tag: [spell-level/witch-0, spell-level/witch-1, spell-level/witch-2, spell-level/witch-3, spell-level/witch-4, spell-level/witch-5]
        value: 2
  - id: witch-spells-gained-6
    name: "Spells Gained (to 6th)"
    capacity:
      - tag: [spell-level/witch-0, spell-level/witch-1, spell-level/witch-2, spell-level/witch-3, spell-level/witch-4, spell-level/witch-5, spell-level/witch-6]
        value: 2
  - id: witch-spells-gained-7
    name: "Spells Gained (to 7th)"
    capacity:
      - tag: [spell-level/witch-0, spell-level/witch-1, spell-level/witch-2, spell-level/witch-3, spell-level/witch-4, spell-level/witch-5, spell-level/witch-6, spell-level/witch-7]
        value: 2
  - id: witch-spells-gained-8
    name: "Spells Gained (to 8th)"
    capacity:
      - tag: [spell-level/witch-0, spell-level/witch-1, spell-level/witch-2, spell-level/witch-3, spell-level/witch-4, spell-level/witch-5, spell-level/witch-6, spell-level/witch-7, spell-level/witch-8]
        value: 2
  - id: witch-spells-gained-9
    name: "Spells Gained (to 9th)"
    capacity:
      - tag: [spell-level/witch-0, spell-level/witch-1, spell-level/witch-2, spell-level/witch-3, spell-level/witch-4, spell-level/witch-5, spell-level/witch-6, spell-level/witch-7, spell-level/witch-8, spell-level/witch-9]
        value: 2
cards:
  - id: witch-spellcasting
    name: "Witch Spellcasting"
    tags: [spellcasting, spellcasting/witch, spellcasting-ability/intelligence, spell-type/arcane, unique, abstract]
    effects:
      - on: Witch Caster Level
        type: levels
        magnitude: 1
      - override: query-witch-caster-level
      - override: query-witch-caster-level-for
      - override: query-witch-casts-spell-level
      - override: query-witch-on-spell-list
  - id: query-witch-caster-level
    name: "Witch Caster Level"
    tags: [query]
    overrides: query-caster-level
    steps:
      - add-value: [Witch Caster Level, Caster Level]
        best-of: [alchemical, competence, enhancement, inherent, insight, luck, morale, profane, sacred, trait]
        sum-of: [levels, ancestry, circumstance, untyped, penalty]
      - add-query: query-negative-level-penalty
      - at-least: 0
  - id: query-witch-caster-level-for
    name: "Witch Caster Level For"
    tags: [query]
    overrides: query-caster-level-for
    params: [casting]
    steps:
      - count-cards-by-tags: [spellcasting/witch, $casting]
      - at-most: 1
      - multiply-query: query-witch-caster-level
  - id: query-witch-casts-spell-level
    name: "Witch Casts Spell Level"
    tags: [query]
    overrides: query-casts-spell-level
    params: [casting, spell-level]
    steps:
      - count-cards-by-tags: [spellcasting/witch, $casting]
      - at-most: 1
      - multiply-query: query-spell-level-reached
        query-params:
          highest-spell-level: Witch Highest Spell Level
          lowest-spell-level: 0
          spell-level: $spell-level
      - multiply-query: query-spell-level-score-met
        query-params:
          class: spellcasting/witch
          ability-for: spellcasting-ability-for/witch
          spell-level: $spell-level
  - id: query-witch-on-spell-list
    name: "Witch On Spell List"
    tags: [query]
    overrides: query-on-spell-list
    params: [casting]
    steps:
      - count-subject-tags: spell-level/witch-0
      - count-subject-tags: spell-level/witch-1
      - count-subject-tags: spell-level/witch-2
      - count-subject-tags: spell-level/witch-3
      - count-subject-tags: spell-level/witch-4
      - count-subject-tags: spell-level/witch-5
      - count-subject-tags: spell-level/witch-6
      - count-subject-tags: spell-level/witch-7
      - count-subject-tags: spell-level/witch-8
      - count-subject-tags: spell-level/witch-9
      - add-query: query-witch-patron-spell-gained
      - at-most: 1
      - multiply-query: query-casts-as
        query-params:
          class: spellcasting/witch
          casting: $casting
  - id: query-witch-patron-spells # the patron spell cards she has gained, also while her familiar is lost
    name: "Witch's Patron Spells"
    tags: [query]
    include-carried: true
    find:
      - cards-by-tags: witch-patron-spell
  - id: query-witch-patron-spell-gained # 1 or more when one of them holds the spell it is asked about, which puts the spell on her list
    name: "Witch Patron Spell Gained"
    tags: [query]
    within: query-witch-patron-spells
    steps:
      - count-cards-by-template: subject
  - id: witch-spellcasting-1
    base: witch-spellcasting
    name: "Witch Spellcasting 1"
    decks: [witch-spell-levels]
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/witch
        minimum: 1
    effects:
      - on: Witch Highest Spell Level
        type: base
        magnitude: 1
      - on: Witch Spells per Day (0)
        type: base
        magnitude: 3
      - on: Witch Spells per Day (1st)
        type: base
        magnitude: 1
  - id: witch-spellcasting-2
    base: witch-spellcasting
    name: "Witch Spellcasting 2"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/witch
        minimum: 1
    effects:
      - on: Witch Spells per Day (0)
        type: base
        magnitude: 4
      - on: Witch Spells per Day (1st)
        type: base
        magnitude: 2
  - id: witch-spellcasting-3
    base: witch-spellcasting
    name: "Witch Spellcasting 3"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/witch
        minimum: 2
    effects:
      - on: Witch Highest Spell Level
        type: base
        magnitude: 2
      - on: Witch Spells per Day (2nd)
        type: base
        magnitude: 1
  - id: witch-spellcasting-4
    base: witch-spellcasting
    name: "Witch Spellcasting 4"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/witch
        minimum: 3
    effects:
      - on: Witch Spells per Day (1st)
        type: base
        magnitude: 3
      - on: Witch Spells per Day (2nd)
        type: base
        magnitude: 2
  - id: witch-spellcasting-5
    base: witch-spellcasting
    name: "Witch Spellcasting 5"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/witch
        minimum: 4
    effects:
      - on: Witch Highest Spell Level
        type: base
        magnitude: 3
      - on: Witch Spells per Day (3rd)
        type: base
        magnitude: 1
  - id: witch-spellcasting-6
    base: witch-spellcasting
    name: "Witch Spellcasting 6"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/witch
        minimum: 5
    effects:
      - on: Witch Spells per Day (2nd)
        type: base
        magnitude: 3
      - on: Witch Spells per Day (3rd)
        type: base
        magnitude: 2
  - id: witch-spellcasting-7
    base: witch-spellcasting
    name: "Witch Spellcasting 7"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/witch
        minimum: 6
    effects:
      - on: Witch Highest Spell Level
        type: base
        magnitude: 4
      - on: Witch Spells per Day (1st)
        type: base
        magnitude: 4
      - on: Witch Spells per Day (4th)
        type: base
        magnitude: 1
  - id: witch-spellcasting-8
    base: witch-spellcasting
    name: "Witch Spellcasting 8"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/witch
        minimum: 7
    effects:
      - on: Witch Spells per Day (3rd)
        type: base
        magnitude: 3
      - on: Witch Spells per Day (4th)
        type: base
        magnitude: 2
  - id: witch-spellcasting-9
    base: witch-spellcasting
    name: "Witch Spellcasting 9"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/witch
        minimum: 8
    effects:
      - on: Witch Highest Spell Level
        type: base
        magnitude: 5
      - on: Witch Spells per Day (2nd)
        type: base
        magnitude: 4
      - on: Witch Spells per Day (5th)
        type: base
        magnitude: 1
  - id: witch-spellcasting-10
    base: witch-spellcasting
    name: "Witch Spellcasting 10"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/witch
        minimum: 9
    effects:
      - on: Witch Spells per Day (4th)
        type: base
        magnitude: 3
      - on: Witch Spells per Day (5th)
        type: base
        magnitude: 2
  - id: witch-spellcasting-11
    base: witch-spellcasting
    name: "Witch Spellcasting 11"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/witch
        minimum: 10
    effects:
      - on: Witch Highest Spell Level
        type: base
        magnitude: 6
      - on: Witch Spells per Day (3rd)
        type: base
        magnitude: 4
      - on: Witch Spells per Day (6th)
        type: base
        magnitude: 1
  - id: witch-spellcasting-12
    base: witch-spellcasting
    name: "Witch Spellcasting 12"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/witch
        minimum: 11
    effects:
      - on: Witch Spells per Day (5th)
        type: base
        magnitude: 3
      - on: Witch Spells per Day (6th)
        type: base
        magnitude: 2
  - id: witch-spellcasting-13
    base: witch-spellcasting
    name: "Witch Spellcasting 13"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/witch
        minimum: 12
    effects:
      - on: Witch Highest Spell Level
        type: base
        magnitude: 7
      - on: Witch Spells per Day (4th)
        type: base
        magnitude: 4
      - on: Witch Spells per Day (7th)
        type: base
        magnitude: 1
  - id: witch-spellcasting-14
    base: witch-spellcasting
    name: "Witch Spellcasting 14"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/witch
        minimum: 13
    effects:
      - on: Witch Spells per Day (6th)
        type: base
        magnitude: 3
      - on: Witch Spells per Day (7th)
        type: base
        magnitude: 2
  - id: witch-spellcasting-15
    base: witch-spellcasting
    name: "Witch Spellcasting 15"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/witch
        minimum: 14
    effects:
      - on: Witch Highest Spell Level
        type: base
        magnitude: 8
      - on: Witch Spells per Day (5th)
        type: base
        magnitude: 4
      - on: Witch Spells per Day (8th)
        type: base
        magnitude: 1
  - id: witch-spellcasting-16
    base: witch-spellcasting
    name: "Witch Spellcasting 16"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/witch
        minimum: 15
    effects:
      - on: Witch Spells per Day (7th)
        type: base
        magnitude: 3
      - on: Witch Spells per Day (8th)
        type: base
        magnitude: 2
  - id: witch-spellcasting-17
    base: witch-spellcasting
    name: "Witch Spellcasting 17"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/witch
        minimum: 16
    effects:
      - on: Witch Highest Spell Level
        type: base
        magnitude: 9
      - on: Witch Spells per Day (6th)
        type: base
        magnitude: 4
      - on: Witch Spells per Day (9th)
        type: base
        magnitude: 1
  - id: witch-spellcasting-18
    base: witch-spellcasting
    name: "Witch Spellcasting 18"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/witch
        minimum: 17
    effects:
      - on: Witch Spells per Day (8th)
        type: base
        magnitude: 3
      - on: Witch Spells per Day (9th)
        type: base
        magnitude: 2
  - id: witch-spellcasting-19
    base: witch-spellcasting
    name: "Witch Spellcasting 19"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/witch
        minimum: 18
    effects:
      - on: Witch Spells per Day (7th)
        type: base
        magnitude: 4
      - on: Witch Spells per Day (9th)
        type: base
        magnitude: 3
  - id: witch-spellcasting-20
    base: witch-spellcasting
    name: "Witch Spellcasting 20"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/witch
        minimum: 19
    effects:
      - on: Witch Spells per Day (8th)
        type: base
        magnitude: 4
      - on: Witch Spells per Day (9th)
        type: base
        magnitude: 4
  - id: witch-level-0
    name: "Witch"
    tags: [class-level, class-level/witch, level-slot, abstract, unique]
    decks: [witch-features, witch-spellcasting-level]
  - id: witch-level-1
    base: witch-level-0
    name: "Witch 1"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/witch
        maximum: 0
        as-of: levels
    decks:
      - id: witch-features
        cards: [will-good-bonus, witch-cantrips, witch-familiar]
      - id: witch-class-skills
        name: "Class Skills"
        cards: [class-skill-acrobatics, class-skill-alchemy, class-skill-arcana, class-skill-emulation, class-skill-intimidation, class-skill-medicine, class-skill-mysticism, class-skill-nature, class-skill-society, class-skill-theology]
      - id: proficiencies
        name: "Proficiencies"
        cards: [simple-weapon-proficiency]
      - witch-patron
      - witch-hex-slot
      - witch-starting-spells
  - id: witch-level-2
    base: witch-level-0
    name: "Witch 2"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/witch
        minimum: 1
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/witch
        maximum: 1
        as-of: levels
    decks:
      - witch-patron-spell-1
      - witch-hex-slot
      - witch-spells-gained-1
  - id: witch-level-3
    base: witch-level-0
    name: "Witch 3"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/witch
        minimum: 2
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/witch
        maximum: 2
        as-of: levels
    decks:
      - witch-spells-gained-2
  - id: witch-level-4
    base: witch-level-0
    name: "Witch 4"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/witch
        minimum: 3
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/witch
        maximum: 3
        as-of: levels
    decks:
      - witch-patron-spell-2
      - witch-hex-slot
      - witch-spells-gained-2
  - id: witch-level-5
    base: witch-level-0
    name: "Witch 5"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/witch
        minimum: 4
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/witch
        maximum: 4
        as-of: levels
    decks:
      - witch-spells-gained-3
  - id: witch-level-6
    base: witch-level-0
    name: "Witch 6"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/witch
        minimum: 5
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/witch
        maximum: 5
        as-of: levels
    decks:
      - witch-patron-spell-3
      - witch-hex-slot
      - witch-spells-gained-3
  - id: witch-level-7
    base: witch-level-0
    name: "Witch 7"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/witch
        minimum: 6
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/witch
        maximum: 6
        as-of: levels
    decks:
      - witch-spells-gained-4
  - id: witch-level-8
    base: witch-level-0
    name: "Witch 8"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/witch
        minimum: 7
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/witch
        maximum: 7
        as-of: levels
    decks:
      - witch-patron-spell-4
      - witch-hex-slot
      - witch-spells-gained-4
  - id: witch-level-9
    base: witch-level-0
    name: "Witch 9"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/witch
        minimum: 8
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/witch
        maximum: 8
        as-of: levels
    decks:
      - witch-spells-gained-5
  - id: witch-level-10
    base: witch-level-0
    name: "Witch 10"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/witch
        minimum: 9
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/witch
        maximum: 9
        as-of: levels
    decks:
      - witch-patron-spell-5
      - witch-major-hex-slot
      - witch-spells-gained-5
  - id: witch-level-11
    base: witch-level-0
    name: "Witch 11"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/witch
        minimum: 10
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/witch
        maximum: 10
        as-of: levels
    decks:
      - witch-spells-gained-6
  - id: witch-level-12
    base: witch-level-0
    name: "Witch 12"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/witch
        minimum: 11
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/witch
        maximum: 11
        as-of: levels
    decks:
      - witch-patron-spell-6
      - witch-major-hex-slot
      - witch-spells-gained-6
  - id: witch-level-13
    base: witch-level-0
    name: "Witch 13"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/witch
        minimum: 12
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/witch
        maximum: 12
        as-of: levels
    decks:
      - witch-spells-gained-7
  - id: witch-level-14
    base: witch-level-0
    name: "Witch 14"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/witch
        minimum: 13
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/witch
        maximum: 13
        as-of: levels
    decks:
      - witch-patron-spell-7
      - witch-major-hex-slot
      - witch-spells-gained-7
  - id: witch-level-15
    base: witch-level-0
    name: "Witch 15"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/witch
        minimum: 14
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/witch
        maximum: 14
        as-of: levels
    decks:
      - witch-spells-gained-8
  - id: witch-level-16
    base: witch-level-0
    name: "Witch 16"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/witch
        minimum: 15
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/witch
        maximum: 15
        as-of: levels
    decks:
      - witch-patron-spell-8
      - witch-major-hex-slot
      - witch-spells-gained-8
  - id: witch-level-17
    base: witch-level-0
    name: "Witch 17"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/witch
        minimum: 16
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/witch
        maximum: 16
        as-of: levels
    decks:
      - witch-spells-gained-9
  - id: witch-level-18
    base: witch-level-0
    name: "Witch 18"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/witch
        minimum: 17
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/witch
        maximum: 17
        as-of: levels
    decks:
      - witch-patron-spell-9
      - witch-grand-hex-slot
      - witch-spells-gained-9
  - id: witch-level-19
    base: witch-level-0
    name: "Witch 19"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/witch
        minimum: 18
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/witch
        maximum: 18
        as-of: levels
    decks:
      - witch-spells-gained-9
  - id: witch-level-20
    base: witch-level-0
    name: "Witch 20"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/witch
        minimum: 19
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/witch
        maximum: 19
        as-of: levels
    decks:
      - witch-grand-hex-slot
      - witch-spells-gained-9
  - id: witch-level-point
    name: "Witch Level +1"
    on: Witch Level
    type: levels
    magnitude: 1
  - id: query-witch-level
    name: "Witch Level"
    tags: [query]
    steps:
      - add-value: Witch Level
        sum-of: [levels]
  - id: witch-cantrips
    name: "Cantrips"
  - id: witch-familiar
    name: "Witch's Familiar"
    tags: [familiar]
    decks:
      - id: witch-familiar-store # a new familiar: take the old card out and put a new one in
        name: "Familiar"
        cards: [witch-familiar-spells]
  - id: witch-familiar-spells # what the familiar stores; switched off while the familiar is lost
    name: "Stored Spells"
    applies-when-query: query-witch-familiar-present
    decks:
      - id: stored-spells
        name: "Stored Spells"
        capacity:
          - tag: [spell-level/witch-0, spell-level/witch-1, spell-level/witch-2, spell-level/witch-3, spell-level/witch-4, spell-level/witch-5, spell-level/witch-6, spell-level/witch-7, spell-level/witch-8, spell-level/witch-9]
            value: unlimited
  - id: witch-familiar-lost # the host puts it on a witch whose familiar is dead, lost or dismissed, and takes it off when the familiar is raised or replaced
    name: "Familiar Lost"
    tags: [penalty, unique]
  - id: query-witch-familiar-present # 0 while the familiar is lost
    name: "Witch's Familiar Present"
    tags: [query]
    steps:
      - count-cards-by-template: witch-familiar-lost
      - multiply: -1
      - add: 1
  - id: query-witch-stored-spells # what a witch prepares from
    name: "Witch's Stored Spells"
    tags: [query]
    find:
      - cards-by-template: witch-familiar-spells
      - cards-by-tags: witch-patron-spell
  - id: witch-patron-spell # what every patron spell card shares; a new familiar still has them, a lost one's can't be prepared
    name: "Patron Spell"
    tags: [witch-patron-spell, abstract]
    applies-when-query: query-witch-familiar-present
    decks:
      - id: stored-spells
        name: "Stored Spells"
  - id: witch-spells-0
    name: "Witch Spells (0)"
    tags: [action]
    decks:
      - id: witch-prepared-0
        name: "Prepared (0)"
        capacity:
          - tag: spell-level/witch-0
            from-query: query-witch-stored-spells
            from-deck: stored-spells
            value: query-spells-per-day
            query-params:
              class: spellcasting/witch
              ability-for: spellcasting-ability-for/witch
              spells-per-day: Witch Spells per Day (0)
              highest-spell-level: Witch Highest Spell Level
              spell-level: 0
    do:
      - id: cast
        cast: witch-prepared-0
        spell-levels:
          - level: 0
            tag: spell-level/witch-0
        caster-level: query-witch-caster-level
        query-params:
          class: spellcasting/witch
          ability-for: spellcasting-ability-for/witch
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2
            minimum: 0
  - id: witch-spells-1
    name: "Witch Spells (1st)"
    tags: [action]
    decks:
      - id: witch-prepared-1
        name: "Prepared (1st)"
        capacity:
          - tag: [spell-level/witch-0, spell-level/witch-1, witch-patron-spell/1]
            from-query: query-witch-stored-spells
            from-deck: stored-spells
            tagged-by: witch-patron-spell
            value: query-spells-per-day
            query-params:
              class: spellcasting/witch
              ability-for: spellcasting-ability-for/witch
              spells-per-day: Witch Spells per Day (1st)
              highest-spell-level: Witch Highest Spell Level
              spell-level: 1
    do:
      - id: cast
        cast: witch-prepared-1
        spell-levels:
          - level: 0
            tag: spell-level/witch-0
          - level: 1
            tag: [spell-level/witch-1, witch-patron-spell/1]
        caster-level: query-witch-caster-level
        query-params:
          class: spellcasting/witch
          ability-for: spellcasting-ability-for/witch
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
  - id: witch-spells-2
    name: "Witch Spells (2nd)"
    tags: [action]
    decks:
      - id: witch-prepared-2
        name: "Prepared (2nd)"
        capacity:
          - tag: [spell-level/witch-0, spell-level/witch-1, spell-level/witch-2, witch-patron-spell/1, witch-patron-spell/2]
            from-query: query-witch-stored-spells
            from-deck: stored-spells
            tagged-by: witch-patron-spell
            value: query-spells-per-day
            query-params:
              class: spellcasting/witch
              ability-for: spellcasting-ability-for/witch
              spells-per-day: Witch Spells per Day (2nd)
              highest-spell-level: Witch Highest Spell Level
              spell-level: 2
    do:
      - id: cast
        cast: witch-prepared-2
        spell-levels:
          - level: 0
            tag: spell-level/witch-0
          - level: 1
            tag: [spell-level/witch-1, witch-patron-spell/1]
          - level: 2
            tag: [spell-level/witch-2, witch-patron-spell/2]
        caster-level: query-witch-caster-level
        query-params:
          class: spellcasting/witch
          ability-for: spellcasting-ability-for/witch
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
  - id: witch-spells-3
    name: "Witch Spells (3rd)"
    tags: [action]
    decks:
      - id: witch-prepared-3
        name: "Prepared (3rd)"
        capacity:
          - tag: [spell-level/witch-0, spell-level/witch-1, spell-level/witch-2, spell-level/witch-3, witch-patron-spell/1, witch-patron-spell/2, witch-patron-spell/3]
            from-query: query-witch-stored-spells
            from-deck: stored-spells
            tagged-by: witch-patron-spell
            value: query-spells-per-day
            query-params:
              class: spellcasting/witch
              ability-for: spellcasting-ability-for/witch
              spells-per-day: Witch Spells per Day (3rd)
              highest-spell-level: Witch Highest Spell Level
              spell-level: 3
    do:
      - id: cast
        cast: witch-prepared-3
        spell-levels:
          - level: 0
            tag: spell-level/witch-0
          - level: 1
            tag: [spell-level/witch-1, witch-patron-spell/1]
          - level: 2
            tag: [spell-level/witch-2, witch-patron-spell/2]
          - level: 3
            tag: [spell-level/witch-3, witch-patron-spell/3]
        caster-level: query-witch-caster-level
        query-params:
          class: spellcasting/witch
          ability-for: spellcasting-ability-for/witch
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
  - id: witch-spells-4
    name: "Witch Spells (4th)"
    tags: [action]
    decks:
      - id: witch-prepared-4
        name: "Prepared (4th)"
        capacity:
          - tag: [spell-level/witch-0, spell-level/witch-1, spell-level/witch-2, spell-level/witch-3, spell-level/witch-4, witch-patron-spell/1, witch-patron-spell/2, witch-patron-spell/3, witch-patron-spell/4]
            from-query: query-witch-stored-spells
            from-deck: stored-spells
            tagged-by: witch-patron-spell
            value: query-spells-per-day
            query-params:
              class: spellcasting/witch
              ability-for: spellcasting-ability-for/witch
              spells-per-day: Witch Spells per Day (4th)
              highest-spell-level: Witch Highest Spell Level
              spell-level: 4
    do:
      - id: cast
        cast: witch-prepared-4
        spell-levels:
          - level: 0
            tag: spell-level/witch-0
          - level: 1
            tag: [spell-level/witch-1, witch-patron-spell/1]
          - level: 2
            tag: [spell-level/witch-2, witch-patron-spell/2]
          - level: 3
            tag: [spell-level/witch-3, witch-patron-spell/3]
          - level: 4
            tag: [spell-level/witch-4, witch-patron-spell/4]
        caster-level: query-witch-caster-level
        query-params:
          class: spellcasting/witch
          ability-for: spellcasting-ability-for/witch
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
  - id: witch-spells-5
    name: "Witch Spells (5th)"
    tags: [action]
    decks:
      - id: witch-prepared-5
        name: "Prepared (5th)"
        capacity:
          - tag: [spell-level/witch-0, spell-level/witch-1, spell-level/witch-2, spell-level/witch-3, spell-level/witch-4, spell-level/witch-5, witch-patron-spell/1, witch-patron-spell/2, witch-patron-spell/3, witch-patron-spell/4, witch-patron-spell/5]
            from-query: query-witch-stored-spells
            from-deck: stored-spells
            tagged-by: witch-patron-spell
            value: query-spells-per-day
            query-params:
              class: spellcasting/witch
              ability-for: spellcasting-ability-for/witch
              spells-per-day: Witch Spells per Day (5th)
              highest-spell-level: Witch Highest Spell Level
              spell-level: 5
    do:
      - id: cast
        cast: witch-prepared-5
        spell-levels:
          - level: 0
            tag: spell-level/witch-0
          - level: 1
            tag: [spell-level/witch-1, witch-patron-spell/1]
          - level: 2
            tag: [spell-level/witch-2, witch-patron-spell/2]
          - level: 3
            tag: [spell-level/witch-3, witch-patron-spell/3]
          - level: 4
            tag: [spell-level/witch-4, witch-patron-spell/4]
          - level: 5
            tag: [spell-level/witch-5, witch-patron-spell/5]
        caster-level: query-witch-caster-level
        query-params:
          class: spellcasting/witch
          ability-for: spellcasting-ability-for/witch
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
  - id: witch-spells-6
    name: "Witch Spells (6th)"
    tags: [action]
    decks:
      - id: witch-prepared-6
        name: "Prepared (6th)"
        capacity:
          - tag: [spell-level/witch-0, spell-level/witch-1, spell-level/witch-2, spell-level/witch-3, spell-level/witch-4, spell-level/witch-5, spell-level/witch-6, witch-patron-spell/1, witch-patron-spell/2, witch-patron-spell/3, witch-patron-spell/4, witch-patron-spell/5, witch-patron-spell/6]
            from-query: query-witch-stored-spells
            from-deck: stored-spells
            tagged-by: witch-patron-spell
            value: query-spells-per-day
            query-params:
              class: spellcasting/witch
              ability-for: spellcasting-ability-for/witch
              spells-per-day: Witch Spells per Day (6th)
              highest-spell-level: Witch Highest Spell Level
              spell-level: 6
    do:
      - id: cast
        cast: witch-prepared-6
        spell-levels:
          - level: 0
            tag: spell-level/witch-0
          - level: 1
            tag: [spell-level/witch-1, witch-patron-spell/1]
          - level: 2
            tag: [spell-level/witch-2, witch-patron-spell/2]
          - level: 3
            tag: [spell-level/witch-3, witch-patron-spell/3]
          - level: 4
            tag: [spell-level/witch-4, witch-patron-spell/4]
          - level: 5
            tag: [spell-level/witch-5, witch-patron-spell/5]
          - level: 6
            tag: [spell-level/witch-6, witch-patron-spell/6]
        caster-level: query-witch-caster-level
        query-params:
          class: spellcasting/witch
          ability-for: spellcasting-ability-for/witch
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
  - id: witch-spells-7
    name: "Witch Spells (7th)"
    tags: [action]
    decks:
      - id: witch-prepared-7
        name: "Prepared (7th)"
        capacity:
          - tag: [spell-level/witch-0, spell-level/witch-1, spell-level/witch-2, spell-level/witch-3, spell-level/witch-4, spell-level/witch-5, spell-level/witch-6, spell-level/witch-7, witch-patron-spell/1, witch-patron-spell/2, witch-patron-spell/3, witch-patron-spell/4, witch-patron-spell/5, witch-patron-spell/6, witch-patron-spell/7]
            from-query: query-witch-stored-spells
            from-deck: stored-spells
            tagged-by: witch-patron-spell
            value: query-spells-per-day
            query-params:
              class: spellcasting/witch
              ability-for: spellcasting-ability-for/witch
              spells-per-day: Witch Spells per Day (7th)
              highest-spell-level: Witch Highest Spell Level
              spell-level: 7
    do:
      - id: cast
        cast: witch-prepared-7
        spell-levels:
          - level: 0
            tag: spell-level/witch-0
          - level: 1
            tag: [spell-level/witch-1, witch-patron-spell/1]
          - level: 2
            tag: [spell-level/witch-2, witch-patron-spell/2]
          - level: 3
            tag: [spell-level/witch-3, witch-patron-spell/3]
          - level: 4
            tag: [spell-level/witch-4, witch-patron-spell/4]
          - level: 5
            tag: [spell-level/witch-5, witch-patron-spell/5]
          - level: 6
            tag: [spell-level/witch-6, witch-patron-spell/6]
          - level: 7
            tag: [spell-level/witch-7, witch-patron-spell/7]
        caster-level: query-witch-caster-level
        query-params:
          class: spellcasting/witch
          ability-for: spellcasting-ability-for/witch
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
  - id: witch-spells-8
    name: "Witch Spells (8th)"
    tags: [action]
    decks:
      - id: witch-prepared-8
        name: "Prepared (8th)"
        capacity:
          - tag: [spell-level/witch-0, spell-level/witch-1, spell-level/witch-2, spell-level/witch-3, spell-level/witch-4, spell-level/witch-5, spell-level/witch-6, spell-level/witch-7, spell-level/witch-8, witch-patron-spell/1, witch-patron-spell/2, witch-patron-spell/3, witch-patron-spell/4, witch-patron-spell/5, witch-patron-spell/6, witch-patron-spell/7, witch-patron-spell/8]
            from-query: query-witch-stored-spells
            from-deck: stored-spells
            tagged-by: witch-patron-spell
            value: query-spells-per-day
            query-params:
              class: spellcasting/witch
              ability-for: spellcasting-ability-for/witch
              spells-per-day: Witch Spells per Day (8th)
              highest-spell-level: Witch Highest Spell Level
              spell-level: 8
    do:
      - id: cast
        cast: witch-prepared-8
        spell-levels:
          - level: 0
            tag: spell-level/witch-0
          - level: 1
            tag: [spell-level/witch-1, witch-patron-spell/1]
          - level: 2
            tag: [spell-level/witch-2, witch-patron-spell/2]
          - level: 3
            tag: [spell-level/witch-3, witch-patron-spell/3]
          - level: 4
            tag: [spell-level/witch-4, witch-patron-spell/4]
          - level: 5
            tag: [spell-level/witch-5, witch-patron-spell/5]
          - level: 6
            tag: [spell-level/witch-6, witch-patron-spell/6]
          - level: 7
            tag: [spell-level/witch-7, witch-patron-spell/7]
          - level: 8
            tag: [spell-level/witch-8, witch-patron-spell/8]
        caster-level: query-witch-caster-level
        query-params:
          class: spellcasting/witch
          ability-for: spellcasting-ability-for/witch
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
  - id: witch-spells-9
    name: "Witch Spells (9th)"
    tags: [action]
    decks:
      - id: witch-prepared-9
        name: "Prepared (9th)"
        capacity:
          - tag: [spell-level/witch-0, spell-level/witch-1, spell-level/witch-2, spell-level/witch-3, spell-level/witch-4, spell-level/witch-5, spell-level/witch-6, spell-level/witch-7, spell-level/witch-8, spell-level/witch-9, witch-patron-spell/1, witch-patron-spell/2, witch-patron-spell/3, witch-patron-spell/4, witch-patron-spell/5, witch-patron-spell/6, witch-patron-spell/7, witch-patron-spell/8, witch-patron-spell/9]
            from-query: query-witch-stored-spells
            from-deck: stored-spells
            tagged-by: witch-patron-spell
            value: query-spells-per-day
            query-params:
              class: spellcasting/witch
              ability-for: spellcasting-ability-for/witch
              spells-per-day: Witch Spells per Day (9th)
              highest-spell-level: Witch Highest Spell Level
              spell-level: 9
    do:
      - id: cast
        cast: witch-prepared-9
        spell-levels:
          - level: 0
            tag: spell-level/witch-0
          - level: 1
            tag: [spell-level/witch-1, witch-patron-spell/1]
          - level: 2
            tag: [spell-level/witch-2, witch-patron-spell/2]
          - level: 3
            tag: [spell-level/witch-3, witch-patron-spell/3]
          - level: 4
            tag: [spell-level/witch-4, witch-patron-spell/4]
          - level: 5
            tag: [spell-level/witch-5, witch-patron-spell/5]
          - level: 6
            tag: [spell-level/witch-6, witch-patron-spell/6]
          - level: 7
            tag: [spell-level/witch-7, witch-patron-spell/7]
          - level: 8
            tag: [spell-level/witch-8, witch-patron-spell/8]
          - level: 9
            tag: [spell-level/witch-9, witch-patron-spell/9]
        caster-level: query-witch-caster-level
        query-params:
          class: spellcasting/witch
          ability-for: spellcasting-ability-for/witch
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
---

# Witch

_Class_

![[rangoric-art/pictures/class-default.png|300]]

- **Hit Die** d6
- **[[rangoric-srd/rules/Base Attack Bonus|Attack Bonus]]** 1/2
- **[[rangoric-srd/rules/Saving Throws|Good Saves]]** Will
- **Skill Points** 2 + Int
- **Alignment** Any

Some gain power through study, some through devotion, others through blood, but the witch gains power from her communion with the unknown. Generally feared and misunderstood, the witch draws her magic from a pact made with an otherworldly power. Communing with that source, using her familiar as a conduit, the witch gains not only a host of spells, but a number of strange abilities known as hexes. As a witch grows in power, she might learn about the source of her magic, but some remain blissfully unaware. Some are even afraid of that source, fearful of what it might be or where its true purposes lie.

**Role**: While many witches are recluses, living on the edge of civilization, some live within society, openly or in hiding. The blend of witches' spells makes them adept at filling a number of different roles, from seer to healer, and their hexes grant them a number of abilities that are useful in a fight. Some witches travel about, seeking greater knowledge and better understanding of the mysterious powers that guide them.

## Class Skills

The witch’s class skills (and the key ability for each skill) are [[rangoric-srd/skills/Acrobatics|Acrobatics]] (Dex), [[rangoric-srd/skills/Alchemy|Alchemy]] (Int), [[rangoric-srd/skills/Arcana|Arcana]] (Int), [[rangoric-srd/skills/Emulation|Emulation]] (Cha), [[rangoric-srd/skills/Intimidation|Intimidation]] (Cha), [[rangoric-srd/skills/Medicine|Medicine]] (Int), [[rangoric-srd/skills/Mysticism|Mysticism]] (Int), [[rangoric-srd/skills/Nature|Nature]] (Int), [[rangoric-srd/skills/Society|Society]] (Int), and [[rangoric-srd/skills/Theology|Theology]] (Int).

**Table: The Witch** ^table-the-witch

| Level | Special                         | Spells per Day: 0 | Spells per Day: 1st | Spells per Day: 2nd | Spells per Day: 3rd | Spells per Day: 4th | Spells per Day: 5th | Spells per Day: 6th | Spells per Day: 7th | Spells per Day: 8th | Spells per Day: 9th |
| ----- | ------------------------------- | ----------------- | ------------------- | ------------------- | ------------------- | ------------------- | ------------------- | ------------------- | ------------------- | ------------------- | ------------------- |
| 1st   | Cantrips, hex, witch’s familiar | 3                 | 1                   | —                   | —                   | —                   | —                   | —                   | —                   | —                   | —                   |
| 2nd   | Hex                             | 4                 | 2                   | —                   | —                   | —                   | —                   | —                   | —                   | —                   | —                   |
| 3rd   | —                               | 4                 | 2                   | 1                   | —                   | —                   | —                   | —                   | —                   | —                   | —                   |
| 4th   | Hex                             | 4                 | 3                   | 2                   | —                   | —                   | —                   | —                   | —                   | —                   | —                   |
| 5th   | —                               | 4                 | 3                   | 2                   | 1                   | —                   | —                   | —                   | —                   | —                   | —                   |
| 6th   | Hex                             | 4                 | 3                   | 3                   | 2                   | —                   | —                   | —                   | —                   | —                   | —                   |
| 7th   | —                               | 4                 | 4                   | 3                   | 2                   | 1                   | —                   | —                   | —                   | —                   | —                   |
| 8th   | Hex                             | 4                 | 4                   | 3                   | 3                   | 2                   | —                   | —                   | —                   | —                   | —                   |
| 9th   | —                               | 4                 | 4                   | 4                   | 3                   | 2                   | 1                   | —                   | —                   | —                   | —                   |
| 10th  | Hex, major hex                  | 4                 | 4                   | 4                   | 3                   | 3                   | 2                   | —                   | —                   | —                   | —                   |
| 11th  | —                               | 4                 | 4                   | 4                   | 4                   | 3                   | 2                   | 1                   | —                   | —                   | —                   |
| 12th  | Hex                             | 4                 | 4                   | 4                   | 4                   | 3                   | 3                   | 2                   | —                   | —                   | —                   |
| 13th  | —                               | 4                 | 4                   | 4                   | 4                   | 4                   | 3                   | 2                   | 1                   | —                   | —                   |
| 14th  | Hex                             | 4                 | 4                   | 4                   | 4                   | 4                   | 3                   | 3                   | 2                   | —                   | —                   |
| 15th  | —                               | 4                 | 4                   | 4                   | 4                   | 4                   | 4                   | 3                   | 2                   | 1                   | —                   |
| 16th  | Hex                             | 4                 | 4                   | 4                   | 4                   | 4                   | 4                   | 3                   | 3                   | 2                   | —                   |
| 17th  | —                               | 4                 | 4                   | 4                   | 4                   | 4                   | 4                   | 4                   | 3                   | 2                   | 1                   |
| 18th  | Hex, grand hex                  | 4                 | 4                   | 4                   | 4                   | 4                   | 4                   | 4                   | 3                   | 3                   | 2                   |
| 19th  | —                               | 4                 | 4                   | 4                   | 4                   | 4                   | 4                   | 4                   | 4                   | 3                   | 3                   |
| 20th  | Hex                             | 4                 | 4                   | 4                   | 4                   | 4                   | 4                   | 4                   | 4                   | 4                   | 4                   |

## Class Features

All of the following are class features of the witch.

**Weapon and Armor Proficiency**: Witches are proficient with all simple weapons. They are not proficient with any type of armor or shield. Armor interferes with a witch’s gestures, which can cause her spells with somatic components to fail.

**Spells**: A witch casts arcane spells drawn from the [[rangoric-srd/spells/Witch Spell List|witch spell list]]. A witch must choose and prepare her spells ahead of time. ^witch-spells

To learn or cast a spell, a witch must have an Intelligence score equal to at least 10 + the spell level. The attack bonus of a witch's spell is the spell level + the witch's Intelligence modifier.

A witch can cast only a certain number of spells of each spell level per day. Her base daily spell allotment is given on Table: The Witch. In addition, she receives bonus spells per day if she has a high Intelligence score.

A witch may know any number of spells. She must choose and prepare her spells ahead of time by getting 8 hours of sleep and spending 1 hour communing with her familiar. While communing, the witch decides which spells to prepare.

A witch can also learn and call stars and constellations; see [[rangoric-srd/rules/star magic/Star Magic#^wizardly-science|Star Magic]].

**Cantrips**: Witches can prepare a number of cantrips, or 0-level spells, each day, as noted on Table: The Witch under “Spells per Day.” These spells are cast like any other spell, but they are not expended when cast and may be used again. Cantrips prepared using other spell slots, due to metamagic feats for example, are expended normally.

**Hex**: Witches learn a number of magic tricks, called [[rangoric-srd/class-options/hexes/Hexes|hexes]], that grant them powers or weaken foes. At 1st level, a witch gains one hex of her choice. She gains an additional hex at 2nd level and for every 2 levels attained after 2nd level, as noted on Table: The Witch. A witch cannot select an individual hex more than once.

Unless otherwise noted, using a hex is a standard action that does not provoke an attack of opportunity. The attack bonus of a hex is 1/2 the witch's level + the witch's Intelligence modifier. ^witch-hex

**Witch’s Familiar (Ex)**: At 1st level, a witch forms a close bond with a familiar, a creature that teaches her magic and helps to guide her along her path. Familiars also aid a witch by granting her skill bonuses, additional spells, and help with some types of magic. This functions like the wizard’s [[rangoric-srd/class-options/familiars/Familiars|familiar]], except as noted in [[#Witch’s Familiar]], below.

A witch must commune with her familiar each day to prepare her spells. Familiars store all of the spells that a witch knows, and a witch cannot prepare a spell that is not stored by her familiar. A witch's familiar begins play storing all of the 0-level witch spells plus three 1st-level spells of the witch's choice. The witch also selects a number of additional 1st-level spells equal to her Intelligence modifier to store in her familiar. At each new witch level, she adds two new spells of any spell level or levels that she can cast (based on her new witch level) to her familiar. A witch can also add additional spells to her familiar through a special ritual (see Adding Spells to a Witch’s Familiar, below). ^witch-familiar

**Patron**: At 1st level, when a witch gains her familiar, she must also select a patron. This patron is a vague and mysterious force, granting the witch power for reasons that she might not entirely understand. While these forces need not be named, they typically hold influence over one of the following forces. At 2nd level, and every two levels thereafter, a witch's patron adds new spells to a witch's list of spells known. These spells are also automatically added to the list of spells stored by the familiar. The spells gained depend upon the patron chosen; each [[rangoric-srd/class-options/patrons/Patrons|patron]] note lists them. A patron spell's level for the witch is half the witch level at which she gains it: 1st at 2nd level, 2nd at 4th level, and so on up to 9th at 18th level. This holds even if the spell isn't on the witch's spell list, or is on it at another level. Each patron is named by its theme; its actual name is up to the GM and the witch to decide. ^witch-patron

**Major Hex**: Starting at 10th level, and every two levels thereafter, a witch can choose one of the major hexes whenever she could select a new hex. The major hexes are listed in [[rangoric-srd/class-options/hexes/Hexes|Hexes]]. ^witch-major-hex

**Grand Hex**: Starting at 18th level, and every two levels thereafter, a witch can choose one of the grand hexes whenever she could select a new hex. The grand hexes are listed in [[rangoric-srd/class-options/hexes/Hexes|Hexes]]. ^witch-grand-hex

**Archetypes**: A witch can take one or more [[rangoric-srd/class-options/archetypes/Archetypes|archetypes]], which replace some of the class features above with others. The witch’s archetypes, with what each replaces: ^witch-archetypes

![[rangoric-srd/class-options/archetypes/Archetypes Index.base#Witch]]

**Class Bonuses**: Members of some ancestries gain a [[rangoric-srd/ancestries/PC Ancestries#^class-bonuses|class bonus]] for each level they have in this class. The witch’s class bonuses, by ancestry: ^witch-class-bonuses

![[rangoric-srd/ancestries/class-bonuses/Class Bonuses.base#Witch]]

### Witch’s Familiar

By forging strange bonds with unnameable beings, witches gain the service of a mystical advisor, a familiar to both serve her and reveal to her secrets unknown to most mortals. A familiar is an animal chosen by a witch to aid her in her spellcasting and grant her special powers. This uses Rangoric’s [[rangoric-srd/class-options/familiars/Familiars|familiar]] rules, except as noted below. A witch uses her level as her effective wizard level when determining the abilities of her familiar. A witch can choose any of the familiars available to a wizard including the centipede, crab, fox, octopus, scorpion, and spider.

Levels of different classes that are entitled to familiars stack for the purpose of determining any familiar abilities that depend on the witch's level. If a witch possesses such levels, her familiar always uses the witch rules for familiars, not those provided by other classes, such as wizards or sorcerers with the arcane bloodline. A witch's familiar only stores witch spells. All other spells are stored normally, as noted in their class features.

If a familiar is lost or dies, it can be replaced through the same [[rangoric-srd/class-options/familiars/Familiars#^familiar-loss|ritual]] as any other familiar. A new familiar begins knowing all of the 0-level spells plus two spells of every level the witch is able to cast. These are in addition to any bonus spells known by the familiar based on the witch's level and her patron (see Patron, above).

**Store Spells**: Starting at 1st level, a witch's familiar stores all of the spells that the witch knows. This does not allow the familiar to cast these spells or use spell-trigger or spell completion magic items. Starting at 2nd level, and every two levels thereafter, a witch's familiar adds new bonus spells to the witch's spell list based on her patron. These spells are automatically stored by the familiar and can be prepared as normal once they are gained.

**Deliver Touch Spells (Su)**: If a witch is 3rd level or higher, her familiar can deliver touch spells or hexes for her. If the witch and the familiar are in contact at the time the witch casts a touch spell, she can designate her familiar as the “toucher.” The familiar can then deliver the touch spell just as the witch would. As usual, if the witch casts another spell before the touch is delivered, the touch spell dissipates. If the witch activates a hex, her familiar can be used to make the touch. She does not have to be in contact with the familiar to use this ability.

**Adding Spells to a Witch’s Familiar**: Witches can add new spells to their familiars through several methods. A witch can only add spells to her familiar if those spells belong to the witch’s spell list.

**Spells Gained at a New Level**: A witch's familiar learns a certain amount of lore and magic as the witch adventures. Whenever a witch gains a level, she may add two spells from the witch spell list to her familiar. The two free spells must be of spell levels she can cast.

**Familiar Teaching Familiar**: A witch's familiar can learn spells from another witch's familiar. To accomplish this, the familiars must spend one hour per level of the spell being taught in communion with one another. At the end of this time, the witch whose familiar is learning a spell must make an [[rangoric-srd/skills/Arcana|Arcana]] check (DC 15 + spell level). If the check succeeds, the familiar has learned the spell and the witch may utilize it the next time she prepares spells. If the check fails, the familiar has failed to learn the spell and cannot try to learn that spell again until the witch has gained another rank in [[rangoric-srd/skills/Arcana|Arcana]]. Most witches require a spell of equal or greater level in return for this service. If a familiar belongs to a witch that has died, it only retains its knowledge of spells for 24 hours, during which time it is possible to coerce or bribe the familiar into teaching its spells to another.

**Learn from a Scroll**: A witch can use a scroll to teach her familiar a new spell. This process takes 1 hour per level of the spell to be learned, during which time the scroll is burned and its ashes used to create a special brew or powder that is consumed by the familiar. This process destroys the scroll. At the end of this time, the witch must make an [[rangoric-srd/skills/Arcana|Arcana]] check (DC 15 + spell level). If the check fails, the process went awry in some way and the spell is not learned, although the scroll is still consumed.
