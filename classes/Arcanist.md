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
pi-review: 2026-11-09
kind: "Class"
image: "[[rangoric-art/pictures/class-arcanist.png]]"
cssclasses: [srd-card, srd-class]
decks:
  - id: arcanist-spellcasting-level
    name: "Spellcasting"
    capacity:
      - tag: spellcasting/arcanist
        value: 1
  - id: arcanist-features
    name: "Class Features"
    cards: [hit-die-d6, bab-weak, fortitude-poor, reflex-poor, will-good, skill-points-2, arcanist-level-point]
  - id: arcanist-exploit-slot
    name: "Exploit"
    capacity:
      - tag: option-type/arcanist-exploit
        value: 1
      - tag: arcanist-exploit-level/11
        value: 0
  - id: arcanist-greater-exploit-slot
    name: "Exploit or Greater Exploit"
    capacity:
      - tag: option-type/arcanist-exploit
        value: 1
  - id: arcanist-spell-levels
    name: "Spell Levels"
    cards: [arcanist-spells-0, arcanist-spells-1, arcanist-spells-2, arcanist-spells-3, arcanist-spells-4, arcanist-spells-5, arcanist-spells-6, arcanist-spells-7, arcanist-spells-8, arcanist-spells-9]
  - id: arcanist-starting-spells
    name: "Starting Spells"
    capacity:
      - tag: spell-level/sorcerer-wizard-1
        value: query-starting-spells
        as-of: levels
  - id: arcanist-spells-gained-1
    name: "Spells Gained (to 1st)"
    capacity:
      - tag: [spell-level/sorcerer-wizard-0, spell-level/sorcerer-wizard-1]
        value: 2
  - id: arcanist-spells-gained-2
    name: "Spells Gained (to 2nd)"
    capacity:
      - tag: [spell-level/sorcerer-wizard-0, spell-level/sorcerer-wizard-1, spell-level/sorcerer-wizard-2]
        value: 2
  - id: arcanist-spells-gained-3
    name: "Spells Gained (to 3rd)"
    capacity:
      - tag: [spell-level/sorcerer-wizard-0, spell-level/sorcerer-wizard-1, spell-level/sorcerer-wizard-2, spell-level/sorcerer-wizard-3]
        value: 2
  - id: arcanist-spells-gained-4
    name: "Spells Gained (to 4th)"
    capacity:
      - tag: [spell-level/sorcerer-wizard-0, spell-level/sorcerer-wizard-1, spell-level/sorcerer-wizard-2, spell-level/sorcerer-wizard-3, spell-level/sorcerer-wizard-4]
        value: 2
  - id: arcanist-spells-gained-5
    name: "Spells Gained (to 5th)"
    capacity:
      - tag: [spell-level/sorcerer-wizard-0, spell-level/sorcerer-wizard-1, spell-level/sorcerer-wizard-2, spell-level/sorcerer-wizard-3, spell-level/sorcerer-wizard-4, spell-level/sorcerer-wizard-5]
        value: 2
  - id: arcanist-spells-gained-6
    name: "Spells Gained (to 6th)"
    capacity:
      - tag: [spell-level/sorcerer-wizard-0, spell-level/sorcerer-wizard-1, spell-level/sorcerer-wizard-2, spell-level/sorcerer-wizard-3, spell-level/sorcerer-wizard-4, spell-level/sorcerer-wizard-5, spell-level/sorcerer-wizard-6]
        value: 2
  - id: arcanist-spells-gained-7
    name: "Spells Gained (to 7th)"
    capacity:
      - tag: [spell-level/sorcerer-wizard-0, spell-level/sorcerer-wizard-1, spell-level/sorcerer-wizard-2, spell-level/sorcerer-wizard-3, spell-level/sorcerer-wizard-4, spell-level/sorcerer-wizard-5, spell-level/sorcerer-wizard-6, spell-level/sorcerer-wizard-7]
        value: 2
  - id: arcanist-spells-gained-8
    name: "Spells Gained (to 8th)"
    capacity:
      - tag: [spell-level/sorcerer-wizard-0, spell-level/sorcerer-wizard-1, spell-level/sorcerer-wizard-2, spell-level/sorcerer-wizard-3, spell-level/sorcerer-wizard-4, spell-level/sorcerer-wizard-5, spell-level/sorcerer-wizard-6, spell-level/sorcerer-wizard-7, spell-level/sorcerer-wizard-8]
        value: 2
  - id: arcanist-spells-gained-9
    name: "Spells Gained (to 9th)"
    capacity:
      - tag: [spell-level/sorcerer-wizard-0, spell-level/sorcerer-wizard-1, spell-level/sorcerer-wizard-2, spell-level/sorcerer-wizard-3, spell-level/sorcerer-wizard-4, spell-level/sorcerer-wizard-5, spell-level/sorcerer-wizard-6, spell-level/sorcerer-wizard-7, spell-level/sorcerer-wizard-8, spell-level/sorcerer-wizard-9]
        value: 2
