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
pi-review: 2026-11-09
decks:
  - id: skald-spellcasting-level
    name: "Spellcasting"
    capacity:
      - tag: spellcasting/skald
        value: 1
  - id: skald-features
    name: "Class Features"
    cards: [hit-die-d8, bab-medium, fortitude-good, reflex-poor, will-good, skill-points-4, skald-level-point]
  - id: skald-versatile-performance
    name: "Versatile Performance"
    capacity:
      - tag: skald-versatile-performance
        value: 1
  - id: skald-rage-power-3
    name: "Rage Power"
    capacity:
      - tag: skald-rage-power
        value: 1
      - tag: skald-rage-power-level/4
        value: query-rage-power-level-4
        as-of: levels
      - tag: skald-rage-power-level/6
        value: query-rage-power-level-6
        as-of: levels
      - tag: skald-rage-power-level/8
        value: query-rage-power-level-8
        as-of: levels
      - tag: skald-rage-power-level/10
        value: query-rage-power-level-10
        as-of: levels
      - tag: skald-rage-power-level/12
        value: query-rage-power-level-12
        as-of: levels
      - tag: skald-rage-power-level/16
        value: query-rage-power-level-16
        as-of: levels
  - id: skald-rage-power-6
    name: "Rage Power"
    capacity:
      - tag: skald-rage-power
        value: 1
      - tag: skald-rage-power-level/8
        value: query-rage-power-level-8
        as-of: levels
      - tag: skald-rage-power-level/10
        value: query-rage-power-level-10
        as-of: levels
      - tag: skald-rage-power-level/12
        value: query-rage-power-level-12
        as-of: levels
      - tag: skald-rage-power-level/16
        value: query-rage-power-level-16
        as-of: levels
  - id: skald-rage-power-9
    name: "Rage Power"
    capacity:
      - tag: skald-rage-power
        value: 1
      - tag: skald-rage-power-level/10
        value: query-rage-power-level-10
        as-of: levels
      - tag: skald-rage-power-level/12
        value: query-rage-power-level-12
        as-of: levels
      - tag: skald-rage-power-level/16
        value: query-rage-power-level-16
        as-of: levels
  - id: skald-rage-power-12
    name: "Rage Power"
    capacity:
      - tag: skald-rage-power
        value: 1
      - tag: skald-rage-power-level/16
        value: query-rage-power-level-16
        as-of: levels
  - id: skald-rage-power-15
    name: "Rage Power"
    capacity:
      - tag: skald-rage-power
        value: 1
      - tag: skald-rage-power-level/16
        value: query-rage-power-level-16
        as-of: levels
  - id: skald-rage-power-18
    name: "Rage Power"
    capacity:
      - tag: skald-rage-power
        value: 1
  - id: skald-spell-levels
    name: "Spell Levels"
    cards: [skald-spells-0, skald-spells-1, skald-spells-2, skald-spells-3, skald-spells-4, skald-spells-5, skald-spells-6]
