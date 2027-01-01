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
pi-review: 2026-11-15
kind: "Class"
image: "[[rangoric-art/pictures/class-default.png]]"
cssclasses: [srd-card, srd-class]
decks:
  - id: investigator-spellcasting-level
    name: "Spellcasting"
    capacity:
      - tag: spellcasting/investigator
        value: 1
  - id: investigator-features
    name: "Class Features"
    cards: [hit-die-d8, bab-medium, fortitude-poor, reflex-good, will-good, skill-points-6, investigator-level-point]
  - id: investigator-talent-3
    name: "Investigator Talent"
    capacity:
      - tag: option-type/investigator-talent
        value: 1
      - tag: investigator-talent-level/5
        value: 0
      - tag: investigator-talent-level/7
        value: 0
      - tag: investigator-talent-level/9
        value: 0
      - tag: investigator-talent-level/11
        value: 0
      - tag: investigator-talent-level/13
        value: 0
      - tag: investigator-talent-level/15
        value: 0
      - tag: investigator-talent-level/17
        value: 0
      - tag: investigator-talent-level/19
        value: 0
  - id: investigator-talent-5
    name: "Investigator Talent"
    capacity:
      - tag: option-type/investigator-talent
        value: 1
      - tag: investigator-talent-level/7
        value: 0
      - tag: investigator-talent-level/9
        value: 0
      - tag: investigator-talent-level/11
        value: 0
      - tag: investigator-talent-level/13
        value: 0
      - tag: investigator-talent-level/15
        value: 0
      - tag: investigator-talent-level/17
        value: 0
      - tag: investigator-talent-level/19
        value: 0
  - id: investigator-talent-7
    name: "Investigator Talent"
    capacity:
      - tag: option-type/investigator-talent
        value: 1
      - tag: investigator-talent-level/9
        value: 0
      - tag: investigator-talent-level/11
        value: 0
      - tag: investigator-talent-level/13
        value: 0
      - tag: investigator-talent-level/15
        value: 0
      - tag: investigator-talent-level/17
        value: 0
      - tag: investigator-talent-level/19
        value: 0
  - id: investigator-talent-9
    name: "Investigator Talent"
    capacity:
      - tag: option-type/investigator-talent
        value: 1
      - tag: investigator-talent-level/11
        value: 0
      - tag: investigator-talent-level/13
        value: 0
      - tag: investigator-talent-level/15
        value: 0
      - tag: investigator-talent-level/17
        value: 0
      - tag: investigator-talent-level/19
        value: 0
  - id: investigator-talent-11
    name: "Investigator Talent"
    capacity:
      - tag: option-type/investigator-talent
        value: 1
      - tag: investigator-talent-level/13
        value: 0
      - tag: investigator-talent-level/15
        value: 0
      - tag: investigator-talent-level/17
        value: 0
      - tag: investigator-talent-level/19
        value: 0
  - id: investigator-talent-13
    name: "Investigator Talent"
    capacity:
      - tag: option-type/investigator-talent
        value: 1
      - tag: investigator-talent-level/15
        value: 0
      - tag: investigator-talent-level/17
        value: 0
      - tag: investigator-talent-level/19
        value: 0
  - id: investigator-talent-15
    name: "Investigator Talent"
    capacity:
      - tag: option-type/investigator-talent
        value: 1
      - tag: investigator-talent-level/17
        value: 0
      - tag: investigator-talent-level/19
        value: 0
  - id: investigator-talent-17
    name: "Investigator Talent"
    capacity:
      - tag: option-type/investigator-talent
        value: 1
      - tag: investigator-talent-level/19
        value: 0
  - id: investigator-talent-19
    name: "Investigator Talent"
    capacity:
      - tag: option-type/investigator-talent
        value: 1