cards:
  - id: arcanist-spellcasting
    name: "Arcanist Spellcasting"
    tags: [spellcasting, spellcasting/arcanist, spellcasting-ability/intelligence, spell-type/arcane, unique, abstract]
    effects:
      - on: Arcanist Caster Level
        type: levels
        magnitude: 1
      - override: query-arcanist-caster-level
      - override: query-arcanist-caster-level-for
      - override: query-arcanist-casts-spell-level
      - override: query-arcanist-on-spell-list
  - id: query-arcanist-caster-level
    name: "Arcanist Caster Level"
    tags: [query]
    overrides: query-caster-level
    steps:
      - add-value: [Arcanist Caster Level, Caster Level]
        best-of: [alchemical, competence, enhancement, inherent, insight, luck, morale, profane, sacred, trait]
        sum-of: [levels, ancestry, circumstance, untyped, penalty]
      - add-query: query-negative-level-penalty
      - at-least: 0
  - id: query-arcanist-caster-level-for
    name: "Arcanist Caster Level For"
    tags: [query]
    overrides: query-caster-level-for
    params: [casting]
    steps:
      - count-cards-by-tags: [spellcasting/arcanist, $casting]
      - at-most: 1
      - multiply-query: query-arcanist-caster-level
  - id: query-arcanist-casts-spell-level
    name: "Arcanist Casts Spell Level"
    tags: [query]
    overrides: query-casts-spell-level
    params: [casting, spell-level]
    steps:
      - count-cards-by-tags: [spellcasting/arcanist, $casting]
      - at-most: 1
      - multiply-query: query-spell-level-reached
        query-params:
          highest-spell-level: Arcanist Highest Spell Level
          lowest-spell-level: 0
          spell-level: $spell-level
      - multiply-query: query-spell-level-score-met
        query-params:
          class: spellcasting/arcanist
          ability-for: spellcasting-ability-for/arcanist
          spell-level: $spell-level
  - id: query-arcanist-on-spell-list
    name: "Arcanist On Spell List"
    tags: [query]
    overrides: query-on-spell-list
    params: [casting]
    steps:
      - count-subject-tags: spell-level/sorcerer-wizard-0
      - count-subject-tags: spell-level/sorcerer-wizard-1
      - count-subject-tags: spell-level/sorcerer-wizard-2
      - count-subject-tags: spell-level/sorcerer-wizard-3
      - count-subject-tags: spell-level/sorcerer-wizard-4
      - count-subject-tags: spell-level/sorcerer-wizard-5
      - count-subject-tags: spell-level/sorcerer-wizard-6
      - count-subject-tags: spell-level/sorcerer-wizard-7
      - count-subject-tags: spell-level/sorcerer-wizard-8
      - count-subject-tags: spell-level/sorcerer-wizard-9
      - at-most: 1
      - multiply-query: query-casts-as
        query-params:
          class: spellcasting/arcanist
          casting: $casting
  - id: arcanist-spellcasting-1
    base: arcanist-spellcasting
    name: "Arcanist Spellcasting 1"
    decks: [arcanist-spell-levels]
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/arcanist
        minimum: 1
    effects:
      - on: Arcanist Highest Spell Level
        type: base
        magnitude: 1
      - on: Arcanist Spells per Day (1st)
        type: base
        magnitude: 2
      - on: Arcanist Spells Prepared (0)
        type: base
        magnitude: 4
      - on: Arcanist Spells Prepared (1st)
        type: base
        magnitude: 2
  - id: arcanist-spellcasting-2
    base: arcanist-spellcasting
    name: "Arcanist Spellcasting 2"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/arcanist
        minimum: 1
    effects:
      - on: Arcanist Spells per Day (1st)
        type: base
        magnitude: 3
      - on: Arcanist Spells Prepared (0)
        type: base
        magnitude: 5
  - id: arcanist-spellcasting-3
    base: arcanist-spellcasting
    name: "Arcanist Spellcasting 3"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/arcanist
        minimum: 2
    effects:
      - on: Arcanist Spells per Day (1st)
        type: base
        magnitude: 4
      - on: Arcanist Spells Prepared (1st)
        type: base
        magnitude: 3
  - id: arcanist-spellcasting-4
    base: arcanist-spellcasting
    name: "Arcanist Spellcasting 4"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/arcanist
        minimum: 3
    effects:
      - on: Arcanist Highest Spell Level
        type: base
        magnitude: 2
      - on: Arcanist Spells per Day (2nd)
        type: base
        magnitude: 2
      - on: Arcanist Spells Prepared (0)
        type: base
        magnitude: 6
      - on: Arcanist Spells Prepared (2nd)
        type: base
        magnitude: 1
  - id: arcanist-spellcasting-5
    base: arcanist-spellcasting
    name: "Arcanist Spellcasting 5"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/arcanist
        minimum: 4
    effects:
      - on: Arcanist Spells per Day (2nd)
        type: base
        magnitude: 3
      - on: Arcanist Spells Prepared (1st)
        type: base
        magnitude: 4
      - on: Arcanist Spells Prepared (2nd)
        type: base
        magnitude: 2
  - id: arcanist-spellcasting-6
    base: arcanist-spellcasting
    name: "Arcanist Spellcasting 6"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/arcanist
        minimum: 5
    effects:
      - on: Arcanist Highest Spell Level
        type: base
        magnitude: 3
      - on: Arcanist Spells per Day (2nd)
        type: base
        magnitude: 4
      - on: Arcanist Spells per Day (3rd)
        type: base
        magnitude: 2
      - on: Arcanist Spells Prepared (0)
        type: base
        magnitude: 7
      - on: Arcanist Spells Prepared (3rd)
        type: base
        magnitude: 1
  - id: arcanist-spellcasting-7
    base: arcanist-spellcasting
    name: "Arcanist Spellcasting 7"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/arcanist
        minimum: 6
    effects:
      - on: Arcanist Spells per Day (3rd)
        type: base
        magnitude: 3
      - on: Arcanist Spells Prepared (1st)
        type: base
        magnitude: 5
      - on: Arcanist Spells Prepared (2nd)
        type: base
        magnitude: 3
      - on: Arcanist Spells Prepared (3rd)
        type: base
        magnitude: 2
  - id: arcanist-spellcasting-8
    base: arcanist-spellcasting
    name: "Arcanist Spellcasting 8"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/arcanist
        minimum: 7
    effects:
      - on: Arcanist Highest Spell Level
        type: base
        magnitude: 4
      - on: Arcanist Spells per Day (3rd)
        type: base
        magnitude: 4
      - on: Arcanist Spells per Day (4th)
        type: base
        magnitude: 2
      - on: Arcanist Spells Prepared (0)
        type: base
        magnitude: 8
      - on: Arcanist Spells Prepared (4th)
        type: base
        magnitude: 1
  - id: arcanist-spellcasting-9
    base: arcanist-spellcasting
    name: "Arcanist Spellcasting 9"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/arcanist
        minimum: 8
    effects:
      - on: Arcanist Spells per Day (4th)
        type: base
        magnitude: 3
      - on: Arcanist Spells Prepared (2nd)
        type: base
        magnitude: 4
      - on: Arcanist Spells Prepared (3rd)
        type: base
        magnitude: 3
      - on: Arcanist Spells Prepared (4th)
        type: base
        magnitude: 2
  - id: arcanist-spellcasting-10
    base: arcanist-spellcasting
    name: "Arcanist Spellcasting 10"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/arcanist
        minimum: 9
    effects:
      - on: Arcanist Highest Spell Level
        type: base
        magnitude: 5
      - on: Arcanist Spells per Day (4th)
        type: base
        magnitude: 4
      - on: Arcanist Spells per Day (5th)
        type: base
        magnitude: 2
      - on: Arcanist Spells Prepared (0)
        type: base
        magnitude: 9
      - on: Arcanist Spells Prepared (5th)
        type: base
        magnitude: 1
  - id: arcanist-spellcasting-11
    base: arcanist-spellcasting
    name: "Arcanist Spellcasting 11"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/arcanist
        minimum: 10
    effects:
      - on: Arcanist Spells per Day (5th)
        type: base
        magnitude: 3
      - on: Arcanist Spells Prepared (2nd)
        type: base
        magnitude: 5
      - on: Arcanist Spells Prepared (3rd)
        type: base
        magnitude: 4
      - on: Arcanist Spells Prepared (4th)
        type: base
        magnitude: 3
      - on: Arcanist Spells Prepared (5th)
        type: base
        magnitude: 2
  - id: arcanist-spellcasting-12
    base: arcanist-spellcasting
    name: "Arcanist Spellcasting 12"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/arcanist
        minimum: 11
    effects:
      - on: Arcanist Highest Spell Level
        type: base
        magnitude: 6
      - on: Arcanist Spells per Day (5th)
        type: base
        magnitude: 4
      - on: Arcanist Spells per Day (6th)
        type: base
        magnitude: 2
      - on: Arcanist Spells Prepared (6th)
        type: base
        magnitude: 1
  - id: arcanist-spellcasting-13
    base: arcanist-spellcasting
    name: "Arcanist Spellcasting 13"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/arcanist
        minimum: 12
    effects:
      - on: Arcanist Spells per Day (6th)
        type: base
        magnitude: 3
      - on: Arcanist Spells Prepared (4th)
        type: base
        magnitude: 4
      - on: Arcanist Spells Prepared (5th)
        type: base
        magnitude: 3
      - on: Arcanist Spells Prepared (6th)
        type: base
        magnitude: 2
  - id: arcanist-spellcasting-14
    base: arcanist-spellcasting
    name: "Arcanist Spellcasting 14"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/arcanist
        minimum: 13
    effects:
      - on: Arcanist Highest Spell Level
        type: base
        magnitude: 7
      - on: Arcanist Spells per Day (6th)
        type: base
        magnitude: 4
      - on: Arcanist Spells per Day (7th)
        type: base
        magnitude: 2
      - on: Arcanist Spells Prepared (7th)
        type: base
        magnitude: 1
  - id: arcanist-spellcasting-15
    base: arcanist-spellcasting
    name: "Arcanist Spellcasting 15"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/arcanist
        minimum: 14
    effects:
      - on: Arcanist Spells per Day (7th)
        type: base
        magnitude: 3
      - on: Arcanist Spells Prepared (5th)
        type: base
        magnitude: 4
      - on: Arcanist Spells Prepared (6th)
        type: base
        magnitude: 3
      - on: Arcanist Spells Prepared (7th)
        type: base
        magnitude: 2
  - id: arcanist-spellcasting-16
    base: arcanist-spellcasting
    name: "Arcanist Spellcasting 16"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/arcanist
        minimum: 15
    effects:
      - on: Arcanist Highest Spell Level
        type: base
        magnitude: 8
      - on: Arcanist Spells per Day (7th)
        type: base
        magnitude: 4
      - on: Arcanist Spells per Day (8th)
        type: base
        magnitude: 2
      - on: Arcanist Spells Prepared (8th)
        type: base
        magnitude: 1
  - id: arcanist-spellcasting-17
    base: arcanist-spellcasting
    name: "Arcanist Spellcasting 17"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/arcanist
        minimum: 16
    effects:
      - on: Arcanist Spells per Day (8th)
        type: base
        magnitude: 3
      - on: Arcanist Spells Prepared (7th)
        type: base
        magnitude: 3
      - on: Arcanist Spells Prepared (8th)
        type: base
        magnitude: 2
  - id: arcanist-spellcasting-18
    base: arcanist-spellcasting
    name: "Arcanist Spellcasting 18"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/arcanist
        minimum: 17
    effects:
      - on: Arcanist Highest Spell Level
        type: base
        magnitude: 9
      - on: Arcanist Spells per Day (8th)
        type: base
        magnitude: 4
      - on: Arcanist Spells per Day (9th)
        type: base
        magnitude: 2
      - on: Arcanist Spells Prepared (9th)
        type: base
        magnitude: 1
  - id: arcanist-spellcasting-19
    base: arcanist-spellcasting
    name: "Arcanist Spellcasting 19"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/arcanist
        minimum: 18
    effects:
      - on: Arcanist Spells per Day (9th)
        type: base
        magnitude: 3
      - on: Arcanist Spells Prepared (8th)
        type: base
        magnitude: 3
      - on: Arcanist Spells Prepared (9th)
        type: base
        magnitude: 2
  - id: arcanist-spellcasting-20
    base: arcanist-spellcasting
    name: "Arcanist Spellcasting 20"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/arcanist
        minimum: 19
    effects:
      - on: Arcanist Spells per Day (9th)
        type: base
        magnitude: 4
      - on: Arcanist Spells Prepared (9th)
        type: base
        magnitude: 3
  - id: arcanist-level-0
    name: "Arcanist"
    tags: [class-level, class-level/arcanist, level-slot, abstract, unique]
    decks: [arcanist-features, arcanist-spellcasting-level]
  - id: arcanist-level-1
    base: arcanist-level-0
    name: "Arcanist 1"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/arcanist
        maximum: 0
        as-of: levels
    decks:
      - id: arcanist-features
        cards: [will-good-bonus, arcanist-arcane-reservoir, arcanist-cantrips, arcanist-consume-spells, arcanist-spellbooks]
      - id: arcanist-class-skills
        name: "Class Skills"
        cards: [class-skill-acrobatics, class-skill-emulation, class-skill-engineering, class-skill-knowledge-all, class-skill-mysticism]
      - id: proficiencies
        name: "Proficiencies"
        cards: [simple-weapon-proficiency]
      - arcanist-exploit-slot
      - arcanist-starting-spells
  - id: arcanist-level-2
    base: arcanist-level-0
    name: "Arcanist 2"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/arcanist
        minimum: 1
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/arcanist
        maximum: 1
        as-of: levels
    decks:
      - arcanist-spells-gained-1
  - id: arcanist-level-3
    base: arcanist-level-0
    name: "Arcanist 3"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/arcanist
        minimum: 2
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/arcanist
        maximum: 2
        as-of: levels
    decks:
      - arcanist-exploit-slot
      - arcanist-spells-gained-1
  - id: arcanist-level-4
    base: arcanist-level-0
    name: "Arcanist 4"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/arcanist
        minimum: 3
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/arcanist
        maximum: 3
        as-of: levels
    decks:
      - arcanist-spells-gained-2
  - id: arcanist-level-5
    base: arcanist-level-0
    name: "Arcanist 5"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/arcanist
        minimum: 4
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/arcanist
        maximum: 4
        as-of: levels
    decks:
      - arcanist-exploit-slot
      - arcanist-spells-gained-2
  - id: arcanist-level-6
    base: arcanist-level-0
    name: "Arcanist 6"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/arcanist
        minimum: 5
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/arcanist
        maximum: 5
        as-of: levels
    decks:
      - arcanist-spells-gained-3
  - id: arcanist-level-7
    base: arcanist-level-0
    name: "Arcanist 7"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/arcanist
        minimum: 6
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/arcanist
        maximum: 6
        as-of: levels
    decks:
      - arcanist-exploit-slot
      - arcanist-spells-gained-3
  - id: arcanist-level-8
    base: arcanist-level-0
    name: "Arcanist 8"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/arcanist
        minimum: 7
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/arcanist
        maximum: 7
        as-of: levels
    decks:
      - arcanist-spells-gained-4
  - id: arcanist-level-9
    base: arcanist-level-0
    name: "Arcanist 9"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/arcanist
        minimum: 8
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/arcanist
        maximum: 8
        as-of: levels
    decks:
      - arcanist-exploit-slot
      - arcanist-spells-gained-4
  - id: arcanist-level-10
    base: arcanist-level-0
    name: "Arcanist 10"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/arcanist
        minimum: 9
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/arcanist
        maximum: 9
        as-of: levels
    decks:
      - arcanist-spells-gained-5
  - id: arcanist-level-11
    base: arcanist-level-0
    name: "Arcanist 11"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/arcanist
        minimum: 10
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/arcanist
        maximum: 10
        as-of: levels
    decks:
      - arcanist-greater-exploit-slot
      - arcanist-spells-gained-5
  - id: arcanist-level-12
    base: arcanist-level-0
    name: "Arcanist 12"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/arcanist
        minimum: 11
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/arcanist
        maximum: 11
        as-of: levels
    decks:
      - arcanist-spells-gained-6
  - id: arcanist-level-13
    base: arcanist-level-0
    name: "Arcanist 13"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/arcanist
        minimum: 12
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/arcanist
        maximum: 12
        as-of: levels
    decks:
      - arcanist-greater-exploit-slot
      - arcanist-spells-gained-6
  - id: arcanist-level-14
    base: arcanist-level-0
    name: "Arcanist 14"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/arcanist
        minimum: 13
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/arcanist
        maximum: 13
        as-of: levels
    decks:
      - arcanist-spells-gained-7
  - id: arcanist-level-15
    base: arcanist-level-0
    name: "Arcanist 15"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/arcanist
        minimum: 14
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/arcanist
        maximum: 14
        as-of: levels
    decks:
      - arcanist-greater-exploit-slot
      - arcanist-spells-gained-7
  - id: arcanist-level-16
    base: arcanist-level-0
    name: "Arcanist 16"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/arcanist
        minimum: 15
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/arcanist
        maximum: 15
        as-of: levels
    decks:
      - arcanist-spells-gained-8
  - id: arcanist-level-17
    base: arcanist-level-0
    name: "Arcanist 17"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/arcanist
        minimum: 16
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/arcanist
        maximum: 16
        as-of: levels
    decks:
      - arcanist-greater-exploit-slot
      - arcanist-spells-gained-8
  - id: arcanist-level-18
    base: arcanist-level-0
    name: "Arcanist 18"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/arcanist
        minimum: 17
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/arcanist
        maximum: 17
        as-of: levels
    decks:
      - arcanist-spells-gained-9
  - id: arcanist-level-19
    base: arcanist-level-0
    name: "Arcanist 19"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/arcanist
        minimum: 18
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/arcanist
        maximum: 18
        as-of: levels
    decks:
      - arcanist-greater-exploit-slot
      - arcanist-spells-gained-9
  - id: arcanist-level-20
    base: arcanist-level-0
    name: "Arcanist 20"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/arcanist
        minimum: 19
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/arcanist
        maximum: 19
        as-of: levels
    decks:
      - id: arcanist-features
        cards: [arcanist-magical-supremacy]
      - arcanist-spells-gained-9
  - id: arcanist-level-point
    name: "Arcanist Level +1"
    on: Arcanist Level
    type: levels
    magnitude: 1
  - id: query-arcanist-level
    name: "Arcanist Level"
    tags: [query]
    steps:
      - add-value: Arcanist Level
        sum-of: [levels]
  - id: arcanist-arcane-reservoir
    name: "Arcane Reservoir"
  - id: arcanist-cantrips
    name: "Cantrips"
  - id: arcanist-consume-spells
    name: "Consume Spells"
  - id: arcanist-spellbooks
    name: "Spellbooks"
    decks:
      - id: recorded-spells # prepared from memory, with no spellbook at hand
        name: "From Memory"
        cards: [spell-read-magic]
  - id: arcanist-magical-supremacy
    name: "Magical Supremacy"
  - id: arcanist-spells-0
    name: "Arcanist Spells (0)"
    tags: [action]
    decks:
      - id: arcanist-prepared-0
        name: "Prepared (0)"
        capacity:
          - tag: spell-level/sorcerer-wizard-0
            from-query: query-spellbooks-at-hand
            from-deck: recorded-spells
            value: query-spells-known
            query-params:
              spells-known: Arcanist Spells Prepared (0)
    do:
      - id: cast
        cast: arcanist-prepared-0
        spell-levels:
          - level: 0
            tag: spell-level/sorcerer-wizard-0
        caster-level: query-arcanist-caster-level
        query-params:
          class: spellcasting/arcanist
          ability-for: spellcasting-ability-for/arcanist
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2-from-4
            minimum: 0
  - id: arcanist-spells-1
    name: "Arcanist Spells (1st)"
    tags: [action]
    decks:
      - id: arcanist-prepared-1
        name: "Prepared (1st)"
        capacity:
          - tag: spell-level/sorcerer-wizard-1
            from-query: query-spellbooks-at-hand
            from-deck: recorded-spells
            value: query-spells-known
            query-params:
              spells-known: Arcanist Spells Prepared (1st)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/arcanist
          ability-for: spellcasting-ability-for/arcanist
          spells-per-day: Arcanist Spells per Day (1st)
          highest-spell-level: Arcanist Highest Spell Level
          spell-level: 1
    do:
      - id: cast
        cast: [arcanist-prepared-0, arcanist-prepared-1]
        spell-levels:
          - level: 0
            tag: spell-level/sorcerer-wizard-0
          - level: 1
            tag: spell-level/sorcerer-wizard-1
        caster-level: query-arcanist-caster-level
        query-params:
          class: spellcasting/arcanist
          ability-for: spellcasting-ability-for/arcanist
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2-from-4
            minimum: 0
    recoil:
      - spend: spent
  - id: arcanist-spells-2
    name: "Arcanist Spells (2nd)"
    tags: [action]
    decks:
      - id: arcanist-prepared-2
        name: "Prepared (2nd)"
        capacity:
          - tag: spell-level/sorcerer-wizard-2
            from-query: query-spellbooks-at-hand
            from-deck: recorded-spells
            value: query-spells-known
            query-params:
              spells-known: Arcanist Spells Prepared (2nd)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/arcanist
          ability-for: spellcasting-ability-for/arcanist
          spells-per-day: Arcanist Spells per Day (2nd)
          highest-spell-level: Arcanist Highest Spell Level
          spell-level: 2
    do:
      - id: cast
        cast: [arcanist-prepared-0, arcanist-prepared-1, arcanist-prepared-2]
        spell-levels:
          - level: 0
            tag: spell-level/sorcerer-wizard-0
          - level: 1
            tag: spell-level/sorcerer-wizard-1
          - level: 2
            tag: spell-level/sorcerer-wizard-2
        caster-level: query-arcanist-caster-level
        query-params:
          class: spellcasting/arcanist
          ability-for: spellcasting-ability-for/arcanist
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2-from-4
            minimum: 0
    recoil:
      - spend: spent
  - id: arcanist-spells-3
    name: "Arcanist Spells (3rd)"
    tags: [action]
    decks:
      - id: arcanist-prepared-3
        name: "Prepared (3rd)"
        capacity:
          - tag: spell-level/sorcerer-wizard-3
            from-query: query-spellbooks-at-hand
            from-deck: recorded-spells
            value: query-spells-known
            query-params:
              spells-known: Arcanist Spells Prepared (3rd)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/arcanist
          ability-for: spellcasting-ability-for/arcanist
          spells-per-day: Arcanist Spells per Day (3rd)
          highest-spell-level: Arcanist Highest Spell Level
          spell-level: 3
    do:
      - id: cast
        cast: [arcanist-prepared-0, arcanist-prepared-1, arcanist-prepared-2, arcanist-prepared-3]
        spell-levels:
          - level: 0
            tag: spell-level/sorcerer-wizard-0
          - level: 1
            tag: spell-level/sorcerer-wizard-1
          - level: 2
            tag: spell-level/sorcerer-wizard-2
          - level: 3
            tag: spell-level/sorcerer-wizard-3
        caster-level: query-arcanist-caster-level
        query-params:
          class: spellcasting/arcanist
          ability-for: spellcasting-ability-for/arcanist
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2-from-4
            minimum: 0
    recoil:
      - spend: spent
  - id: arcanist-spells-4
    name: "Arcanist Spells (4th)"
    tags: [action]
    decks:
      - id: arcanist-prepared-4
        name: "Prepared (4th)"
        capacity:
          - tag: spell-level/sorcerer-wizard-4
            from-query: query-spellbooks-at-hand
            from-deck: recorded-spells
            value: query-spells-known
            query-params:
              spells-known: Arcanist Spells Prepared (4th)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/arcanist
          ability-for: spellcasting-ability-for/arcanist
          spells-per-day: Arcanist Spells per Day (4th)
          highest-spell-level: Arcanist Highest Spell Level
          spell-level: 4
    do:
      - id: cast
        cast: [arcanist-prepared-0, arcanist-prepared-1, arcanist-prepared-2, arcanist-prepared-3, arcanist-prepared-4]
        spell-levels:
          - level: 0
            tag: spell-level/sorcerer-wizard-0
          - level: 1
            tag: spell-level/sorcerer-wizard-1
          - level: 2
            tag: spell-level/sorcerer-wizard-2
          - level: 3
            tag: spell-level/sorcerer-wizard-3
          - level: 4
            tag: spell-level/sorcerer-wizard-4
        caster-level: query-arcanist-caster-level
        query-params:
          class: spellcasting/arcanist
          ability-for: spellcasting-ability-for/arcanist
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2-from-4
            minimum: 0
    recoil:
      - spend: spent
  - id: arcanist-spells-5
    name: "Arcanist Spells (5th)"
    tags: [action]
    decks:
      - id: arcanist-prepared-5
        name: "Prepared (5th)"
        capacity:
          - tag: spell-level/sorcerer-wizard-5
            from-query: query-spellbooks-at-hand
            from-deck: recorded-spells
            value: query-spells-known
            query-params:
              spells-known: Arcanist Spells Prepared (5th)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/arcanist
          ability-for: spellcasting-ability-for/arcanist
          spells-per-day: Arcanist Spells per Day (5th)
          highest-spell-level: Arcanist Highest Spell Level
          spell-level: 5
    do:
      - id: cast
        cast: [arcanist-prepared-0, arcanist-prepared-1, arcanist-prepared-2, arcanist-prepared-3, arcanist-prepared-4, arcanist-prepared-5]
        spell-levels:
          - level: 0
            tag: spell-level/sorcerer-wizard-0
          - level: 1
            tag: spell-level/sorcerer-wizard-1
          - level: 2
            tag: spell-level/sorcerer-wizard-2
          - level: 3
            tag: spell-level/sorcerer-wizard-3
          - level: 4
            tag: spell-level/sorcerer-wizard-4
          - level: 5
            tag: spell-level/sorcerer-wizard-5
        caster-level: query-arcanist-caster-level
        query-params:
          class: spellcasting/arcanist
          ability-for: spellcasting-ability-for/arcanist
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2-from-4
            minimum: 0
    recoil:
      - spend: spent
  - id: arcanist-spells-6
    name: "Arcanist Spells (6th)"
    tags: [action]
    decks:
      - id: arcanist-prepared-6
        name: "Prepared (6th)"
        capacity:
          - tag: spell-level/sorcerer-wizard-6
            from-query: query-spellbooks-at-hand
            from-deck: recorded-spells
            value: query-spells-known
            query-params:
              spells-known: Arcanist Spells Prepared (6th)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/arcanist
          ability-for: spellcasting-ability-for/arcanist
          spells-per-day: Arcanist Spells per Day (6th)
          highest-spell-level: Arcanist Highest Spell Level
          spell-level: 6
    do:
      - id: cast
        cast: [arcanist-prepared-0, arcanist-prepared-1, arcanist-prepared-2, arcanist-prepared-3, arcanist-prepared-4, arcanist-prepared-5, arcanist-prepared-6]
        spell-levels:
          - level: 0
            tag: spell-level/sorcerer-wizard-0
          - level: 1
            tag: spell-level/sorcerer-wizard-1
          - level: 2
            tag: spell-level/sorcerer-wizard-2
          - level: 3
            tag: spell-level/sorcerer-wizard-3
          - level: 4
            tag: spell-level/sorcerer-wizard-4
          - level: 5
            tag: spell-level/sorcerer-wizard-5
          - level: 6
            tag: spell-level/sorcerer-wizard-6
        caster-level: query-arcanist-caster-level
        query-params:
          class: spellcasting/arcanist
          ability-for: spellcasting-ability-for/arcanist
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2-from-4
            minimum: 0
    recoil:
      - spend: spent
  - id: arcanist-spells-7
    name: "Arcanist Spells (7th)"
    tags: [action]
    decks:
      - id: arcanist-prepared-7
        name: "Prepared (7th)"
        capacity:
          - tag: spell-level/sorcerer-wizard-7
            from-query: query-spellbooks-at-hand
            from-deck: recorded-spells
            value: query-spells-known
            query-params:
              spells-known: Arcanist Spells Prepared (7th)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/arcanist
          ability-for: spellcasting-ability-for/arcanist
          spells-per-day: Arcanist Spells per Day (7th)
          highest-spell-level: Arcanist Highest Spell Level
          spell-level: 7
    do:
      - id: cast
        cast: [arcanist-prepared-0, arcanist-prepared-1, arcanist-prepared-2, arcanist-prepared-3, arcanist-prepared-4, arcanist-prepared-5, arcanist-prepared-6, arcanist-prepared-7]
        spell-levels:
          - level: 0
            tag: spell-level/sorcerer-wizard-0
          - level: 1
            tag: spell-level/sorcerer-wizard-1
          - level: 2
            tag: spell-level/sorcerer-wizard-2
          - level: 3
            tag: spell-level/sorcerer-wizard-3
          - level: 4
            tag: spell-level/sorcerer-wizard-4
          - level: 5
            tag: spell-level/sorcerer-wizard-5
          - level: 6
            tag: spell-level/sorcerer-wizard-6
          - level: 7
            tag: spell-level/sorcerer-wizard-7
        caster-level: query-arcanist-caster-level
        query-params:
          class: spellcasting/arcanist
          ability-for: spellcasting-ability-for/arcanist
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2-from-4
            minimum: 0
    recoil:
      - spend: spent
  - id: arcanist-spells-8
    name: "Arcanist Spells (8th)"
    tags: [action]
    decks:
      - id: arcanist-prepared-8
        name: "Prepared (8th)"
        capacity:
          - tag: spell-level/sorcerer-wizard-8
            from-query: query-spellbooks-at-hand
            from-deck: recorded-spells
            value: query-spells-known
            query-params:
              spells-known: Arcanist Spells Prepared (8th)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/arcanist
          ability-for: spellcasting-ability-for/arcanist
          spells-per-day: Arcanist Spells per Day (8th)
          highest-spell-level: Arcanist Highest Spell Level
          spell-level: 8
    do:
      - id: cast
        cast: [arcanist-prepared-0, arcanist-prepared-1, arcanist-prepared-2, arcanist-prepared-3, arcanist-prepared-4, arcanist-prepared-5, arcanist-prepared-6, arcanist-prepared-7, arcanist-prepared-8]
        spell-levels:
          - level: 0
            tag: spell-level/sorcerer-wizard-0
          - level: 1
            tag: spell-level/sorcerer-wizard-1
          - level: 2
            tag: spell-level/sorcerer-wizard-2
          - level: 3
            tag: spell-level/sorcerer-wizard-3
          - level: 4
            tag: spell-level/sorcerer-wizard-4
          - level: 5
            tag: spell-level/sorcerer-wizard-5
          - level: 6
            tag: spell-level/sorcerer-wizard-6
          - level: 7
            tag: spell-level/sorcerer-wizard-7
          - level: 8
            tag: spell-level/sorcerer-wizard-8
        caster-level: query-arcanist-caster-level
        query-params:
          class: spellcasting/arcanist
          ability-for: spellcasting-ability-for/arcanist
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2-from-4
            minimum: 0
    recoil:
      - spend: spent
  - id: arcanist-spells-9
    name: "Arcanist Spells (9th)"
    tags: [action]
    decks:
      - id: arcanist-prepared-9
        name: "Prepared (9th)"
        capacity:
          - tag: spell-level/sorcerer-wizard-9
            from-query: query-spellbooks-at-hand
            from-deck: recorded-spells
            value: query-spells-known
            query-params:
              spells-known: Arcanist Spells Prepared (9th)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/arcanist
          ability-for: spellcasting-ability-for/arcanist
          spells-per-day: Arcanist Spells per Day (9th)
          highest-spell-level: Arcanist Highest Spell Level
          spell-level: 9
    do:
      - id: cast
        cast: [arcanist-prepared-0, arcanist-prepared-1, arcanist-prepared-2, arcanist-prepared-3, arcanist-prepared-4, arcanist-prepared-5, arcanist-prepared-6, arcanist-prepared-7, arcanist-prepared-8, arcanist-prepared-9]
        spell-levels:
          - level: 0
            tag: spell-level/sorcerer-wizard-0
          - level: 1
            tag: spell-level/sorcerer-wizard-1
          - level: 2
            tag: spell-level/sorcerer-wizard-2
          - level: 3
            tag: spell-level/sorcerer-wizard-3
          - level: 4
            tag: spell-level/sorcerer-wizard-4
          - level: 5
            tag: spell-level/sorcerer-wizard-5
          - level: 6
            tag: spell-level/sorcerer-wizard-6
          - level: 7
            tag: spell-level/sorcerer-wizard-7
          - level: 8
            tag: spell-level/sorcerer-wizard-8
          - level: 9
            tag: spell-level/sorcerer-wizard-9
        caster-level: query-arcanist-caster-level
        query-params:
          class: spellcasting/arcanist
          ability-for: spellcasting-ability-for/arcanist
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2-from-4
            minimum: 0
    recoil:
      - spend: spent
