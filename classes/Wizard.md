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
  - id: wizard-spellcasting-level
    name: "Spellcasting"
    capacity:
      - tag: spellcasting/wizard
        value: 1
  - id: wizard-features
    name: "Class Features"
    cards: [hit-die-d6, bab-weak, fortitude-poor, reflex-poor, will-good, skill-points-2, wizard-level-point]
  - id: arcane-bond
    name: "Arcane Bond"
    capacity:
      - tag: arcane-bond
        value: 1
  - id: wizard-arcane-school
    name: "Arcane School"
    capacity:
      - tag: option-type/arcane-school
        value: 1
  - id: wizard-bonus-feat
    name: "Wizard Bonus Feat"
    capacity:
      - tag: wizard-bonus
        value: 1
  - id: wizard-spell-levels
    name: "Spell Levels"
    cards: [wizard-spells-0, wizard-spells-1, wizard-spells-2, wizard-spells-3, wizard-spells-4, wizard-spells-5, wizard-spells-6, wizard-spells-7, wizard-spells-8, wizard-spells-9]
  - id: wizard-starting-spells
    name: "Starting Spells"
    capacity:
      - tag: spell-level/sorcerer-wizard-1
        value: query-starting-spells
        as-of: levels
  - id: wizard-spells-gained-1
    name: "Spells Gained (to 1st)"
    capacity:
      - tag: [spell-level/sorcerer-wizard-0, spell-level/sorcerer-wizard-1]
        value: 2
  - id: wizard-spells-gained-2
    name: "Spells Gained (to 2nd)"
    capacity:
      - tag: [spell-level/sorcerer-wizard-0, spell-level/sorcerer-wizard-1, spell-level/sorcerer-wizard-2]
        value: 2
  - id: wizard-spells-gained-3
    name: "Spells Gained (to 3rd)"
    capacity:
      - tag: [spell-level/sorcerer-wizard-0, spell-level/sorcerer-wizard-1, spell-level/sorcerer-wizard-2, spell-level/sorcerer-wizard-3]
        value: 2
  - id: wizard-spells-gained-4
    name: "Spells Gained (to 4th)"
    capacity:
      - tag: [spell-level/sorcerer-wizard-0, spell-level/sorcerer-wizard-1, spell-level/sorcerer-wizard-2, spell-level/sorcerer-wizard-3, spell-level/sorcerer-wizard-4]
        value: 2
  - id: wizard-spells-gained-5
    name: "Spells Gained (to 5th)"
    capacity:
      - tag: [spell-level/sorcerer-wizard-0, spell-level/sorcerer-wizard-1, spell-level/sorcerer-wizard-2, spell-level/sorcerer-wizard-3, spell-level/sorcerer-wizard-4, spell-level/sorcerer-wizard-5]
        value: 2
  - id: wizard-spells-gained-6
    name: "Spells Gained (to 6th)"
    capacity:
      - tag: [spell-level/sorcerer-wizard-0, spell-level/sorcerer-wizard-1, spell-level/sorcerer-wizard-2, spell-level/sorcerer-wizard-3, spell-level/sorcerer-wizard-4, spell-level/sorcerer-wizard-5, spell-level/sorcerer-wizard-6]
        value: 2
  - id: wizard-spells-gained-7
    name: "Spells Gained (to 7th)"
    capacity:
      - tag: [spell-level/sorcerer-wizard-0, spell-level/sorcerer-wizard-1, spell-level/sorcerer-wizard-2, spell-level/sorcerer-wizard-3, spell-level/sorcerer-wizard-4, spell-level/sorcerer-wizard-5, spell-level/sorcerer-wizard-6, spell-level/sorcerer-wizard-7]
        value: 2
  - id: wizard-spells-gained-8
    name: "Spells Gained (to 8th)"
    capacity:
      - tag: [spell-level/sorcerer-wizard-0, spell-level/sorcerer-wizard-1, spell-level/sorcerer-wizard-2, spell-level/sorcerer-wizard-3, spell-level/sorcerer-wizard-4, spell-level/sorcerer-wizard-5, spell-level/sorcerer-wizard-6, spell-level/sorcerer-wizard-7, spell-level/sorcerer-wizard-8]
        value: 2
  - id: wizard-spells-gained-9
    name: "Spells Gained (to 9th)"
    capacity:
      - tag: [spell-level/sorcerer-wizard-0, spell-level/sorcerer-wizard-1, spell-level/sorcerer-wizard-2, spell-level/sorcerer-wizard-3, spell-level/sorcerer-wizard-4, spell-level/sorcerer-wizard-5, spell-level/sorcerer-wizard-6, spell-level/sorcerer-wizard-7, spell-level/sorcerer-wizard-8, spell-level/sorcerer-wizard-9]
        value: 2
