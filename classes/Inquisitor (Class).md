---
srd-type: "class"
section: "Classes"
alignment: "Within one step of her deity’s"
hit-die: "d8"
bab: medium
fort: good
ref: poor
will: good
skill-points: "6 + Int modifier"
status: draft
pi-review: 2026-11-10
kind: "Class"
image: "[[rangoric-art/pictures/class-inquisitor.png]]"
cssclasses: [srd-card, srd-class]
decks:
  - id: inquisitor-spellcasting-level
    name: "Spellcasting"
    capacity:
      - tag: spellcasting/inquisitor
        value: 1
  - id: inquisitor-features
    name: "Class Features"
    cards: [hit-die-d8, bab-medium, fortitude-good, reflex-poor, will-good, skill-points-6, inquisitor-level-point]
  - id: inquisitor-domain
    name: "Domain"
    capacity:
      - tag: cleric-domain
        value: 1
  - id: inquisitor-teamwork-feat
    name: "Teamwork Feat"
    capacity:
      - tag: teamwork
        value: 1
  - id: inquisitor-spell-levels
    name: "Spell Levels"
    cards: [inquisitor-spells-0, inquisitor-spells-1, inquisitor-spells-2, inquisitor-spells-3, inquisitor-spells-4, inquisitor-spells-5, inquisitor-spells-6]
