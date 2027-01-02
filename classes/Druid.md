---
srd-type: "class"
section: "Classes"
alignment: "Neutral good, lawful neutral, neutral, chaotic neutral, or neutral evil"
hit-die: "d8"
bab: medium
fort: good
ref: poor
will: good
skill-points: "4 + Int modifier"
status: draft
pi-review: 2026-11-23
kind: "Class"
image: "[[rangoric-art/pictures/class-druid.png]]"
cssclasses: [srd-card, srd-class]
decks:
  - id: druid-spellcasting-level
    name: "Spellcasting"
    capacity:
      - tag: spellcasting/druid
        value: 1
  - id: druid-features
    name: "Class Features"
    cards: [hit-die-d8, bab-medium, fortitude-good, reflex-poor, will-good, skill-points-4, druid-level-point]
  - id: druid-spell-levels
    name: "Spell Levels"
    cards: [druid-spells-0, druid-spells-1, druid-spells-2, druid-spells-3, druid-spells-4, druid-spells-5, druid-spells-6, druid-spells-7, druid-spells-8, druid-spells-9]
cards:
  - id: druid-bonus-languages
    name: "Bonus Languages"
    on: Bonus Language Option
    type: base
    magnitude: 1
    for: language-sylvan
  - id: query-no-forbidden-armor # 1 with no metal armor worn and no shield but wooden ones, else 0: druid and shifter
    name: "Not in Metal Armor or a Nonwooden Shield"
    tags: [query]
    steps:
      - count-cards-by-tags: [shield, material/wood]
      - multiply: -1
      - count-cards-by-tags: shield
      - count-cards-by-tags: [armor, material/metal]
      - at-most: 1
      - multiply: -1
      - add: 1
  - id: query-druid-casting-armor # 1 unless she has a druid level and wears forbidden armor: a nymph's druid casting without druid levels keeps no armor rule
    name: "Not in Metal Armor or a Nonwooden Shield, or No Druid Level"
    tags: [query]
    steps:
      - count-cards-by-tags: class-level/druid
      - at-most: 1
      - multiply: -1
      - add: 1
      - add-query: query-no-forbidden-armor
      - at-most: 1
  - id: druid-spellcasting
    name: "Druid Spellcasting"
    applies-when-query: query-druid-casting-armor
    tags: [spellcasting, spellcasting/druid, spellcasting-ability/wisdom, spell-type/divine, unique, abstract]
    effects:
      - on: Druid Caster Level
        type: levels
        magnitude: 1
      - override: query-druid-caster-level
      - override: query-druid-caster-level-for
      - override: query-druid-casts-spell-level
      - override: query-druid-on-spell-list
  - id: query-druid-caster-level
    name: "Druid Caster Level"
    tags: [query]
    overrides: query-caster-level
    steps:
      - add-value: [Druid Caster Level, Caster Level]
        best-of: [alchemical, competence, enhancement, inherent, insight, luck, morale, profane, sacred, trait]
        sum-of: [levels, ancestry, circumstance, untyped, penalty]
      - add-query: query-negative-level-penalty
      - at-least: 0
  - id: query-druid-caster-level-for
    name: "Druid Caster Level For"
    tags: [query]
    overrides: query-caster-level-for
    params: [casting]
    steps:
      - count-cards-by-tags: [spellcasting/druid, $casting]
      - at-most: 1
      - multiply-query: query-druid-caster-level
  - id: query-druid-casts-spell-level
    name: "Druid Casts Spell Level"
    tags: [query]
    overrides: query-casts-spell-level
    params: [casting, spell-level]
    steps:
      - count-cards-by-tags: [spellcasting/druid, $casting]
      - at-most: 1
      - multiply-query: query-spell-level-reached
        query-params:
          highest-spell-level: Druid Highest Spell Level
          lowest-spell-level: 0
          spell-level: $spell-level
      - multiply-query: query-spell-level-score-met
        query-params:
          class: spellcasting/druid
          ability-for: spellcasting-ability-for/druid
          spell-level: $spell-level
  - id: query-druid-on-spell-list
    name: "Druid On Spell List"
    tags: [query]
    overrides: query-on-spell-list
    params: [casting]
    steps:
      - count-subject-tags: spell-level/druid-0
      - count-subject-tags: spell-level/druid-1
      - count-subject-tags: spell-level/druid-2
      - count-subject-tags: spell-level/druid-3
      - count-subject-tags: spell-level/druid-4
      - count-subject-tags: spell-level/druid-5
      - count-subject-tags: spell-level/druid-6
      - count-subject-tags: spell-level/druid-7
      - count-subject-tags: spell-level/druid-8
      - count-subject-tags: spell-level/druid-9
      - at-most: 1
      - multiply-query: query-druid-casts-as
        query-params:
          casting: $casting
  - id: query-druid-rows # her druid spellcasting rows, also while armor switches them off: it stops her casting and takes nothing off her list
    name: "Druid Spellcasting Rows"
    tags: [query]
    include-carried: true
    find:
      - cards-by-tags: spellcasting/druid
  - id: query-druid-casts-as # 1 when those rows carry `casting`
    name: "Druid Casts As"
    tags: [query]
    params: [casting]
    within: query-druid-rows
    steps:
      - count-cards-by-tags: $casting
      - at-most: 1
  - id: druid-spellcasting-1 # asks for no druid level: a nymph casts as a druid without one (classes/Nymph (Ancestry Class)), and every deck that takes a druid row says whose it is
    base: druid-spellcasting
    name: "Druid Spellcasting 1"
    decks: [druid-spell-levels]
    effects:
      - on: Druid Highest Spell Level
        type: base
        magnitude: 1
      - on: Druid Spells per Day (0)
        type: base
        magnitude: 3
      - on: Druid Spells per Day (1st)
        type: base
        magnitude: 1
  - id: druid-spellcasting-2
    base: druid-spellcasting
    name: "Druid Spellcasting 2"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/druid
        minimum: 1
    effects:
      - on: Druid Spells per Day (0)
        type: base
        magnitude: 4
      - on: Druid Spells per Day (1st)
        type: base
        magnitude: 2
  - id: druid-spellcasting-3
    base: druid-spellcasting
    name: "Druid Spellcasting 3"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/druid
        minimum: 2
    effects:
      - on: Druid Highest Spell Level
        type: base
        magnitude: 2
      - on: Druid Spells per Day (2nd)
        type: base
        magnitude: 1
  - id: druid-spellcasting-4
    base: druid-spellcasting
    name: "Druid Spellcasting 4"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/druid
        minimum: 3
    effects:
      - on: Druid Spells per Day (0)
        type: base
        magnitude: 5
      - on: Druid Spells per Day (1st)
        type: base
        magnitude: 3
      - on: Druid Spells per Day (2nd)
        type: base
        magnitude: 2
  - id: druid-spellcasting-5
    base: druid-spellcasting
    name: "Druid Spellcasting 5"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/druid
        minimum: 4
    effects:
      - on: Druid Highest Spell Level
        type: base
        magnitude: 3
      - on: Druid Spells per Day (3rd)
        type: base
        magnitude: 1
  - id: druid-spellcasting-6
    base: druid-spellcasting
    name: "Druid Spellcasting 6"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/druid
        minimum: 5
    effects:
      - on: Druid Spells per Day (2nd)
        type: base
        magnitude: 3
      - on: Druid Spells per Day (3rd)
        type: base
        magnitude: 2
  - id: druid-spellcasting-7
    base: druid-spellcasting
    name: "Druid Spellcasting 7"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/druid
        minimum: 6
    effects:
      - on: Druid Highest Spell Level
        type: base
        magnitude: 4
      - on: Druid Spells per Day (0)
        type: base
        magnitude: 6
      - on: Druid Spells per Day (1st)
        type: base
        magnitude: 4
      - on: Druid Spells per Day (4th)
        type: base
        magnitude: 1
  - id: druid-spellcasting-8
    base: druid-spellcasting
    name: "Druid Spellcasting 8"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/druid
        minimum: 7
    effects:
      - on: Druid Spells per Day (3rd)
        type: base
        magnitude: 3
      - on: Druid Spells per Day (4th)
        type: base
        magnitude: 2
  - id: druid-spellcasting-9
    base: druid-spellcasting
    name: "Druid Spellcasting 9"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/druid
        minimum: 8
    effects:
      - on: Druid Highest Spell Level
        type: base
        magnitude: 5
      - on: Druid Spells per Day (2nd)
        type: base
        magnitude: 4
      - on: Druid Spells per Day (5th)
        type: base
        magnitude: 1
  - id: druid-spellcasting-10
    base: druid-spellcasting
    name: "Druid Spellcasting 10"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/druid
        minimum: 9
    effects:
      - on: Druid Spells per Day (4th)
        type: base
        magnitude: 3
      - on: Druid Spells per Day (5th)
        type: base
        magnitude: 2
  - id: druid-spellcasting-11
    base: druid-spellcasting
    name: "Druid Spellcasting 11"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/druid
        minimum: 10
    effects:
      - on: Druid Highest Spell Level
        type: base
        magnitude: 6
      - on: Druid Spells per Day (1st)
        type: base
        magnitude: 5
      - on: Druid Spells per Day (3rd)
        type: base
        magnitude: 4
      - on: Druid Spells per Day (6th)
        type: base
        magnitude: 1
  - id: druid-spellcasting-12
    base: druid-spellcasting
    name: "Druid Spellcasting 12"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/druid
        minimum: 11
    effects:
      - on: Druid Spells per Day (5th)
        type: base
        magnitude: 3
      - on: Druid Spells per Day (6th)
        type: base
        magnitude: 2
  - id: druid-spellcasting-13
    base: druid-spellcasting
    name: "Druid Spellcasting 13"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/druid
        minimum: 12
    effects:
      - on: Druid Highest Spell Level
        type: base
        magnitude: 7
      - on: Druid Spells per Day (2nd)
        type: base
        magnitude: 5
      - on: Druid Spells per Day (4th)
        type: base
        magnitude: 4
      - on: Druid Spells per Day (7th)
        type: base
        magnitude: 1
  - id: druid-spellcasting-14
    base: druid-spellcasting
    name: "Druid Spellcasting 14"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/druid
        minimum: 13
    effects:
      - on: Druid Spells per Day (6th)
        type: base
        magnitude: 3
      - on: Druid Spells per Day (7th)
        type: base
        magnitude: 2
  - id: druid-spellcasting-15
    base: druid-spellcasting
    name: "Druid Spellcasting 15"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/druid
        minimum: 14
    effects:
      - on: Druid Highest Spell Level
        type: base
        magnitude: 8
      - on: Druid Spells per Day (3rd)
        type: base
        magnitude: 5
      - on: Druid Spells per Day (5th)
        type: base
        magnitude: 4
      - on: Druid Spells per Day (8th)
        type: base
        magnitude: 1
  - id: druid-spellcasting-16
    base: druid-spellcasting
    name: "Druid Spellcasting 16"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/druid
        minimum: 15
    effects:
      - on: Druid Spells per Day (7th)
        type: base
        magnitude: 3
      - on: Druid Spells per Day (8th)
        type: base
        magnitude: 2
  - id: druid-spellcasting-17
    base: druid-spellcasting
    name: "Druid Spellcasting 17"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/druid
        minimum: 16
    effects:
      - on: Druid Highest Spell Level
        type: base
        magnitude: 9
      - on: Druid Spells per Day (4th)
        type: base
        magnitude: 5
      - on: Druid Spells per Day (6th)
        type: base
        magnitude: 4
      - on: Druid Spells per Day (9th)
        type: base
        magnitude: 1
  - id: druid-spellcasting-18
    base: druid-spellcasting
    name: "Druid Spellcasting 18"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/druid
        minimum: 17
    effects:
      - on: Druid Spells per Day (8th)
        type: base
        magnitude: 3
      - on: Druid Spells per Day (9th)
        type: base
        magnitude: 2
  - id: druid-spellcasting-19
    base: druid-spellcasting
    name: "Druid Spellcasting 19"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/druid
        minimum: 18
    effects:
      - on: Druid Spells per Day (5th)
        type: base
        magnitude: 5
      - on: Druid Spells per Day (7th)
        type: base
        magnitude: 4
      - on: Druid Spells per Day (9th)
        type: base
        magnitude: 3
  - id: druid-spellcasting-20
    base: druid-spellcasting
    name: "Druid Spellcasting 20"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/druid
        minimum: 19
    effects:
      - on: Druid Spells per Day (8th)
        type: base
        magnitude: 4
      - on: Druid Spells per Day (9th)
        type: base
        magnitude: 4
  - id: druid-level-0
    name: "Druid"
    tags: [class-level, class-level/druid, level-slot, abstract, unique]
    effects:
      - override: query-druid-on-spell-list # on her rows too, for a nymph with no druid level: armor switches the rows off only beside a druid level
    decks: [druid-features, druid-spellcasting-level]
  - id: druid-level-1
    base: druid-level-0
    name: "Druid 1"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/druid
        maximum: 0
        as-of: levels
    decks:
      - id: druid-features
        cards: [fortitude-good-bonus, will-good-bonus, druid-bonus-languages, druid-nature-bond, druid-nature-sense, druid-orisons, druid-spontaneous-casting, druid-wild-empathy]
      - id: druid-class-skills
        name: "Class Skills"
        cards: [class-skill-acrobatics, class-skill-alchemy, class-skill-arcana, class-skill-athletics, class-skill-fieldcraft, class-skill-investigation, class-skill-medicine, class-skill-mysticism, class-skill-nature, class-skill-perception, class-skill-persuasion, class-skill-society]
      - id: proficiencies
        name: "Proficiencies"
        cards: [weapon-proficiency-club, weapon-proficiency-dagger, weapon-proficiency-dart, weapon-proficiency-quarterstaff, weapon-proficiency-scimitar, weapon-proficiency-scythe, weapon-proficiency-sickle, weapon-proficiency-shortspear, weapon-proficiency-sling, weapon-proficiency-spear, armor-proficiency-light, armor-proficiency-medium, shield-proficiency]
      - id: languages
        name: "Languages"
        cards: [language-druidic]
  - id: druid-level-2
    base: druid-level-0
    name: "Druid 2"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/druid
        minimum: 1
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/druid
        maximum: 1
        as-of: levels
    decks:
      - id: druid-features
        cards: [druid-woodland-stride]
  - id: druid-level-3
    base: druid-level-0
    name: "Druid 3"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/druid
        minimum: 2
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/druid
        maximum: 2
        as-of: levels
    decks:
      - id: druid-features
        cards: [druid-trackless-step]
  - id: druid-level-4
    base: druid-level-0
    name: "Druid 4"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/druid
        minimum: 3
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/druid
        maximum: 3
        as-of: levels
    decks:
      - id: druid-features
        cards: [druid-resist-natures-lure, druid-wild-shape]
  - id: druid-level-5
    base: druid-level-0
    name: "Druid 5"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/druid
        minimum: 4
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/druid
        maximum: 4
        as-of: levels
  - id: druid-level-6
    base: druid-level-0
    name: "Druid 6"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/druid
        minimum: 5
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/druid
        maximum: 5
        as-of: levels
  - id: druid-level-7
    base: druid-level-0
    name: "Druid 7"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/druid
        minimum: 6
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/druid
        maximum: 6
        as-of: levels
  - id: druid-level-8
    base: druid-level-0
    name: "Druid 8"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/druid
        minimum: 7
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/druid
        maximum: 7
        as-of: levels
  - id: druid-level-9
    base: druid-level-0
    name: "Druid 9"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/druid
        minimum: 8
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/druid
        maximum: 8
        as-of: levels
    decks:
      - id: druid-features
        cards: [druid-venom-immunity]
  - id: druid-level-10
    base: druid-level-0
    name: "Druid 10"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/druid
        minimum: 9
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/druid
        maximum: 9
        as-of: levels
  - id: druid-level-11
    base: druid-level-0
    name: "Druid 11"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/druid
        minimum: 10
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/druid
        maximum: 10
        as-of: levels
  - id: druid-level-12
    base: druid-level-0
    name: "Druid 12"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/druid
        minimum: 11
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/druid
        maximum: 11
        as-of: levels
  - id: druid-level-13
    base: druid-level-0
    name: "Druid 13"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/druid
        minimum: 12
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/druid
        maximum: 12
        as-of: levels
    decks:
      - id: druid-features
        cards: [druid-a-thousand-faces]
  - id: druid-level-14
    base: druid-level-0
    name: "Druid 14"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/druid
        minimum: 13
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/druid
        maximum: 13
        as-of: levels
  - id: druid-level-15
    base: druid-level-0
    name: "Druid 15"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/druid
        minimum: 14
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/druid
        maximum: 14
        as-of: levels
    decks:
      - id: druid-features
        cards: [druid-timeless-body]
  - id: druid-level-16
    base: druid-level-0
    name: "Druid 16"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/druid
        minimum: 15
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/druid
        maximum: 15
        as-of: levels
  - id: druid-level-17
    base: druid-level-0
    name: "Druid 17"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/druid
        minimum: 16
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/druid
        maximum: 16
        as-of: levels
  - id: druid-level-18
    base: druid-level-0
    name: "Druid 18"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/druid
        minimum: 17
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/druid
        maximum: 17
        as-of: levels
  - id: druid-level-19
    base: druid-level-0
    name: "Druid 19"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/druid
        minimum: 18
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/druid
        maximum: 18
        as-of: levels
  - id: druid-level-20
    base: druid-level-0
    name: "Druid 20"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/druid
        minimum: 19
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/druid
        maximum: 19
        as-of: levels
    decks:
      - id: druid-features
        cards: [druid-wild-shape-at-will]
  - id: druid-level-point
    name: "Druid Level +1"
    on: Druid Level
    type: levels
    magnitude: 1
  - id: query-druid-level
    name: "Druid Level"
    tags: [query]
    steps:
      - add-value: Druid Level
        sum-of: [levels]
  - id: druid-nature-bond
    name: "Nature Bond"
    decks:
      - id: druid-nature-bond-form
        name: "Bond"
        capacity:
          - tag: druid-choice/nature-bond
            value: 1
  - id: druid-nature-bond-domain
    name: "Domain"
    applies-when-query: query-no-forbidden-armor
    tags: [druid-choice/nature-bond]
    on: Druid Domain Slots
    type: base
    magnitude: 1
    decks:
      - id: druid-nature-bond-domain-choice
        name: "Domain"
        capacity:
          - tag: druid-domain
            value: 1
  - id: druid-nature-bond-animal-companion
    name: "Animal Companion"
    tags: [druid-choice/nature-bond]
    on: Animal Companion Link
    type: base
    magnitude: 1
  - id: query-animal-companion-link
    name: "Animal Companion Link"
    tags: [query]
    steps:
      - add-value: Animal Companion Link
        best-of: [base]
      - at-most: 1
  - id: query-animal-companion-link-bonus
    name: "Animal Companion Link Bonus"
    tags: [query]
    steps:
      - add-query: query-animal-companion-link
      - multiply: 4
  - id: query-wild-empathy-animal-companion
    name: "Wild Empathy with an animal companion"
    tags: [query]
    steps:
      - add-value: [Wild Empathy, Wild Empathy with an animal companion]
        best-of: [competence, insight, trait]
        sum-of: [ancestry, circumstance, untyped, penalty]
      - add-query: query-wild-empathy-level
      - add-query: query-charisma-modifier
      - add-query: query-animal-companion-link-bonus
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: query-wild-empathy-animal-companion-by-animal-handling
    name: "Wild Empathy with an animal companion (Animal Handling)"
    tags: [query]
    overrides: query-wild-empathy-animal-companion
    steps:
      - add-query: query-skill-animal-handling-animal-companion
  - id: query-domain-level-druid
    name: "Domain Level (Druid)"
    tags: [query]
    steps:
      - count-cards-by-template: druid-nature-bond-domain
      - multiply-query: query-druid-level
  - id: query-druid-domain-slots
    name: "Druid Domain Slots"
    tags: [query]
    params: [spell-level]
    steps:
      - add-value: Druid Domain Slots
        best-of: [base]
      - multiply-query: query-bonus-spells-apply
        query-params:
          highest-spell-level: Druid Highest Spell Level
          spell-level: $spell-level
  - id: druid-nature-sense
    name: "Nature Sense"
    effects:
      - on: Nature
        type: untyped
        magnitude: 2
      - on: Fieldcraft
        type: untyped
        magnitude: 2
  - id: druid-orisons
    name: "Orisons"
    applies-when-query: query-no-forbidden-armor
  - id: druid-spontaneous-casting
    name: "Spontaneous Casting"
    applies-when-query: query-no-forbidden-armor
  - id: druid-wild-empathy
    name: "Wild Empathy"
    effects:
      - override: query-wild-empathy-by-animal-handling
      - override: query-wild-empathy-animal-companion-by-animal-handling
  - id: query-wild-empathy-level-druid
    name: "Wild Empathy Level (Druid)"
    tags: [query]
    steps:
      - count-cards-by-template: druid-wild-empathy
      - multiply-query: query-druid-level
  - id: query-wild-empathy-level
    name: "Wild Empathy Level"
    tags: [query]
    steps:
      - add-query: query-wild-empathy-level-druid
      - add-query: query-wild-empathy-level-ranger
      - add-query: query-wild-empathy-level-shifter
      - add-query: query-wild-empathy-level-hunter
      - add-query: query-wild-empathy-level-order-of-the-beast
  - id: query-has-wild-empathy
    name: "Has Wild Empathy"
    tags: [query]
    steps:
      - add-query: query-wild-empathy-level
      - at-most: 1
  - id: query-wild-empathy
    name: "Wild Empathy"
    tags: [query]
    steps:
      - add-value: Wild Empathy
        best-of: [competence, insight, trait]
        sum-of: [ancestry, circumstance, untyped, penalty]
      - add-query: query-wild-empathy-level
      - add-query: query-charisma-modifier
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: query-wild-empathy-by-animal-handling
    name: "Wild Empathy (Animal Handling)"
    tags: [query]
    overrides: query-wild-empathy
    steps:
      - add-query: query-skill-animal-handling
  - id: query-wild-empathy-magical-beast
    name: "Wild Empathy with a magical beast"
    tags: [query]
    steps:
      - add-query: query-wild-empathy
      - subtract: 4
  - id: query-wild-empathy-on-vermin
    name: "Wild Empathy On Vermin"
    tags: [query]
    steps:
      - add-value: Wild Empathy On Vermin
        best-of: [base]
      - at-most: 1
      - multiply-query: query-has-wild-empathy
  - id: druid-woodland-stride
    name: "Woodland Stride"
  - id: druid-trackless-step
    name: "Trackless Step"
  - id: druid-resist-natures-lure
    name: "Resist Nature’s Lure"
  - id: druid-wild-shape
    name: "Wild Shape"
    applies-when-query: query-no-forbidden-armor
    scalars:
      - id: uses-spent
        max: query-druid-wild-shape-uses
  - id: query-druid-wild-shape-uses
    name: "Wild Shape Uses"
    tags: [query]
    steps:
      - add-query: query-druid-level
      - divide: 2
      - subtract: 1
      - at-least: 0
      - at-most: 8
  - id: druid-wild-shape-at-will
    name: "Wild Shape (At Will)"
    applies-when-query: query-no-forbidden-armor
  - id: druid-venom-immunity
    name: "Venom Immunity"
    on: Poison Immunity
    type: base
    magnitude: 1
  - id: druid-a-thousand-faces
    name: "A Thousand Faces"
    applies-when-query: query-no-forbidden-armor
  - id: druid-timeless-body
    name: "Timeless Body"
  - id: druid-spells-0
    name: "Druid Spells (0)"
    tags: [action]
    decks:
      - id: druid-prepared-0
        name: "Prepared (0)"
        capacity:
          - tag: spell-level/druid-0
            value: query-spells-per-day
            query-params:
              class: spellcasting/druid
              ability-for: spellcasting-ability-for/druid
              spells-per-day: Druid Spells per Day (0)
              highest-spell-level: Druid Highest Spell Level
              spell-level: 0
    do:
      - id: cast
        cast: druid-prepared-0
        spell-levels:
          - level: 0
            tag: spell-level/druid-0
        caster-level: query-druid-caster-level
        query-params:
          class: spellcasting/druid
          ability-for: spellcasting-ability-for/druid
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2
            minimum: 0
  - id: druid-spells-1
    name: "Druid Spells (1st)"
    tags: [action]
    decks:
      - id: druid-prepared-1
        name: "Prepared (1st)"
        capacity:
          - tag: [spell-level/druid-0, spell-level/druid-1]
            value: query-spells-per-day
            query-params:
              class: spellcasting/druid
              ability-for: spellcasting-ability-for/druid
              spells-per-day: Druid Spells per Day (1st)
              highest-spell-level: Druid Highest Spell Level
              spell-level: 1
    do:
      - id: cast
        cast: druid-prepared-1
        spell-levels:
          - level: 0
            tag: spell-level/druid-0
          - level: 1
            tag: spell-level/druid-1
        caster-level: query-druid-caster-level
        query-params:
          class: spellcasting/druid
          ability-for: spellcasting-ability-for/druid
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
  - id: druid-spells-2
    name: "Druid Spells (2nd)"
    tags: [action]
    decks:
      - id: druid-prepared-2
        name: "Prepared (2nd)"
        capacity:
          - tag: [spell-level/druid-0, spell-level/druid-1, spell-level/druid-2]
            value: query-spells-per-day
            query-params:
              class: spellcasting/druid
              ability-for: spellcasting-ability-for/druid
              spells-per-day: Druid Spells per Day (2nd)
              highest-spell-level: Druid Highest Spell Level
              spell-level: 2
    do:
      - id: cast
        cast: druid-prepared-2
        spell-levels:
          - level: 0
            tag: spell-level/druid-0
          - level: 1
            tag: spell-level/druid-1
          - level: 2
            tag: spell-level/druid-2
        caster-level: query-druid-caster-level
        query-params:
          class: spellcasting/druid
          ability-for: spellcasting-ability-for/druid
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
  - id: druid-spells-3
    name: "Druid Spells (3rd)"
    tags: [action]
    decks:
      - id: druid-prepared-3
        name: "Prepared (3rd)"
        capacity:
          - tag: [spell-level/druid-0, spell-level/druid-1, spell-level/druid-2, spell-level/druid-3]
            value: query-spells-per-day
            query-params:
              class: spellcasting/druid
              ability-for: spellcasting-ability-for/druid
              spells-per-day: Druid Spells per Day (3rd)
              highest-spell-level: Druid Highest Spell Level
              spell-level: 3
    do:
      - id: cast
        cast: druid-prepared-3
        spell-levels:
          - level: 0
            tag: spell-level/druid-0
          - level: 1
            tag: spell-level/druid-1
          - level: 2
            tag: spell-level/druid-2
          - level: 3
            tag: spell-level/druid-3
        caster-level: query-druid-caster-level
        query-params:
          class: spellcasting/druid
          ability-for: spellcasting-ability-for/druid
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
  - id: druid-spells-4
    name: "Druid Spells (4th)"
    tags: [action]
    decks:
      - id: druid-prepared-4
        name: "Prepared (4th)"
        capacity:
          - tag: [spell-level/druid-0, spell-level/druid-1, spell-level/druid-2, spell-level/druid-3, spell-level/druid-4]
            value: query-spells-per-day
            query-params:
              class: spellcasting/druid
              ability-for: spellcasting-ability-for/druid
              spells-per-day: Druid Spells per Day (4th)
              highest-spell-level: Druid Highest Spell Level
              spell-level: 4
    do:
      - id: cast
        cast: druid-prepared-4
        spell-levels:
          - level: 0
            tag: spell-level/druid-0
          - level: 1
            tag: spell-level/druid-1
          - level: 2
            tag: spell-level/druid-2
          - level: 3
            tag: spell-level/druid-3
          - level: 4
            tag: spell-level/druid-4
        caster-level: query-druid-caster-level
        query-params:
          class: spellcasting/druid
          ability-for: spellcasting-ability-for/druid
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
  - id: druid-spells-5
    name: "Druid Spells (5th)"
    tags: [action]
    decks:
      - id: druid-prepared-5
        name: "Prepared (5th)"
        capacity:
          - tag: [spell-level/druid-0, spell-level/druid-1, spell-level/druid-2, spell-level/druid-3, spell-level/druid-4, spell-level/druid-5]
            value: query-spells-per-day
            query-params:
              class: spellcasting/druid
              ability-for: spellcasting-ability-for/druid
              spells-per-day: Druid Spells per Day (5th)
              highest-spell-level: Druid Highest Spell Level
              spell-level: 5
    do:
      - id: cast
        cast: druid-prepared-5
        spell-levels:
          - level: 0
            tag: spell-level/druid-0
          - level: 1
            tag: spell-level/druid-1
          - level: 2
            tag: spell-level/druid-2
          - level: 3
            tag: spell-level/druid-3
          - level: 4
            tag: spell-level/druid-4
          - level: 5
            tag: spell-level/druid-5
        caster-level: query-druid-caster-level
        query-params:
          class: spellcasting/druid
          ability-for: spellcasting-ability-for/druid
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
  - id: druid-spells-6
    name: "Druid Spells (6th)"
    tags: [action]
    decks:
      - id: druid-prepared-6
        name: "Prepared (6th)"
        capacity:
          - tag: [spell-level/druid-0, spell-level/druid-1, spell-level/druid-2, spell-level/druid-3, spell-level/druid-4, spell-level/druid-5, spell-level/druid-6]
            value: query-spells-per-day
            query-params:
              class: spellcasting/druid
              ability-for: spellcasting-ability-for/druid
              spells-per-day: Druid Spells per Day (6th)
              highest-spell-level: Druid Highest Spell Level
              spell-level: 6
    do:
      - id: cast
        cast: druid-prepared-6
        spell-levels:
          - level: 0
            tag: spell-level/druid-0
          - level: 1
            tag: spell-level/druid-1
          - level: 2
            tag: spell-level/druid-2
          - level: 3
            tag: spell-level/druid-3
          - level: 4
            tag: spell-level/druid-4
          - level: 5
            tag: spell-level/druid-5
          - level: 6
            tag: spell-level/druid-6
        caster-level: query-druid-caster-level
        query-params:
          class: spellcasting/druid
          ability-for: spellcasting-ability-for/druid
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
  - id: druid-spells-7
    name: "Druid Spells (7th)"
    tags: [action]
    decks:
      - id: druid-prepared-7
        name: "Prepared (7th)"
        capacity:
          - tag: [spell-level/druid-0, spell-level/druid-1, spell-level/druid-2, spell-level/druid-3, spell-level/druid-4, spell-level/druid-5, spell-level/druid-6, spell-level/druid-7]
            value: query-spells-per-day
            query-params:
              class: spellcasting/druid
              ability-for: spellcasting-ability-for/druid
              spells-per-day: Druid Spells per Day (7th)
              highest-spell-level: Druid Highest Spell Level
              spell-level: 7
    do:
      - id: cast
        cast: druid-prepared-7
        spell-levels:
          - level: 0
            tag: spell-level/druid-0
          - level: 1
            tag: spell-level/druid-1
          - level: 2
            tag: spell-level/druid-2
          - level: 3
            tag: spell-level/druid-3
          - level: 4
            tag: spell-level/druid-4
          - level: 5
            tag: spell-level/druid-5
          - level: 6
            tag: spell-level/druid-6
          - level: 7
            tag: spell-level/druid-7
        caster-level: query-druid-caster-level
        query-params:
          class: spellcasting/druid
          ability-for: spellcasting-ability-for/druid
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
  - id: druid-spells-8
    name: "Druid Spells (8th)"
    tags: [action]
    decks:
      - id: druid-prepared-8
        name: "Prepared (8th)"
        capacity:
          - tag: [spell-level/druid-0, spell-level/druid-1, spell-level/druid-2, spell-level/druid-3, spell-level/druid-4, spell-level/druid-5, spell-level/druid-6, spell-level/druid-7, spell-level/druid-8]
            value: query-spells-per-day
            query-params:
              class: spellcasting/druid
              ability-for: spellcasting-ability-for/druid
              spells-per-day: Druid Spells per Day (8th)
              highest-spell-level: Druid Highest Spell Level
              spell-level: 8
    do:
      - id: cast
        cast: druid-prepared-8
        spell-levels:
          - level: 0
            tag: spell-level/druid-0
          - level: 1
            tag: spell-level/druid-1
          - level: 2
            tag: spell-level/druid-2
          - level: 3
            tag: spell-level/druid-3
          - level: 4
            tag: spell-level/druid-4
          - level: 5
            tag: spell-level/druid-5
          - level: 6
            tag: spell-level/druid-6
          - level: 7
            tag: spell-level/druid-7
          - level: 8
            tag: spell-level/druid-8
        caster-level: query-druid-caster-level
        query-params:
          class: spellcasting/druid
          ability-for: spellcasting-ability-for/druid
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
  - id: druid-spells-9
    name: "Druid Spells (9th)"
    tags: [action]
    decks:
      - id: druid-prepared-9
        name: "Prepared (9th)"
        capacity:
          - tag: [spell-level/druid-0, spell-level/druid-1, spell-level/druid-2, spell-level/druid-3, spell-level/druid-4, spell-level/druid-5, spell-level/druid-6, spell-level/druid-7, spell-level/druid-8, spell-level/druid-9]
            value: query-spells-per-day
            query-params:
              class: spellcasting/druid
              ability-for: spellcasting-ability-for/druid
              spells-per-day: Druid Spells per Day (9th)
              highest-spell-level: Druid Highest Spell Level
              spell-level: 9
    do:
      - id: cast
        cast: druid-prepared-9
        spell-levels:
          - level: 0
            tag: spell-level/druid-0
          - level: 1
            tag: spell-level/druid-1
          - level: 2
            tag: spell-level/druid-2
          - level: 3
            tag: spell-level/druid-3
          - level: 4
            tag: spell-level/druid-4
          - level: 5
            tag: spell-level/druid-5
          - level: 6
            tag: spell-level/druid-6
          - level: 7
            tag: spell-level/druid-7
          - level: 8
            tag: spell-level/druid-8
          - level: 9
            tag: spell-level/druid-9
        caster-level: query-druid-caster-level
        query-params:
          class: spellcasting/druid
          ability-for: spellcasting-ability-for/druid
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
---