cards:
  - id: investigator-spellcasting
    name: "Investigator Spellcasting"
    tags: [spellcasting, spellcasting/investigator, spellcasting-ability/intelligence, unique, abstract]
    effects:
      - on: Investigator Caster Level
        type: levels
        magnitude: 1
      - override: query-investigator-caster-level
      - override: query-investigator-caster-level-for
      - override: query-investigator-casts-spell-level
      - override: query-investigator-on-spell-list
  - id: query-investigator-caster-level
    name: "Investigator Caster Level"
    tags: [query]
    overrides: query-caster-level
    steps:
      - add-value: Investigator Caster Level
        best-of: [alchemical, competence, enhancement, inherent, insight, luck, morale, profane, sacred, trait]
        sum-of: [levels, ancestry, circumstance, untyped, penalty]
      - add-query: query-negative-level-penalty
      - at-least: 0
  - id: query-investigator-caster-level-for
    name: "Investigator Caster Level For"
    tags: [query]
    overrides: query-caster-level-for
    params: [casting]
    steps:
      - count-cards-by-tags: [spellcasting/investigator, $casting]
      - at-most: 1
      - multiply-query: query-investigator-caster-level
  - id: query-investigator-casts-spell-level
    name: "Investigator Casts Spell Level"
    tags: [query]
    overrides: query-casts-spell-level
    params: [casting, spell-level]
    steps:
      - count-cards-by-tags: [spellcasting/investigator, $casting]
      - at-most: 1
      - multiply-query: query-spell-level-reached
        query-params:
          highest-spell-level: Investigator Highest Spell Level
          lowest-spell-level: 1
          spell-level: $spell-level
      - multiply-query: query-spell-level-score-met
        query-params:
          class: spellcasting/investigator
          ability-for: spellcasting-ability-for/investigator
          spell-level: $spell-level
  - id: query-investigator-on-spell-list
    name: "Investigator On Spell List"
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
          class: spellcasting/investigator
          casting: $casting
  - id: investigator-spellcasting-1
    base: investigator-spellcasting
    name: "Investigator Spellcasting 1"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/investigator
        minimum: 1
    effects:
      - on: Investigator Highest Spell Level
        type: base
        magnitude: 1
      - on: Investigator Extracts per Day (1st)
        type: base
        magnitude: 1
  - id: investigator-spellcasting-2
    base: investigator-spellcasting
    name: "Investigator Spellcasting 2"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/investigator
        minimum: 1
    effects:
      - on: Investigator Extracts per Day (1st)
        type: base
        magnitude: 2
  - id: investigator-spellcasting-3
    base: investigator-spellcasting
    name: "Investigator Spellcasting 3"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/investigator
        minimum: 2
    effects:
      - on: Investigator Extracts per Day (1st)
        type: base
        magnitude: 3
  - id: investigator-spellcasting-4
    base: investigator-spellcasting
    name: "Investigator Spellcasting 4"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/investigator
        minimum: 3
    effects:
      - on: Investigator Highest Spell Level
        type: base
        magnitude: 2
      - on: Investigator Extracts per Day (2nd)
        type: base
        magnitude: 1
  - id: investigator-spellcasting-5
    base: investigator-spellcasting
    name: "Investigator Spellcasting 5"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/investigator
        minimum: 4
    effects:
      - on: Investigator Extracts per Day (1st)
        type: base
        magnitude: 4
      - on: Investigator Extracts per Day (2nd)
        type: base
        magnitude: 2
  - id: investigator-spellcasting-6
    base: investigator-spellcasting
    name: "Investigator Spellcasting 6"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/investigator
        minimum: 5
    effects:
      - on: Investigator Extracts per Day (2nd)
        type: base
        magnitude: 3
  - id: investigator-spellcasting-7
    base: investigator-spellcasting
    name: "Investigator Spellcasting 7"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/investigator
        minimum: 6
    effects:
      - on: Investigator Highest Spell Level
        type: base
        magnitude: 3
      - on: Investigator Extracts per Day (3rd)
        type: base
        magnitude: 1
  - id: investigator-spellcasting-8
    base: investigator-spellcasting
    name: "Investigator Spellcasting 8"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/investigator
        minimum: 7
    effects:
      - on: Investigator Extracts per Day (2nd)
        type: base
        magnitude: 4
      - on: Investigator Extracts per Day (3rd)
        type: base
        magnitude: 2
  - id: investigator-spellcasting-9
    base: investigator-spellcasting
    name: "Investigator Spellcasting 9"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/investigator
        minimum: 8
    effects:
      - on: Investigator Extracts per Day (1st)
        type: base
        magnitude: 5
      - on: Investigator Extracts per Day (3rd)
        type: base
        magnitude: 3
  - id: investigator-spellcasting-10
    base: investigator-spellcasting
    name: "Investigator Spellcasting 10"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/investigator
        minimum: 9
    effects:
      - on: Investigator Highest Spell Level
        type: base
        magnitude: 4
      - on: Investigator Extracts per Day (4th)
        type: base
        magnitude: 1
  - id: investigator-spellcasting-11
    base: investigator-spellcasting
    name: "Investigator Spellcasting 11"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/investigator
        minimum: 10
    effects:
      - on: Investigator Extracts per Day (3rd)
        type: base
        magnitude: 4
      - on: Investigator Extracts per Day (4th)
        type: base
        magnitude: 2
  - id: investigator-spellcasting-12
    base: investigator-spellcasting
    name: "Investigator Spellcasting 12"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/investigator
        minimum: 11
    effects:
      - on: Investigator Extracts per Day (2nd)
        type: base
        magnitude: 5
      - on: Investigator Extracts per Day (4th)
        type: base
        magnitude: 3
  - id: investigator-spellcasting-13
    base: investigator-spellcasting
    name: "Investigator Spellcasting 13"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/investigator
        minimum: 12
    effects:
      - on: Investigator Highest Spell Level
        type: base
        magnitude: 5
      - on: Investigator Extracts per Day (5th)
        type: base
        magnitude: 1
  - id: investigator-spellcasting-14
    base: investigator-spellcasting
    name: "Investigator Spellcasting 14"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/investigator
        minimum: 13
    effects:
      - on: Investigator Extracts per Day (4th)
        type: base
        magnitude: 4
      - on: Investigator Extracts per Day (5th)
        type: base
        magnitude: 2
  - id: investigator-spellcasting-15
    base: investigator-spellcasting
    name: "Investigator Spellcasting 15"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/investigator
        minimum: 14
    effects:
      - on: Investigator Extracts per Day (3rd)
        type: base
        magnitude: 5
      - on: Investigator Extracts per Day (5th)
        type: base
        magnitude: 3
  - id: investigator-spellcasting-16
    base: investigator-spellcasting
    name: "Investigator Spellcasting 16"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/investigator
        minimum: 15
    effects:
      - on: Investigator Highest Spell Level
        type: base
        magnitude: 6
      - on: Investigator Extracts per Day (6th)
        type: base
        magnitude: 1
  - id: investigator-spellcasting-17
    base: investigator-spellcasting
    name: "Investigator Spellcasting 17"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/investigator
        minimum: 16
    effects:
      - on: Investigator Extracts per Day (5th)
        type: base
        magnitude: 4
      - on: Investigator Extracts per Day (6th)
        type: base
        magnitude: 2
  - id: investigator-spellcasting-18
    base: investigator-spellcasting
    name: "Investigator Spellcasting 18"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/investigator
        minimum: 17
    effects:
      - on: Investigator Extracts per Day (4th)
        type: base
        magnitude: 5
      - on: Investigator Extracts per Day (6th)
        type: base
        magnitude: 3
  - id: investigator-spellcasting-19
    base: investigator-spellcasting
    name: "Investigator Spellcasting 19"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/investigator
        minimum: 18
    effects:
      - on: Investigator Extracts per Day (5th)
        type: base
        magnitude: 5
      - on: Investigator Extracts per Day (6th)
        type: base
        magnitude: 4
  - id: investigator-spellcasting-20
    base: investigator-spellcasting
    name: "Investigator Spellcasting 20"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/investigator
        minimum: 19
    effects:
      - on: Investigator Extracts per Day (6th)
        type: base
        magnitude: 5
  - id: investigator-level-0
    name: "Investigator"
    tags: [class-level, class-level/investigator, level-slot, abstract, unique]
    decks: [investigator-features, investigator-spellcasting-level]
  - id: investigator-level-1
    base: investigator-level-0
    name: "Investigator 1"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/investigator
        maximum: 0
        as-of: levels
    decks:
      - id: investigator-features
        cards: [reflex-good-bonus, will-good-bonus, investigator-alchemy, investigator-inspiration, investigator-trapfinding]
      - id: investigator-class-skills
        name: "Class Skills"
        cards: [class-skill-acrobatics, class-skill-alchemy, class-skill-arcana, class-skill-athletics, class-skill-deception, class-skill-dungeoneering, class-skill-emulation, class-skill-engineering, class-skill-escape-artist, class-skill-fieldcraft, class-skill-imitation, class-skill-intimidation, class-skill-investigation, class-skill-medicine, class-skill-mysticism, class-skill-nature, class-skill-perception, class-skill-persuasion, class-skill-sense-motive, class-skill-sleight-of-hand, class-skill-society, class-skill-stealth, class-skill-theology]
      - id: proficiencies
        name: "Proficiencies"
        cards: [simple-weapon-proficiency, weapon-proficiency-hand-crossbow, weapon-proficiency-rapier, weapon-proficiency-sap, weapon-proficiency-shortbow, weapon-proficiency-short-sword, weapon-proficiency-sword-cane, armor-proficiency-light]
  - id: investigator-level-2
    base: investigator-level-0
    name: "Investigator 2"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/investigator
        minimum: 1
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/investigator
        maximum: 1
        as-of: levels
    decks:
      - id: investigator-features
        cards: [investigator-poison-lore, investigator-poison-resistance]
  - id: investigator-level-3
    base: investigator-level-0
    name: "Investigator 3"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/investigator
        minimum: 2
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/investigator
        maximum: 2
        as-of: levels
    decks:
      - investigator-talent-3
      - id: investigator-features
        cards: [investigator-keen-recollection, investigator-trap-sense-point]
  - id: investigator-level-4
    base: investigator-level-0
    name: "Investigator 4"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/investigator
        minimum: 3
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/investigator
        maximum: 3
        as-of: levels
    decks:
      - id: investigator-features
        cards: [investigator-studied-combat, investigator-studied-strike-die, investigator-swift-alchemy]
  - id: investigator-level-5
    base: investigator-level-0
    name: "Investigator 5"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/investigator
        minimum: 4
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/investigator
        maximum: 4
        as-of: levels
    decks:
      - investigator-talent-5
  - id: investigator-level-6
    base: investigator-level-0
    name: "Investigator 6"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/investigator
        minimum: 5
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/investigator
        maximum: 5
        as-of: levels
    decks:
      - id: investigator-features
        cards: [investigator-studied-strike-die, investigator-trap-sense-point]
  - id: investigator-level-7
    base: investigator-level-0
    name: "Investigator 7"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/investigator
        minimum: 6
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/investigator
        maximum: 6
        as-of: levels
    decks:
      - investigator-talent-7
  - id: investigator-level-8
    base: investigator-level-0
    name: "Investigator 8"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/investigator
        minimum: 7
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/investigator
        maximum: 7
        as-of: levels
    decks:
      - id: investigator-features
        cards: [investigator-studied-strike-die]
  - id: investigator-level-9
    base: investigator-level-0
    name: "Investigator 9"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/investigator
        minimum: 8
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/investigator
        maximum: 8
        as-of: levels
    decks:
      - investigator-talent-9
      - id: investigator-features
        cards: [investigator-trap-sense-point]
  - id: investigator-level-10
    base: investigator-level-0
    name: "Investigator 10"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/investigator
        minimum: 9
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/investigator
        maximum: 9
        as-of: levels
    decks:
      - id: investigator-features
        cards: [investigator-studied-strike-die]
  - id: investigator-level-11
    base: investigator-level-0
    name: "Investigator 11"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/investigator
        minimum: 10
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/investigator
        maximum: 10
        as-of: levels
    decks:
      - investigator-talent-11
      - id: investigator-features
        cards: [investigator-poison-immunity]
  - id: investigator-level-12
    base: investigator-level-0
    name: "Investigator 12"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/investigator
        minimum: 11
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/investigator
        maximum: 11
        as-of: levels
    decks:
      - id: investigator-features
        cards: [investigator-studied-strike-die, investigator-trap-sense-point]
  - id: investigator-level-13
    base: investigator-level-0
    name: "Investigator 13"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/investigator
        minimum: 12
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/investigator
        maximum: 12
        as-of: levels
    decks:
      - investigator-talent-13
  - id: investigator-level-14
    base: investigator-level-0
    name: "Investigator 14"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/investigator
        minimum: 13
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/investigator
        maximum: 13
        as-of: levels
    decks:
      - id: investigator-features
        cards: [investigator-studied-strike-die]
  - id: investigator-level-15
    base: investigator-level-0
    name: "Investigator 15"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/investigator
        minimum: 14
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/investigator
        maximum: 14
        as-of: levels
    decks:
      - investigator-talent-15
      - id: investigator-features
        cards: [investigator-trap-sense-point]
  - id: investigator-level-16
    base: investigator-level-0
    name: "Investigator 16"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/investigator
        minimum: 15
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/investigator
        maximum: 15
        as-of: levels
    decks:
      - id: investigator-features
        cards: [investigator-studied-strike-die]
  - id: investigator-level-17
    base: investigator-level-0
    name: "Investigator 17"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/investigator
        minimum: 16
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/investigator
        maximum: 16
        as-of: levels
    decks:
      - investigator-talent-17
  - id: investigator-level-18
    base: investigator-level-0
    name: "Investigator 18"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/investigator
        minimum: 17
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/investigator
        maximum: 17
        as-of: levels
    decks:
      - id: investigator-features
        cards: [investigator-studied-strike-die, investigator-trap-sense-point]
  - id: investigator-level-19
    base: investigator-level-0
    name: "Investigator 19"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/investigator
        minimum: 18
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/investigator
        maximum: 18
        as-of: levels
    decks:
      - investigator-talent-19
  - id: investigator-level-20
    base: investigator-level-0
    name: "Investigator 20"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/investigator
        minimum: 19
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/investigator
        maximum: 19
        as-of: levels
    decks:
      - id: investigator-features
        cards: [investigator-studied-strike-die, investigator-true-inspiration]
  - id: investigator-level-point
    name: "Investigator Level +1"
    on: Investigator Level
    type: levels
    magnitude: 1
  - id: query-investigator-level
    name: "Investigator Level"
    tags: [query]
    steps:
      - add-value: Investigator Level
        sum-of: [levels]
  - id: investigator-alchemy
    name: "Alchemy"
    effects:
      - on: Alchemy to make alchemical items
        type: competence
        magnitude: 1
        conditional-when-query: query-investigator-level
        conditional-minimum: 1
      - on: Alchemy to make alchemical items
        type: competence
        magnitude: 2
        conditional-when-query: query-investigator-level
        conditional-minimum: 2
      - on: Alchemy to make alchemical items
        type: competence
        magnitude: 3
        conditional-when-query: query-investigator-level
        conditional-minimum: 3
      - on: Alchemy to make alchemical items
        type: competence
        magnitude: 4
        conditional-when-query: query-investigator-level
        conditional-minimum: 4
      - on: Alchemy to make alchemical items
        type: competence
        magnitude: 5
        conditional-when-query: query-investigator-level
        conditional-minimum: 5
      - on: Alchemy to make alchemical items
        type: competence
        magnitude: 6
        conditional-when-query: query-investigator-level
        conditional-minimum: 6
      - on: Alchemy to make alchemical items
        type: competence
        magnitude: 7
        conditional-when-query: query-investigator-level
        conditional-minimum: 7
      - on: Alchemy to make alchemical items
        type: competence
        magnitude: 8
        conditional-when-query: query-investigator-level
        conditional-minimum: 8
      - on: Alchemy to make alchemical items
        type: competence
        magnitude: 9
        conditional-when-query: query-investigator-level
        conditional-minimum: 9
      - on: Alchemy to make alchemical items
        type: competence
        magnitude: 10
        conditional-when-query: query-investigator-level
        conditional-minimum: 10
      - on: Alchemy to make alchemical items
        type: competence
        magnitude: 11
        conditional-when-query: query-investigator-level
        conditional-minimum: 11
      - on: Alchemy to make alchemical items
        type: competence
        magnitude: 12
        conditional-when-query: query-investigator-level
        conditional-minimum: 12
      - on: Alchemy to make alchemical items
        type: competence
        magnitude: 13
        conditional-when-query: query-investigator-level
        conditional-minimum: 13
      - on: Alchemy to make alchemical items
        type: competence
        magnitude: 14
        conditional-when-query: query-investigator-level
        conditional-minimum: 14
      - on: Alchemy to make alchemical items
        type: competence
        magnitude: 15
        conditional-when-query: query-investigator-level
        conditional-minimum: 15
      - on: Alchemy to make alchemical items
        type: competence
        magnitude: 16
        conditional-when-query: query-investigator-level
        conditional-minimum: 16
      - on: Alchemy to make alchemical items
        type: competence
        magnitude: 17
        conditional-when-query: query-investigator-level
        conditional-minimum: 17
      - on: Alchemy to make alchemical items
        type: competence
        magnitude: 18
        conditional-when-query: query-investigator-level
        conditional-minimum: 18
      - on: Alchemy to make alchemical items
        type: competence
        magnitude: 19
        conditional-when-query: query-investigator-level
        conditional-minimum: 19
      - on: Alchemy to make alchemical items
        type: competence
        magnitude: 20
        conditional-when-query: query-investigator-level
        conditional-minimum: 20
  - id: investigator-inspiration
    name: "Inspiration"
    tags: [inspiration-pool]
    scalars:
      - id: uses-spent
        max: query-investigator-inspiration
  - id: query-investigator-inspiration
    name: "Inspiration per Day"
    tags: [query]
    steps:
      - add-query: query-investigator-level
      - divide: 2
      - add-query: query-intelligence-modifier
      - at-least: 1
      - add-value: Inspiration Uses
        sum-of: [untyped]
  - id: query-inspiration-pool
    name: "Inspiration Pools"
    tags: [query]
    steps:
      - count-cards-by-tags: inspiration-pool
  - id: investigator-trapfinding
    name: "Trapfinding"
    effects:
      - on: Trapfinding
        type: base
        magnitude: 1
      - on: Investigation to find traps
        type: untyped
        magnitude: 1
        conditional-when-query: query-investigator-level
        conditional-minimum: 1
      - on: Investigation to find traps
        type: untyped
        magnitude: 1
        conditional-when-query: query-investigator-level
        conditional-minimum: 4
      - on: Investigation to find traps
        type: untyped
        magnitude: 1
        conditional-when-query: query-investigator-level
        conditional-minimum: 6
      - on: Investigation to find traps
        type: untyped
        magnitude: 1
        conditional-when-query: query-investigator-level
        conditional-minimum: 8
      - on: Investigation to find traps
        type: untyped
        magnitude: 1
        conditional-when-query: query-investigator-level
        conditional-minimum: 10
      - on: Investigation to find traps
        type: untyped
        magnitude: 1
        conditional-when-query: query-investigator-level
        conditional-minimum: 12
      - on: Investigation to find traps
        type: untyped
        magnitude: 1
        conditional-when-query: query-investigator-level
        conditional-minimum: 14
      - on: Investigation to find traps
        type: untyped
        magnitude: 1
        conditional-when-query: query-investigator-level
        conditional-minimum: 16
      - on: Investigation to find traps
        type: untyped
        magnitude: 1
        conditional-when-query: query-investigator-level
        conditional-minimum: 18
      - on: Investigation to find traps
        type: untyped
        magnitude: 1
        conditional-when-query: query-investigator-level
        conditional-minimum: 20
      - on: Engineering
        type: untyped
        magnitude: 1
        conditional-when-query: query-investigator-level
        conditional-minimum: 1
      - on: Engineering
        type: untyped
        magnitude: 1
        conditional-when-query: query-investigator-level
        conditional-minimum: 4
      - on: Engineering
        type: untyped
        magnitude: 1
        conditional-when-query: query-investigator-level
        conditional-minimum: 6
      - on: Engineering
        type: untyped
        magnitude: 1
        conditional-when-query: query-investigator-level
        conditional-minimum: 8
      - on: Engineering
        type: untyped
        magnitude: 1
        conditional-when-query: query-investigator-level
        conditional-minimum: 10
      - on: Engineering
        type: untyped
        magnitude: 1
        conditional-when-query: query-investigator-level
        conditional-minimum: 12
      - on: Engineering
        type: untyped
        magnitude: 1
        conditional-when-query: query-investigator-level
        conditional-minimum: 14
      - on: Engineering
        type: untyped
        magnitude: 1
        conditional-when-query: query-investigator-level
        conditional-minimum: 16
      - on: Engineering
        type: untyped
        magnitude: 1
        conditional-when-query: query-investigator-level
        conditional-minimum: 18
      - on: Engineering
        type: untyped
        magnitude: 1
        conditional-when-query: query-investigator-level
        conditional-minimum: 20
      - on: Sleight of Hand to open locks
        type: untyped
        magnitude: 1
        conditional-when-query: query-investigator-level
        conditional-minimum: 1
      - on: Sleight of Hand to open locks
        type: untyped
        magnitude: 1
        conditional-when-query: query-investigator-level
        conditional-minimum: 4
      - on: Sleight of Hand to open locks
        type: untyped
        magnitude: 1
        conditional-when-query: query-investigator-level
        conditional-minimum: 6
      - on: Sleight of Hand to open locks
        type: untyped
        magnitude: 1
        conditional-when-query: query-investigator-level
        conditional-minimum: 8
      - on: Sleight of Hand to open locks
        type: untyped
        magnitude: 1
        conditional-when-query: query-investigator-level
        conditional-minimum: 10
      - on: Sleight of Hand to open locks
        type: untyped
        magnitude: 1
        conditional-when-query: query-investigator-level
        conditional-minimum: 12
      - on: Sleight of Hand to open locks
        type: untyped
        magnitude: 1
        conditional-when-query: query-investigator-level
        conditional-minimum: 14
      - on: Sleight of Hand to open locks
        type: untyped
        magnitude: 1
        conditional-when-query: query-investigator-level
        conditional-minimum: 16
      - on: Sleight of Hand to open locks
        type: untyped
        magnitude: 1
        conditional-when-query: query-investigator-level
        conditional-minimum: 18
      - on: Sleight of Hand to open locks
        type: untyped
        magnitude: 1
        conditional-when-query: query-investigator-level
        conditional-minimum: 20
  - id: investigator-poison-lore
    name: "Poison Lore"
    tags: [poison-use/class]
  - id: investigator-poison-resistance
    name: "Poison Resistance"
  - id: investigator-keen-recollection
    name: "Keen Recollection"
    effects:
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
  - id: investigator-trap-sense-point
    name: "Trap Sense +1"
    on: Trap Sense
    type: levels
    magnitude: 1
  - id: investigator-studied-combat
    name: "Studied Combat"
  - id: investigator-studied-strike-die
    name: "Studied Strike +1d6"
    on: Studied Strike Dice
    type: levels
    magnitude: 1
  - id: query-studied-strike-dice
    name: "Studied Strike Dice"
    tags: [query]
    steps:
      - add-value: Studied Strike Dice
        sum-of: [levels]
  - id: investigator-swift-alchemy
    name: "Swift Alchemy"
  - id: investigator-poison-immunity
    name: "Poison Immunity"
    on: Poison Immunity
    type: base
    magnitude: 1
  - id: investigator-true-inspiration
    name: "True Inspiration"
  - id: query-investigator-talent-level-5
    name: "Investigator Talents of 5th Level"
    tags: [query]
    steps:
      - add-query: query-investigator-level
      - subtract: 4
      - at-least: 0
      - at-most: 1
  - id: query-investigator-talent-level-7
    name: "Investigator Talents of 7th Level"
    tags: [query]
    steps:
      - add-query: query-investigator-level
      - subtract: 6
      - at-least: 0
      - at-most: 1
  - id: query-investigator-talent-level-9
    name: "Investigator Talents of 9th Level"
    tags: [query]
    steps:
      - add-query: query-investigator-level
      - subtract: 8
      - at-least: 0
      - at-most: 1
  - id: query-investigator-talent-level-11
    name: "Investigator Talents of 11th Level"
    tags: [query]
    steps:
      - add-query: query-investigator-level
      - subtract: 10
      - at-least: 0
      - at-most: 1
  - id: query-investigator-talent-level-13
    name: "Investigator Talents of 13th Level"
    tags: [query]
    steps:
      - add-query: query-investigator-level
      - subtract: 12
      - at-least: 0
      - at-most: 1
  - id: query-investigator-talent-level-15
    name: "Investigator Talents of 15th Level"
    tags: [query]
    steps:
      - add-query: query-investigator-level
      - subtract: 14
      - at-least: 0
      - at-most: 1
  - id: query-investigator-talent-level-17
    name: "Investigator Talents of 17th Level"
    tags: [query]
    steps:
      - add-query: query-investigator-level
      - subtract: 16
      - at-least: 0
      - at-most: 1
  - id: query-investigator-talent-level-19
    name: "Investigator Talents of 19th Level"
    tags: [query]
    steps:
      - add-query: query-investigator-level
      - subtract: 18
      - at-least: 0
      - at-most: 1