cards:
  - id: inquisitor-spellcasting
    name: "Inquisitor Spellcasting"
    tags: [spellcasting, spellcasting/inquisitor, spellcasting-ability/wisdom, spell-type/divine, unique, abstract]
    effects:
      - on: Inquisitor Caster Level
        type: levels
        magnitude: 1
      - override: query-inquisitor-caster-level
      - override: query-inquisitor-caster-level-for
      - override: query-inquisitor-casts-spell-level
      - override: query-inquisitor-on-spell-list
  - id: query-inquisitor-caster-level
    name: "Inquisitor Caster Level"
    tags: [query]
    overrides: query-caster-level
    steps:
      - add-value: [Inquisitor Caster Level, Caster Level]
        best-of: [alchemical, competence, enhancement, inherent, insight, luck, morale, profane, sacred, trait]
        sum-of: [levels, ancestry, circumstance, untyped, penalty]
      - add-query: query-negative-level-penalty
      - at-least: 0
  - id: query-inquisitor-caster-level-for
    name: "Inquisitor Caster Level For"
    tags: [query]
    overrides: query-caster-level-for
    params: [casting]
    steps:
      - count-cards-by-tags: [spellcasting/inquisitor, $casting]
      - at-most: 1
      - multiply-query: query-inquisitor-caster-level
  - id: query-inquisitor-casts-spell-level
    name: "Inquisitor Casts Spell Level"
    tags: [query]
    overrides: query-casts-spell-level
    params: [casting, spell-level]
    steps:
      - count-cards-by-tags: [spellcasting/inquisitor, $casting]
      - at-most: 1
      - multiply-query: query-spell-level-reached
        query-params:
          highest-spell-level: Inquisitor Highest Spell Level
          lowest-spell-level: 0
          spell-level: $spell-level
      - multiply-query: query-spell-level-score-met
        query-params:
          class: spellcasting/inquisitor
          ability-for: spellcasting-ability-for/inquisitor
          spell-level: $spell-level
  - id: query-inquisitor-on-spell-list
    name: "Inquisitor On Spell List"
    tags: [query]
    overrides: query-on-spell-list
    params: [casting]
    steps:
      - count-subject-tags: spell-level/inquisitor-0
      - count-subject-tags: spell-level/inquisitor-1
      - count-subject-tags: spell-level/inquisitor-2
      - count-subject-tags: spell-level/inquisitor-3
      - count-subject-tags: spell-level/inquisitor-4
      - count-subject-tags: spell-level/inquisitor-5
      - count-subject-tags: spell-level/inquisitor-6
      - at-most: 1
      - multiply-query: query-casts-as
        query-params:
          class: spellcasting/inquisitor
          casting: $casting
  - id: inquisitor-spellcasting-1
    base: inquisitor-spellcasting
    name: "Inquisitor Spellcasting 1"
    decks: [inquisitor-spell-levels]
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/inquisitor
        minimum: 1
    effects:
      - on: Inquisitor Highest Spell Level
        type: base
        magnitude: 1
      - on: Inquisitor Spells per Day (1st)
        type: base
        magnitude: 1
      - on: Inquisitor Spells Known (0)
        type: base
        magnitude: 4
      - on: Inquisitor Spells Known (1st)
        type: base
        magnitude: 2
  - id: inquisitor-spellcasting-2
    base: inquisitor-spellcasting
    name: "Inquisitor Spellcasting 2"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/inquisitor
        minimum: 1
    effects:
      - on: Inquisitor Spells per Day (1st)
        type: base
        magnitude: 2
      - on: Inquisitor Spells Known (0)
        type: base
        magnitude: 5
      - on: Inquisitor Spells Known (1st)
        type: base
        magnitude: 3
  - id: inquisitor-spellcasting-3
    base: inquisitor-spellcasting
    name: "Inquisitor Spellcasting 3"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/inquisitor
        minimum: 2
    effects:
      - on: Inquisitor Spells per Day (1st)
        type: base
        magnitude: 3
      - on: Inquisitor Spells Known (0)
        type: base
        magnitude: 6
      - on: Inquisitor Spells Known (1st)
        type: base
        magnitude: 4
  - id: inquisitor-spellcasting-4
    base: inquisitor-spellcasting
    name: "Inquisitor Spellcasting 4"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/inquisitor
        minimum: 3
    effects:
      - on: Inquisitor Highest Spell Level
        type: base
        magnitude: 2
      - on: Inquisitor Spells per Day (2nd)
        type: base
        magnitude: 1
      - on: Inquisitor Spells Known (2nd)
        type: base
        magnitude: 2
  - id: inquisitor-spellcasting-5
    base: inquisitor-spellcasting
    name: "Inquisitor Spellcasting 5"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/inquisitor
        minimum: 4
    effects:
      - on: Inquisitor Spells per Day (1st)
        type: base
        magnitude: 4
      - on: Inquisitor Spells per Day (2nd)
        type: base
        magnitude: 2
      - on: Inquisitor Spells Known (2nd)
        type: base
        magnitude: 3
  - id: inquisitor-spellcasting-6
    base: inquisitor-spellcasting
    name: "Inquisitor Spellcasting 6"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/inquisitor
        minimum: 5
    effects:
      - on: Inquisitor Spells per Day (2nd)
        type: base
        magnitude: 3
      - on: Inquisitor Spells Known (2nd)
        type: base
        magnitude: 4
  - id: inquisitor-spellcasting-7
    base: inquisitor-spellcasting
    name: "Inquisitor Spellcasting 7"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/inquisitor
        minimum: 6
    effects:
      - on: Inquisitor Highest Spell Level
        type: base
        magnitude: 3
      - on: Inquisitor Spells per Day (3rd)
        type: base
        magnitude: 1
      - on: Inquisitor Spells Known (1st)
        type: base
        magnitude: 5
      - on: Inquisitor Spells Known (3rd)
        type: base
        magnitude: 2
  - id: inquisitor-spellcasting-8
    base: inquisitor-spellcasting
    name: "Inquisitor Spellcasting 8"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/inquisitor
        minimum: 7
    effects:
      - on: Inquisitor Spells per Day (2nd)
        type: base
        magnitude: 4
      - on: Inquisitor Spells per Day (3rd)
        type: base
        magnitude: 2
      - on: Inquisitor Spells Known (3rd)
        type: base
        magnitude: 3
  - id: inquisitor-spellcasting-9
    base: inquisitor-spellcasting
    name: "Inquisitor Spellcasting 9"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/inquisitor
        minimum: 8
    effects:
      - on: Inquisitor Spells per Day (1st)
        type: base
        magnitude: 5
      - on: Inquisitor Spells per Day (3rd)
        type: base
        magnitude: 3
      - on: Inquisitor Spells Known (3rd)
        type: base
        magnitude: 4
  - id: inquisitor-spellcasting-10
    base: inquisitor-spellcasting
    name: "Inquisitor Spellcasting 10"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/inquisitor
        minimum: 9
    effects:
      - on: Inquisitor Highest Spell Level
        type: base
        magnitude: 4
      - on: Inquisitor Spells per Day (4th)
        type: base
        magnitude: 1
      - on: Inquisitor Spells Known (2nd)
        type: base
        magnitude: 5
      - on: Inquisitor Spells Known (4th)
        type: base
        magnitude: 2
  - id: inquisitor-spellcasting-11
    base: inquisitor-spellcasting
    name: "Inquisitor Spellcasting 11"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/inquisitor
        minimum: 10
    effects:
      - on: Inquisitor Spells per Day (3rd)
        type: base
        magnitude: 4
      - on: Inquisitor Spells per Day (4th)
        type: base
        magnitude: 2
      - on: Inquisitor Spells Known (1st)
        type: base
        magnitude: 6
      - on: Inquisitor Spells Known (4th)
        type: base
        magnitude: 3
  - id: inquisitor-spellcasting-12
    base: inquisitor-spellcasting
    name: "Inquisitor Spellcasting 12"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/inquisitor
        minimum: 11
    effects:
      - on: Inquisitor Spells per Day (2nd)
        type: base
        magnitude: 5
      - on: Inquisitor Spells per Day (4th)
        type: base
        magnitude: 3
      - on: Inquisitor Spells Known (4th)
        type: base
        magnitude: 4
  - id: inquisitor-spellcasting-13
    base: inquisitor-spellcasting
    name: "Inquisitor Spellcasting 13"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/inquisitor
        minimum: 12
    effects:
      - on: Inquisitor Highest Spell Level
        type: base
        magnitude: 5
      - on: Inquisitor Spells per Day (5th)
        type: base
        magnitude: 1
      - on: Inquisitor Spells Known (3rd)
        type: base
        magnitude: 5
      - on: Inquisitor Spells Known (5th)
        type: base
        magnitude: 2
  - id: inquisitor-spellcasting-14
    base: inquisitor-spellcasting
    name: "Inquisitor Spellcasting 14"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/inquisitor
        minimum: 13
    effects:
      - on: Inquisitor Spells per Day (4th)
        type: base
        magnitude: 4
      - on: Inquisitor Spells per Day (5th)
        type: base
        magnitude: 2
      - on: Inquisitor Spells Known (2nd)
        type: base
        magnitude: 6
      - on: Inquisitor Spells Known (5th)
        type: base
        magnitude: 3
  - id: inquisitor-spellcasting-15
    base: inquisitor-spellcasting
    name: "Inquisitor Spellcasting 15"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/inquisitor
        minimum: 14
    effects:
      - on: Inquisitor Spells per Day (3rd)
        type: base
        magnitude: 5
      - on: Inquisitor Spells per Day (5th)
        type: base
        magnitude: 3
      - on: Inquisitor Spells Known (5th)
        type: base
        magnitude: 4
  - id: inquisitor-spellcasting-16
    base: inquisitor-spellcasting
    name: "Inquisitor Spellcasting 16"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/inquisitor
        minimum: 15
    effects:
      - on: Inquisitor Highest Spell Level
        type: base
        magnitude: 6
      - on: Inquisitor Spells per Day (6th)
        type: base
        magnitude: 1
      - on: Inquisitor Spells Known (4th)
        type: base
        magnitude: 5
      - on: Inquisitor Spells Known (6th)
        type: base
        magnitude: 2
  - id: inquisitor-spellcasting-17
    base: inquisitor-spellcasting
    name: "Inquisitor Spellcasting 17"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/inquisitor
        minimum: 16
    effects:
      - on: Inquisitor Spells per Day (5th)
        type: base
        magnitude: 4
      - on: Inquisitor Spells per Day (6th)
        type: base
        magnitude: 2
      - on: Inquisitor Spells Known (3rd)
        type: base
        magnitude: 6
      - on: Inquisitor Spells Known (6th)
        type: base
        magnitude: 3
  - id: inquisitor-spellcasting-18
    base: inquisitor-spellcasting
    name: "Inquisitor Spellcasting 18"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/inquisitor
        minimum: 17
    effects:
      - on: Inquisitor Spells per Day (4th)
        type: base
        magnitude: 5
      - on: Inquisitor Spells per Day (6th)
        type: base
        magnitude: 3
      - on: Inquisitor Spells Known (6th)
        type: base
        magnitude: 4
  - id: inquisitor-spellcasting-19
    base: inquisitor-spellcasting
    name: "Inquisitor Spellcasting 19"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/inquisitor
        minimum: 18
    effects:
      - on: Inquisitor Spells per Day (5th)
        type: base
        magnitude: 5
      - on: Inquisitor Spells per Day (6th)
        type: base
        magnitude: 4
      - on: Inquisitor Spells Known (5th)
        type: base
        magnitude: 5
  - id: inquisitor-spellcasting-20
    base: inquisitor-spellcasting
    name: "Inquisitor Spellcasting 20"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/inquisitor
        minimum: 19
    effects:
      - on: Inquisitor Spells per Day (6th)
        type: base
        magnitude: 5
      - on: Inquisitor Spells Known (4th)
        type: base
        magnitude: 6
      - on: Inquisitor Spells Known (6th)
        type: base
        magnitude: 5
  - id: inquisitor-level-0
    name: "Inquisitor"
    tags: [class-level, class-level/inquisitor, level-slot, abstract, unique]
    decks: [inquisitor-features, inquisitor-spellcasting-level]
  - id: inquisitor-level-1
    base: inquisitor-level-0
    name: "Inquisitor 1"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/inquisitor
        maximum: 0
        as-of: levels
    decks:
      - id: inquisitor-features
        cards: [fortitude-good-bonus, will-good-bonus, inquisitor-judgment, inquisitor-monster-lore, inquisitor-orisons, inquisitor-stern-gaze]
      - id: inquisitor-class-skills
        name: "Class Skills"
        cards: [class-skill-arcana, class-skill-athletics, class-skill-deception, class-skill-dungeoneering, class-skill-fieldcraft, class-skill-imitation, class-skill-intimidation, class-skill-investigation, class-skill-medicine, class-skill-mysticism, class-skill-nature, class-skill-perception, class-skill-persuasion, class-skill-sense-motive, class-skill-stealth, class-skill-theology]
      - id: proficiencies
        name: "Proficiencies"
        cards: [simple-weapon-proficiency, weapon-proficiency-hand-crossbow, weapon-proficiency-longbow, weapon-proficiency-light-repeating-crossbow, weapon-proficiency-heavy-repeating-crossbow, weapon-proficiency-shortbow, armor-proficiency-light, armor-proficiency-medium, shield-proficiency]
      - inquisitor-domain
  - id: inquisitor-level-2
    base: inquisitor-level-0
    name: "Inquisitor 2"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/inquisitor
        minimum: 1
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/inquisitor
        maximum: 1
        as-of: levels
    decks:
      - id: inquisitor-features
        cards: [inquisitor-cunning-initiative, inquisitor-detect-alignment, inquisitor-track]
      - id: inquisitor-track-feat
        name: "Track"
        granted: true
        cards: [track]
  - id: inquisitor-level-3
    base: inquisitor-level-0
    name: "Inquisitor 3"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/inquisitor
        minimum: 2
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/inquisitor
        maximum: 2
        as-of: levels
    decks:
      - inquisitor-teamwork-feat
      - id: inquisitor-features
        cards: [inquisitor-solo-tactics]
  - id: inquisitor-level-4
    base: inquisitor-level-0
    name: "Inquisitor 4"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/inquisitor
        minimum: 3
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/inquisitor
        maximum: 3
        as-of: levels
  - id: inquisitor-level-5
    base: inquisitor-level-0
    name: "Inquisitor 5"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/inquisitor
        minimum: 4
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/inquisitor
        maximum: 4
        as-of: levels
    decks:
      - id: inquisitor-features
        cards: [inquisitor-bane, inquisitor-discern-lies]
  - id: inquisitor-level-6
    base: inquisitor-level-0
    name: "Inquisitor 6"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/inquisitor
        minimum: 5
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/inquisitor
        maximum: 5
        as-of: levels
    decks:
      - inquisitor-teamwork-feat
  - id: inquisitor-level-7
    base: inquisitor-level-0
    name: "Inquisitor 7"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/inquisitor
        minimum: 6
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/inquisitor
        maximum: 6
        as-of: levels
  - id: inquisitor-level-8
    base: inquisitor-level-0
    name: "Inquisitor 8"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/inquisitor
        minimum: 7
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/inquisitor
        maximum: 7
        as-of: levels
    decks:
      - id: inquisitor-features
        cards: [inquisitor-second-judgment]
  - id: inquisitor-level-9
    base: inquisitor-level-0
    name: "Inquisitor 9"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/inquisitor
        minimum: 8
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/inquisitor
        maximum: 8
        as-of: levels
    decks:
      - inquisitor-teamwork-feat
  - id: inquisitor-level-10
    base: inquisitor-level-0
    name: "Inquisitor 10"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/inquisitor
        minimum: 9
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/inquisitor
        maximum: 9
        as-of: levels
  - id: inquisitor-level-11
    base: inquisitor-level-0
    name: "Inquisitor 11"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/inquisitor
        minimum: 10
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/inquisitor
        maximum: 10
        as-of: levels
    decks:
      - id: inquisitor-features
        cards: [inquisitor-stalwart]
  - id: inquisitor-level-12
    base: inquisitor-level-0
    name: "Inquisitor 12"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/inquisitor
        minimum: 11
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/inquisitor
        maximum: 11
        as-of: levels
    decks:
      - inquisitor-teamwork-feat
      - id: inquisitor-features
        cards: [inquisitor-greater-bane]
  - id: inquisitor-level-13
    base: inquisitor-level-0
    name: "Inquisitor 13"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/inquisitor
        minimum: 12
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/inquisitor
        maximum: 12
        as-of: levels
  - id: inquisitor-level-14
    base: inquisitor-level-0
    name: "Inquisitor 14"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/inquisitor
        minimum: 13
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/inquisitor
        maximum: 13
        as-of: levels
    decks:
      - id: inquisitor-features
        cards: [inquisitor-exploit-weakness]
  - id: inquisitor-level-15
    base: inquisitor-level-0
    name: "Inquisitor 15"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/inquisitor
        minimum: 14
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/inquisitor
        maximum: 14
        as-of: levels
    decks:
      - inquisitor-teamwork-feat
  - id: inquisitor-level-16
    base: inquisitor-level-0
    name: "Inquisitor 16"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/inquisitor
        minimum: 15
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/inquisitor
        maximum: 15
        as-of: levels
    decks:
      - id: inquisitor-features
        cards: [inquisitor-third-judgment]
  - id: inquisitor-level-17
    base: inquisitor-level-0
    name: "Inquisitor 17"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/inquisitor
        minimum: 16
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/inquisitor
        maximum: 16
        as-of: levels
    decks:
      - id: inquisitor-features
        cards: [inquisitor-slayer]
  - id: inquisitor-level-18
    base: inquisitor-level-0
    name: "Inquisitor 18"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/inquisitor
        minimum: 17
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/inquisitor
        maximum: 17
        as-of: levels
    decks:
      - inquisitor-teamwork-feat
  - id: inquisitor-level-19
    base: inquisitor-level-0
    name: "Inquisitor 19"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/inquisitor
        minimum: 18
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/inquisitor
        maximum: 18
        as-of: levels
  - id: inquisitor-level-20
    base: inquisitor-level-0
    name: "Inquisitor 20"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/inquisitor
        minimum: 19
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/inquisitor
        maximum: 19
        as-of: levels
    decks:
      - id: inquisitor-features
        cards: [inquisitor-true-judgment]
  - id: inquisitor-level-point
    name: "Inquisitor Level +1"
    on: Inquisitor Level
    type: levels
    magnitude: 1
  - id: query-inquisitor-level
    name: "Inquisitor Level"
    tags: [query]
    steps:
      - add-value: Inquisitor Level
        sum-of: [levels]
  - id: inquisitor-judgment
    name: "Judgment"
    scalars:
      - id: uses-spent
        max: query-inquisitor-judgment-uses
    decks:
      - id: inquisitor-judgment-bonus
        name: "Bonus Type"
        capacity:
          - tag: inquisitor-choice/judgment-bonus
            value: 1
  - id: inquisitor-judgment-sacred
    name: "Sacred Bonuses"
    tags: [inquisitor-choice/judgment-bonus]
  - id: inquisitor-judgment-profane
    name: "Profane Bonuses"
    tags: [inquisitor-choice/judgment-bonus]
  - id: query-inquisitor-judgment-uses
    name: "Judgment Uses"
    tags: [query]
    steps:
      - add-query: query-inquisitor-level
      - add: 2
      - divide: 3
  - id: inquisitor-monster-lore
    name: "Monster Lore"
    on: Wisdom To Identify Creatures
    type: base
    magnitude: 1
  - id: query-wisdom-to-identify-creatures
    name: "Wisdom to Identify Creatures"
    tags: [query]
    steps:
      - add-query: query-wisdom-modifier
      - multiply-value: Wisdom To Identify Creatures
        best-of: [base]
  - id: inquisitor-orisons
    name: "Orisons"
  - id: inquisitor-stern-gaze
    name: "Stern Gaze"
    effects:
      - on: Intimidation
        type: morale
        magnitude: 1
        conditional-when-query: query-inquisitor-level
        conditional-minimum: 1
      - on: Intimidation
        type: morale
        magnitude: 2
        conditional-when-query: query-inquisitor-level
        conditional-minimum: 4
      - on: Intimidation
        type: morale
        magnitude: 3
        conditional-when-query: query-inquisitor-level
        conditional-minimum: 6
      - on: Intimidation
        type: morale
        magnitude: 4
        conditional-when-query: query-inquisitor-level
        conditional-minimum: 8
      - on: Intimidation
        type: morale
        magnitude: 5
        conditional-when-query: query-inquisitor-level
        conditional-minimum: 10
      - on: Intimidation
        type: morale
        magnitude: 6
        conditional-when-query: query-inquisitor-level
        conditional-minimum: 12
      - on: Intimidation
        type: morale
        magnitude: 7
        conditional-when-query: query-inquisitor-level
        conditional-minimum: 14
      - on: Intimidation
        type: morale
        magnitude: 8
        conditional-when-query: query-inquisitor-level
        conditional-minimum: 16
      - on: Intimidation
        type: morale
        magnitude: 9
        conditional-when-query: query-inquisitor-level
        conditional-minimum: 18
      - on: Intimidation
        type: morale
        magnitude: 10
        conditional-when-query: query-inquisitor-level
        conditional-minimum: 20
      - on: Sense Motive
        type: morale
        magnitude: 1
        conditional-when-query: query-inquisitor-level
        conditional-minimum: 1
      - on: Sense Motive
        type: morale
        magnitude: 2
        conditional-when-query: query-inquisitor-level
        conditional-minimum: 4
      - on: Sense Motive
        type: morale
        magnitude: 3
        conditional-when-query: query-inquisitor-level
        conditional-minimum: 6
      - on: Sense Motive
        type: morale
        magnitude: 4
        conditional-when-query: query-inquisitor-level
        conditional-minimum: 8
      - on: Sense Motive
        type: morale
        magnitude: 5
        conditional-when-query: query-inquisitor-level
        conditional-minimum: 10
      - on: Sense Motive
        type: morale
        magnitude: 6
        conditional-when-query: query-inquisitor-level
        conditional-minimum: 12
      - on: Sense Motive
        type: morale
        magnitude: 7
        conditional-when-query: query-inquisitor-level
        conditional-minimum: 14
      - on: Sense Motive
        type: morale
        magnitude: 8
        conditional-when-query: query-inquisitor-level
        conditional-minimum: 16
      - on: Sense Motive
        type: morale
        magnitude: 9
        conditional-when-query: query-inquisitor-level
        conditional-minimum: 18
      - on: Sense Motive
        type: morale
        magnitude: 10
        conditional-when-query: query-inquisitor-level
        conditional-minimum: 20
  - id: inquisitor-cunning-initiative
    name: "Cunning Initiative"
    on: Wisdom To Initiative
    type: base
    magnitude: 1
  - id: query-wisdom-to-initiative
    name: "Wisdom on Initiative"
    tags: [query]
    steps:
      - add-query: query-wisdom-modifier
      - multiply-value: Wisdom To Initiative
        best-of: [base]
  - id: inquisitor-detect-alignment
    name: "Detect Alignment"
  - id: inquisitor-track
    name: "Track (Inquisitor)"
    effects:
      - on: Fieldcraft to follow tracks
        type: untyped
        magnitude: 1
        conditional-when-query: query-inquisitor-level
        conditional-minimum: 2
      - on: Fieldcraft to follow tracks
        type: untyped
        magnitude: 1
        conditional-when-query: query-inquisitor-level
        conditional-minimum: 4
      - on: Fieldcraft to follow tracks
        type: untyped
        magnitude: 1
        conditional-when-query: query-inquisitor-level
        conditional-minimum: 6
      - on: Fieldcraft to follow tracks
        type: untyped
        magnitude: 1
        conditional-when-query: query-inquisitor-level
        conditional-minimum: 8
      - on: Fieldcraft to follow tracks
        type: untyped
        magnitude: 1
        conditional-when-query: query-inquisitor-level
        conditional-minimum: 10
      - on: Fieldcraft to follow tracks
        type: untyped
        magnitude: 1
        conditional-when-query: query-inquisitor-level
        conditional-minimum: 12
      - on: Fieldcraft to follow tracks
        type: untyped
        magnitude: 1
        conditional-when-query: query-inquisitor-level
        conditional-minimum: 14
      - on: Fieldcraft to follow tracks
        type: untyped
        magnitude: 1
        conditional-when-query: query-inquisitor-level
        conditional-minimum: 16
      - on: Fieldcraft to follow tracks
        type: untyped
        magnitude: 1
        conditional-when-query: query-inquisitor-level
        conditional-minimum: 18
      - on: Fieldcraft to follow tracks
        type: untyped
        magnitude: 1
        conditional-when-query: query-inquisitor-level
        conditional-minimum: 20
  - id: inquisitor-solo-tactics
    name: "Solo Tactics"
  - id: inquisitor-bane
    name: "Bane"
    scalars:
      - id: rounds-spent
        max: query-inquisitor-level
  - id: inquisitor-discern-lies
    name: "Discern Lies"
    scalars:
      - id: rounds-spent
        max: query-inquisitor-level
  - id: inquisitor-second-judgment
    name: "Second Judgment"
  - id: inquisitor-stalwart
    name: "Stalwart"
    effects:
      - on: Fortitude Evasion
        type: base
        magnitude: 1
        conditional-when-query: query-no-heavy-armor
      - on: Will Evasion
        type: base
        magnitude: 1
        conditional-when-query: query-no-heavy-armor
  - id: inquisitor-greater-bane
    name: "Greater Bane"
  - id: inquisitor-exploit-weakness
    name: "Exploit Weakness"
  - id: inquisitor-third-judgment
    name: "Third Judgment"
  - id: inquisitor-slayer
    name: "Slayer"
  - id: inquisitor-true-judgment
    name: "True Judgment"
  - id: inquisitor-spells-0
    name: "Inquisitor Spells (0)"
    tags: [action]
    decks:
      - id: inquisitor-known-0
        name: "Known (0)"
        capacity:
          - tag: spell-level/inquisitor-0
            value: query-spells-known
            query-params:
              spells-known: Inquisitor Spells Known (0)
    do:
      - id: cast
        cast: inquisitor-known-0
        spell-levels:
          - level: 0
            tag: spell-level/inquisitor-0
        caster-level: query-inquisitor-caster-level
        query-params:
          class: spellcasting/inquisitor
          ability-for: spellcasting-ability-for/inquisitor
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
  - id: inquisitor-spells-1
    name: "Inquisitor Spells (1st)"
    tags: [action]
    decks:
      - id: inquisitor-known-1
        name: "Known (1st)"
        capacity:
          - tag: spell-level/inquisitor-1
            value: query-spells-known
            query-params:
              spells-known: Inquisitor Spells Known (1st)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/inquisitor
          ability-for: spellcasting-ability-for/inquisitor
          spells-per-day: Inquisitor Spells per Day (1st)
          highest-spell-level: Inquisitor Highest Spell Level
          spell-level: 1
    do:
      - id: cast
        cast: [inquisitor-known-0, inquisitor-known-1]
        spell-levels:
          - level: 0
            tag: spell-level/inquisitor-0
          - level: 1
            tag: spell-level/inquisitor-1
        caster-level: query-inquisitor-caster-level
        query-params:
          class: spellcasting/inquisitor
          ability-for: spellcasting-ability-for/inquisitor
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: spent
  - id: inquisitor-spells-2
    name: "Inquisitor Spells (2nd)"
    tags: [action]
    decks:
      - id: inquisitor-known-2
        name: "Known (2nd)"
        capacity:
          - tag: spell-level/inquisitor-2
            value: query-spells-known
            query-params:
              spells-known: Inquisitor Spells Known (2nd)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/inquisitor
          ability-for: spellcasting-ability-for/inquisitor
          spells-per-day: Inquisitor Spells per Day (2nd)
          highest-spell-level: Inquisitor Highest Spell Level
          spell-level: 2
    do:
      - id: cast
        cast: [inquisitor-known-0, inquisitor-known-1, inquisitor-known-2]
        spell-levels:
          - level: 0
            tag: spell-level/inquisitor-0
          - level: 1
            tag: spell-level/inquisitor-1
          - level: 2
            tag: spell-level/inquisitor-2
        caster-level: query-inquisitor-caster-level
        query-params:
          class: spellcasting/inquisitor
          ability-for: spellcasting-ability-for/inquisitor
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: spent
  - id: inquisitor-spells-3
    name: "Inquisitor Spells (3rd)"
    tags: [action]
    decks:
      - id: inquisitor-known-3
        name: "Known (3rd)"
        capacity:
          - tag: spell-level/inquisitor-3
            value: query-spells-known
            query-params:
              spells-known: Inquisitor Spells Known (3rd)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/inquisitor
          ability-for: spellcasting-ability-for/inquisitor
          spells-per-day: Inquisitor Spells per Day (3rd)
          highest-spell-level: Inquisitor Highest Spell Level
          spell-level: 3
    do:
      - id: cast
        cast: [inquisitor-known-0, inquisitor-known-1, inquisitor-known-2, inquisitor-known-3]
        spell-levels:
          - level: 0
            tag: spell-level/inquisitor-0
          - level: 1
            tag: spell-level/inquisitor-1
          - level: 2
            tag: spell-level/inquisitor-2
          - level: 3
            tag: spell-level/inquisitor-3
        caster-level: query-inquisitor-caster-level
        query-params:
          class: spellcasting/inquisitor
          ability-for: spellcasting-ability-for/inquisitor
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: spent
  - id: inquisitor-spells-4
    name: "Inquisitor Spells (4th)"
    tags: [action]
    decks:
      - id: inquisitor-known-4
        name: "Known (4th)"
        capacity:
          - tag: spell-level/inquisitor-4
            value: query-spells-known
            query-params:
              spells-known: Inquisitor Spells Known (4th)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/inquisitor
          ability-for: spellcasting-ability-for/inquisitor
          spells-per-day: Inquisitor Spells per Day (4th)
          highest-spell-level: Inquisitor Highest Spell Level
          spell-level: 4
    do:
      - id: cast
        cast: [inquisitor-known-0, inquisitor-known-1, inquisitor-known-2, inquisitor-known-3, inquisitor-known-4]
        spell-levels:
          - level: 0
            tag: spell-level/inquisitor-0
          - level: 1
            tag: spell-level/inquisitor-1
          - level: 2
            tag: spell-level/inquisitor-2
          - level: 3
            tag: spell-level/inquisitor-3
          - level: 4
            tag: spell-level/inquisitor-4
        caster-level: query-inquisitor-caster-level
        query-params:
          class: spellcasting/inquisitor
          ability-for: spellcasting-ability-for/inquisitor
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: spent
  - id: inquisitor-spells-5
    name: "Inquisitor Spells (5th)"
    tags: [action]
    decks:
      - id: inquisitor-known-5
        name: "Known (5th)"
        capacity:
          - tag: spell-level/inquisitor-5
            value: query-spells-known
            query-params:
              spells-known: Inquisitor Spells Known (5th)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/inquisitor
          ability-for: spellcasting-ability-for/inquisitor
          spells-per-day: Inquisitor Spells per Day (5th)
          highest-spell-level: Inquisitor Highest Spell Level
          spell-level: 5
    do:
      - id: cast
        cast: [inquisitor-known-0, inquisitor-known-1, inquisitor-known-2, inquisitor-known-3, inquisitor-known-4, inquisitor-known-5]
        spell-levels:
          - level: 0
            tag: spell-level/inquisitor-0
          - level: 1
            tag: spell-level/inquisitor-1
          - level: 2
            tag: spell-level/inquisitor-2
          - level: 3
            tag: spell-level/inquisitor-3
          - level: 4
            tag: spell-level/inquisitor-4
          - level: 5
            tag: spell-level/inquisitor-5
        caster-level: query-inquisitor-caster-level
        query-params:
          class: spellcasting/inquisitor
          ability-for: spellcasting-ability-for/inquisitor
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: spent
  - id: inquisitor-spells-6
    name: "Inquisitor Spells (6th)"
    tags: [action]
    decks:
      - id: inquisitor-known-6
        name: "Known (6th)"
        capacity:
          - tag: spell-level/inquisitor-6
            value: query-spells-known
            query-params:
              spells-known: Inquisitor Spells Known (6th)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/inquisitor
          ability-for: spellcasting-ability-for/inquisitor
          spells-per-day: Inquisitor Spells per Day (6th)
          highest-spell-level: Inquisitor Highest Spell Level
          spell-level: 6
    do:
      - id: cast
        cast: [inquisitor-known-0, inquisitor-known-1, inquisitor-known-2, inquisitor-known-3, inquisitor-known-4, inquisitor-known-5, inquisitor-known-6]
        spell-levels:
          - level: 0
            tag: spell-level/inquisitor-0
          - level: 1
            tag: spell-level/inquisitor-1
          - level: 2
            tag: spell-level/inquisitor-2
          - level: 3
            tag: spell-level/inquisitor-3
          - level: 4
            tag: spell-level/inquisitor-4
          - level: 5
            tag: spell-level/inquisitor-5
          - level: 6
            tag: spell-level/inquisitor-6
        caster-level: query-inquisitor-caster-level
        query-params:
          class: spellcasting/inquisitor
          ability-for: spellcasting-ability-for/inquisitor
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: spent
---