cards:
  - id: skald-spellcasting
    name: "Skald Spellcasting"
    tags: [spellcasting, spellcasting/skald, spellcasting-ability/charisma, spell-type/arcane, unique, abstract]
    effects:
      - on: Skald Caster Level
        type: levels
        magnitude: 1
      - override: query-skald-caster-level
      - override: query-skald-caster-level-for
      - override: query-skald-casts-spell-level
      - override: query-skald-on-spell-list
  - id: query-skald-caster-level
    name: "Skald Caster Level"
    tags: [query]
    overrides: query-caster-level
    steps:
      - add-value: [Skald Caster Level, Caster Level]
        best-of: [alchemical, competence, enhancement, inherent, insight, luck, morale, profane, sacred, trait]
        sum-of: [levels, ancestry, circumstance, untyped, penalty]
      - add-query: query-negative-level-penalty
      - at-least: 0
  - id: query-skald-caster-level-for
    name: "Skald Caster Level For"
    tags: [query]
    overrides: query-caster-level-for
    params: [casting]
    steps:
      - count-cards-by-tags: [spellcasting/skald, $casting]
      - at-most: 1
      - multiply-query: query-skald-caster-level
  - id: query-skald-casts-spell-level
    name: "Skald Casts Spell Level"
    tags: [query]
    overrides: query-casts-spell-level
    params: [casting, spell-level]
    steps:
      - count-cards-by-tags: [spellcasting/skald, $casting]
      - at-most: 1
      - multiply-query: query-spell-level-reached
        query-params:
          highest-spell-level: Skald Highest Spell Level
          lowest-spell-level: 0
          spell-level: $spell-level
      - multiply-query: query-spell-level-score-met
        query-params:
          class: spellcasting/skald
          ability-for: spellcasting-ability-for/skald
          spell-level: $spell-level
  - id: query-skald-on-spell-list
    name: "Skald On Spell List"
    tags: [query]
    overrides: query-on-spell-list
    params: [casting]
    steps:
      - count-subject-tags: spell-level/skald-0
      - count-subject-tags: spell-level/skald-1
      - count-subject-tags: spell-level/skald-2
      - count-subject-tags: spell-level/skald-3
      - count-subject-tags: spell-level/skald-4
      - count-subject-tags: spell-level/skald-5
      - count-subject-tags: spell-level/skald-6
      - at-most: 1
      - multiply-query: query-casts-as
        query-params:
          class: spellcasting/skald
          casting: $casting
  - id: skald-spellcasting-1
    base: skald-spellcasting
    name: "Skald Spellcasting 1"
    decks: [skald-spell-levels]
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/skald
        minimum: 1
    effects:
      - on: Skald Highest Spell Level
        type: base
        magnitude: 1
      - on: Skald Spells per Day (1st)
        type: base
        magnitude: 1
      - on: Skald Spells Known (0)
        type: base
        magnitude: 4
      - on: Skald Spells Known (1st)
        type: base
        magnitude: 2
  - id: skald-spellcasting-2
    base: skald-spellcasting
    name: "Skald Spellcasting 2"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/skald
        minimum: 1
    effects:
      - on: Skald Spells per Day (1st)
        type: base
        magnitude: 2
      - on: Skald Spells Known (0)
        type: base
        magnitude: 5
      - on: Skald Spells Known (1st)
        type: base
        magnitude: 3
  - id: skald-spellcasting-3
    base: skald-spellcasting
    name: "Skald Spellcasting 3"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/skald
        minimum: 2
    effects:
      - on: Skald Spells per Day (1st)
        type: base
        magnitude: 3
      - on: Skald Spells Known (0)
        type: base
        magnitude: 6
      - on: Skald Spells Known (1st)
        type: base
        magnitude: 4
  - id: skald-spellcasting-4
    base: skald-spellcasting
    name: "Skald Spellcasting 4"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/skald
        minimum: 3
    effects:
      - on: Skald Highest Spell Level
        type: base
        magnitude: 2
      - on: Skald Spells per Day (2nd)
        type: base
        magnitude: 1
      - on: Skald Spells Known (2nd)
        type: base
        magnitude: 2
  - id: skald-spellcasting-5
    base: skald-spellcasting
    name: "Skald Spellcasting 5"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/skald
        minimum: 4
    effects:
      - on: Skald Spells per Day (1st)
        type: base
        magnitude: 4
      - on: Skald Spells per Day (2nd)
        type: base
        magnitude: 2
      - on: Skald Spells Known (2nd)
        type: base
        magnitude: 3
  - id: skald-spellcasting-6
    base: skald-spellcasting
    name: "Skald Spellcasting 6"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/skald
        minimum: 5
    effects:
      - on: Skald Spells per Day (2nd)
        type: base
        magnitude: 3
      - on: Skald Spells Known (2nd)
        type: base
        magnitude: 4
  - id: skald-spellcasting-7
    base: skald-spellcasting
    name: "Skald Spellcasting 7"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/skald
        minimum: 6
    effects:
      - on: Skald Highest Spell Level
        type: base
        magnitude: 3
      - on: Skald Spells per Day (3rd)
        type: base
        magnitude: 1
      - on: Skald Spells Known (1st)
        type: base
        magnitude: 5
      - on: Skald Spells Known (3rd)
        type: base
        magnitude: 2
  - id: skald-spellcasting-8
    base: skald-spellcasting
    name: "Skald Spellcasting 8"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/skald
        minimum: 7
    effects:
      - on: Skald Spells per Day (2nd)
        type: base
        magnitude: 4
      - on: Skald Spells per Day (3rd)
        type: base
        magnitude: 2
      - on: Skald Spells Known (3rd)
        type: base
        magnitude: 3
  - id: skald-spellcasting-9
    base: skald-spellcasting
    name: "Skald Spellcasting 9"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/skald
        minimum: 8
    effects:
      - on: Skald Spells per Day (1st)
        type: base
        magnitude: 5
      - on: Skald Spells per Day (3rd)
        type: base
        magnitude: 3
      - on: Skald Spells Known (3rd)
        type: base
        magnitude: 4
  - id: skald-spellcasting-10
    base: skald-spellcasting
    name: "Skald Spellcasting 10"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/skald
        minimum: 9
    effects:
      - on: Skald Highest Spell Level
        type: base
        magnitude: 4
      - on: Skald Spells per Day (4th)
        type: base
        magnitude: 1
      - on: Skald Spells Known (2nd)
        type: base
        magnitude: 5
      - on: Skald Spells Known (4th)
        type: base
        magnitude: 2
  - id: skald-spellcasting-11
    base: skald-spellcasting
    name: "Skald Spellcasting 11"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/skald
        minimum: 10
    effects:
      - on: Skald Spells per Day (3rd)
        type: base
        magnitude: 4
      - on: Skald Spells per Day (4th)
        type: base
        magnitude: 2
      - on: Skald Spells Known (1st)
        type: base
        magnitude: 6
      - on: Skald Spells Known (4th)
        type: base
        magnitude: 3
  - id: skald-spellcasting-12
    base: skald-spellcasting
    name: "Skald Spellcasting 12"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/skald
        minimum: 11
    effects:
      - on: Skald Spells per Day (2nd)
        type: base
        magnitude: 5
      - on: Skald Spells per Day (4th)
        type: base
        magnitude: 3
      - on: Skald Spells Known (4th)
        type: base
        magnitude: 4
  - id: skald-spellcasting-13
    base: skald-spellcasting
    name: "Skald Spellcasting 13"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/skald
        minimum: 12
    effects:
      - on: Skald Highest Spell Level
        type: base
        magnitude: 5
      - on: Skald Spells per Day (5th)
        type: base
        magnitude: 1
      - on: Skald Spells Known (3rd)
        type: base
        magnitude: 5
      - on: Skald Spells Known (5th)
        type: base
        magnitude: 2
  - id: skald-spellcasting-14
    base: skald-spellcasting
    name: "Skald Spellcasting 14"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/skald
        minimum: 13
    effects:
      - on: Skald Spells per Day (4th)
        type: base
        magnitude: 4
      - on: Skald Spells per Day (5th)
        type: base
        magnitude: 2
      - on: Skald Spells Known (2nd)
        type: base
        magnitude: 6
      - on: Skald Spells Known (5th)
        type: base
        magnitude: 3
  - id: skald-spellcasting-15
    base: skald-spellcasting
    name: "Skald Spellcasting 15"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/skald
        minimum: 14
    effects:
      - on: Skald Spells per Day (3rd)
        type: base
        magnitude: 5
      - on: Skald Spells per Day (5th)
        type: base
        magnitude: 3
      - on: Skald Spells Known (5th)
        type: base
        magnitude: 4
  - id: skald-spellcasting-16
    base: skald-spellcasting
    name: "Skald Spellcasting 16"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/skald
        minimum: 15
    effects:
      - on: Skald Highest Spell Level
        type: base
        magnitude: 6
      - on: Skald Spells per Day (6th)
        type: base
        magnitude: 1
      - on: Skald Spells Known (4th)
        type: base
        magnitude: 5
      - on: Skald Spells Known (6th)
        type: base
        magnitude: 2
  - id: skald-spellcasting-17
    base: skald-spellcasting
    name: "Skald Spellcasting 17"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/skald
        minimum: 16
    effects:
      - on: Skald Spells per Day (5th)
        type: base
        magnitude: 4
      - on: Skald Spells per Day (6th)
        type: base
        magnitude: 2
      - on: Skald Spells Known (3rd)
        type: base
        magnitude: 6
      - on: Skald Spells Known (6th)
        type: base
        magnitude: 3
  - id: skald-spellcasting-18
    base: skald-spellcasting
    name: "Skald Spellcasting 18"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/skald
        minimum: 17
    effects:
      - on: Skald Spells per Day (4th)
        type: base
        magnitude: 5
      - on: Skald Spells per Day (6th)
        type: base
        magnitude: 3
      - on: Skald Spells Known (6th)
        type: base
        magnitude: 4
  - id: skald-spellcasting-19
    base: skald-spellcasting
    name: "Skald Spellcasting 19"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/skald
        minimum: 18
    effects:
      - on: Skald Spells per Day (5th)
        type: base
        magnitude: 5
      - on: Skald Spells per Day (6th)
        type: base
        magnitude: 4
      - on: Skald Spells Known (5th)
        type: base
        magnitude: 5
  - id: skald-spellcasting-20
    base: skald-spellcasting
    name: "Skald Spellcasting 20"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/skald
        minimum: 19
    effects:
      - on: Skald Spells per Day (6th)
        type: base
        magnitude: 5
      - on: Skald Spells Known (4th)
        type: base
        magnitude: 6
      - on: Skald Spells Known (6th)
        type: base
        magnitude: 5
  - id: skald-level-0
    name: "Skald"
    tags: [class-level, class-level/skald, level-slot, abstract, unique]
    decks: [skald-features, skald-spellcasting-level]
  - id: skald-level-1
    base: skald-level-0
    name: "Skald 1"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/skald
        maximum: 0
        as-of: levels
    decks:
      - id: skald-features
        cards: [fortitude-good-bonus, will-good-bonus, skald-bardic-knowledge, skald-cantrips, skald-raging-song, skald-inspired-rage]
      - id: skald-scribe-scroll-feat
        name: "Scribe Scroll"
        granted: true
        cards: [scribe-scroll]
      - id: skald-class-skills
        name: "Class Skills"
        cards: [class-skill-acrobatics, class-skill-athletics, class-skill-deception, class-skill-emulation, class-skill-escape-artist, class-skill-intimidation, class-skill-investigation, class-skill-knowledge-all, class-skill-mysticism, class-skill-perception, class-skill-persuasion, class-skill-sense-motive]
      - id: proficiencies
        name: "Proficiencies"
        cards: [simple-weapon-proficiency, martial-weapon-proficiency, armor-proficiency-light, armor-proficiency-medium, shield-proficiency]
  - id: skald-level-2
    base: skald-level-0
    name: "Skald 2"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/skald
        minimum: 1
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/skald
        maximum: 1
        as-of: levels
    decks:
      - skald-versatile-performance
      - id: skald-features
        cards: [skald-well-versed]
  - id: skald-level-3
    base: skald-level-0
    name: "Skald 3"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/skald
        minimum: 2
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/skald
        maximum: 2
        as-of: levels
    decks:
      - skald-rage-power-3
      - id: skald-features
        cards: [skald-song-of-marching]
  - id: skald-level-4
    base: skald-level-0
    name: "Skald 4"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/skald
        minimum: 3
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/skald
        maximum: 3
        as-of: levels
    decks:
      - id: skald-features
        cards: [skald-uncanny-dodge]
  - id: skald-level-5
    base: skald-level-0
    name: "Skald 5"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/skald
        minimum: 4
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/skald
        maximum: 4
        as-of: levels
    decks:
      - id: skald-features
        cards: [skald-spell-kenning]
  - id: skald-level-6
    base: skald-level-0
    name: "Skald 6"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/skald
        minimum: 5
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/skald
        maximum: 5
        as-of: levels
    decks:
      - skald-rage-power-6
      - id: skald-features
        cards: [skald-song-of-strength]
  - id: skald-level-7
    base: skald-level-0
    name: "Skald 7"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/skald
        minimum: 6
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/skald
        maximum: 6
        as-of: levels
    decks:
      - skald-versatile-performance
      - id: skald-features
        cards: [skald-lore-master]
  - id: skald-level-8
    base: skald-level-0
    name: "Skald 8"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/skald
        minimum: 7
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/skald
        maximum: 7
        as-of: levels
    decks:
      - id: skald-features
        cards: [skald-improved-uncanny-dodge]
  - id: skald-level-9
    base: skald-level-0
    name: "Skald 9"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/skald
        minimum: 8
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/skald
        maximum: 8
        as-of: levels
    decks:
      - skald-rage-power-9
      - id: skald-features
        cards: [skald-damage-reduction-1]
  - id: skald-level-10
    base: skald-level-0
    name: "Skald 10"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/skald
        minimum: 9
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/skald
        maximum: 9
        as-of: levels
    decks:
      - id: skald-features
        cards: [skald-dirge-of-doom]
  - id: skald-level-11
    base: skald-level-0
    name: "Skald 11"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/skald
        minimum: 10
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/skald
        maximum: 10
        as-of: levels
  - id: skald-level-12
    base: skald-level-0
    name: "Skald 12"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/skald
        minimum: 11
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/skald
        maximum: 11
        as-of: levels
    decks:
      - skald-versatile-performance
      - skald-rage-power-12
  - id: skald-level-13
    base: skald-level-0
    name: "Skald 13"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/skald
        minimum: 12
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/skald
        maximum: 12
        as-of: levels
  - id: skald-level-14
    base: skald-level-0
    name: "Skald 14"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/skald
        minimum: 13
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/skald
        maximum: 13
        as-of: levels
    decks:
      - id: skald-features
        cards: [skald-damage-reduction-2, skald-song-of-the-fallen]
  - id: skald-level-15
    base: skald-level-0
    name: "Skald 15"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/skald
        minimum: 14
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/skald
        maximum: 14
        as-of: levels
    decks:
      - skald-rage-power-15
  - id: skald-level-16
    base: skald-level-0
    name: "Skald 16"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/skald
        minimum: 15
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/skald
        maximum: 15
        as-of: levels
  - id: skald-level-17
    base: skald-level-0
    name: "Skald 17"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/skald
        minimum: 16
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/skald
        maximum: 16
        as-of: levels
    decks:
      - skald-versatile-performance
  - id: skald-level-18
    base: skald-level-0
    name: "Skald 18"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/skald
        minimum: 17
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/skald
        maximum: 17
        as-of: levels
    decks:
      - skald-rage-power-18
  - id: skald-level-19
    base: skald-level-0
    name: "Skald 19"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/skald
        minimum: 18
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/skald
        maximum: 18
        as-of: levels
    decks:
      - id: skald-features
        cards: [skald-damage-reduction-3]
  - id: skald-level-20
    base: skald-level-0
    name: "Skald 20"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/skald
        minimum: 19
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/skald
        maximum: 19
        as-of: levels
    decks:
      - id: skald-features
        cards: [skald-master-skald]
  - id: skald-level-point
    name: "Skald Level +1"
    on: Skald Level
    type: levels
    magnitude: 1
  - id: query-skald-level
    name: "Skald Level"
    tags: [query]
    steps:
      - add-value: Skald Level
        sum-of: [levels]
  - id: skald-bardic-knowledge
    name: "Bardic Knowledge"
    effects:
      - on: Knowledge
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 1
      - on: Knowledge
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 4
      - on: Knowledge
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 6
      - on: Knowledge
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 8
      - on: Knowledge
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 10
      - on: Knowledge
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 12
      - on: Knowledge
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 14
      - on: Knowledge
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 16
      - on: Knowledge
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 18
      - on: Knowledge
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 20
      - on: Background (astrology)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 1
      - on: Background (astrology)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 4
      - on: Background (astrology)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 6
      - on: Background (astrology)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 8
      - on: Background (astrology)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 10
      - on: Background (astrology)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 12
      - on: Background (astrology)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 14
      - on: Background (astrology)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 16
      - on: Background (astrology)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 18
      - on: Background (astrology)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 20
      - on: Background (dragons)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 1
      - on: Background (dragons)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 4
      - on: Background (dragons)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 6
      - on: Background (dragons)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 8
      - on: Background (dragons)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 10
      - on: Background (dragons)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 12
      - on: Background (dragons)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 14
      - on: Background (dragons)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 16
      - on: Background (dragons)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 18
      - on: Background (dragons)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 20
      - on: Background (fey)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 1
      - on: Background (fey)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 4
      - on: Background (fey)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 6
      - on: Background (fey)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 8
      - on: Background (fey)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 10
      - on: Background (fey)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 12
      - on: Background (fey)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 14
      - on: Background (fey)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 16
      - on: Background (fey)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 18
      - on: Background (fey)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 20
      - on: Background (folk tales)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 1
      - on: Background (folk tales)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 4
      - on: Background (folk tales)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 6
      - on: Background (folk tales)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 8
      - on: Background (folk tales)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 10
      - on: Background (folk tales)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 12
      - on: Background (folk tales)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 14
      - on: Background (folk tales)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 16
      - on: Background (folk tales)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 18
      - on: Background (folk tales)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 20
      - on: Background (heraldry)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 1
      - on: Background (heraldry)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 4
      - on: Background (heraldry)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 6
      - on: Background (heraldry)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 8
      - on: Background (heraldry)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 10
      - on: Background (heraldry)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 12
      - on: Background (heraldry)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 14
      - on: Background (heraldry)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 16
      - on: Background (heraldry)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 18
      - on: Background (heraldry)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 20
      - on: Background (poisons)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 1
      - on: Background (poisons)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 4
      - on: Background (poisons)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 6
      - on: Background (poisons)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 8
      - on: Background (poisons)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 10
      - on: Background (poisons)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 12
      - on: Background (poisons)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 14
      - on: Background (poisons)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 16
      - on: Background (poisons)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 18
      - on: Background (poisons)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 20
      - on: Background (runes)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 1
      - on: Background (runes)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 4
      - on: Background (runes)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 6
      - on: Background (runes)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 8
      - on: Background (runes)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 10
      - on: Background (runes)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 12
      - on: Background (runes)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 14
      - on: Background (runes)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 16
      - on: Background (runes)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 18
      - on: Background (runes)
        type: untyped
        magnitude: 1
        conditional-when-query: query-skald-level
        conditional-minimum: 20
      - on: Arcana Untrained Use
        type: base
        magnitude: 1
      - on: Dungeoneering Untrained Use
        type: base
        magnitude: 1
      - on: Nature Untrained Use
        type: base
        magnitude: 1
      - on: Psionics Untrained Use
        type: base
        magnitude: 1
      - on: Psychic Untrained Use
        type: base
        magnitude: 1
      - on: Society Untrained Use
        type: base
        magnitude: 1
      - on: Tactics Untrained Use
        type: base
        magnitude: 1
      - on: Theology Untrained Use
        type: base
        magnitude: 1
      - on: Background Lore Untrained Use
        type: base
        magnitude: 1
  - id: skald-raging-song
    name: "Raging Song"
    tags: [bardic-performance]
    scalars:
      - id: rounds-spent
        max: query-skald-raging-song-rounds
  - id: query-skald-raging-song-rounds
    name: "Raging Song Rounds per Day"
    tags: [query]
    steps:
      - add-query: query-skald-level
      - multiply: 2
      - add: 1
      - add-query: query-charisma-modifier
      - add-value: Bardic Performance Rounds
        sum-of: [untyped]
      - at-least: 0
  - id: skald-spell-kenning
    name: "Spell Kenning"
    scalars:
      - id: uses-spent
        max: query-skald-spell-kenning-uses
  - id: query-skald-spell-kenning-uses
    name: "Spell Kenning Uses"
    tags: [query]
    steps:
      - add-query: query-skald-level
      - add: 1
      - divide: 6
      - at-most: 3
  - id: skald-lore-master
    name: "Lore Master"
    scalars:
      - id: uses-spent
        max: query-skald-lore-master-uses
  - id: query-skald-lore-master-uses
    name: "Lore Master Uses (Skald)"
    tags: [query]
    steps:
      - add-query: query-skald-level
      - subtract: 1
      - divide: 6
      - at-most: 3
  - id: skald-inspired-rage
    name: "Inspired Rage"
    tags: [raging-song-type]
  - id: skald-song-of-marching
    name: "Song of Marching"
    tags: [raging-song-type]
  - id: skald-song-of-strength
    name: "Song of Strength"
    tags: [raging-song-type]
  - id: skald-dirge-of-doom
    name: "Dirge of Doom"
    tags: [raging-song-type]
  - id: skald-song-of-the-fallen
    name: "Song of the Fallen"
    tags: [raging-song-type]
  - id: skald-cantrips
    name: "Cantrips"
  - id: skald-well-versed
    name: "Well-Versed"
  - id: skald-uncanny-dodge
    name: "Uncanny Dodge"
    on: Uncanny Dodge
    type: base
    magnitude: 1
  - id: skald-improved-uncanny-dodge
    name: "Improved Uncanny Dodge"
    on: Cannot Be Flanked
    type: base
    magnitude: 1
  - id: skald-damage-reduction-1
    name: "Damage Reduction 1/—"
  - id: skald-damage-reduction-2
    name: "Damage Reduction 2/—"
  - id: skald-damage-reduction-3
    name: "Damage Reduction 3/—"
  - id: skald-master-skald
    name: "Master Skald"
  - id: query-rage-power-level
    name: "Barbarian Level for Rage Powers"
    tags: [query]
    steps:
      - add-query: query-barbarian-level
      - add-query: query-skald-level
  - id: query-rage-power-level-4
    name: "Rage Powers of 4th Level"
    tags: [query]
    steps:
      - add-query: query-rage-power-level
      - subtract: 3
      - at-least: 0
      - at-most: 1
  - id: query-rage-power-level-6
    name: "Rage Powers of 6th Level"
    tags: [query]
    steps:
      - add-query: query-rage-power-level
      - subtract: 5
      - at-least: 0
      - at-most: 1
  - id: query-rage-power-level-8
    name: "Rage Powers of 8th Level"
    tags: [query]
    steps:
      - add-query: query-rage-power-level
      - subtract: 7
      - at-least: 0
      - at-most: 1
  - id: query-rage-power-level-10
    name: "Rage Powers of 10th Level"
    tags: [query]
    steps:
      - add-query: query-rage-power-level
      - subtract: 9
      - at-least: 0
      - at-most: 1
  - id: query-rage-power-level-12
    name: "Rage Powers of 12th Level"
    tags: [query]
    steps:
      - add-query: query-rage-power-level
      - subtract: 11
      - at-least: 0
      - at-most: 1
  - id: query-rage-power-level-16
    name: "Rage Powers of 16th Level"
    tags: [query]
    steps:
      - add-query: query-rage-power-level
      - subtract: 15
      - at-least: 0
      - at-most: 1
  - id: skald-spells-0
    name: "Skald Spells (0)"
    tags: [action]
    decks:
      - id: skald-known-0
        name: "Known (0)"
        capacity:
          - tag: spell-level/skald-0
            value: query-spells-known
            query-params:
              spells-known: Skald Spells Known (0)
    do:
      - id: cast
        cast: skald-known-0
        spell-levels:
          - level: 0
            tag: spell-level/skald-0
        caster-level: query-skald-caster-level
        query-params:
          class: spellcasting/skald
          ability-for: spellcasting-ability-for/skald
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
  - id: skald-spells-1
    name: "Skald Spells (1st)"
    tags: [action]
    decks:
      - id: skald-known-1
        name: "Known (1st)"
        capacity:
          - tag: spell-level/skald-1
            value: query-spells-known
            query-params:
              spells-known: Skald Spells Known (1st)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/skald
          ability-for: spellcasting-ability-for/skald
          spells-per-day: Skald Spells per Day (1st)
          highest-spell-level: Skald Highest Spell Level
          spell-level: 1
    do:
      - id: cast
        cast: [skald-known-0, skald-known-1]
        spell-levels:
          - level: 0
            tag: spell-level/skald-0
          - level: 1
            tag: spell-level/skald-1
        caster-level: query-skald-caster-level
        query-params:
          class: spellcasting/skald
          ability-for: spellcasting-ability-for/skald
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: spent
  - id: skald-spells-2
    name: "Skald Spells (2nd)"
    tags: [action]
    decks:
      - id: skald-known-2
        name: "Known (2nd)"
        capacity:
          - tag: spell-level/skald-2
            value: query-spells-known
            query-params:
              spells-known: Skald Spells Known (2nd)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/skald
          ability-for: spellcasting-ability-for/skald
          spells-per-day: Skald Spells per Day (2nd)
          highest-spell-level: Skald Highest Spell Level
          spell-level: 2
    do:
      - id: cast
        cast: [skald-known-0, skald-known-1, skald-known-2]
        spell-levels:
          - level: 0
            tag: spell-level/skald-0
          - level: 1
            tag: spell-level/skald-1
          - level: 2
            tag: spell-level/skald-2
        caster-level: query-skald-caster-level
        query-params:
          class: spellcasting/skald
          ability-for: spellcasting-ability-for/skald
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: spent
  - id: skald-spells-3
    name: "Skald Spells (3rd)"
    tags: [action]
    decks:
      - id: skald-known-3
        name: "Known (3rd)"
        capacity:
          - tag: spell-level/skald-3
            value: query-spells-known
            query-params:
              spells-known: Skald Spells Known (3rd)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/skald
          ability-for: spellcasting-ability-for/skald
          spells-per-day: Skald Spells per Day (3rd)
          highest-spell-level: Skald Highest Spell Level
          spell-level: 3
    do:
      - id: cast
        cast: [skald-known-0, skald-known-1, skald-known-2, skald-known-3]
        spell-levels:
          - level: 0
            tag: spell-level/skald-0
          - level: 1
            tag: spell-level/skald-1
          - level: 2
            tag: spell-level/skald-2
          - level: 3
            tag: spell-level/skald-3
        caster-level: query-skald-caster-level
        query-params:
          class: spellcasting/skald
          ability-for: spellcasting-ability-for/skald
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: spent
  - id: skald-spells-4
    name: "Skald Spells (4th)"
    tags: [action]
    decks:
      - id: skald-known-4
        name: "Known (4th)"
        capacity:
          - tag: spell-level/skald-4
            value: query-spells-known
            query-params:
              spells-known: Skald Spells Known (4th)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/skald
          ability-for: spellcasting-ability-for/skald
          spells-per-day: Skald Spells per Day (4th)
          highest-spell-level: Skald Highest Spell Level
          spell-level: 4
    do:
      - id: cast
        cast: [skald-known-0, skald-known-1, skald-known-2, skald-known-3, skald-known-4]
        spell-levels:
          - level: 0
            tag: spell-level/skald-0
          - level: 1
            tag: spell-level/skald-1
          - level: 2
            tag: spell-level/skald-2
          - level: 3
            tag: spell-level/skald-3
          - level: 4
            tag: spell-level/skald-4
        caster-level: query-skald-caster-level
        query-params:
          class: spellcasting/skald
          ability-for: spellcasting-ability-for/skald
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: spent
  - id: skald-spells-5
    name: "Skald Spells (5th)"
    tags: [action]
    decks:
      - id: skald-known-5
        name: "Known (5th)"
        capacity:
          - tag: spell-level/skald-5
            value: query-spells-known
            query-params:
              spells-known: Skald Spells Known (5th)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/skald
          ability-for: spellcasting-ability-for/skald
          spells-per-day: Skald Spells per Day (5th)
          highest-spell-level: Skald Highest Spell Level
          spell-level: 5
    do:
      - id: cast
        cast: [skald-known-0, skald-known-1, skald-known-2, skald-known-3, skald-known-4, skald-known-5]
        spell-levels:
          - level: 0
            tag: spell-level/skald-0
          - level: 1
            tag: spell-level/skald-1
          - level: 2
            tag: spell-level/skald-2
          - level: 3
            tag: spell-level/skald-3
          - level: 4
            tag: spell-level/skald-4
          - level: 5
            tag: spell-level/skald-5
        caster-level: query-skald-caster-level
        query-params:
          class: spellcasting/skald
          ability-for: spellcasting-ability-for/skald
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: spent
  - id: skald-spells-6
    name: "Skald Spells (6th)"
    tags: [action]
    decks:
      - id: skald-known-6
        name: "Known (6th)"
        capacity:
          - tag: spell-level/skald-6
            value: query-spells-known
            query-params:
              spells-known: Skald Spells Known (6th)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/skald
          ability-for: spellcasting-ability-for/skald
          spells-per-day: Skald Spells per Day (6th)
          highest-spell-level: Skald Highest Spell Level
          spell-level: 6
    do:
      - id: cast
        cast: [skald-known-0, skald-known-1, skald-known-2, skald-known-3, skald-known-4, skald-known-5, skald-known-6]
        spell-levels:
          - level: 0
            tag: spell-level/skald-0
          - level: 1
            tag: spell-level/skald-1
          - level: 2
            tag: spell-level/skald-2
          - level: 3
            tag: spell-level/skald-3
          - level: 4
            tag: spell-level/skald-4
          - level: 5
            tag: spell-level/skald-5
          - level: 6
            tag: spell-level/skald-6
        caster-level: query-skald-caster-level
        query-params:
          class: spellcasting/skald
          ability-for: spellcasting-ability-for/skald
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: spent
---