---

# Arcanist

_Class_

![[rangoric-art/pictures/class-arcanist.png|300]]

- **Hit Die** d6
- **[[rangoric-srd/rules/Base Attack Bonus|Attack Bonus]]** 1/2
- **[[rangoric-srd/rules/Saving Throws|Good Saves]]** Will
- **Skill Points** 2 + Int
- **Alignment** Any

Some spellcasters seek the secrets of magic, pursuing the power to make the impossible possible. Others are born with magic in their blood, commanding unbelievable forces as effortlessly as they breathe. Yet still others seek to meld the science of arcane scholars with the natural might of innate casters. These arcanists seek to discover the mysterious laws of magic and through will and expertise bend those forces to their whims. Arcanists are the shapers and tinkers of the arcane world, and no magic can resist their control.

**Role**: Arcanists are scholars of all things magical. They constantly seek out new forms of magic to discover how they work, and in many cases, to collect the energy of such magic for their own uses. Many arcanists are seen as reckless, more concerned with the potency of magic than the ramifications of unleashing such power.

**Parent Classes**: [[rangoric-srd/classes/Sorcerer|Sorcerer]] and [[rangoric-srd/classes/Wizard|Wizard]].

## Class Skills

The arcanist’s class skills (and the key ability for each skill) are [[rangoric-srd/skills/Acrobatics|Acrobatics]] (Dex), [[rangoric-srd/skills/Emulation|Emulation]] (Cha), [[rangoric-srd/skills/Engineering|Engineering]] (Int), all [[rangoric-srd/skills/Knowledge|Knowledge skills]] (Int), and [[rangoric-srd/skills/Mysticism|Mysticism]] (Int).