# Druid

_Class_

![[rangoric-art/pictures/class-druid.png|300]]

- **Hit Die** d8
- **[[rangoric-srd/rules/Base Attack Bonus|Attack Bonus]]** 3/4
- **[[rangoric-srd/rules/Saving Throws|Good Saves]]** Fortitude, Will
- **Skill Points** 4 + Int
- **Alignment** Neutral good, lawful neutral, neutral, chaotic neutral, or neutral evil

Within the purity of the elements and the order of the wilds lingers a power beyond the marvels of civilization. Furtive yet undeniable, these primal magics are guarded over by servants of philosophical balance known as druids. Allies to beasts and manipulators of nature, these often misunderstood protectors of the wild strive to shield their lands from all who would threaten them and prove the might of the wilds to those who lock themselves behind city walls. Rewarded for their devotion with incredible powers, druids gain unparalleled shape-shifting abilities, the companionship of mighty beasts, and the power to call upon nature's wrath. The mightiest temper powers akin to storms, earthquakes, and volcanoes with primeval wisdom long abandoned and forgotten by civilization.

**Role**: While some druids might keep to the fringe of battle, allowing companions and summoned creatures to fight while they confound foes with the powers of nature, others transform into deadly beasts and savagely wade into combat. Druids worship personifications of elemental forces, natural powers, or nature itself. Typically this means devotion to a nature deity, though druids are just as likely to revere vague spirits, animalistic demigods, or even specific awe-inspiring natural wonders.