## Character Classes

### Skald

Skalds are poets, historians, and keepers of lore who use their gifts for oration and song to inspire allies into a frenzied rage. They balance a violent spirit with the veneer of civilization, recording events such as heroic battles and the deeds of great leaders, enhancing these stories in the retelling to earn bloodier victories in combat. A skald's poetry is nuanced and often has multiple overlapping meanings, and he applies similar talents to emulate magic from other spellcasters.

**Role**: A skald inspires his allies, and often presses forward to fight enemies in melee. Outside of combat, he's useful as a healer and scholar, less versatile but more durable than a bard.

**Parent Classes**: [[rangoric-srd/classes/Barbarian|Barbarian]] and [[rangoric-srd/classes/Bard|bard]].

**Alignment**: Any.

**Hit Die**: d8.

**[[rangoric-srd/rules/Base Attack Bonus|Base Attack Bonus]]**: Medium (3/4 per level).

**[[rangoric-srd/rules/Saving Throws|Saving Throws]]**: Good Fortitude and Will, poor Reflex.

###### Class Skills

The skald’s class skills (and the key ability for each skill) are [[rangoric-srd/skills/Acrobatics|Acrobatics]] (Dex), [[rangoric-srd/skills/Athletics|Athletics]] (Str), [[rangoric-srd/skills/Deception|Deception]] (Cha), [[rangoric-srd/skills/Emulation|Emulation]] (Cha), [[rangoric-srd/skills/Escape Artist|Escape Artist]] (Dex), [[rangoric-srd/skills/Intimidation|Intimidation]] (Cha), [[rangoric-srd/skills/Investigation|Investigation]] (Int), all [[rangoric-srd/skills/Knowledge|Knowledge skills]] (Int), [[rangoric-srd/skills/Mysticism|Mysticism]] (Int), [[rangoric-srd/skills/Perception|Perception]] (Wis), [[rangoric-srd/skills/Persuasion|Persuasion]] (Cha), and [[rangoric-srd/skills/Sense Motive|Sense Motive]] (Wis).