**Table: The Arcanist** ^table-the-arcanist

| Level | Special                                                      | Spells per Day: 1st | Spells per Day: 2nd | Spells per Day: 3rd | Spells per Day: 4th | Spells per Day: 5th | Spells per Day: 6th | Spells per Day: 7th | Spells per Day: 8th | Spells per Day: 9th |
| ----- | ------------------------------------------------------------ | ------------------- | ------------------- | ------------------- | ------------------- | ------------------- | ------------------- | ------------------- | ------------------- | ------------------- |
| 1st   | Arcane reservoir, arcanist exploit, cantrips, consume spells | 2                   | —                   | —                   | —                   | —                   | —                   | —                   | —                   | —                   |
| 2nd   | —                                                            | 3                   | —                   | —                   | —                   | —                   | —                   | —                   | —                   | —                   |
| 3rd   | Arcanist exploit                                             | 4                   | —                   | —                   | —                   | —                   | —                   | —                   | —                   | —                   |
| 4th   | —                                                            | 4                   | 2                   | —                   | —                   | —                   | —                   | —                   | —                   | —                   |
| 5th   | Arcanist exploit                                             | 4                   | 3                   | —                   | —                   | —                   | —                   | —                   | —                   | —                   |
| 6th   | —                                                            | 4                   | 4                   | 2                   | —                   | —                   | —                   | —                   | —                   | —                   |
| 7th   | Arcanist exploit                                             | 4                   | 4                   | 3                   | —                   | —                   | —                   | —                   | —                   | —                   |
| 8th   | —                                                            | 4                   | 4                   | 4                   | 2                   | —                   | —                   | —                   | —                   | —                   |
| 9th   | Arcanist exploit                                             | 4                   | 4                   | 4                   | 3                   | —                   | —                   | —                   | —                   | —                   |
| 10th  | —                                                            | 4                   | 4                   | 4                   | 4                   | 2                   | —                   | —                   | —                   | —                   |
| 11th  | Arcanist exploit, greater exploits                           | 4                   | 4                   | 4                   | 4                   | 3                   | —                   | —                   | —                   | —                   |
| 12th  | —                                                            | 4                   | 4                   | 4                   | 4                   | 4                   | 2                   | —                   | —                   | —                   |
| 13th  | Arcanist exploit                                             | 4                   | 4                   | 4                   | 4                   | 4                   | 3                   | —                   | —                   | —                   |
| 14th  | —                                                            | 4                   | 4                   | 4                   | 4                   | 4                   | 4                   | 2                   | —                   | —                   |
| 15th  | Arcanist exploit                                             | 4                   | 4                   | 4                   | 4                   | 4                   | 4                   | 3                   | —                   | —                   |
| 16th  | —                                                            | 4                   | 4                   | 4                   | 4                   | 4                   | 4                   | 4                   | 2                   | —                   |
| 17th  | Arcanist exploit                                             | 4                   | 4                   | 4                   | 4                   | 4                   | 4                   | 4                   | 3                   | —                   |
| 18th  | —                                                            | 4                   | 4                   | 4                   | 4                   | 4                   | 4                   | 4                   | 4                   | 2                   |
| 19th  | Arcanist exploit                                             | 4                   | 4                   | 4                   | 4                   | 4                   | 4                   | 4                   | 4                   | 3                   |
| 20th  | Magical supremacy                                            | 4                   | 4                   | 4                   | 4                   | 4                   | 4                   | 4                   | 4                   | 4                   |