# Inquisitor

_Class_

![[rangoric-art/pictures/class-inquisitor.png|300]]

- **Hit Die** d8
- **[[rangoric-srd/rules/Base Attack Bonus|Attack Bonus]]** 3/4
- **[[rangoric-srd/rules/Saving Throws|Good Saves]]** Fortitude, Will
- **Skill Points** 6 + Int
- **Alignment** Within one step of her deity’s

Grim and determined, the inquisitor roots out enemies of the faith, using trickery and guile when righteousness and purity is not enough. Although inquisitors are dedicated to a deity, they are above many of the normal rules and conventions of the church. They answer to their deity and their own sense of justice alone, and are willing to take extreme measures to meet their goals.

**Role**: Inquisitors tend to move from place to place, chasing down enemies and researching emerging threats. As a result, they often travel with others, if for no other reason than to mask their presence. Inquisitors work with members of their faith whenever possible, but even such allies are not above suspicion.

**Alignment**: An inquisitor’s alignment must be within one step of her deity’s, along either the law/chaos axis or the good/evil axis.

## Class Skills

The inquisitor’s class skills (and the key ability for each skill) are [[rangoric-srd/skills/Arcana|Arcana]] (Int), [[rangoric-srd/skills/Athletics|Athletics]] (Str), [[rangoric-srd/skills/Deception|Deception]] (Cha), [[rangoric-srd/skills/Dungeoneering|Dungeoneering]] (Int), [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] (Wis), [[rangoric-srd/skills/Imitation|Imitation]] (Int), [[rangoric-srd/skills/Intimidation|Intimidation]] (Cha), [[rangoric-srd/skills/Investigation|Investigation]] (Int), [[rangoric-srd/skills/Medicine|Medicine]] (Int), [[rangoric-srd/skills/Mysticism|Mysticism]] (Int), [[rangoric-srd/skills/Nature|Nature]] (Int), [[rangoric-srd/skills/Perception|Perception]] (Wis), [[rangoric-srd/skills/Persuasion|Persuasion]] (Cha), [[rangoric-srd/skills/Sense Motive|Sense Motive]] (Wis), [[rangoric-srd/skills/Stealth|Stealth]] (Dex), and [[rangoric-srd/skills/Theology|Theology]] (Int).