**Skill Points at Each Level**: 4 + Int modifier.

**Table: The Skald** ^table-the-skald

| Level | Special                                                                               | Spells per Day: 1st | Spells per Day: 2nd | Spells per Day: 3rd | Spells per Day: 4th | Spells per Day: 5th | Spells per Day: 6th |
| ----- | ------------------------------------------------------------------------------------- | ------------------- | ------------------- | ------------------- | ------------------- | ------------------- | ------------------- |
| 1st   | Bardic knowledge, cantrips, inspired rage +1 (+2 Str/Con), raging song, scribe scroll | 1                   | —                   | —                   | —                   | —                   | —                   |
| 2nd   | Versatile performance, well-versed                                                    | 2                   | —                   | —                   | —                   | —                   | —                   |
| 3rd   | Rage power, song of marching                                                          | 3                   | —                   | —                   | —                   | —                   | —                   |
| 4th   | Inspired rage +2, uncanny dodge                                                       | 3                   | 1                   | —                   | —                   | —                   | —                   |
| 5th   | Spell kenning 1/day                                                                   | 4                   | 2                   | —                   | —                   | —                   | —                   |
| 6th   | Rage power, song of strength                                                          | 4                   | 3                   | —                   | —                   | —                   | —                   |
| 7th   | Lore master 1/day, versatile performance                                              | 4                   | 3                   | 1                   | —                   | —                   | —                   |
| 8th   | Improved uncanny dodge, inspired rage +3 (+4 Str/Con)                                 | 4                   | 4                   | 2                   | —                   | —                   | —                   |
| 9th   | Rage power, DR 1/—                                                                    | 5                   | 4                   | 3                   | —                   | —                   | —                   |
| 10th  | Dirge of doom                                                                         | 5                   | 4                   | 3                   | 1                   | —                   | —                   |
| 11th  | Spell kenning 2/day                                                                   | 5                   | 4                   | 4                   | 2                   | —                   | —                   |
| 12th  | Inspired rage +4, rage power, versatile performance                                   | 5                   | 5                   | 4                   | 3                   | —                   | —                   |
| 13th  | Lore master 2/day                                                                     | 5                   | 5                   | 4                   | 3                   | 1                   | —                   |
| 14th  | DR 2/—, song of the fallen                                                            | 5                   | 5                   | 4                   | 4                   | 2                   | —                   |
| 15th  | Rage power                                                                            | 5                   | 5                   | 5                   | 4                   | 3                   | —                   |
| 16th  | Inspired rage +5 (+6 Str/Con)                                                         | 5                   | 5                   | 5                   | 4                   | 3                   | 1                   |
| 17th  | Spell kenning 3/day, versatile performance                                            | 5                   | 5                   | 5                   | 4                   | 4                   | 2                   |
| 18th  | Rage power                                                                            | 5                   | 5                   | 5                   | 5                   | 4                   | 3                   |
| 19th  | DR 3/—, lore master 3/day                                                             | 5                   | 5                   | 5                   | 5                   | 5                   | 4                   |
| 20th  | Inspired rage +6, master skald                                                        | 5                   | 5                   | 5                   | 5                   | 5                   | 5                   |