**Alignment**: Neutral good, lawful neutral, neutral, chaotic neutral, or neutral evil.

## Class Skills

The druid’s class skills (and the key ability for each skill) are [[rangoric-srd/skills/Acrobatics|Acrobatics]] (Dex), [[rangoric-srd/skills/Alchemy|Alchemy]] (Int), [[rangoric-srd/skills/Arcana|Arcana]] (Int), [[rangoric-srd/skills/Athletics|Athletics]] (Str), [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] (Wis), [[rangoric-srd/skills/Investigation|Investigation]] (Int), [[rangoric-srd/skills/Medicine|Medicine]] (Int), [[rangoric-srd/skills/Mysticism|Mysticism]] (Int), [[rangoric-srd/skills/Nature|Nature]] (Int), [[rangoric-srd/skills/Perception|Perception]] (Wis), [[rangoric-srd/skills/Persuasion|Persuasion]] (Cha), and [[rangoric-srd/skills/Society|Society]] (Int).

**Table: The Druid** ^table-the-druid

| Level | Special                                          | Spells per Day: 0 | Spells per Day: 1st | Spells per Day: 2nd | Spells per Day: 3rd | Spells per Day: 4th | Spells per Day: 5th | Spells per Day: 6th | Spells per Day: 7th | Spells per Day: 8th | Spells per Day: 9th |
| ----- | ------------------------------------------------ | ----------------- | ------------------- | ------------------- | ------------------- | ------------------- | ------------------- | ------------------- | ------------------- | ------------------- | ------------------- |
| 1st   | Nature bond, nature sense, orisons, wild empathy | 3                 | 1                   | —                   | —                   | —                   | —                   | —                   | —                   | —                   | —                   |
| 2nd   | Woodland stride                                  | 4                 | 2                   | —                   | —                   | —                   | —                   | —                   | —                   | —                   | —                   |
| 3rd   | Trackless step                                   | 4                 | 2                   | 1                   | —                   | —                   | —                   | —                   | —                   | —                   | —                   |
| 4th   | Resist nature’s lure, wild shape (1/day)         | 5                 | 3                   | 2                   | —                   | —                   | —                   | —                   | —                   | —                   | —                   |
| 5th   | —                                                | 5                 | 3                   | 2                   | 1                   | —                   | —                   | —                   | —                   | —                   | —                   |
| 6th   | Wild shape (2/day)                               | 5                 | 3                   | 3                   | 2                   | —                   | —                   | —                   | —                   | —                   | —                   |
| 7th   | —                                                | 6                 | 4                   | 3                   | 2                   | 1                   | —                   | —                   | —                   | —                   | —                   |
| 8th   | Wild shape (3/day)                               | 6                 | 4                   | 3                   | 3                   | 2                   | —                   | —                   | —                   | —                   | —                   |
| 9th   | Venom immunity                                   | 6                 | 4                   | 4                   | 3                   | 2                   | 1                   | —                   | —                   | —                   | —                   |
| 10th  | Wild shape (4/day)                               | 6                 | 4                   | 4                   | 3                   | 3                   | 2                   | —                   | —                   | —                   | —                   |
| 11th  | —                                                | 6                 | 5                   | 4                   | 4                   | 3                   | 2                   | 1                   | —                   | —                   | —                   |
| 12th  | Wild shape (5/day)                               | 6                 | 5                   | 4                   | 4                   | 3                   | 3                   | 2                   | —                   | —                   | —                   |
| 13th  | A thousand faces                                 | 6                 | 5                   | 5                   | 4                   | 4                   | 3                   | 2                   | 1                   | —                   | —                   |
| 14th  | Wild shape (6/day)                               | 6                 | 5                   | 5                   | 4                   | 4                   | 3                   | 3                   | 2                   | —                   | —                   |
| 15th  | Timeless body                                    | 6                 | 5                   | 5                   | 5                   | 4                   | 4                   | 3                   | 2                   | 1                   | —                   |
| 16th  | Wild shape (7/day)                               | 6                 | 5                   | 5                   | 5                   | 4                   | 4                   | 3                   | 3                   | 2                   | —                   |
| 17th  | —                                                | 6                 | 5                   | 5                   | 5                   | 5                   | 4                   | 4                   | 3                   | 2                   | 1                   |
| 18th  | Wild shape (8/day)                               | 6                 | 5                   | 5                   | 5                   | 5                   | 4                   | 4                   | 3                   | 3                   | 2                   |
| 19th  | —                                                | 6                 | 5                   | 5                   | 5                   | 5                   | 5                   | 4                   | 4                   | 3                   | 3                   |
| 20th  | Wild shape (at will)                             | 6                 | 5                   | 5                   | 5                   | 5                   | 5                   | 4                   | 4                   | 4                   | 4                   |