**Table: The Inquisitor** ^table-the-inquisitor

| Level | Special                                                   | Spells per Day: 1st | Spells per Day: 2nd | Spells per Day: 3rd | Spells per Day: 4th | Spells per Day: 5th | Spells per Day: 6th |
| ----- | --------------------------------------------------------- | ------------------- | ------------------- | ------------------- | ------------------- | ------------------- | ------------------- |
| 1st   | Domain, judgment 1/day, monster lore, orisons, stern gaze | 1                   | —                   | —                   | —                   | —                   | —                   |
| 2nd   | Cunning initiative, _detect alignment_, track             | 2                   | —                   | —                   | —                   | —                   | —                   |
| 3rd   | Solo tactics, teamwork feat                               | 3                   | —                   | —                   | —                   | —                   | —                   |
| 4th   | Judgment 2/day                                            | 3                   | 1                   | —                   | —                   | —                   | —                   |
| 5th   | Bane, _discern lies_                                      | 4                   | 2                   | —                   | —                   | —                   | —                   |
| 6th   | Teamwork feat                                             | 4                   | 3                   | —                   | —                   | —                   | —                   |
| 7th   | Judgment 3/day                                            | 4                   | 3                   | 1                   | —                   | —                   | —                   |
| 8th   | Second judgment                                           | 4                   | 4                   | 2                   | —                   | —                   | —                   |
| 9th   | Teamwork feat                                             | 5                   | 4                   | 3                   | —                   | —                   | —                   |
| 10th  | Judgment 4/day                                            | 5                   | 4                   | 3                   | 1                   | —                   | —                   |
| 11th  | Stalwart                                                  | 5                   | 4                   | 4                   | 2                   | —                   | —                   |
| 12th  | Greater bane, teamwork feat                               | 5                   | 5                   | 4                   | 3                   | —                   | —                   |
| 13th  | Judgment 5/day                                            | 5                   | 5                   | 4                   | 3                   | 1                   | —                   |
| 14th  | Exploit weakness                                          | 5                   | 5                   | 4                   | 4                   | 2                   | —                   |
| 15th  | Teamwork feat                                             | 5                   | 5                   | 5                   | 4                   | 3                   | —                   |
| 16th  | Judgment 6/day, third judgment                            | 5                   | 5                   | 5                   | 4                   | 3                   | 1                   |
| 17th  | Slayer                                                    | 5                   | 5                   | 5                   | 4                   | 4                   | 2                   |
| 18th  | Teamwork feat                                             | 5                   | 5                   | 5                   | 5                   | 4                   | 3                   |
| 19th  | Judgment 7/day                                            | 5                   | 5                   | 5                   | 5                   | 5                   | 4                   |
| 20th  | True judgment                                             | 5                   | 5                   | 5                   | 5                   | 5                   | 5                   |