**Table: Skald Spells Known** ^table-skald-spells-known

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

All of the following are class features of the skald.

**Weapon and Armor Proficiency**: A skald is proficient with all simple and martial weapons, light and medium armor, and shields (except tower shields). A skald can cast skald spells while wearing light or medium armor and even using a shield without incurring the normal arcane spell failure chance. This does not affect the arcane spell failure chance for arcane spells received from other classes. Like other arcane spellcasters, a skald wearing heavy armor incurs a chance of arcane spell failure if the spell in question has somatic components.

**Bardic Knowledge (Ex)**: A skald adds 1/2 his class level (minimum 1) on all [[rangoric-srd/skills/Knowledge|Knowledge skill]] checks, and may make all Knowledge skill checks untrained. ^skald-bardic-knowledge

**Cantrips**: Skalds learn a number of cantrips, or 0-level spells, as noted on Table: Skald Spells Known. These spells are cast like any other spell, but they do not consume any slots and may be used again. ^skald-cantrips

**Spells**: A skald casts arcane spells drawn from the [[rangoric-srd/spells/Bard Spell List|bard spell list]]; each one shows its skald level as “Skd” in its Level line. He can cast any spell he knows without preparing it ahead of time. Every skald spell has a verbal component—these verbal components can take the form of song, recitation, or even non-verbal music like percussion. To learn or cast a spell, a skald must have a Charisma score equal to at least 10 + the spell's level. The attack bonus of a skald's spell is the spell's level + the skald's Charisma modifier. ^skald-spells