**Table: Arcanist Spells Prepared** ^table-arcanist-spells-prepared

| Level | 0   | 1st | 2nd | 3rd | 4th | 5th | 6th | 7th | 8th | 9th |
| ----- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1st   | 4   | 2   | —   | —   | —   | —   | —   | —   | —   | —   |
| 2nd   | 5   | 2   | —   | —   | —   | —   | —   | —   | —   | —   |
| 3rd   | 5   | 3   | —   | —   | —   | —   | —   | —   | —   | —   |
| 4th   | 6   | 3   | 1   | —   | —   | —   | —   | —   | —   | —   |
| 5th   | 6   | 4   | 2   | —   | —   | —   | —   | —   | —   | —   |
| 6th   | 7   | 4   | 2   | 1   | —   | —   | —   | —   | —   | —   |
| 7th   | 7   | 5   | 3   | 2   | —   | —   | —   | —   | —   | —   |
| 8th   | 8   | 5   | 3   | 2   | 1   | —   | —   | —   | —   | —   |
| 9th   | 8   | 5   | 4   | 3   | 2   | —   | —   | —   | —   | —   |
| 10th  | 9   | 5   | 4   | 3   | 2   | 1   | —   | —   | —   | —   |
| 11th  | 9   | 5   | 5   | 4   | 3   | 2   | —   | —   | —   | —   |
| 12th  | 9   | 5   | 5   | 4   | 3   | 2   | 1   | —   | —   | —   |
| 13th  | 9   | 5   | 5   | 4   | 4   | 3   | 2   | —   | —   | —   |
| 14th  | 9   | 5   | 5   | 4   | 4   | 3   | 2   | 1   | —   | —   |
| 15th  | 9   | 5   | 5   | 4   | 4   | 4   | 3   | 2   | —   | —   |
| 16th  | 9   | 5   | 5   | 4   | 4   | 4   | 3   | 2   | 1   | —   |
| 17th  | 9   | 5   | 5   | 4   | 4   | 4   | 3   | 3   | 2   | —   |
| 18th  | 9   | 5   | 5   | 4   | 4   | 4   | 3   | 3   | 2   | 1   |
| 19th  | 9   | 5   | 5   | 4   | 4   | 4   | 3   | 3   | 3   | 2   |
| 20th  | 9   | 5   | 5   | 4   | 4   | 4   | 3   | 3   | 3   | 3   |