## Class Features

All of the following are class features of the druid.

**Weapon and Armor Proficiency**: Druids are proficient with the following weapons: club, dagger, dart, quarterstaff, scimitar, scythe, sickle, shortspear, sling, and spear. They are also proficient with all natural attacks (claw, bite, and so forth) of any form they assume with wild shape (see below).

Druids are proficient with light and medium armor but are prohibited from wearing metal armor; thus, they may wear only padded, leather, or hide armor. (A druid may also wear wooden armor that has been altered by the _[[rangoric-srd/spells/Ironwood|ironwood]]_ spell so that it functions as though it were steel.) Druids are proficient with shields (except tower shields) but must use only wooden ones.

A druid who wears prohibited armor or carries a prohibited shield is unable to cast druid spells or use any of her supernatural or spell-like class abilities while doing so and for 24 hours thereafter.

**Spells**: A druid casts divine spells, which are drawn from the [[rangoric-srd/spells/Druid Spell List|druid spell list]]. Her alignment may restrict her from casting certain spells opposed to her moral or ethical beliefs; see Chaotic, Evil, Good, and Lawful Spells, below. A druid must choose and prepare her spells in advance (see below).

To prepare or cast a spell, the druid must have a Wisdom score equal to at least 10 + the spell level. The attack bonus of a druid’s spell is the spell level + the druid’s Wisdom modifier.