Like other spellcasters, a skald can cast only a certain number of spells of each spell level per day. His base daily spell allotment is given on Table: The Skald. In addition, he receives bonus spells per day if he has a high Charisma score.

The skald's selection of spells is limited. A skald begins play knowing four 0-level spells and two 1st-level spells of the skald's choice. At each new skald level, he gains one or more new spells. Unlike spells per day, the number of spells a skald knows isn't affected by his Charisma score; the numbers on Table: Skald Spells Known are fixed.

At 5th level and every 3 levels thereafter, a skald can choose to learn a new spell in place of one he already knows. In effect, the skald loses the old spell in exchange for the new one. The new spell's level must be the same as that of the spell being exchanged, and it must be at least 1 level lower than the highest-level skald spell the skald can cast. A skald may swap only a single spell at any given level, and must choose whether or not to swap the spell at the same time that he gains new spells known for the level.

A skald need not prepare his spells in advance. He can cast any spell he knows at any time, assuming he has not yet used up his allotment of spells per day for the spell's level.

**Raging Song (Su)**: A skald is trained to use music, oration, and similar performances to inspire his allies to feats of strength and ferocity. At 1st level, a skald can use this ability for a number of rounds per day equal to 3 + his Charisma modifier. For each level thereafter, he can use raging song for 2 additional rounds per day. ^skald-raging-song