## Class Features

All of the following are class features of the arcanist.

**Weapon and Armor Proficiency**: Arcanists are proficient with all simple weapons. They are not proficient with any type of armor or shield. Armor interferes with an arcanist's gestures, which can cause her spells with somatic components to fail. ^arcanist-proficiency

**Spells**: An arcanist casts arcane spells drawn from the [[rangoric-srd/spells/Sorcerer and Wizards Spell List|sorcerer/wizard spell list]]. An arcanist must prepare her spells ahead of time, but unlike a wizard, her spells are not expended when they're cast. Instead, she can cast any spell that she has prepared consuming a spell slot of the appropriate level, assuming she hasn't yet used up her spell slots per day for that level. ^arcanist-spells

To learn, prepare, or cast a spell, the arcanist must have an Intelligence score equal to at least 10 + the spell's level. The attack bonus of an arcanist's spell is the spell's level + the arcanist's Intelligence modifier.

An arcanist can only cast a certain number of spells of each spell level per day. Her base daily spell allotment is given on the table above. In addition, she receives bonus spells per day if she has a high Intelligence score.

An arcanist may know any number of spells, but the number she can prepare each day is limited. At 1st level, she can prepare four 0-level spells and two 1st-level spells each day. At each new arcanist level, the number of spells she can prepare each day increases, adding new spell levels as indicated on the table above. Unlike the number of spells she can cast per day, the number of spells an arcanist can prepare each day is not affected by her Intelligence score. Feats and other effects that modify the number of spells known by a spellcaster instead affect the number of spells an arcanist can prepare.