cards:
  - id: wizard-bonus-languages
    name: "Bonus Languages"
    on: Bonus Language Option
    type: base
    magnitude: 1
    for: language-draconic
  - id: wizard-spellcasting
    name: "Wizard Spellcasting"
    tags: [spellcasting, spellcasting/wizard, spellcasting-ability/intelligence, spell-type/arcane, unique, abstract]
    effects:
      - on: Wizard Caster Level
        type: levels
        magnitude: 1
      - override: query-wizard-caster-level
      - override: query-wizard-caster-level-for
      - override: query-wizard-casts-spell-level
      - override: query-wizard-on-spell-list
  - id: query-wizard-caster-level
    name: "Wizard Caster Level"
    tags: [query]
    overrides: query-caster-level
    steps:
      - add-value: [Wizard Caster Level, Caster Level]
        best-of: [alchemical, competence, enhancement, inherent, insight, luck, morale, profane, sacred, trait]
        sum-of: [levels, ancestry, circumstance, untyped, penalty]
      - add-query: query-negative-level-penalty
      - at-least: 0
  - id: query-wizard-caster-level-for
    name: "Wizard Caster Level For"
    tags: [query]
    overrides: query-caster-level-for
    params: [casting]
    steps:
      - count-cards-by-tags: [spellcasting/wizard, $casting]
      - at-most: 1
      - multiply-query: query-wizard-caster-level
  - id: query-wizard-casts-spell-level
    name: "Wizard Casts Spell Level"
    tags: [query]
    overrides: query-casts-spell-level
    params: [casting, spell-level]
    steps:
      - count-cards-by-tags: [spellcasting/wizard, $casting]
      - at-most: 1
      - multiply-query: query-spell-level-reached
        query-params:
          highest-spell-level: Wizard Highest Spell Level
          lowest-spell-level: 0
          spell-level: $spell-level
      - multiply-query: query-spell-level-score-met
        query-params:
          class: spellcasting/wizard
          ability-for: spellcasting-ability-for/wizard
          spell-level: $spell-level
  - id: query-wizard-on-spell-list
    name: "Wizard On Spell List"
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
          class: spellcasting/wizard
          casting: $casting
  - id: wizard-spellcasting-1
    base: wizard-spellcasting
    name: "Wizard Spellcasting 1"
    decks: [wizard-spell-levels]
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/wizard
        minimum: 1
    effects:
      - on: Wizard Highest Spell Level
        type: base
        magnitude: 1
      - on: Wizard Spells per Day (0)
        type: base
        magnitude: 3
      - on: Wizard Spells per Day (1st)
        type: base
        magnitude: 1
  - id: wizard-spellcasting-2
    base: wizard-spellcasting
    name: "Wizard Spellcasting 2"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/wizard
        minimum: 1
    effects:
      - on: Wizard Spells per Day (0)
        type: base
        magnitude: 4
      - on: Wizard Spells per Day (1st)
        type: base
        magnitude: 2
  - id: wizard-spellcasting-3
    base: wizard-spellcasting
    name: "Wizard Spellcasting 3"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/wizard
        minimum: 2
    effects:
      - on: Wizard Highest Spell Level
        type: base
        magnitude: 2
      - on: Wizard Spells per Day (2nd)
        type: base
        magnitude: 1
  - id: wizard-spellcasting-4
    base: wizard-spellcasting
    name: "Wizard Spellcasting 4"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/wizard
        minimum: 3
    effects:
      - on: Wizard Spells per Day (1st)
        type: base
        magnitude: 3
      - on: Wizard Spells per Day (2nd)
        type: base
        magnitude: 2
  - id: wizard-spellcasting-5
    base: wizard-spellcasting
    name: "Wizard Spellcasting 5"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/wizard
        minimum: 4
    effects:
      - on: Wizard Highest Spell Level
        type: base
        magnitude: 3
      - on: Wizard Spells per Day (3rd)
        type: base
        magnitude: 1
  - id: wizard-spellcasting-6
    base: wizard-spellcasting
    name: "Wizard Spellcasting 6"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/wizard
        minimum: 5
    effects:
      - on: Wizard Spells per Day (2nd)
        type: base
        magnitude: 3
      - on: Wizard Spells per Day (3rd)
        type: base
        magnitude: 2
  - id: wizard-spellcasting-7
    base: wizard-spellcasting
    name: "Wizard Spellcasting 7"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/wizard
        minimum: 6
    effects:
      - on: Wizard Highest Spell Level
        type: base
        magnitude: 4
      - on: Wizard Spells per Day (1st)
        type: base
        magnitude: 4
      - on: Wizard Spells per Day (4th)
        type: base
        magnitude: 1
  - id: wizard-spellcasting-8
    base: wizard-spellcasting
    name: "Wizard Spellcasting 8"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/wizard
        minimum: 7
    effects:
      - on: Wizard Spells per Day (3rd)
        type: base
        magnitude: 3
      - on: Wizard Spells per Day (4th)
        type: base
        magnitude: 2
  - id: wizard-spellcasting-9
    base: wizard-spellcasting
    name: "Wizard Spellcasting 9"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/wizard
        minimum: 8
    effects:
      - on: Wizard Highest Spell Level
        type: base
        magnitude: 5
      - on: Wizard Spells per Day (2nd)
        type: base
        magnitude: 4
      - on: Wizard Spells per Day (5th)
        type: base
        magnitude: 1
  - id: wizard-spellcasting-10
    base: wizard-spellcasting
    name: "Wizard Spellcasting 10"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/wizard
        minimum: 9
    effects:
      - on: Wizard Spells per Day (4th)
        type: base
        magnitude: 3
      - on: Wizard Spells per Day (5th)
        type: base
        magnitude: 2
  - id: wizard-spellcasting-11
    base: wizard-spellcasting
    name: "Wizard Spellcasting 11"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/wizard
        minimum: 10
    effects:
      - on: Wizard Highest Spell Level
        type: base
        magnitude: 6
      - on: Wizard Spells per Day (3rd)
        type: base
        magnitude: 4
      - on: Wizard Spells per Day (6th)
        type: base
        magnitude: 1
  - id: wizard-spellcasting-12
    base: wizard-spellcasting
    name: "Wizard Spellcasting 12"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/wizard
        minimum: 11
    effects:
      - on: Wizard Spells per Day (5th)
        type: base
        magnitude: 3
      - on: Wizard Spells per Day (6th)
        type: base
        magnitude: 2
  - id: wizard-spellcasting-13
    base: wizard-spellcasting
    name: "Wizard Spellcasting 13"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/wizard
        minimum: 12
    effects:
      - on: Wizard Highest Spell Level
        type: base
        magnitude: 7
      - on: Wizard Spells per Day (4th)
        type: base
        magnitude: 4
      - on: Wizard Spells per Day (7th)
        type: base
        magnitude: 1
  - id: wizard-spellcasting-14
    base: wizard-spellcasting
    name: "Wizard Spellcasting 14"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/wizard
        minimum: 13
    effects:
      - on: Wizard Spells per Day (6th)
        type: base
        magnitude: 3
      - on: Wizard Spells per Day (7th)
        type: base
        magnitude: 2
  - id: wizard-spellcasting-15
    base: wizard-spellcasting
    name: "Wizard Spellcasting 15"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/wizard
        minimum: 14
    effects:
      - on: Wizard Highest Spell Level
        type: base
        magnitude: 8
      - on: Wizard Spells per Day (5th)
        type: base
        magnitude: 4
      - on: Wizard Spells per Day (8th)
        type: base
        magnitude: 1
  - id: wizard-spellcasting-16
    base: wizard-spellcasting
    name: "Wizard Spellcasting 16"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/wizard
        minimum: 15
    effects:
      - on: Wizard Spells per Day (7th)
        type: base
        magnitude: 3
      - on: Wizard Spells per Day (8th)
        type: base
        magnitude: 2
  - id: wizard-spellcasting-17
    base: wizard-spellcasting
    name: "Wizard Spellcasting 17"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/wizard
        minimum: 16
    effects:
      - on: Wizard Highest Spell Level
        type: base
        magnitude: 9
      - on: Wizard Spells per Day (6th)
        type: base
        magnitude: 4
      - on: Wizard Spells per Day (9th)
        type: base
        magnitude: 1
  - id: wizard-spellcasting-18
    base: wizard-spellcasting
    name: "Wizard Spellcasting 18"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/wizard
        minimum: 17
    effects:
      - on: Wizard Spells per Day (8th)
        type: base
        magnitude: 3
      - on: Wizard Spells per Day (9th)
        type: base
        magnitude: 2
  - id: wizard-spellcasting-19
    base: wizard-spellcasting
    name: "Wizard Spellcasting 19"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/wizard
        minimum: 18
    effects:
      - on: Wizard Spells per Day (7th)
        type: base
        magnitude: 4
      - on: Wizard Spells per Day (9th)
        type: base
        magnitude: 3
  - id: wizard-spellcasting-20
    base: wizard-spellcasting
    name: "Wizard Spellcasting 20"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/wizard
        minimum: 19
    effects:
      - on: Wizard Spells per Day (8th)
        type: base
        magnitude: 4
      - on: Wizard Spells per Day (9th)
        type: base
        magnitude: 4
  - id: wizard-level-0
    name: "Wizard"
    tags: [class-level, class-level/wizard, level-slot, abstract, unique]
    decks: [wizard-features, wizard-spellcasting-level]
  - id: wizard-level-1
    base: wizard-level-0
    name: "Wizard 1"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/wizard
        maximum: 0
        as-of: levels
    decks:
      - id: wizard-features
        cards: [will-good-bonus, wizard-bonus-languages, wizard-cantrips, wizard-spellbooks]
      - id: wizard-scribe-scroll-feat
        name: "Scribe Scroll"
        granted: true
        cards: [scribe-scroll]
      - id: wizard-class-skills
        name: "Class Skills"
        cards: [class-skill-acrobatics, class-skill-alchemy, class-skill-engineering, class-skill-knowledge-all, class-skill-mysticism]
      - id: proficiencies
        name: "Proficiencies"
        cards: [weapon-proficiency-club, weapon-proficiency-dagger, weapon-proficiency-heavy-crossbow, weapon-proficiency-light-crossbow, weapon-proficiency-quarterstaff]
      - arcane-bond
      - wizard-arcane-school
      - wizard-starting-spells
  - id: wizard-level-2
    base: wizard-level-0
    name: "Wizard 2"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/wizard
        minimum: 1
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/wizard
        maximum: 1
        as-of: levels
    decks:
      - wizard-spells-gained-1
  - id: wizard-level-3
    base: wizard-level-0
    name: "Wizard 3"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/wizard
        minimum: 2
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/wizard
        maximum: 2
        as-of: levels
    decks:
      - wizard-spells-gained-2
  - id: wizard-level-4
    base: wizard-level-0
    name: "Wizard 4"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/wizard
        minimum: 3
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/wizard
        maximum: 3
        as-of: levels
    decks:
      - wizard-spells-gained-2
  - id: wizard-level-5
    base: wizard-level-0
    name: "Wizard 5"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/wizard
        minimum: 4
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/wizard
        maximum: 4
        as-of: levels
    decks:
      - wizard-bonus-feat
      - wizard-spells-gained-3
  - id: wizard-level-6
    base: wizard-level-0
    name: "Wizard 6"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/wizard
        minimum: 5
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/wizard
        maximum: 5
        as-of: levels
    decks:
      - wizard-spells-gained-3
  - id: wizard-level-7
    base: wizard-level-0
    name: "Wizard 7"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/wizard
        minimum: 6
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/wizard
        maximum: 6
        as-of: levels
    decks:
      - wizard-spells-gained-4
  - id: wizard-level-8
    base: wizard-level-0
    name: "Wizard 8"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/wizard
        minimum: 7
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/wizard
        maximum: 7
        as-of: levels
    decks:
      - wizard-spells-gained-4
  - id: wizard-level-9
    base: wizard-level-0
    name: "Wizard 9"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/wizard
        minimum: 8
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/wizard
        maximum: 8
        as-of: levels
    decks:
      - wizard-spells-gained-5
  - id: wizard-level-10
    base: wizard-level-0
    name: "Wizard 10"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/wizard
        minimum: 9
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/wizard
        maximum: 9
        as-of: levels
    decks:
      - wizard-bonus-feat
      - wizard-spells-gained-5
  - id: wizard-level-11
    base: wizard-level-0
    name: "Wizard 11"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/wizard
        minimum: 10
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/wizard
        maximum: 10
        as-of: levels
    decks:
      - wizard-spells-gained-6
  - id: wizard-level-12
    base: wizard-level-0
    name: "Wizard 12"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/wizard
        minimum: 11
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/wizard
        maximum: 11
        as-of: levels
    decks:
      - wizard-spells-gained-6
  - id: wizard-level-13
    base: wizard-level-0
    name: "Wizard 13"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/wizard
        minimum: 12
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/wizard
        maximum: 12
        as-of: levels
    decks:
      - wizard-spells-gained-7
  - id: wizard-level-14
    base: wizard-level-0
    name: "Wizard 14"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/wizard
        minimum: 13
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/wizard
        maximum: 13
        as-of: levels
    decks:
      - wizard-spells-gained-7
  - id: wizard-level-15
    base: wizard-level-0
    name: "Wizard 15"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/wizard
        minimum: 14
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/wizard
        maximum: 14
        as-of: levels
    decks:
      - wizard-bonus-feat
      - wizard-spells-gained-8
  - id: wizard-level-16
    base: wizard-level-0
    name: "Wizard 16"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/wizard
        minimum: 15
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/wizard
        maximum: 15
        as-of: levels
    decks:
      - wizard-spells-gained-8
  - id: wizard-level-17
    base: wizard-level-0
    name: "Wizard 17"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/wizard
        minimum: 16
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/wizard
        maximum: 16
        as-of: levels
    decks:
      - wizard-spells-gained-9
  - id: wizard-level-18
    base: wizard-level-0
    name: "Wizard 18"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/wizard
        minimum: 17
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/wizard
        maximum: 17
        as-of: levels
    decks:
      - wizard-spells-gained-9
  - id: wizard-level-19
    base: wizard-level-0
    name: "Wizard 19"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/wizard
        minimum: 18
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/wizard
        maximum: 18
        as-of: levels
    decks:
      - wizard-spells-gained-9
  - id: wizard-level-20
    base: wizard-level-0
    name: "Wizard 20"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/wizard
        minimum: 19
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/wizard
        maximum: 19
        as-of: levels
    decks:
      - wizard-bonus-feat
      - wizard-spells-gained-9
  - id: wizard-level-point
    name: "Wizard Level +1"
    on: Wizard Level
    type: levels
    magnitude: 1
  - id: query-wizard-level
    name: "Wizard Level"
    tags: [query]
    steps:
      - add-value: Wizard Level
        sum-of: [levels]
  - id: wizard-cantrips
    name: "Cantrips"
  - id: wizard-spellbooks
    name: "Spellbooks"
    decks:
      - id: recorded-spells # prepared from memory, with no spellbook at hand
        name: "From Memory"
        cards: [spell-read-magic]
  - id: arcane-bond-familiar
    name: "Arcane Bond (Familiar)"
    short-name: "Familiar"
    tags: [arcane-bond, familiar]
    prerequisites:
      - query: query-either-card-by-id
        query-params:
          first: arcane-bond-familiar
          second: arcane-bond-object
        maximum: 0
  - id: arcane-bond-object
    name: "Arcane Bond (Bonded Object)"
    short-name: "Bonded Object"
    tags: [arcane-bond]
    prerequisites:
      - query: query-either-card-by-id
        query-params:
          first: arcane-bond-familiar
          second: arcane-bond-object
        maximum: 0
  - id: opposition-school-abjuration
    name: "Opposition School (Abjuration)"
    short-name: "Abjuration"
    tags: [opposition-school, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: abjuration-school
        maximum: 0
      - query: query-card-by-id
        query-params:
          id: banishment-focused-school
        maximum: 0
      - query: query-card-by-id
        query-params:
          id: counterspell-focused-school
        maximum: 0
  - id: opposition-school-conjuration
    name: "Opposition School (Conjuration)"
    short-name: "Conjuration"
    tags: [opposition-school, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: conjuration-school
        maximum: 0
      - query: query-card-by-id
        query-params:
          id: creation-focused-school
        maximum: 0
      - query: query-card-by-id
        query-params:
          id: teleportation-focused-school
        maximum: 0
  - id: opposition-school-divination
    name: "Opposition School (Divination)"
    short-name: "Divination"
    tags: [opposition-school, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: divination-school
        maximum: 0
      - query: query-card-by-id
        query-params:
          id: foresight-focused-school
        maximum: 0
      - query: query-card-by-id
        query-params:
          id: scryer-focused-school
        maximum: 0
  - id: opposition-school-enchantment
    name: "Opposition School (Enchantment)"
    short-name: "Enchantment"
    tags: [opposition-school, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: enchantment-school
        maximum: 0
      - query: query-card-by-id
        query-params:
          id: controller-focused-school
        maximum: 0
      - query: query-card-by-id
        query-params:
          id: manipulator-focused-school
        maximum: 0
  - id: opposition-school-evocation
    name: "Opposition School (Evocation)"
    short-name: "Evocation"
    tags: [opposition-school, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: evocation-school
        maximum: 0
      - query: query-card-by-id
        query-params:
          id: admixture-focused-school
        maximum: 0
      - query: query-card-by-id
        query-params:
          id: generation-focused-school
        maximum: 0
  - id: opposition-school-illusion
    name: "Opposition School (Illusion)"
    short-name: "Illusion"
    tags: [opposition-school, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: illusion-school
        maximum: 0
      - query: query-card-by-id
        query-params:
          id: phantasm-focused-school
        maximum: 0
      - query: query-card-by-id
        query-params:
          id: shadow-focused-school
        maximum: 0
  - id: opposition-school-necromancy
    name: "Opposition School (Necromancy)"
    short-name: "Necromancy"
    tags: [opposition-school, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: necromancy-school
        maximum: 0
      - query: query-card-by-id
        query-params:
          id: life-focused-school
        maximum: 0
      - query: query-card-by-id
        query-params:
          id: undead-focused-school
        maximum: 0
  - id: opposition-school-transmutation
    name: "Opposition School (Transmutation)"
    short-name: "Transmutation"
    tags: [opposition-school, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: transmutation-school
        maximum: 0
      - query: query-card-by-id
        query-params:
          id: enhancement-focused-school
        maximum: 0
      - query: query-card-by-id
        query-params:
          id: shapechange-focused-school
        maximum: 0
  - id: opposition-school-air
    name: "Opposition School (Air)"
    short-name: "Air"
    tags: [opposition-school, opposition-school/element, unique]
  - id: opposition-school-earth
    name: "Opposition School (Earth)"
    short-name: "Earth"
    tags: [opposition-school, opposition-school/element, unique]
  - id: opposition-school-fire
    name: "Opposition School (Fire)"
    short-name: "Fire"
    tags: [opposition-school, opposition-school/element, unique]
  - id: opposition-school-water
    name: "Opposition School (Water)"
    short-name: "Water"
    tags: [opposition-school, opposition-school/element, unique]
  - id: opposition-school-metal
    name: "Opposition School (Metal)"
    short-name: "Metal"
    tags: [opposition-school, opposition-school/element, unique]
  - id: query-wizard-school-slots
    name: "Wizard School Slots"
    tags: [query]
    params: [spell-level]
    steps:
      - add-value: Wizard School Slots
        best-of: [base]
      - multiply-query: query-bonus-spells-apply
        query-params:
          highest-spell-level: Wizard Highest Spell Level
          spell-level: $spell-level
  - id: query-wizard-school-power-6
    name: "School Power from 6th Level"
    tags: [query]
    steps:
      - add-query: query-arcane-school-level
      - subtract: 5
      - at-least: 0
      - at-most: 1
  - id: query-wizard-school-power-8
    name: "School Power from 8th Level"
    tags: [query]
    steps:
      - add-query: query-arcane-school-level
      - subtract: 7
      - at-least: 0
      - at-most: 1
  - id: query-wizard-school-power-20
    name: "School Power from 20th Level"
    tags: [query]
    steps:
      - add-query: query-arcane-school-level
      - subtract: 19
      - at-least: 0
      - at-most: 1
  - id: query-arcane-school-level
    name: "Arcane School Level"
    tags: [query]
    steps:
      - add-query: query-wizard-level
  - id: query-arcane-school-half-level
    name: "Half Arcane School Level"
    tags: [query]
    steps:
      - add-query: query-arcane-school-level
      - divide: 2
  - id: query-arcane-school-half-level-minimum-1 # "a number of rounds equal to 1/2 your wizard level (minimum 1)"
    name: "Half Arcane School Level (minimum 1)"
    tags: [query]
    steps:
      - add-query: query-arcane-school-half-level
      - at-least: 1
  - id: query-arcane-school-power-uses
    name: "Arcane School Power Uses"
    tags: [query]
    steps:
      - add: 3
      - add-query: query-intelligence-modifier
      - at-least: 0
  - id: query-arcane-school-power-attack
    name: "Arcane School Power Attack"
    tags: [query]
    steps:
      - add-query: query-arcane-school-half-level
      - add-query: query-intelligence-modifier
  - id: query-arcane-school-ability-choices
    name: "Arcane School Ability Choices"
    tags: [query]
    steps:
      - add: 1
      - add-query: query-wizard-school-power-20
  - id: wizard-spells-0
    name: "Wizard Spells (0)"
    tags: [action]
    decks:
      - id: wizard-prepared-0
        name: "Prepared (0)"
        capacity:
          - tag: spell-level/sorcerer-wizard-0
            from-query: query-spellbooks-at-hand
            from-deck: recorded-spells
            value: query-spells-per-day
            query-params:
              class: spellcasting/wizard
              ability-for: spellcasting-ability-for/wizard
              spells-per-day: Wizard Spells per Day (0)
              highest-spell-level: Wizard Highest Spell Level
              spell-level: 0
    do:
      - id: cast
        cast: wizard-prepared-0
        spell-levels:
          - level: 0
            tag: spell-level/sorcerer-wizard-0
        caster-level: query-wizard-caster-level
        query-params:
          class: spellcasting/wizard
          ability-for: spellcasting-ability-for/wizard
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2
            minimum: 0
  - id: wizard-spells-1
    name: "Wizard Spells (1st)"
    tags: [action]
    decks:
      - id: wizard-prepared-1
        name: "Prepared (1st)"
        capacity:
          - tag: [spell-level/sorcerer-wizard-0, spell-level/sorcerer-wizard-1]
            from-query: query-spellbooks-at-hand
            from-deck: recorded-spells
            value: query-spells-per-day
            query-params:
              class: spellcasting/wizard
              ability-for: spellcasting-ability-for/wizard
              spells-per-day: Wizard Spells per Day (1st)
              highest-spell-level: Wizard Highest Spell Level
              spell-level: 1
    do:
      - id: cast
        cast: wizard-prepared-1
        spell-levels:
          - level: 0
            tag: spell-level/sorcerer-wizard-0
          - level: 1
            tag: spell-level/sorcerer-wizard-1
        caster-level: query-wizard-caster-level
        query-params:
          class: spellcasting/wizard
          ability-for: spellcasting-ability-for/wizard
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
  - id: wizard-spells-2
    name: "Wizard Spells (2nd)"
    tags: [action]
    decks:
      - id: wizard-prepared-2
        name: "Prepared (2nd)"
        capacity:
          - tag: [spell-level/sorcerer-wizard-0, spell-level/sorcerer-wizard-1, spell-level/sorcerer-wizard-2]
            from-query: query-spellbooks-at-hand
            from-deck: recorded-spells
            value: query-spells-per-day
            query-params:
              class: spellcasting/wizard
              ability-for: spellcasting-ability-for/wizard
              spells-per-day: Wizard Spells per Day (2nd)
              highest-spell-level: Wizard Highest Spell Level
              spell-level: 2
    do:
      - id: cast
        cast: wizard-prepared-2
        spell-levels:
          - level: 0
            tag: spell-level/sorcerer-wizard-0
          - level: 1
            tag: spell-level/sorcerer-wizard-1
          - level: 2
            tag: spell-level/sorcerer-wizard-2
        caster-level: query-wizard-caster-level
        query-params:
          class: spellcasting/wizard
          ability-for: spellcasting-ability-for/wizard
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
  - id: wizard-spells-3
    name: "Wizard Spells (3rd)"
    tags: [action]
    decks:
      - id: wizard-prepared-3
        name: "Prepared (3rd)"
        capacity:
          - tag: [spell-level/sorcerer-wizard-0, spell-level/sorcerer-wizard-1, spell-level/sorcerer-wizard-2, spell-level/sorcerer-wizard-3]
            from-query: query-spellbooks-at-hand
            from-deck: recorded-spells
            value: query-spells-per-day
            query-params:
              class: spellcasting/wizard
              ability-for: spellcasting-ability-for/wizard
              spells-per-day: Wizard Spells per Day (3rd)
              highest-spell-level: Wizard Highest Spell Level
              spell-level: 3
    do:
      - id: cast
        cast: wizard-prepared-3
        spell-levels:
          - level: 0
            tag: spell-level/sorcerer-wizard-0
          - level: 1
            tag: spell-level/sorcerer-wizard-1
          - level: 2
            tag: spell-level/sorcerer-wizard-2
          - level: 3
            tag: spell-level/sorcerer-wizard-3
        caster-level: query-wizard-caster-level
        query-params:
          class: spellcasting/wizard
          ability-for: spellcasting-ability-for/wizard
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
  - id: wizard-spells-4
    name: "Wizard Spells (4th)"
    tags: [action]
    decks:
      - id: wizard-prepared-4
        name: "Prepared (4th)"
        capacity:
          - tag: [spell-level/sorcerer-wizard-0, spell-level/sorcerer-wizard-1, spell-level/sorcerer-wizard-2, spell-level/sorcerer-wizard-3, spell-level/sorcerer-wizard-4]
            from-query: query-spellbooks-at-hand
            from-deck: recorded-spells
            value: query-spells-per-day
            query-params:
              class: spellcasting/wizard
              ability-for: spellcasting-ability-for/wizard
              spells-per-day: Wizard Spells per Day (4th)
              highest-spell-level: Wizard Highest Spell Level
              spell-level: 4
    do:
      - id: cast
        cast: wizard-prepared-4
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
        caster-level: query-wizard-caster-level
        query-params:
          class: spellcasting/wizard
          ability-for: spellcasting-ability-for/wizard
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
  - id: wizard-spells-5
    name: "Wizard Spells (5th)"
    tags: [action]
    decks:
      - id: wizard-prepared-5
        name: "Prepared (5th)"
        capacity:
          - tag: [spell-level/sorcerer-wizard-0, spell-level/sorcerer-wizard-1, spell-level/sorcerer-wizard-2, spell-level/sorcerer-wizard-3, spell-level/sorcerer-wizard-4, spell-level/sorcerer-wizard-5]
            from-query: query-spellbooks-at-hand
            from-deck: recorded-spells
            value: query-spells-per-day
            query-params:
              class: spellcasting/wizard
              ability-for: spellcasting-ability-for/wizard
              spells-per-day: Wizard Spells per Day (5th)
              highest-spell-level: Wizard Highest Spell Level
              spell-level: 5
    do:
      - id: cast
        cast: wizard-prepared-5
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
        caster-level: query-wizard-caster-level
        query-params:
          class: spellcasting/wizard
          ability-for: spellcasting-ability-for/wizard
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
  - id: wizard-spells-6
    name: "Wizard Spells (6th)"
    tags: [action]
    decks:
      - id: wizard-prepared-6
        name: "Prepared (6th)"
        capacity:
          - tag: [spell-level/sorcerer-wizard-0, spell-level/sorcerer-wizard-1, spell-level/sorcerer-wizard-2, spell-level/sorcerer-wizard-3, spell-level/sorcerer-wizard-4, spell-level/sorcerer-wizard-5, spell-level/sorcerer-wizard-6]
            from-query: query-spellbooks-at-hand
            from-deck: recorded-spells
            value: query-spells-per-day
            query-params:
              class: spellcasting/wizard
              ability-for: spellcasting-ability-for/wizard
              spells-per-day: Wizard Spells per Day (6th)
              highest-spell-level: Wizard Highest Spell Level
              spell-level: 6
    do:
      - id: cast
        cast: wizard-prepared-6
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
        caster-level: query-wizard-caster-level
        query-params:
          class: spellcasting/wizard
          ability-for: spellcasting-ability-for/wizard
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
  - id: wizard-spells-7
    name: "Wizard Spells (7th)"
    tags: [action]
    decks:
      - id: wizard-prepared-7
        name: "Prepared (7th)"
        capacity:
          - tag: [spell-level/sorcerer-wizard-0, spell-level/sorcerer-wizard-1, spell-level/sorcerer-wizard-2, spell-level/sorcerer-wizard-3, spell-level/sorcerer-wizard-4, spell-level/sorcerer-wizard-5, spell-level/sorcerer-wizard-6, spell-level/sorcerer-wizard-7]
            from-query: query-spellbooks-at-hand
            from-deck: recorded-spells
            value: query-spells-per-day
            query-params:
              class: spellcasting/wizard
              ability-for: spellcasting-ability-for/wizard
              spells-per-day: Wizard Spells per Day (7th)
              highest-spell-level: Wizard Highest Spell Level
              spell-level: 7
    do:
      - id: cast
        cast: wizard-prepared-7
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
        caster-level: query-wizard-caster-level
        query-params:
          class: spellcasting/wizard
          ability-for: spellcasting-ability-for/wizard
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
  - id: wizard-spells-8
    name: "Wizard Spells (8th)"
    tags: [action]
    decks:
      - id: wizard-prepared-8
        name: "Prepared (8th)"
        capacity:
          - tag: [spell-level/sorcerer-wizard-0, spell-level/sorcerer-wizard-1, spell-level/sorcerer-wizard-2, spell-level/sorcerer-wizard-3, spell-level/sorcerer-wizard-4, spell-level/sorcerer-wizard-5, spell-level/sorcerer-wizard-6, spell-level/sorcerer-wizard-7, spell-level/sorcerer-wizard-8]
            from-query: query-spellbooks-at-hand
            from-deck: recorded-spells
            value: query-spells-per-day
            query-params:
              class: spellcasting/wizard
              ability-for: spellcasting-ability-for/wizard
              spells-per-day: Wizard Spells per Day (8th)
              highest-spell-level: Wizard Highest Spell Level
              spell-level: 8
    do:
      - id: cast
        cast: wizard-prepared-8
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
        caster-level: query-wizard-caster-level
        query-params:
          class: spellcasting/wizard
          ability-for: spellcasting-ability-for/wizard
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
  - id: wizard-spells-9
    name: "Wizard Spells (9th)"
    tags: [action]
    decks:
      - id: wizard-prepared-9
        name: "Prepared (9th)"
        capacity:
          - tag: [spell-level/sorcerer-wizard-0, spell-level/sorcerer-wizard-1, spell-level/sorcerer-wizard-2, spell-level/sorcerer-wizard-3, spell-level/sorcerer-wizard-4, spell-level/sorcerer-wizard-5, spell-level/sorcerer-wizard-6, spell-level/sorcerer-wizard-7, spell-level/sorcerer-wizard-8, spell-level/sorcerer-wizard-9]
            from-query: query-spellbooks-at-hand
            from-deck: recorded-spells
            value: query-spells-per-day
            query-params:
              class: spellcasting/wizard
              ability-for: spellcasting-ability-for/wizard
              spells-per-day: Wizard Spells per Day (9th)
              highest-spell-level: Wizard Highest Spell Level
              spell-level: 9
    do:
      - id: cast
        cast: wizard-prepared-9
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
        caster-level: query-wizard-caster-level
        query-params:
          class: spellcasting/wizard
          ability-for: spellcasting-ability-for/wizard
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
---

# Wizard

_Class_

![[rangoric-art/pictures/class-default.png|300]]

- **Hit Die** d6
- **[[rangoric-srd/rules/Base Attack Bonus|Attack Bonus]]** 1/2
- **[[rangoric-srd/rules/Saving Throws|Good Saves]]** Will
- **Skill Points** 2 + Int
- **Alignment** Any

Beyond the veil of the mundane hide the secrets of absolute power. The works of beings beyond mortals, the legends of realms where gods and spirits tread, the lore of creations both wondrous and terrible—such mysteries call to those with the ambition and the intellect to rise above the common folk to grasp true might. Such is the path of the wizard. These shrewd magic-users seek, collect, and covet esoteric knowledge, drawing on cultic arts to work wonders beyond the abilities of mere mortals. While some might choose a particular field of magical study and become masters of such powers, others embrace versatility, reveling in the unbounded wonders of all magic. In either case, wizards prove a cunning and potent lot, capable of smiting their foes, empowering their allies, and shaping the world to their every desire.

**Role**: While universalist wizards might study to prepare themselves for any manner of danger, specialist wizards research schools of magic that make them exceptionally skilled within a specific focus. Yet no matter their specialty, all wizards are masters of the impossible and can aid their allies in overcoming any danger.

## Class Skills

The wizard’s class skills (and the key ability for each skill) are [[rangoric-srd/skills/Acrobatics|Acrobatics]] (Dex), [[rangoric-srd/skills/Alchemy|Alchemy]] (Int), [[rangoric-srd/skills/Engineering|Engineering]] (Int), all [[rangoric-srd/skills/Knowledge|Knowledge skills]] (Int), and [[rangoric-srd/skills/Mysticism|Mysticism]] (Int).

**Table: Wizard** ^table-the-wizard

| Level | Special                                             | Spells per Day: 0 | Spells per Day: 1st | Spells per Day: 2nd | Spells per Day: 3rd | Spells per Day: 4th | Spells per Day: 5th | Spells per Day: 6th | Spells per Day: 7th | Spells per Day: 8th | Spells per Day: 9th |
| ----- | --------------------------------------------------- | ----------------- | ------------------- | ------------------- | ------------------- | ------------------- | ------------------- | ------------------- | ------------------- | ------------------- | ------------------- |
| 1st   | Arcane bond, arcane school, cantrips, Scribe Scroll | 3                 | 1                   | —                   | —                   | —                   | —                   | —                   | —                   | —                   | —                   |
| 2nd   | —                                                   | 4                 | 2                   | —                   | —                   | —                   | —                   | —                   | —                   | —                   | —                   |
| 3rd   | —                                                   | 4                 | 2                   | 1                   | —                   | —                   | —                   | —                   | —                   | —                   | —                   |
| 4th   | —                                                   | 4                 | 3                   | 2                   | —                   | —                   | —                   | —                   | —                   | —                   | —                   |
| 5th   | Bonus feat                                          | 4                 | 3                   | 2                   | 1                   | —                   | —                   | —                   | —                   | —                   | —                   |
| 6th   | —                                                   | 4                 | 3                   | 3                   | 2                   | —                   | —                   | —                   | —                   | —                   | —                   |
| 7th   | —                                                   | 4                 | 4                   | 3                   | 2                   | 1                   | —                   | —                   | —                   | —                   | —                   |
| 8th   | —                                                   | 4                 | 4                   | 3                   | 3                   | 2                   | —                   | —                   | —                   | —                   | —                   |
| 9th   | —                                                   | 4                 | 4                   | 4                   | 3                   | 2                   | 1                   | —                   | —                   | —                   | —                   |
| 10th  | Bonus feat                                          | 4                 | 4                   | 4                   | 3                   | 3                   | 2                   | —                   | —                   | —                   | —                   |
| 11th  | —                                                   | 4                 | 4                   | 4                   | 4                   | 3                   | 2                   | 1                   | —                   | —                   | —                   |
| 12th  | —                                                   | 4                 | 4                   | 4                   | 4                   | 3                   | 3                   | 2                   | —                   | —                   | —                   |
| 13th  | —                                                   | 4                 | 4                   | 4                   | 4                   | 4                   | 3                   | 2                   | 1                   | —                   | —                   |
| 14th  | —                                                   | 4                 | 4                   | 4                   | 4                   | 4                   | 3                   | 3                   | 2                   | —                   | —                   |
| 15th  | Bonus feat                                          | 4                 | 4                   | 4                   | 4                   | 4                   | 4                   | 3                   | 2                   | 1                   | —                   |
| 16th  | —                                                   | 4                 | 4                   | 4                   | 4                   | 4                   | 4                   | 3                   | 3                   | 2                   | —                   |
| 17th  | —                                                   | 4                 | 4                   | 4                   | 4                   | 4                   | 4                   | 4                   | 3                   | 2                   | 1                   |
| 18th  | —                                                   | 4                 | 4                   | 4                   | 4                   | 4                   | 4                   | 4                   | 3                   | 3                   | 2                   |
| 19th  | —                                                   | 4                 | 4                   | 4                   | 4                   | 4                   | 4                   | 4                   | 4                   | 3                   | 3                   |
| 20th  | Bonus feat                                          | 4                 | 4                   | 4                   | 4                   | 4                   | 4                   | 4                   | 4                   | 4                   | 4                   |

## Class Features

All of the following are class features of the wizard.

**Weapon and Armor Proficiency**: Wizards are proficient with the club, dagger, heavy crossbow, light crossbow, and quarterstaff, but not with any type of armor or shield. Armor of any type interferes with a wizard’s movements, which can cause her spells with somatic components to fail.

**Spells**: A wizard casts arcane spells which are drawn from the [[rangoric-srd/spells/Sorcerer and Wizards Spell List|sorcerer/ wizard spell list]]. A wizard must choose and prepare her spells ahead of time (see below). ^wizard-spells

To learn, prepare, or cast a spell, the wizard must have an Intelligence score equal to at least 10 + the spell level. The attack bonus of a wizard’s spell is the spell level + the wizard’s Intelligence modifier.

Like other spellcasters, a wizard can cast only a certain number of spells of each spell level per day. Her base daily spell allotment is given on Table: The Wizard. In addition, she receives bonus spells per day if she has a high Intelligence score.

Unlike a bard or sorcerer, a wizard may know any number of spells. She must choose and prepare her spells ahead of time by getting a good night’s sleep and spending 1 hour studying her spellbook. While studying, the wizard decides which spells to prepare.

**Bonus Languages**: A wizard may substitute Draconic for one of the bonus languages available to the character because of her ancestry. ^wizard-bonus-languages

**Arcane Bond (Sp)**: At 1st level, wizards form a powerful bond with an object or a creature. This bond can take one of two forms: a familiar or a bonded object. A familiar is a magical pet that enhances the wizard's skills and senses and can aid her in magic, while a bonded object is an item a wizard can use to cast additional spells or to serve as a magical item. Once a wizard makes this choice, it is permanent and cannot be changed. Rules for bonded objects are given below; a familiar is gained with the rules in [[rangoric-srd/class-options/familiars/Familiars|Familiars]]. ^wizard-arcane-bond

Wizards who select a bonded object begin play with one at no cost. Objects that are the subject of an arcane bond must fall into one of the following categories: amulet, ring, staff, wand, or weapon. These objects are always masterwork quality. Weapons acquired at 1st level are not made of any special material. If the object is an amulet or ring, it must be worn to have effect, while staves, wands, and weapons must be held in one hand. If a wizard attempts to cast a spell without her bonded object worn or in hand, she must make a [[rangoric-srd/rules/Concentration (Check)|concentration]] check or lose the spell. The DC for this check is equal to 20 + the spell's level. If the object is a ring or amulet, it occupies the ring or neck slot accordingly.

A bonded object can be used once per day to cast any one spell that the wizard has in her spellbook and is capable of casting, even if the spell is not prepared. This spell is treated like any other spell cast by the wizard, including casting time, duration, and other effects dependent on the wizard's level. This spell cannot be modified by metamagic feats or other abilities. The bonded object cannot be used to cast spells from the wizard's opposition schools (see Arcane School, below).

A wizard can add additional magic abilities to her bonded object as if she has the required item creation feats and if she meets the level prerequisites of the feat. For example, a wizard with a bonded dagger must be at least 5th level to add magic abilities to the dagger (see the [[rangoric-srd/feats/Craft Magic Arms and Armor|Craft Magic Arms and Armor]] feat). If the bonded object is a wand, it loses its wand abilities when its last charge is consumed, but it is not destroyed and it retains all of its bonded object properties and can be used to craft a new wand. The magic properties of a bonded object, including any magic abilities added to the object, only function for the wizard who owns it. If a bonded object's owner dies, or the item is replaced, the object reverts to being an ordinary masterwork item of the appropriate type.

If a bonded object is damaged, it is restored to full hit points the next time the wizard prepares her spells. If the object of an arcane bond is lost or destroyed, it can be replaced after 1 week in a special ritual that costs 200 gp per wizard level plus the cost of the masterwork item. This ritual takes 8 hours to complete. Items replaced in this way do not possess any of the additional enchantments of the previous bonded item. A wizard can designate an existing magic item as her bonded item. This functions in the same way as replacing a lost or destroyed item except that the new magic item retains its abilities while gaining the benefits and drawbacks of becoming a bonded item. ^wizard-familiar

**Arcane School**: At 1st level, a wizard chooses an arcane school, or takes the universalist school; see Arcane School, below. ^wizard-arcane-school-feature

**Cantrips**: Wizards can prepare a number of cantrips, or 0-level spells, each day, as noted on Table: Wizard under “Spells per Day.” These spells are cast like any other spell, but they are not expended when cast and may be used again. A wizard can prepare a cantrip from an opposition school, but it uses up two of her available slots (see Arcane School, below). ^wizard-cantrips

**Scribe Scroll**: At 1st level, a wizard gains [[rangoric-srd/feats/Scribe Scroll|Scribe Scroll]] as a bonus feat. ^wizard-scribe-scroll

**Bonus Feats**: At 5th, 10th, 15th, and 20th level, a wizard gains a bonus feat. At each such opportunity, she can choose a metamagic feat, an item creation feat, or Spell Mastery. The wizard must still meet all prerequisites for a bonus feat, including caster level minimums. ^wizard-bonus-feats

These bonus feats are in addition to the feat that a character of any class gets from advancing levels. The wizard is not limited to the categories of [[rangoric-srd/feats/Feats Item Creation|item creation feats]], [[rangoric-srd/feats/Feats Metamagic|metamagic feats]], or [[rangoric-srd/feats/Spell Mastery|Spell Mastery]] when choosing these feats.

**Arcane Discoveries**: A wizard can take an arcane discovery in place of a bonus feat (or a regular feat), if she meets its level requirement. The discoveries: [[rangoric-srd/class-options/arcane-discoveries/Arcane Builder (Arcane Discovery)|arcane builder]], [[rangoric-srd/class-options/arcane-discoveries/Fast Study (Arcane Discovery)|fast study]], [[rangoric-srd/class-options/arcane-discoveries/Feral Speech (Arcane Discovery)|feral speech]], [[rangoric-srd/class-options/arcane-discoveries/Golem Constructor (Arcane Discovery)|golem constructor]], [[rangoric-srd/class-options/arcane-discoveries/Immortality (Arcane Discovery)|immortality]], [[rangoric-srd/class-options/arcane-discoveries/Multimorph (Arcane Discovery)|multimorph]], [[rangoric-srd/class-options/arcane-discoveries/Opposition Research (Arcane Discovery)|opposition research]], [[rangoric-srd/class-options/arcane-discoveries/Split Slot (Arcane Discovery)|split slot]], [[rangoric-srd/class-options/arcane-discoveries/True Name (Arcane Discovery)|true name]], [[rangoric-srd/class-options/arcane-discoveries/Staff-Like Wand (Arcane Discovery)|staff-like wand]] (see [[rangoric-srd/class-options/arcane-discoveries/Arcane Discoveries|Arcane Discoveries]]). ^wizard-arcane-discoveries

**Spellbooks**: A wizard must study her spellbook each day to prepare her spells. She cannot prepare any spell not recorded in her spellbook, except for _[[rangoric-srd/spells/Read Magic|read magic]]_, which all wizards can prepare from memory. ^wizard-spellbooks

A wizard begins play with a spellbook containing all 0-level wizard spells plus three 1st-level spells of your choice. For each point of Intelligence bonus the wizard has, the spellbook holds one additional 1st-level spell of your choice. At each new wizard level, she gains two new spells of any spell level or levels that she can cast (based on her new wizard level) for her spellbook. At any time, a wizard can also add spells found in other wizards’ spellbooks to her own.

**Archetypes**: A wizard can take one or more [[rangoric-srd/class-options/archetypes/Archetypes|archetypes]], which replace some of the class features above with others. The wizard’s archetypes, with what each replaces: ^wizard-archetypes

![[rangoric-srd/class-options/archetypes/Archetypes Index.base#Wizard]]

**Class Bonuses**: Members of some ancestries gain a [[rangoric-srd/ancestries/PC Ancestries#^class-bonuses|class bonus]] for each level they have in this class. The wizard’s class bonuses, by ancestry: ^wizard-class-bonuses

![[rangoric-srd/ancestries/class-bonuses/Class Bonuses.base#Wizard]]

### Arcane School

A wizard can choose to specialize in one school of magic, gaining additional spells and powers based on that school. This choice must be made at 1st level, and once made, it cannot be changed. A wizard that does not select a school receives the universalist school instead. ^wizard-arcane-school

A wizard that chooses to specialize in one school of magic must select two other schools as her opposition schools, representing knowledge sacrificed in one area of arcane lore to gain mastery in another. A wizard who prepares spells from her opposition schools must use two spell slots of that level to prepare the spell. For example, a wizard with evocation as an opposition school must expend two of her available 3rd-level spell slots to prepare a _[[rangoric-srd/spells/Fireball|fireball]]_. In addition, a specialist takes a –4 penalty on any skill checks made when crafting a magic item that has a spell from one of her opposition schools as a prerequisite. A universalist wizard can prepare spells from any school without restriction.

Each arcane school gives the wizard a number of school powers. In addition, specialist wizards receive an additional spell slot of each spell level she can cast, from 1st on up. Each day, a wizard can prepare a spell from her specialty school in that slot. This spell must be in the wizard's spellbook. A wizard can select a spell modified by a metamagic feat to prepare in her school slot, but it uses up a higher-level spell slot. Wizards with the universalist school do not receive a school slot.

A specialist also gains a +2 bonus on checks to learn the spells of her chosen school (see [[rangoric-srd/spells/Arcane Magic#Adding Spells to a Wizard’s Spellbook|Arcane Magic]]) and on Mysticism checks when dealing with a spell or effect from it, and takes a –5 penalty on Mysticism checks when dealing with a spell or effect from one of her opposition schools.

The eight schools of arcane magic are abjuration, conjuration, divination, enchantment, evocation, illusion, necromancy, and transmutation. Spells that do not fall into any of these schools are called universal spells; universal is not a school, so it can be neither a specialty nor an opposition school.

The schools and their powers, one note each: [[rangoric-srd/class-options/arcane-schools/Abjuration School|abjuration]], [[rangoric-srd/class-options/arcane-schools/Conjuration School|conjuration]], [[rangoric-srd/class-options/arcane-schools/Divination School|divination]], [[rangoric-srd/class-options/arcane-schools/Enchantment School|enchantment]], [[rangoric-srd/class-options/arcane-schools/Evocation School|evocation]], [[rangoric-srd/class-options/arcane-schools/Illusion School|illusion]], [[rangoric-srd/class-options/arcane-schools/Necromancy School|necromancy]], [[rangoric-srd/class-options/arcane-schools/Transmutation School|transmutation]], and the [[rangoric-srd/class-options/arcane-schools/Universalist School|universalist school]] (see [[rangoric-srd/class-options/arcane-schools/Arcane Schools|Arcane Schools]], which also lists the elemental and focused schools).

Star magic is also an arcane school, with its own rules for universalists and specialists; see [[rangoric-srd/rules/star magic/Star Magic#^wizardly-science|Star Magic]].

**Elemental Schools**: Instead of specializing in an arcane school, a wizard can choose to specialize in one of the elemental schools of magic. Like a normal arcane school, an elemental school grants a number of school powers and one bonus spell slot of each level the wizard can cast, from 1st on up. This bonus spell slot must be used to prepare a spell from the elemental school’s spell list. Unlike a normal arcane school, each elemental school requires the wizard to select her opposed element as his opposition school (_air_ opposes _earth_, _fire_ opposes _water_). She does not need to select a second opposition school. She must expend two spell slots to prepare a spell from her opposed elemental school as normal. ^wizard-elemental-schools

**Five Elements**: In some lands, scholars of magic insist that material things consist of five elements, not four: fire, earth, metal, water, and wood. Rather than directly opposing each other, these five elements counter and generate each other in a wheel-like formation: wood overcomes earth, earth overcomes water, water overcomes fire, fire overcomes metal, and metal overcomes wood. Some wizards specialize in the schools based on metal or wood. Like a normal arcane school, an elemental school grants a number of school powers and one bonus spell slot of each level the wizard can cast, from 1st on up. This bonus spell slot must be used to prepare a spell from the elemental school's spell list (see below). Unlike a normal arcane school, each elemental school requires the wizard to select his opposed element as his opposition school—in the case of the five-element system, he must choose the element that overcomes his element as his opposition element (so a metal elementalist must select fire as his opposition school because fire overcomes metal). He does not need to select a second opposition school. He must expend two spell slots to prepare a spell from his opposed elemental school as normal.

**Focused Schools**: A wizard who specializes in a school can instead choose a focused school of it: it works like that school, except that it replaces one or more of the school’s powers with its own, as each focused school notes. Opposition schools are chosen as normal. ^wizard-focused-schools

### Arcane Spells and Armor

Wizards and sorcerers do not know how to wear armor effectively. If desired, they can wear armor anyway (though they’ll be clumsy in it), or they can gain training in the proper use of armor (with the various Armor Proficiency feats—light, medium, and heavy—and the Shield Proficiency feat), or they can multiclass to add a class that grants them armor proficiency. Even if a wizard or sorcerer is wearing armor with which he or she is proficient, however, it might still interfere with spellcasting.

Armor restricts the complicated gestures that a wizards or sorcerer must make while casting any spell that has a somatic component (most do). The armor and shield descriptions list the arcane spell failure chance for different armors and shields.

By contrast, bards not only know how to wear light armor effectively, but they can also ignore the arcane spell failure chance for such armor. A bard wearing armor heavier than light or using any type of shield incurs the normal arcane spell failure chance, even if he becomes proficient with that armor.

If a spell doesn’t have a somatic component, an arcane spellcaster can cast it with no problem while wearing armor. Such spells can also be cast even if the caster’s hands are bound or if he or she is [[rangoric-srd/rules/conditions/Grappled (Condition)|grappling]] (although [[rangoric-srd/spells/Magic Overview#Concentration|Concentration]] checks still apply normally). Also, the metamagic feat [[rangoric-srd/feats/Still Spell|Still Spell]] allows a spellcaster to prepare or cast a spell at one spell level higher than normal without the somatic component. This also provides a way to cast a spell while wearing armor without risking arcane spell failure.