Like other spellcasters, a druid can cast only a certain number of spells of each spell level per day. Her base daily spell allotment is given on Table: The Druid. In addition, she receives bonus spells per day if she has a high Wisdom score. Unless she takes a domain as her nature bond (see below), she does not have access to any domain spells or granted powers, as a cleric does.

A druid prepares and casts spells the way a cleric does, though she cannot lose a prepared spell to cast a cure spell in its place (but see Spontaneous Casting, below). A druid may prepare and cast any spell on the druid spell list, provided that she can cast spells of that level, but she must choose which spells to prepare during her daily meditation.

**Spontaneous Casting**: A druid can channel stored spell energy into summoning spells that she hasn’t prepared ahead of time. She can “lose” a prepared spell in order to cast any _[[rangoric-srd/spells/Summon Nature’s Ally I|summon nature’s ally]]_ spell of the same level or lower. ^druid-spontaneous-casting

**Chaotic, Evil, Good, and Lawful Spells**: A druid can’t cast spells of an alignment opposed to her own or her deity’s (if she has one). Spells associated with particular alignments are indicated by the chaotic, evil, good, and lawful descriptors in their spell descriptions. ^druid-chaotic-evil-good-and-lawful-spells

**Orisons**: Druids can prepare a number of orisons, or 0-level spells, each day, as noted on Table: The Druid under “Spells per Day.” These spells are cast like any other spell, but they are not expended when cast and may be used again. ^druid-orisons