An arcanist must choose and prepare her spells ahead of time by getting 8 hours of sleep and spending 1 hour studying her spellbook. While studying, the arcanist decides what spells to prepare and refreshes her available spell slots for the day.

Like a sorcerer, an arcanist can choose to apply any metamagic feats she knows to a prepared spell as she casts it, with the same increase in casting time (see [[rangoric-srd/feats/Feats Overview|Spontaneous Casting and Metamagic Feats]]). However, she may also prepare a spell with any metamagic feats she knows and cast it without increasing casting time like a wizard. She cannot combine these options—a spell prepared with metamagic feats cannot be further modified with another metamagic feat at the time of casting (unless she has the [[rangoric-srd/class-options/arcanist-exploits/Metamixing (Exploit)|metamixing]] arcanist exploit).

**Spellbooks**: An arcanist must study her spellbook each day to prepare her spells. She can't prepare any spell not recorded in her spellbook, except for _[[rangoric-srd/spells/Read Magic|read magic]]_ (which all arcanists can prepare from memory). ^arcanist-spellbooks

An arcanist begins play with a spellbook containing all 0-level wizard/sorcerer spells plus three 1st-level spells of her choice. The arcanist also selects a number of additional 1st-level spells equal to her Intelligence modifier to add to the spellbook. At each new arcanist level, she gains two new spells of any spell level or levels that she can cast (based on her new arcanist level) for her spellbook. At any time, an arcanist can also add spells found in other wizards' spellbooks to her own.

**Arcane Reservoir (Su)**: An arcanist has an innate pool of magical energy that she can draw upon to fuel her arcanist exploits and enhance her spells. The arcanist's arcane reservoir can hold a maximum amount of magical energy equal to 3 + the arcanist's level. Each day, when preparing spells, the arcanist's arcane reservoir fills with raw magical energy, gaining a number of points equal to 3 + 1/2 her arcanist level. Any points she had from the previous day are lost. She can also regain these points through the [[rangoric-srd/classes/Arcanist#^arcanist-consume-spells|consume spells]] class feature and some arcanist exploits. The arcane reservoir can never hold more points than the maximum amount noted above; points gained in excess of this total are lost. ^arcanist-arcane-reservoir