---

# Investigator

_Class_

![[rangoric-art/pictures/class-default.png|300]]

- **Hit Die** d8
- **[[rangoric-srd/rules/Base Attack Bonus|Attack Bonus]]** 3/4
- **[[rangoric-srd/rules/Saving Throws|Good Saves]]** Reflex, Will
- **Skill Points** 6 + Int
- **Alignment** Any

Whether on the trail of a fugitive, a long-lost treasure trove, or a criminal mastermind, investigators are motivated by an intense curiosity about the world and use knowledge of it as a weapon. Mixing gumption and learnedness into a personal alchemy of daring, investigators are full of surprises. Observing the world around them, they gain valuable knowledge about the situation they're in, process that information using inspiration and deduction, and cut to the quick of the matter in unexpected ways. Investigators are always evaluating situations they encounter, sizing up potential foes, and looking out for secret dangers, all while using their vast knowledge and powers of perception to find solutions to the most perplexing problems.

**Role**: Investigators live to solve mysteries and find inventive ways to get out of jams. They serve as advisors and support for their adventuring parties, but can take center stage when knowledge and cunning are needed. No slouches in battle, they know how to make surprise attacks and use inspiration to bring those attacks home.

**Parent Classes**: [[rangoric-srd/classes/Alchemist|Alchemist]] and [[rangoric-srd/classes/Rogue|rogue]].