Starting a raging song is a standard action, but it can be maintained each round as a free action. A raging song cannot be disrupted, but it ends immediately if the skald is killed, [[rangoric-srd/rules/Special Abilities and Conditions#^paralyzed|paralyzed]], [[rangoric-srd/rules/Special Abilities and Conditions#^stunned|stunned]], knocked [[rangoric-srd/rules/Special Abilities and Conditions#^unconscious|unconscious]], or otherwise prevented from taking a free action each round to maintain it. A raging song counts as the [[rangoric-srd/classes/Bard#^bardic-music|bard’s bardic performance]] special ability for any effect that affects bardic performances. A skald may learn bard [[rangoric-srd/class-options/masterpieces/Masterpieces|masterpieces]], paying with a skald spell known in place of a bard spell known and spending rounds of raging song for its rounds of bardic performance; he counts his skald levels as bard levels for them.

A raging song has audible components, but not visual components. Affected allies must be able to hear the skald for the song to have any effect. A deaf skald has a 20% chance to fail when attempting to use a raging song. If he fails this check, the attempt still counts against his daily limit. Deaf creatures are immune to raging songs.

If a raging song affects allies, when the skald begins a raging song and at the start of each ally's turn in which they can hear the raging song, the skald's allies must decide whether to accept or refuse its effects. This is not an action. Unconscious allies automatically accept the song. If accepted, the raging song's effects last for that ally's turn or until the song ends, whichever comes first.

At 7th level, a skald can start a raging song as a move action instead of a standard action. At 13th level, a skald can start a raging song as a swift action instead.

**Inspired Rage (Su)**: At 1st level, affected allies gain a +2 morale bonus to Strength and Constitution and a +1 morale bonus on Will Defense, but also take a –1 penalty to AC. While under the effects of inspired rage, allies other than the skald cannot use any Charisma-, Dexterity-, or Intelligence-based skills (except [[rangoric-srd/skills/Acrobatics|Acrobatics]], [[rangoric-srd/skills/Animal Handling|Animal Handling]], and [[rangoric-srd/skills/Intimidation|Intimidation]]) or any ability that requires patience or concentration. At 4th level and every 4 levels thereafter, the song's bonuses on Will Defense increase by 1; the penalty to AC doesn't change. At 8th and 16th levels, the song's bonuses to Strength and Constitution increase by 2. (Unlike the [[rangoric-srd/classes/Barbarian#^barbarian-rage|barbarian’s rage]] ability, those affected are not [[rangoric-srd/rules/Special Abilities and Conditions#^fatigued|fatigued]] after the song ends.) ^skald-inspired-rage

If an ally has her own rage class ability (such as [[rangoric-srd/classes/Barbarian#^barbarian-rage|barbarian’s rage]], bloodrager's bloodrage, or skald's inspired rage), she may use the Strength, Constitution, and Will Defense bonuses, as well as AC penalties, based on her own ability and level instead of those from the skald (still suffering no fatigue afterward). However, inspired rage does not allow the ally to activate abilities dependent on other rage class abilities, such as [[rangoric-srd/class-options/rage-powers/Rage Powers|rage powers]], blood casting, or bloodrager bloodlines; the ally must activate her own rage class ability in order to use these features.

**Song of Marching (Su)**: At 3rd level, a skald can use raging song to inspire his allies to move faster without suffering from fatigue. By expending 1 round of raging song, the skald invigorates allies within 60 feet, who may [[rangoric-srd/rules/Carrying, Movement, and Exploration#Overland Movement|hustle]] for the next hour; this movement counts as a walk (not a hustle) for the purpose of accruing [[rangoric-srd/combat/Injury and Death#Nonlethal Damage|nonlethal damage]] and fatigue. The skald must continue to perform the song for the remainder of the hour, otherwise its effects end, but only 1 round of raging song is expended for that hour. ^skald-song-of-marching

**Song of Strength (Su)**: At 6th level, a skald can use raging song to inspire his allies to superhuman feats of strength. Once each round while the skald uses this performance, allies within 60 feet who can hear the skald may add 1/2 the skald's level to a Strength check or Strength-based skill check. ^skald-song-of-strength

**Dirge of Doom (Su)**: At 10th level, a skald can create a sense of growing dread in his enemies, causing them to become [[rangoric-srd/rules/Special Abilities and Conditions#^shaken|shaken]]. This only affects enemies that are within 30 feet and able to hear the skald's performance. The effect persists for as long as the enemy is within 30 feet and the skald continues his performance. This cannot cause a creature to become [[rangoric-srd/rules/Special Abilities and Conditions#^frightened|frightened]] or [[rangoric-srd/rules/Special Abilities and Conditions#^panicked|panicked]], even if the targets are already shaken from another effect. This is a sonic mind-affecting fear effect, and relies on audible components. ^skald-dirge-of-doom

**Song of the Fallen (Su)**: At 14th level, a skald can temporarily revive dead allies to continue fighting, with the same limitations as _[[rangoric-srd/spells/Raise Dead|raise dead]]_. The skald selects a dead ally within 60 feet and expends 1 round of raging song to bring that ally back to life. The revived ally is alive but [[rangoric-srd/rules/Special Abilities and Conditions#^staggered|staggered]]. Each round, the skald may expend another 1 round of raging song to keep that ally alive for another round. The ally automatically dies if the skald ends this performance or is interrupted. The skald may revive multiple allies with this ability (either at the same time or over successive rounds) but must expend 1 round of raging song per revived ally per round to maintain the effect. ^skald-song-of-the-fallen

**Scribe Scroll**: At 1st level, a skald gains [[rangoric-srd/feats/Scribe Scroll|Scribe Scroll]] as a bonus feat. ^skald-scribe-scroll

**Versatile Performance (Ex)**: At 2nd level, a skald can choose one type of [[rangoric-srd/skills/Performance|Performance]] skill associated with the skald class. He can use his bonus in that skill in place of his bonus in the associated skills listed below. When substituting in this way, the skald uses his total Performance skill bonus, including class skill bonus, in place of the associated skill's bonus, whether or not he has ranks in that skill or if it is a class skill. At 7th level, and every 5 levels thereafter, the skald can select an additional type of Performance to substitute. ^skald-versatile-performance

The types of Performance and their associated skills are: Oratory (Persuasion, Sense Motive), Percussion Instruments (Animal Handling, Intimidation), Sing (Deception, Sense Motive), String Instruments (Deception, Persuasion), and Wind Instruments (Animal Handling, Persuasion).

**Well-Versed (Ex)**: At 2nd level, the skald becomes resistant to sonic effects. The skald gains a +4 bonus on defenses against [[rangoric-srd/classes/Bard#^bardic-music|bardic performance]], as well as all sonic or language-dependent effects. ^skald-well-versed

**Rage Powers (Ex)**: At 3rd level and every 3 levels thereafter, a skald learns a [[rangoric-srd/class-options/rage-powers/Rage Powers|rage power]] that affects the skald and any allies under the influence of his inspired rage. This cannot be a rage power that requires the creature to spend a standard action or rounds of rage to activate it. For example, the skald cannot choose [[rangoric-srd/class-options/rage-powers/Terrifying Howl (Rage Power)|terrifying howl]] (which requires a standard action to activate), but can choose [[rangoric-srd/class-options/rage-powers/Knockback (Rage Power)|knockback]] (which is made in place of a melee attack). ^skald-rage-powers

Unless otherwise noted, a skald cannot select an individual rage power more than once.

When starting an inspired rage, the skald chooses which rage powers (if any) to add to the song, and all affected allies gain the benefit of these rage powers, using the skald's level as their effective barbarian level. The skald uses his skald level as his barbarian level for the purpose of selecting rage powers that require a minimum barbarian level. If the rage power's effects depend on the skald's ability modifier (such as [[rangoric-srd/class-options/rage-powers/Spirit Totem, Lesser (Rage Power)|lesser spirit totem]]), affected allies use the skald's ability modifier instead of their own for the purposes of this effect.

If a rage power requires another rage power (such as [[rangoric-srd/class-options/rage-powers/Disruptive (Rage Power)|disruptive]], which requires [[rangoric-srd/class-options/rage-powers/Superstition (Rage Power)|superstition]]), the skald cannot grant that rage power to allies unless he can also grant that power's prerequisite. He may add multiple rage powers to an inspired rage at the same time using this ability (such as granting superstition and disruptive simultaneously).

If a rage power can only be used a certain number of times per day or per rage (such as [[rangoric-srd/class-options/rage-powers/Strength Surge (Rage Power)|strength surge]]), each ally affected by the inspired rage song is subject to that limit (with once per rage abilities limited to once per inspired rage).

If the skald has rage powers from another source, he (but not his allies) can use those rage powers during an inspired rage. He cannot select a duplicate rage power, unless that rage power can be taken multiple times.

If the skald has the ability to rage from another source, he can use his skald rage powers during that rage as well.

**Uncanny Dodge (Ex)**: At 4th level, a skald gains the ability to react to danger before his senses would normally allow him to do so. He cannot be caught [[rangoric-srd/rules/Special Abilities and Conditions#^flat-footed|flat-footed]], nor does he lose his Dex bonus to AC if the attacker is [[rangoric-srd/rules/conditions/Invisibility (Condition)|invisible]]. He still loses his Dexterity bonus to AC if he is immobilized. A skald with this ability can still lose his Dexterity bonus to AC if an opponent successfully uses the [[rangoric-srd/combat/Combat Special Attacks#Feint|feint]] action against him. ^skald-uncanny-dodge

If a skald already has uncanny dodge from a different class, he automatically gains [[rangoric-srd/classes/Skald#^skald-improved-uncanny-dodge|improved uncanny dodge]] (see below) instead.

**Spell Kenning (Su)**: At 5th level, a skald is learned in the magic of other spellcasters, and can use his own magic to duplicate those classes' spells. Once per day, a skald can cast any spell on the [[rangoric-srd/spells/Bard Spell List|bard]], [[rangoric-srd/spells/Cleric Spell List|cleric]], or [[rangoric-srd/spells/Sorcerer and Wizards Spell List|sorcerer/wizard]] spell list as if it were one of his skald spells known, expending a skald spell slot of the same spell level to cast the desired spell. Casting a spell with spell kenning always has a minimum casting time of 1 full round, regardless of the casting time of the spell. ^skald-spell-kenning

At 11th level, a skald can use this ability twice per day. At 17th level, he can use this ability three times per day.

**Lore Master (Ex)**: At 7th level, the skald becomes a master of many different types of lore, and can choose to take 10 on any [[rangoric-srd/skills/Knowledge|Knowledge skill]] check that he has ranks in. Once per day, the skald can take 20 on any Knowledge skill check as a standard action, instead of spending the normal time taking 20 requires. He can use this ability to take 20 on a Knowledge skill check twice per day at 13th level and three times per day 19th level. ^skald-lore-master

**Improved Uncanny Dodge (Ex)**: At 8th level and higher, a skald can no longer be [[rangoric-srd/combat/Combat Modifiers#Flanking|flanked]]. This defense denies enemies the ability to [[rangoric-srd/classes/Rogue#^rogue-sneak-attack|sneak attack]] the skald by flanking him, unless the attacker has at least four more levels in a class that grants sneak attack than the target has skald levels. ^skald-improved-uncanny-dodge

If a character already has [[rangoric-srd/classes/Skald#^skald-uncanny-dodge|uncanny dodge]] (see above) from another class, the levels from the classes that grant uncanny dodge stack to determine the minimum level required to flank the character.

**Damage Reduction (Ex)**: At 9th level, a skald gains [[rangoric-srd/rules/Special Abilities and Conditions#Damage Reduction|damage reduction]]. Subtract 1 from the damage the skald takes each time he is dealt damage from a weapon or a natural attack. At 14th and 19th levels, this damage reduction increases by 1. Damage reduction can reduce damage to 0, but not below 0. Additionally, the skald grants this DR to all allies affected by his [[rangoric-srd/classes/Skald#^skald-inspired-rage|inspired rage]]. ^skald-damage-reduction

**Master Skald (Su)**: At 20th level, a skald's [[rangoric-srd/classes/Skald#^skald-inspired-rage|inspired rage]] no longer gives allies a penalty to AC, nor limits what skills or abilities they can use. Allies with rage class abilities may use features dependent on those abilities without restriction, such as a [[rangoric-srd/classes/Barbarian#^barbarian-rage-powers|barbarian’s rage powers]] and a bloodrager's blood casting and bloodline abilities. Finally, when making a full attack, affected allies may make an additional attack each round (as if using a _[[rangoric-srd/spells/Haste|haste]]_ effect). ^skald-master-skald

**Archetypes**: A skald can take one or more [[rangoric-srd/class-options/archetypes/Archetypes|archetypes]], which replace some of the class features above with others. The skald’s archetypes, with what each replaces: ^skald-archetypes

![[rangoric-srd/class-options/archetypes/Archetypes Index.base#Skald]]

**Class Bonuses**: Members of some ancestries gain a [[rangoric-srd/ancestries/PC Ancestries#^class-bonuses|class bonus]] for each level they have in this class. The skald’s class bonuses, by ancestry: ^skald-class-bonuses

![[rangoric-srd/ancestries/class-bonuses/Class Bonuses.base#Skald]]