Points from the arcanist reservoir are used to fuel many of the arcanist's powers. In addition, the arcanist can expend 1 point from her arcane reservoir as a free action whenever she casts an arcanist spell. If she does, she can choose to increase the caster level by 1 or increase the spell's attack bonus by 1. She can expend no more than 1 point from her reservoir on a given spell in this way.

**Arcanist Exploits**: By bending and sometimes even breaking the rules of magic, the arcanist learns to exploit gaps and exceptions in the laws of magic. Some of these exploits allow her to break down various forms of magic, adding their essence to her arcane reservoir. At 1st level and every 2 levels thereafter, the arcanist learns a new arcane exploit selected from the following list (one note each; see [[rangoric-srd/class-options/arcanist-exploits/Arcanist Exploits|Arcanist Exploits]]). An arcanist exploit cannot be selected more than once. Once an arcanist exploit has been selected, it cannot be changed. Most arcanist exploits require the arcanist to expend points from her arcane reservoir to function. Unless otherwise noted, the attack bonus of an arcanist exploit is 1/2 the arcanist's level + the arcanist's Charisma modifier. ^arcanist-exploits

![[rangoric-srd/class-options/arcanist-exploits/Acid Jet (Exploit)]]

![[rangoric-srd/class-options/arcanist-exploits/Arcane Barrier (Exploit)]]

![[rangoric-srd/class-options/arcanist-exploits/Arcane Weapon (Exploit)]]

![[rangoric-srd/class-options/arcanist-exploits/Bloodline Development (Exploit)]]

![[rangoric-srd/class-options/arcanist-exploits/Consume Magic Items (Exploit)]]

![[rangoric-srd/class-options/arcanist-exploits/Counterspell (Exploit)]]

![[rangoric-srd/class-options/arcanist-exploits/Dimensional Slide (Exploit)]]

![[rangoric-srd/class-options/arcanist-exploits/Energy Shield (Exploit)]]

![[rangoric-srd/class-options/arcanist-exploits/Familiar (Exploit)]]

![[rangoric-srd/class-options/arcanist-exploits/Flame Arc (Exploit)]]

![[rangoric-srd/class-options/arcanist-exploits/Force Strike (Exploit)]]

![[rangoric-srd/class-options/arcanist-exploits/Ice Missile (Exploit)]]

![[rangoric-srd/class-options/arcanist-exploits/Item Crafting (Exploit)]]

![[rangoric-srd/class-options/arcanist-exploits/Lightning Lance (Exploit)]]

![[rangoric-srd/class-options/arcanist-exploits/Metamagic Knowledge (Exploit)]]

![[rangoric-srd/class-options/arcanist-exploits/Metamixing (Exploit)]]

![[rangoric-srd/class-options/arcanist-exploits/Potent Magic (Exploit)]]

![[rangoric-srd/class-options/arcanist-exploits/Quick Study (Exploit)]]

![[rangoric-srd/class-options/arcanist-exploits/School Understanding (Exploit)]]

![[rangoric-srd/class-options/arcanist-exploits/See Magic (Exploit)]]

![[rangoric-srd/class-options/arcanist-exploits/Spell Disruption (Exploit)]]

![[rangoric-srd/class-options/arcanist-exploits/Spell Resistance (Exploit)]]

![[rangoric-srd/class-options/arcanist-exploits/Spell Tinkerer (Exploit)]]

![[rangoric-srd/class-options/arcanist-exploits/Swift Consume (Exploit)]]

**Cantrips**: Arcanists can prepare a number of cantrips, or 0-level spells, each day as noted on the table above. These spells are cast like any other spell, but they do not consume spell slots. As with her other spells, these spells are not expended when cast. ^arcanist-cantrips

**Consume Spells (Su)**: At 1st level, an arcanist can expend an available arcanist spell slot as a move action, making it unavailable for the rest of the day, just as if she had used it to cast a spell. Doing this adds a number of points to her arcane reservoir equal to the level of the spell slot consumed. She cannot consume cantrips (0 level spells) in this way. Points gained in excess of the reservoir's maximum are lost. ^arcanist-consume-spells

**Greater Exploits**: At 11th level and every 2 levels thereafter, an arcanist can choose one of the following greater exploits in place of an arcanist exploit. A greater exploit that names another exploit needs that exploit first. ^arcanist-greater-exploits

![[rangoric-srd/class-options/arcanist-exploits/Alter Enhancements (Exploit)]]

![[rangoric-srd/class-options/arcanist-exploits/Burning Flame (Exploit)]]

![[rangoric-srd/class-options/arcanist-exploits/Counter Drain (Exploit)]]

![[rangoric-srd/class-options/arcanist-exploits/Dancing Electricity (Exploit)]]

![[rangoric-srd/class-options/arcanist-exploits/Energy Absorption (Exploit)]]

![[rangoric-srd/class-options/arcanist-exploits/Greater Counterspell (Exploit)]]

![[rangoric-srd/class-options/arcanist-exploits/Greater Metamagic Knowledge (Exploit)]]

![[rangoric-srd/class-options/arcanist-exploits/Greater Spell Disruption (Exploit)]]

![[rangoric-srd/class-options/arcanist-exploits/Greater Spell Resistance (Exploit)]]

![[rangoric-srd/class-options/arcanist-exploits/Icy Tomb (Exploit)]]

![[rangoric-srd/class-options/arcanist-exploits/Lingering Acid (Exploit)]]

![[rangoric-srd/class-options/arcanist-exploits/Redirect Spell (Exploit)]]

![[rangoric-srd/class-options/arcanist-exploits/Resistance Drain (Exploit)]]

![[rangoric-srd/class-options/arcanist-exploits/Siphon Spell (Exploit)]]

![[rangoric-srd/class-options/arcanist-exploits/Spell Thief (Exploit)]]

![[rangoric-srd/class-options/arcanist-exploits/Suffering Knowledge (Exploit)]]

**Magical Supremacy (Su)**: At 20th level, the arcanist learns how to convert her arcane reservoir into spells and back again. She can cast any spell she has prepared by expending a number of points from her arcane reservoir equal to 1 + the level of the spell to be cast instead of expending a spell slot. When she casts a spell in this fashion, she treats her caster level as 2 higher than normal, and the attack bonus of any attacks the spell makes against defenses increases by 2. She cannot further expend points from her arcane reservoir to enhance a spell cast in this way. ^arcanist-magical-supremacy

**Archetypes**: An arcanist can take one or more [[rangoric-srd/class-options/archetypes/Archetypes|archetypes]], which replace some of the class features above with others. The arcanist’s archetypes, with what each replaces: ^arcanist-archetypes

![[rangoric-srd/class-options/archetypes/Archetypes Index.base#Arcanist]]

**Class Bonuses**: Members of some ancestries gain a [[rangoric-srd/ancestries/PC Ancestries#^class-bonuses|class bonus]] for each level they have in this class. The arcanist’s class bonuses, by ancestry: ^arcanist-class-bonuses

![[rangoric-srd/ancestries/class-bonuses/Class Bonuses.base#Arcanist]]