## Class Skills

The investigator’s class skills (and the key ability for each skill) are [[rangoric-srd/skills/Acrobatics|Acrobatics]] (Dex), [[rangoric-srd/skills/Alchemy|Alchemy]] (Int), [[rangoric-srd/skills/Arcana|Arcana]] (Int), [[rangoric-srd/skills/Athletics|Athletics]] (Str), [[rangoric-srd/skills/Deception|Deception]] (Cha), [[rangoric-srd/skills/Dungeoneering|Dungeoneering]] (Int), [[rangoric-srd/skills/Emulation|Emulation]] (Cha), [[rangoric-srd/skills/Engineering|Engineering]] (Int), [[rangoric-srd/skills/Escape Artist|Escape Artist]] (Dex), [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] (Wis), [[rangoric-srd/skills/Imitation|Imitation]] (Int), [[rangoric-srd/skills/Intimidation|Intimidation]] (Cha), [[rangoric-srd/skills/Investigation|Investigation]] (Int), [[rangoric-srd/skills/Medicine|Medicine]] (Int), [[rangoric-srd/skills/Mysticism|Mysticism]] (Int), [[rangoric-srd/skills/Nature|Nature]] (Int), [[rangoric-srd/skills/Perception|Perception]] (Wis), [[rangoric-srd/skills/Persuasion|Persuasion]] (Cha), [[rangoric-srd/skills/Sense Motive|Sense Motive]] (Wis), [[rangoric-srd/skills/Sleight of Hand|Sleight of Hand]] (Dex), [[rangoric-srd/skills/Society|Society]] (Int), [[rangoric-srd/skills/Stealth|Stealth]] (Dex), and [[rangoric-srd/skills/Theology|Theology]] (Int).