**Table: Inquisitor Spells Known** ^table-inquisitor-spells-known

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

All of the following are class features of the inquisitor.

**Weapon and Armor Proficiency**: An inquisitor is proficient with all simple weapons, plus the hand crossbow, longbow, repeating crossbow, shortbow, and the favored weapon of her deity. She is also proficient with light armor, medium armor, and shields (except tower shields).

**Spells**: An inquisitor casts divine spells drawn from the [[rangoric-srd/spells/Inquisitor Spell List|inquisitor spell list]]. She can cast any spell she knows at any time without preparing it ahead of time, assuming she has not yet used up her allotment of spells per day for the spell's level. ^inquisitor-spells

To learn or cast a spell, an inquisitor must have a Wisdom score equal to at least 10 + the spell level. The attack bonus of an inquisitor’s spell is the spell level + the inquisitor’s Wisdom modifier.

An inquisitor can cast only a certain number of spells of each spell level each day. Her base daily spell allotment is given on [[rangoric-srd/classes/Inquisitor (Class)#^table-the-inquisitor|Table: The Inquisitor]]. In addition, she receives bonus spells per day if she has a high Wisdom score.

An inquisitor’s selection of spells is extremely limited. An inquisitor begins play knowing four 0-level spells and two 1st-level spells of the inquisitor’s choice. At each new inquisitor level, she gains one or more new spells as indicated on [[rangoric-srd/classes/Inquisitor (Class)#^table-inquisitor-spells-known|Table: Inquisitor Spells Known]]. (Unlike spells per day, the number of spells an inquisitor knows is not affected by her Wisdom score. The numbers on that table are fixed.)

Upon reaching 5th level, and at every third inquisitor level thereafter (8th, 11th, and so on), an inquisitor can choose to learn a new spell in place of one she already knows. In effect, the inquisitor “loses” the old spell in exchange for the new one. The new spell's level must be the same as that of the spell being exchanged, and it must be at least one level lower than the highest-level inquisitor spell she can cast. The inquisitor may swap out only a single spell at any given level and must choose whether or not to swap the spell at the same time that she gains new spells known for the level.

**Domain**: Like a [[rangoric-srd/classes/Cleric#^cleric-domains|cleric]]’s deity, an inquisitor’s deity influences her alignment, what magic she can perform, and her values. Although not as tied to the tenets of the deity as a cleric, an inquisitor must still hold such guidelines in high regard, despite that fact she can go against them if it serves the greater good of the faith. An inquisitor can select one [[rangoric-srd/class-options/domains/Domains|domain]] from among those belonging to her deity (or, if her deity allows it, one of its [[rangoric-srd/class-options/domains/Domains#^subdomains|subdomains]]). She can select an alignment domain only if her alignment matches that domain. With the GM's approval, an inquisitor can be devoted to an ideal instead of a deity, selecting one domain to represent her personal inclination and abilities. The restriction on alignment domains still applies. An inquisitor may select an [[rangoric-srd/class-options/inquisitions/Inquisitions|inquisition]] in place of a domain. ^inquisitor-domain

Each domain grants a number of domain powers, depending on the level of the inquisitor. An inquisitor does not gain the bonus spells listed for each domain, nor does she gain bonus spell slots. The inquisitor uses her level as her effective cleric level when determining the power and effect of her domain powers. If the inquisitor has cleric levels, one of her two domain selections must be the same domain selected as an inquisitor. Levels of cleric and inquisitor stack for the purpose of determining domain powers and abilities, but not for bonus spells.

**Judgment (Su)**: Starting at 1st level, an inquisitor can pronounce judgment upon her foes as a swift action. Starting when the judgment is made, the inquisitor receives a bonus or special ability based on the type of judgment made. ^inquisitor-judgment

At 1st level, an inquisitor can use this ability once per day. At 4th level and every three levels thereafter, the inquisitor can use this ability one additional time per day. Once activated, this ability lasts until the combat ends, at which point all of the bonuses immediately end. The inquisitor must participate in the combat to gain these bonuses. If she is [[rangoric-srd/rules/conditions/Frightened (Condition)|frightened]], [[rangoric-srd/rules/conditions/Panicked (Condition)|panicked]], [[rangoric-srd/rules/conditions/Paralyzed (Condition)|paralyzed]], [[rangoric-srd/rules/conditions/Stunned (Condition)|stunned]], [[rangoric-srd/rules/conditions/Unconscious (Condition)|unconscious]], or otherwise prevented from participating in the combat, the ability does not end, but the bonuses do not resume until she can participate in the combat again.

When the inquisitor uses this ability, she must select one type of judgment to make (the judgments are in [[rangoric-srd/class-options/judgments/Judgments|Judgments]], each with its own note). As a swift action, she can change this judgment to another type. If the inquisitor is evil, she receives profane bonuses instead of sacred, as appropriate. Neutral inquisitors must select profane or sacred bonuses. Once made, this choice cannot be changed.

![[rangoric-srd/class-options/judgments/Destruction (Judgment)]]

![[rangoric-srd/class-options/judgments/Healing (Judgment)]]

![[rangoric-srd/class-options/judgments/Justice (Judgment)]]

![[rangoric-srd/class-options/judgments/Piercing (Judgment)]]

![[rangoric-srd/class-options/judgments/Protection (Judgment)]]

![[rangoric-srd/class-options/judgments/Purity (Judgment)]]

![[rangoric-srd/class-options/judgments/Resiliency (Judgment)]]

![[rangoric-srd/class-options/judgments/Resistance (Judgment)]]

![[rangoric-srd/class-options/judgments/Smiting (Judgment)]]

**Monster Lore (Ex)**: The inquisitor adds her Wisdom modifier on [[rangoric-srd/skills/Knowledge|Knowledge skill]] checks in addition to her Intelligence modifier, when making skill checks to [[rangoric-srd/skills/Identifying Creatures|identify the abilities and weaknesses of creatures]]. ^inquisitor-monster-lore

**Orisons**: Inquisitors learn a number of orisons, or 0-level spells, as noted on [[rangoric-srd/classes/Inquisitor (Class)#^table-inquisitor-spells-known|Table: Inquisitor Spells Known]]. These spells are cast like any other spell, but they are not expended when cast and may be used again. Orisons prepared using other spell slots, such as those due to metamagic feats, are expended normally. ^inquisitor-orisons

**Stern Gaze (Ex)**: Inquisitors are skilled at sensing deception and intimidating their foes. An inquisitor receives a morale bonus on all [[rangoric-srd/skills/Intimidation|Intimidation]] and [[rangoric-srd/skills/Sense Motive|Sense Motive]] checks equal to 1/2 her inquisitor level (minimum +1). ^inquisitor-stern-gaze

**Cunning Initiative (Ex)**: At 2nd level, an inquisitor adds her Wisdom modifier on initiative checks, in addition to her Dexterity modifier. ^inquisitor-cunning-initiative

**Detect Alignment (Sp)**: At will, an inquisitor can use _[[rangoric-srd/spells/Detect Chaos|detect chaos]]_, _[[rangoric-srd/spells/Detect Evil|detect evil]]_, _[[rangoric-srd/spells/Detect Good|detect good]]_, or _[[rangoric-srd/spells/Detect Law|detect law]]_. She can only use one of these at any given time. ^inquisitor-detect-alignment

**Track (Ex)**: At 2nd level, an inquisitor gains [[rangoric-srd/feats/Track|Track]] as a bonus feat, and adds half her level on [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] checks made to follow or identify tracks. ^inquisitor-track

**Solo Tactics (Ex)**: At 3rd level, all of the inquisitor’s allies are treated as if they possessed the same [[rangoric-srd/feats/Feats Overview#^teamwork-feats|teamwork feats]] as the inquisitor for the purpose of determining whether the inquisitor receives a bonus from her teamwork feats. Her allies do not receive any bonuses from these feats unless they actually possess the feats themselves. The allies' positioning and actions must still meet the prerequisites listed in the teamwork feat for the inquisitor to receive the listed bonus. ^inquisitor-solo-tactics

**Teamwork Feat**: At 3rd level, and every three levels thereafter, the inquisitor gains a bonus feat in addition to those gained from normal advancement. These bonus feats must be selected from the [[rangoric-srd/feats/Feats Overview#^teamwork-feats|teamwork feats]]. The inquisitor must meet the prerequisites of the selected bonus feat. ^inquisitor-teamwork-feat

As a standard action, the inquisitor can choose to learn a new bonus teamwork feat in place of the most recent bonus teamwork feat she has already learned. In effect, the inquisitor loses the bonus feat in exchange for the new one. She can only change the most recent teamwork feat gained. Whenever she gains a new teamwork feat, the previous teamwork feat becomes set and cannot be changed again. An inquisitor can change her most recent teamwork feat a number of times per day equal to her Wisdom modifier.

**Bane (Su)**: At 5th level, an inquisitor can imbue one of her weapons with the _[[rangoric-srd/magic-items/weapon-abilities/Bane (Weapon Special Ability)|bane]]_ weapon special ability as a swift action. She must select one creature type when she uses this ability (and a subtype if the creature type selected is humanoid or outsider). Once selected, the type can be changed as a swift action. This ability only functions while the inquisitor wields the weapon. If dropped or taken, the weapon resumes granting this ability if it is returned to the inquisitor before the duration expires. This ability lasts for a number of rounds per day equal to the inquisitor’s level. These rounds do not need to be consecutive. ^inquisitor-bane

**Discern Lies (Sp)**: At 5th level, an inquisitor can _[[rangoric-srd/spells/Discern Lies|discern lies]]_, as per the spell, for a number of rounds per day equal to her inquisitor level. These rounds do not need to be consecutive. Activating this ability is an immediate action. ^inquisitor-discern-lies

**Second Judgment (Ex)**: At 8th level, whenever an inquisitor uses her judgment ability, she selects two different judgments, instead of one. This only consumes one use of her judgment ability. As a swift action, she can change one of these judgments to another type. ^inquisitor-second-judgment

**Stalwart (Ex)**: At 11th level, an inquisitor can use mental and physical resiliency to avoid certain attacks. If an attack against her Fortitude or Will Defense that has a reduced effect on a miss misses her, she instead avoids the effect entirely. This ability can only be used if the inquisitor is wearing light armor, medium armor, or no armor. A [[rangoric-srd/rules/conditions/Helpless (Condition)|helpless]] inquisitor does not gain the benefit of the stalwart ability. ^inquisitor-stalwart

**Greater Bane (Su)**: At 12th level, whenever an inquisitor uses her bane ability, the amount of bonus damage dealt by the weapon against creatures of the selected type increases to 4d6. ^inquisitor-greater-bane

**Exploit Weakness (Ex)**: At 14th level, the inquisitor learns to take advantage of any opportunity that presents itself. Whenever the inquisitor scores a critical hit, she ignores any [[rangoric-srd/rules/Special Abilities and Conditions#Damage Reduction|damage reduction]] the target might have. In addition, if the target has [[rangoric-srd/monsters/abilities/Regeneration|regeneration]], the creature loses regeneration on the round following the critical hit and can die normally during that round. Creatures whose regeneration always functions are immune to this ability. Finally, if the inquisitor deals energy damage to a creature with vulnerability to that energy type, she deals +1 point of damage per die rolled. ^inquisitor-exploit-weakness

**Third Judgment (Ex)**: At 16th level, whenever an inquisitor uses her judgment ability, she selects three different judgments, instead of just two. This only consumes one use of her judgment ability. As a swift action, the inquisitor can change one of these judgments to another type. ^inquisitor-third-judgment

**Slayer (Ex)**: At 17th level, an inquisitor learns to focus her judgment. Whenever an inquisitor uses her judgment ability, she must select one type of judgment. She is treated as if she were 5 levels higher for the purposes of determining the bonus granted by the judgment. Unlike other types of judgment, the one enhanced by this ability cannot be changed for the remainder of the judgment. ^inquisitor-slayer

**True Judgment (Su)**: At 20th level, an inquisitor can call true judgment down upon a foe during combat. Whenever an inquisitor uses her judgment ability, the inquisitor can invoke true judgment on a foe as a swift action. Once declared, the inquisitor can make a single melee (or ranged attack, if the foe is within 30 feet) against the target. If the attack hits, it deals damage normally, and the judgment attacks the target’s Fortitude, its attack bonus 1/2 the inquisitor’s level + the inquisitor’s Wisdom modifier; on a hit the target dies. Whether that attack hits or misses, the target creature is immune to the inquisitor’s true judgment ability for 24 hours. Once this ability has been used, it cannot be used again for 1d4 rounds. ^inquisitor-true-judgment

**Chaotic, Evil, Good, and Lawful Spells**: An inquisitor can't cast spells of an alignment opposed to her own or her deity’s (if she has one). Spells associated with particular alignments are indicated by the chaotic, evil, good and lawful descriptors in their spell descriptions. ^inquisitor-chaotic-evil-good-and-lawful-spells

**Archetypes**: An inquisitor can take one or more [[rangoric-srd/class-options/archetypes/Archetypes|archetypes]], which replace some of the class features above with others. The inquisitor’s archetypes, with what each replaces: ^inquisitor-archetypes

![[rangoric-srd/class-options/archetypes/Archetypes Index.base#Inquisitor]]

**Class Bonuses**: Members of some ancestries gain a [[rangoric-srd/ancestries/PC Ancestries#^class-bonuses|class bonus]] for each level they have in this class. The inquisitor’s class bonuses, by ancestry: ^inquisitor-class-bonuses

![[rangoric-srd/ancestries/class-bonuses/Class Bonuses.base#Inquisitor]]

**Ex-Inquisitors**: An inquisitor who slips into corruption or changes to a prohibited alignment loses all spells and the judgment ability. She cannot thereafter gain levels as an inquisitor until she atones (see the _[[rangoric-srd/spells/Atonement|atonement]]_ spell description). ^inquisitor-ex-inquisitors