**Bonus Languages**: A druid’s bonus language options include Sylvan, the language of woodland creatures. This choice is in addition to the bonus languages available to the character because of her ancestry. ^druid-bonus-languages

A druid also knows Druidic, a secret language known only to druids, shifters, and leshys, which she learns upon becoming a 1st-level druid. Druidic is a free language for a druid; that is, she knows it in addition to her regular allotment of languages and it doesn’t take up a language slot. Druids are forbidden to teach this language to nondruids. Druidic has its own alphabet.

**Nature Bond (Ex)**: At 1st level, a druid forms a bond with nature. This bond can take one of two forms. The first is a close tie to the natural world, granting the druid one of the following cleric domains: [[rangoric-srd/class-options/domains/Air Domain|Air]], [[rangoric-srd/class-options/domains/Animal Domain|Animal]], [[rangoric-srd/class-options/domains/Earth Domain|Earth]], [[rangoric-srd/class-options/domains/Fire Domain|Fire]], [[rangoric-srd/class-options/domains/Plant Domain|Plant]], [[rangoric-srd/class-options/domains/Water Domain|Water]], or [[rangoric-srd/class-options/domains/Weather Domain|Weather]], or one of their [[rangoric-srd/class-options/domains/Domains#^subdomains|subdomains]] (except Metal); or one of the [[rangoric-srd/class-options/domains/Domains#^druid-domains|druid domains]]: [[rangoric-srd/class-options/domains/Aquatic Domain|Aquatic]], [[rangoric-srd/class-options/domains/Arctic Domain|Arctic]], [[rangoric-srd/class-options/domains/Cave Domain|Cave]], [[rangoric-srd/class-options/domains/Desert Domain|Desert]], [[rangoric-srd/class-options/domains/Jungle Domain|Jungle]], [[rangoric-srd/class-options/domains/Mountain Domain|Mountain]], [[rangoric-srd/class-options/domains/Plains Domain|Plains]], [[rangoric-srd/class-options/domains/Swamp Domain|Swamp]], [[rangoric-srd/class-options/domains/Eagle Domain|Eagle]], [[rangoric-srd/class-options/domains/Frog Domain|Frog]], [[rangoric-srd/class-options/domains/Monkey Domain|Monkey]], [[rangoric-srd/class-options/domains/Serpent Domain|Serpent]], [[rangoric-srd/class-options/domains/Wolf Domain|Wolf]], [[rangoric-srd/class-options/domains/Erosion Domain|Erosion]], and [[rangoric-srd/class-options/domains/Vermin Domain|Vermin]]. When determining the powers and bonus spells granted by this domain, the druid’s effective cleric level is equal to her druid level. A druid that selects this option also receives additional domain spell slots, just like a cleric. She must prepare the spell from her domain in this slot and this spell cannot be used to cast a spell spontaneously. ^druid-nature-bond

The second option is to form a close bond with an animal companion, as described below.

**Animal Companion (Ex)**: A druid who chooses an animal companion as her nature bond may begin play with an animal companion selected from the following list: badger, camel, dire rat, dog, riding dog, eagle, hawk, horse (light or heavy), owl, pony, snake (Small or Medium viper), or wolf. If the campaign takes place wholly or partly in an aquatic environment, the following creatures are also available: crocodile, porpoise, Medium shark, and squid. This animal is a loyal companion that accompanies the druid on her adventures as appropriate for its kind. ^druid-animal-companion

A 1st-level druid’s companion is completely typical for its kind except as noted below. As a druid advances in level, the animal’s power increases as shown on the table. If a druid releases her companion from service, she may gain a new one by performing a ceremony requiring 24 uninterrupted hours of prayer. This ceremony can also replace an animal companion that has perished.

A druid of 4th level or higher may select from [[rangoric-srd/class-options/animal-companions/Animal Companions#Alternative Animal Companions|alternative lists of animals]]. Should she select an animal companion from one of these alternative lists, the creature gains abilities as if the character’s druid level were lower than it actually is. Subtract the value indicated in the appropriate list header from the character’s druid level and compare the result with the druid level entry on the table to determine the animal companion’s powers. (If this adjustment would reduce the druid’s effective level to 0 or lower, she can’t have that animal as a companion.)

Instead of a base creature from these lists, a druid can choose one of the [[rangoric-srd/class-options/animal-companions/Animal Companions|animal companions]] that have stat blocks of their own, which come with their own advancement. A druid who would rather not have a traditional animal companion can choose a [[rangoric-srd/class-options/animal-companions/Animal Companions#Vermin Companions|vermin companion]] instead. ^druid-stat-block-companions

**Nature Sense (Ex)**: A druid gains a +2 bonus on Nature and Fieldcraft checks. ^druid-nature-sense

**Wild Empathy (Ex)**: A druid can improve the attitude of an animal. This ability functions just like a [[rangoric-srd/skills/Persuasion|Persuasion]] check made to improve the attitude of a person. The druid rolls 1d20 and adds her druid level and her Charisma modifier to determine the wild empathy check result. An [[rangoric-srd/skills/Animal Handling|Animal Handling]] check can be used in its place, against the same DC. The typical domestic animal has a starting attitude of indifferent, while wild animals are usually unfriendly. ^druid-wild-empathy

To use wild empathy, the druid and the animal must be able to study each other, which means that they must be within 30 feet of one another under normal conditions. Generally, influencing an animal in this way takes 1 minute but, as with influencing people, it might take more or less time.

A druid can also use this ability to influence a magical beast with an Intelligence score of 1 or 2, but she takes a –4 penalty on the check.

**Woodland Stride (Ex)**: Starting at 2nd level, a druid may move through any sort of undergrowth (such as natural thorns, briars, overgrown areas, and similar terrain) at her normal speed and without taking damage or suffering any other impairment. However, thorns, briars, and overgrown areas that have been magically manipulated to impede motion still affect her. ^druid-woodland-stride

**Trackless Step (Ex)**: Starting at 3rd level, a druid leaves no trail in natural surroundings and cannot be tracked. She may choose to leave a trail if so desired. ^druid-trackless-step

**Resist Nature’s Lure (Ex)**: Starting at 4th level, a druid gains a +4 bonus on defenses against the spell-like abilities of fey. ^druid-resist-natures-lure

**Wild Shape (Su)**: At 4th level, a druid gains the ability to turn herself into any Small or Medium animal and back again once per day. Her options for new forms include all creatures with the animal type. This ability functions like the _[[rangoric-srd/spells/Beast Shape I|beast shape I]]_ spell, except as noted here. The effect lasts for 1 hour per druid level, or until she changes back. Changing form (to animal or back) is a standard action and doesn't provoke an attack of opportunity. The form chosen must be that of an animal with which the druid is familiar. Each time she uses wild shape, she regains hit points as if she had rested for a night. ^druid-wild-shape

A druid loses her ability to speak while in animal form because she is limited to the sounds that a normal, untrained animal can make, but she can communicate normally with other animals of the same general grouping as her new form. (The normal sound a wild parrot makes is a squawk, so changing to this form does not permit speech.)

A druid can use this ability an additional time per day at 6th level and every two levels thereafter, for a total of eight times at 18th level. At 20th level, a druid can use wild shape at will. As a druid gains levels, this ability allows the druid to take on the form of larger and smaller animals, elementals, and plants. Each form expends one daily use of this ability, regardless of the form taken.

At 6th level, a druid can also use wild shape to change into a Large or Tiny animal or a Small elemental. When taking the form of an animal, a druid's wild shape now functions as _[[rangoric-srd/spells/Beast Shape II|beast shape II]]_. When taking the form of an elemental, the druid's wild shape functions as _[[rangoric-srd/spells/Elemental Body I|elemental body I]]_.

At 8th level, a druid can also use wild shape to change into a Huge or Diminutive animal, a Medium elemental, or a Small or Medium plant creature. When taking the form of animals, a druid's wild shape now functions as _[[rangoric-srd/spells/Beast Shape III|beast shape III]]_. When taking the form of an elemental, the druid's wild shape now functions as _[[rangoric-srd/spells/Elemental Body II|elemental body II]]_. When taking the form of a plant creature, the druid's wild shape functions as _[[rangoric-srd/spells/Plant Shape I|plant shape I]]_.

At 10th level, a druid can also use wild shape to change into a Large elemental or a Large plant creature. When taking the form of an elemental, the druid's wild shape now functions as _[[rangoric-srd/spells/Elemental Body III|elemental body III]]_. When taking the form of a plant, the druid's wild shape now functions as _[[rangoric-srd/spells/Plant Shape II|plant shape II]]_.

At 12th level, a druid can also use wild shape to change into a Huge elemental or a Huge plant creature. When taking the form of an elemental, the druid's wild shape now functions as _[[rangoric-srd/spells/Elemental Body IV|elemental body IV]]_. When taking the form of a plant, the druid's wild shape now functions as _[[rangoric-srd/spells/Plant Shape III|plant shape III]]_.

**Venom Immunity (Ex)**: At 9th level, a druid gains immunity to all poisons. ^druid-venom-immunity

**A Thousand Faces (Su)**: At 13th level, a druid gains the ability to change her appearance at will, as if using the [[rangoric-srd/spells/Disguise Self|disguise self]] spell, but only while in her normal form. This affects the druid’s body but not her possessions. It is not an illusory effect, but a minor physical alteration of the druid’s appearance, within the limits described for the spell. ^druid-a-thousand-faces

**Timeless Body (Ex)**: After attaining 15th level, a druid no longer takes ability score penalties for aging and cannot be magically aged. Any penalties she may have already incurred, however, remain in place. Bonuses still accrue, and the druid still dies of old age when her time is up. ^druid-timeless-body

**Archetypes**: A druid can take one or more [[rangoric-srd/class-options/archetypes/Archetypes|archetypes]], which replace some of the class features above with others. The druid’s archetypes, with what each replaces: ^druid-archetypes

![[rangoric-srd/class-options/archetypes/Archetypes Index.base#Druid]]

**Class Bonuses**: Members of some ancestries gain a [[rangoric-srd/ancestries/PC Ancestries#^class-bonuses|class bonus]] for each level they have in this class. The druid’s class bonuses, by ancestry: ^druid-class-bonuses

![[rangoric-srd/ancestries/class-bonuses/Class Bonuses.base#Druid]]

### Ex-Druids

A druid who ceases to revere nature, changes to a prohibited alignment, or teaches the Druidic language to a nondruid loses all spells and druid abilities (including her animal companion, but not including weapon, armor, and shield proficiencies). She cannot thereafter gain levels as a druid until she atones (see the _[[rangoric-srd/spells/Atonement|atonement]]_ spell description).

### The Druid’s Animal Companion

A druid’s animal companion is superior to a normal animal of its kind and has special powers, as described below. It remains an animal for the purpose of which spells can affect it. ^animal-companion-intro

| Class Level | Bonus HD | Natural Armor Adj. | Str/Dex Adj. | Bonus Tricks | Special                                                                                                                                                                                                                    |
| ----------- | -------- | ------------------ | ------------ | ------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1st–2nd     | +0       | +0                 | +0           | 1            | [[rangoric-srd/class-options/companion-features/Link (Companion Feature)\|Link]], [[rangoric-srd/class-options/companion-features/Share Spells (Companion Feature)\|share spells]]                                         |
| 3rd–5th     | +2       | +2                 | +1           | 2            | [[rangoric-srd/class-options/companion-features/Evasion (Companion Feature)\|Evasion]], [[rangoric-srd/class-options/companion-features/Ability Score Increase (Companion Feature)\|ability score increase]] (4th)         |
| 6th–8th     | +4       | +4                 | +2           | 3            | [[rangoric-srd/class-options/companion-features/Devotion (Companion Feature)\|Devotion]]                                                                                                                                   |
| 9th–11th    | +6       | +6                 | +3           | 4            | [[rangoric-srd/class-options/companion-features/Multiattack (Companion Feature)\|Multiattack]], [[rangoric-srd/class-options/companion-features/Ability Score Increase (Companion Feature)\|ability score increase]] (9th) |
| 12th–14th   | +8       | +8                 | +4           | 5            | [[rangoric-srd/class-options/companion-features/Ability Score Increase (Companion Feature)\|Ability score increase]] (14th)                                                                                                |
| 15th–17th   | +10      | +10                | +5           | 6            | [[rangoric-srd/class-options/companion-features/Improved Evasion (Companion Feature)\|Improved evasion]]                                                                                                                   |
| 18th–20th   | +12      | +12                | +6           | 7            | [[rangoric-srd/class-options/companion-features/Ability Score Increase (Companion Feature)\|Ability score increase]] (20th)                                                                                                |

**Animal Companion Basics**: Use the base statistics for a creature of the companion’s kind, but make the following changes. ^animal-companion-basics

_Class Level_: The character’s druid level. The druid’s class levels stack with levels of any other classes that are entitled to an animal companion for the purpose of determining the companion’s abilities and the alternative lists available to the character.

_Bonus HD_: Extra eight-sided (d8) Hit Dice, each of which gains a Constitution modifier, as normal. Remember that extra Hit Dice improve the animal companion’s base attack and base save bonuses. An animal companion’s base attack bonus is the same as that of a druid of a level equal to the animal’s HD. An animal companion has good Fortitude and Reflex saves (treat it as a character whose level equals the animal’s HD). An animal companion gains additional skill points and feats for bonus HD as normal for advancing a monster’s Hit Dice. ^animal-companion-bonus-hd

_Natural Armor Adj._: The number noted here is an improvement to the animal companion’s existing natural armor bonus. ^animal-companion-natural-armor

_Str/Dex Adj._: Add this value to the animal companion’s Strength and Dexterity scores.

_Bonus Tricks_: The value given in this column is the total number of “bonus” tricks that the animal knows in addition to any that the druid might choose to teach it (see the Animal Handling skill). These bonus tricks don’t require any training time or Animal Handling checks, and they don’t count against the normal limit of tricks known by the animal. The druid selects these bonus tricks, and once selected, they can’t be changed. ^animal-companion-bonus-tricks

_Link (Ex)_: A druid can handle her animal companion as a free action, or push it as a move action, even if she doesn’t have any ranks in the Animal Handling skill. The druid gains a +4 circumstance bonus on all wild empathy checks and Animal Handling checks made regarding an animal companion. ^animal-companion-link

_Share Spells (Ex)_: At the druid’s option, she may have any spell (but not any spell-like ability) she casts upon herself also affect her animal companion. The animal companion must be within 5 feet of her at the time of casting to receive the benefit. If the spell or effect has a duration other than instantaneous, it stops affecting the animal companion if the companion moves farther than 5 feet away and will not affect the animal again, even if it returns to the druid before the duration expires. Additionally, the druid may cast a spell with a target of “You” on her animal companion (as a touch range spell) instead of on herself. A druid and her animal companion can share spells even if the spells normally do not affect creatures of the companion’s type (animal). Spells cast in this way must come from a class that grants an animal companion. This ability does not allow the animal to share abilities that are not spells, even if they function like spells. ^animal-companion-share-spell

_Evasion (Ex)_: If an animal companion is subjected to an attack against its Reflex Defense that normally deals half damage on a miss, it takes no damage on a miss. ^animal-companion-evasion

_Ability Score Increase (Ex)_: The animal companion adds +1 to one of its ability scores. ^animal-companion-ability-score-increase

_Devotion (Ex)_: An animal companion gains a +4 morale bonus on Will Defense against enchantment spells and effects. ^animal-companion-devotion

_Multiattack_: An animal companion gains Multiattack as a bonus feat if it has three or more natural attacks and does not already have that feat. If it does not have the requisite three or more natural attacks, the animal companion instead gains a second attack with its primary natural weapon, albeit at a –5 penalty. ^animal-companion-multiattack

_Improved Evasion (Ex)_: When subjected to an attack against its Reflex Defense that normally deals half damage on a miss, an animal companion takes no damage on a miss and only half damage on a hit. ^animal-companion-improved-evasion

_Animal Skills_: An animal companion can have ranks in any of the following skills: [[rangoric-srd/skills/Acrobatics|Acrobatics]]\* (Dex), [[rangoric-srd/skills/Athletics|Athletics]]\* (Str), [[rangoric-srd/skills/Escape Artist|Escape Artist]] (Dex), [[rangoric-srd/skills/Intimidation|Intimidation]] (Cha), [[rangoric-srd/skills/Perception|Perception]]\* (Wis), [[rangoric-srd/skills/Stealth|Stealth]]\* (Dex), [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] (Wis). All of the skills marked with an (\*) are class skills for animal companions. An animal companion with an Intelligence of 3 or higher can put ranks into any skill. ^animal-companion-skills

_Animal Feats_: An animal companion can select from the following feats: [[rangoric-srd/feats/Agile Maneuvers|Agile Maneuvers]], Armor Proficiency ([[rangoric-srd/feats/Armor Proficiency (Light)|light]], [[rangoric-srd/feats/Armor Proficiency (Medium)|medium]], and [[rangoric-srd/feats/Armor Proficiency (Heavy)|heavy]]), [[rangoric-srd/feats/Blind-Fight|Blind-Fight]], [[rangoric-srd/feats/Combat Reflexes|Combat Reflexes]], [[rangoric-srd/feats/Diehard|Diehard]], [[rangoric-srd/feats/Dodge|Dodge]], [[rangoric-srd/feats/Endurance|Endurance]], [[rangoric-srd/feats/Great Fortitude|Great Fortitude]], [[rangoric-srd/feats/Improved Bull Rush|Improved Bull Rush]], [[rangoric-srd/feats/Improved Initiative|Improved Initiative]], [[rangoric-srd/feats/Improved Natural Armor|Improved Natural Armor]], [[rangoric-srd/feats/Improved Natural Attack|Improved Natural Attack]], [[rangoric-srd/feats/Improved Overrun|Improved Overrun]], [[rangoric-srd/feats/Intimidating Prowess|Intimidating Prowess]], [[rangoric-srd/feats/Iron Will|Iron Will]], [[rangoric-srd/feats/Lightning Reflexes|Lightning Reflexes]], [[rangoric-srd/feats/Mobility|Mobility]], [[rangoric-srd/feats/Power Attack|Power Attack]], [[rangoric-srd/feats/Run|Run]], [[rangoric-srd/feats/Skill Focus|Skill Focus]], [[rangoric-srd/feats/Spring Attack|Spring Attack]], [[rangoric-srd/feats/Toughness|Toughness]], [[rangoric-srd/feats/Weapon Finesse|Weapon Finesse]], and [[rangoric-srd/feats/Weapon Focus|Weapon Focus]]. A companion that would have taken a feat for a bonus on a skill takes [[rangoric-srd/feats/Skill Focus|Skill Focus]] in that skill instead. An animal companion with an Intelligence of 3 or higher can select any feat it is physically capable of using. The GM might expand this list. ^animal-companion-feats