**Table: The Investigator** ^table-the-investigator

| Level | Special                                               | Extracts per Day: 1st | Extracts per Day: 2nd | Extracts per Day: 3rd | Extracts per Day: 4th | Extracts per Day: 5th | Extracts per Day: 6th |
| ----- | ----------------------------------------------------- | --------------------- | --------------------- | --------------------- | --------------------- | --------------------- | --------------------- |
| 1st   | Alchemy, inspiration, trapfinding                     | 1                     | —                     | —                     | —                     | —                     | —                     |
| 2nd   | Poison lore, poison resistance +2                     | 2                     | —                     | —                     | —                     | —                     | —                     |
| 3rd   | Investigator talent, keen recollection, trap sense +1 | 3                     | —                     | —                     | —                     | —                     | —                     |
| 4th   | Studied combat, studied strike +1d6, swift alchemy    | 3                     | 1                     | —                     | —                     | —                     | —                     |
| 5th   | Investigator talent, poison resistance +4             | 4                     | 2                     | —                     | —                     | —                     | —                     |
| 6th   | Studied strike +2d6, trap sense +2                    | 4                     | 3                     | —                     | —                     | —                     | —                     |
| 7th   | Investigator talent                                   | 4                     | 3                     | 1                     | —                     | —                     | —                     |
| 8th   | Poison resistance +6, studied strike +3d6             | 4                     | 4                     | 2                     | —                     | —                     | —                     |
| 9th   | Investigator talent, trap sense +3                    | 5                     | 4                     | 3                     | —                     | —                     | —                     |
| 10th  | Studied strike +4d6                                   | 5                     | 4                     | 3                     | 1                     | —                     | —                     |
| 11th  | Investigator talent, poison immunity                  | 5                     | 4                     | 4                     | 2                     | —                     | —                     |
| 12th  | Studied strike +5d6, trap sense +4                    | 5                     | 5                     | 4                     | 3                     | —                     | —                     |
| 13th  | Investigator talent                                   | 5                     | 5                     | 4                     | 3                     | 1                     | —                     |
| 14th  | Studied strike +6d6                                   | 5                     | 5                     | 4                     | 4                     | 2                     | —                     |
| 15th  | Investigator talent, trap sense +5                    | 5                     | 5                     | 5                     | 4                     | 3                     | —                     |
| 16th  | Studied strike +7d6                                   | 5                     | 5                     | 5                     | 4                     | 3                     | 1                     |
| 17th  | Investigator talent                                   | 5                     | 5                     | 5                     | 4                     | 4                     | 2                     |
| 18th  | Studied strike +8d6, trap sense +6                    | 5                     | 5                     | 5                     | 5                     | 4                     | 3                     |
| 19th  | Investigator talent                                   | 5                     | 5                     | 5                     | 5                     | 5                     | 4                     |
| 20th  | Studied strike +9d6, true inspiration                 | 5                     | 5                     | 5                     | 5                     | 5                     | 5                     |

## Class Features

All of the following are class features of the investigator.

**Weapon and Armor Proficiency**: Investigators are proficient with simple weapons, plus the hand crossbow, rapier, sap, shortbow, short sword, and sword cane. They are proficient in light armors, but not shields. ^investigator-proficiency

**Alchemy (Su)**: Investigators are highly trained in the creation of mundane alchemical substances and magical potionlike extracts. An investigator creates and drinks extracts as an [[rangoric-srd/classes/Alchemist|alchemist]] does, using the [[rangoric-srd/spells/Alchemist Formula List|alchemist formula list]]: the alchemist’s [[rangoric-srd/classes/Alchemist#^alchemist-alchemy|Alchemy]] rules below are his, reading “investigator” for “alchemist” and his investigator level for the alchemist level. ^investigator-alchemy

![[rangoric-srd/classes/Alchemist#^alchemist-alchemy-2]]

![[rangoric-srd/classes/Alchemist#^alchemist-alchemy-4]]

![[rangoric-srd/classes/Alchemist#^alchemist-alchemy-5]]

![[rangoric-srd/classes/Alchemist#^alchemist-alchemy-6]]

![[rangoric-srd/classes/Alchemist#^alchemist-alchemy-7]]

![[rangoric-srd/classes/Alchemist#^alchemist-alchemy-8]]

![[rangoric-srd/classes/Alchemist#^alchemist-alchemy-9]]

![[rangoric-srd/classes/Alchemist#^alchemist-alchemy-10]]

His base daily allotment of extracts is given on [[rangoric-srd/classes/Investigator#^table-the-investigator|Table: The Investigator]], not the alchemist’s. A formula book costs as much as a spellbook. An investigator can also learn formulae from another investigator’s or an alchemist’s formula book (and vice versa). ^investigator-alchemy-2

**Inspiration (Ex)**: An investigator is beyond knowledgeable and skilled—he also possesses keen powers of observation and deduction that far surpass the abilities of others. An investigator typically uses these powers to aid in their investigations, but can also use these flashes of inspiration in other situations. ^investigator-inspiration

An investigator has the ability to augment skill checks and ability checks through his brilliant inspiration. The investigator has an inspiration pool equal to 1/2 his investigator level + his Intelligence modifier (minimum 1). An investigator’s inspiration pool refreshes each day, typically after he gets a restful night’s sleep. As a free action, he can expend one use of inspiration from his pool to add 1d6 to the result of that check, including any on which he takes 10 or 20. This choice is made after the check is rolled and before the results are revealed. An investigator can only use inspiration once per check or roll. The investigator can use inspiration on any [[rangoric-srd/skills/Knowledge|Knowledge skill]] checks (Arcana included) or [[rangoric-srd/skills/Linguistics|Linguistics]] checks without expending a use of inspiration, provided he’s trained in the skill. ^investigator-inspiration-2

Inspiration can also be used on attack rolls and defenses, at the cost of expending two uses of inspiration each time from the investigator’s pool. In the case of a defense, using inspiration is an immediate action rather than a free action, and the inspiration die adds to that defense against one attack. ^investigator-inspiration-3

**Trapfinding**: An investigator adds 1/2 his level to [[rangoric-srd/skills/Investigation|Investigation]] checks made to locate traps, to [[rangoric-srd/skills/Engineering|Engineering]] checks, and to [[rangoric-srd/skills/Sleight of Hand|Sleight of Hand]] checks made to open locks (minimum 1). An investigator can use Engineering to disarm magical traps. ^investigator-trapfinding

**Poison Lore (Ex)**: An investigator has a deep understanding and appreciation for poisons. At 2nd level, he has [[rangoric-srd/rules/Afflictions#^poison-use|poison use]]. If the investigator spends 1 minute physically examining the poison, he can attempt a [[rangoric-srd/skills/Nature|Nature]] check to identify any natural [[rangoric-srd/rules/Afflictions#Poison|poison]] or [[rangoric-srd/skills/Arcana|Arcana]] check to identify any magical poison (DC = 10 + the poison’s attack bonus). Lastly, once a poison is identified, he can spend 1 minute and attempt an [[rangoric-srd/skills/Alchemy|Alchemy]] check (DC = 10 + the poison’s attack bonus) to neutralize 1 dose of the poison. Success renders the dose harmless. The investigator has no chance of accidentally poisoning himself when examining or attempting to neutralize a poison. ^investigator-poison-lore

**Poison Resistance (Ex)**: At 2nd level, an investigator gains a +2 bonus on all defenses against [[rangoric-srd/rules/Afflictions#Poison|poison]]. This bonus increases to +4 at 5th level, and to +6 at 8th level. At 11th level, the investigator becomes completely immune to poison. ^investigator-poison-resistance

**Investigator Talent (Ex)**: At 3rd level and every 2 levels thereafter, an investigator gains an investigator talent. Except where otherwise noted, each investigator talent can only be selected once. ^investigator-investigator-talent

Investigator talents marked with an asterisk (\*) add effects to an investigator’s studied combat or studied strike. Only one of these talents can be applied to an individual attack, but the decision can be made when the damage is dealt. ^investigator-investigator-talent-2

The talents are listed in [[rangoric-srd/class-options/investigator-talents/Investigator Talents|Investigator Talents]], one note each: 30, grouped by minimum level, 8 of them marked \* (studied combat and studied strike talents). Through the [[rangoric-srd/class-options/investigator-talents/Alchemist Discovery (Investigator Talent)|alchemist discovery]] and [[rangoric-srd/class-options/investigator-talents/Rogue Talent (Investigator Talent)|rogue talent]] talents, an investigator can take some [[rangoric-srd/class-options/discoveries/Discoveries|alchemist discoveries]] and [[rangoric-srd/class-options/rogue-talents/Rogue Talents|rogue talents]] instead.

**Keen Recollection**: At 3rd level, an investigator can attempt all [[rangoric-srd/skills/Knowledge|Knowledge skills]] checks untrained. ^investigator-keen-recollection

**Trap Sense (Ex)**: At 3rd level, an investigator gains an intuitive sense that alerts him to danger from traps, granting him a +1 bonus on Reflex Defense against traps and a +1 dodge bonus to AC against attacks by traps. At 6th level and every 3 levels thereafter, these bonuses increase by 1 (to a maximum of +6 at 18th level). ^investigator-trap-sense

**Studied Combat (Ex)**: With a keen eye and calculating mind, an investigator can assess the mettle of his opponent to take advantage of gaps in talent and training. At 4th level, an investigator can use a move action to study a single enemy that he can see. Upon doing so, he adds 1/2 his investigator level as an insight bonus on melee attack rolls and as a bonus on damage rolls against the creature. This effect lasts for a number of rounds equal to his Intelligence modifier (minimum 1) or until he deals damage with a studied strike, whichever comes first. The bonus on damage rolls is precision damage, and is not multiplied on a critical hit. ^investigator-studied-combat

An investigator can only have one target of studied combat at a time, and once a creature has become the target of an investigator’s studied combat, he cannot become the target of the same investigator’s studied combat again for 24 hours unless the investigator expends one use of inspiration when taking the move action to use this ability. ^investigator-studied-combat-2

**Studied Strike (Ex)**: At 4th level, an investigator can choose to make a studied strike against the target of his studied combat as a free action, upon successfully hitting his studied target with a melee attack, to deal additional damage. The damage is 1d6 at 4th level, and increases by 1d6 for every 2 levels thereafter (to a maximum of 9d6 at 20th level). The damage of studied strike is precision damage and is not multiplied on a critical hit; creatures that are immune to sneak attacks are also immune to studied strike. ^investigator-studied-strike

If the investigator’s attack used a weapon that deals nonlethal damage (like a sap, whip, or an unarmed strike), he may choose to have the additional damage from studied strike be nonlethal damage instead of lethal damage. If the investigator chose to make an attack with a lethal weapon instead deal nonlethal damage (with the usual –4 penalty), the studied strike damage may also deal nonlethal damage. ^investigator-studied-strike-2

The investigator must be able to see the target well enough to pick out a vital spot and must be able to reach such a spot. An investigator cannot use studied strike against a creature with concealment. ^investigator-studied-strike-3

**Swift Alchemy (Ex)**: At 4th level, an investigator can create alchemical items with astounding speed. It takes an investigator half the normal amount of time to create alchemical items. He can also apply poison to a weapon as a move action instead of a standard action. ^investigator-swift-alchemy

**True Inspiration (Ex)**: At 20th level, an investigator can use inspiration on all skill checks—even ones he isn’t trained in—and all ability checks without spending inspiration. ^investigator-true-inspiration

In addition, whenever he expends inspiration on an ability check, attack roll, defense, or skill check, he adds 2d6 rather than 1d6 to the result. Some talents can affect this. If using the [[rangoric-srd/class-options/investigator-talents/Amazing Inspiration (Investigator Talent)|amazing inspiration]] investigator talent, he rolls 2d8 instead. If using this with [[rangoric-srd/class-options/investigator-talents/Empathy (Ex, Su) (Investigator Talent)|empathy]], [[rangoric-srd/class-options/investigator-talents/Tenacious Inspiration (Investigator Talent)|tenacious inspiration]], [[rangoric-srd/class-options/investigator-talents/Underworld Inspiration (Investigator Talent)|underworld inspiration]], or a similar talent, he rolls two sets of inspiration dice and uses the higher of the two results. ^investigator-true-inspiration-2

**Archetypes**: An investigator can take one or more [[rangoric-srd/class-options/archetypes/Archetypes|archetypes]], which replace some of the class features above with others. The investigator’s archetypes, with what each replaces: ^investigator-archetypes

![[rangoric-srd/class-options/archetypes/Archetypes Index.base#Investigator]]

**Class Bonuses**: Members of some ancestries gain a [[rangoric-srd/ancestries/PC Ancestries#^class-bonuses|class bonus]] for each level they have in this class. The investigator’s class bonuses, by ancestry: ^investigator-class-bonuses

![[rangoric-srd/ancestries/class-bonuses/Class Bonuses.base#Investigator]]
