---
srd-type: "class"
section: "Classes"
alignment: "Any neutral"
hit-die: "d8"
bab: medium
fort: good
ref: good
will: poor
skill-points: "6 + Int modifier"
status: draft
pi-review: 2026-11-09
kind: "Class"
image: "[[rangoric-art/pictures/class-default.png]]"
cssclasses: [srd-card, srd-class]
decks:
  - id: hunter-spellcasting-level
    name: "Spellcasting"
    capacity:
      - tag: spellcasting/hunter
        value: 1
  - id: hunter-features
    name: "Class Features"
    cards: [hit-die-d8, bab-medium, fortitude-good, reflex-good, will-poor, skill-points-6, hunter-level-point]
  - id: hunter-teamwork-feat
    name: "Teamwork Feat"
    capacity:
      - tag: teamwork
        value: 1
  - id: hunter-spell-levels
    name: "Spell Levels"
    cards: [hunter-spells-0, hunter-spells-1, hunter-spells-2, hunter-spells-3, hunter-spells-4, hunter-spells-5, hunter-spells-6]
cards:
  - id: hunter-spellcasting
    name: "Hunter Spellcasting"
    tags: [spellcasting, spellcasting/hunter, spellcasting-ability/wisdom, spell-type/divine, unique, abstract]
    effects:
      - on: Hunter Caster Level
        type: levels
        magnitude: 1
      - override: query-hunter-caster-level
      - override: query-hunter-caster-level-for
      - override: query-hunter-casts-spell-level
      - override: query-hunter-on-spell-list
  - id: query-hunter-caster-level
    name: "Hunter Caster Level"
    tags: [query]
    overrides: query-caster-level
    steps:
      - add-value: [Hunter Caster Level, Caster Level]
        best-of: [alchemical, competence, enhancement, inherent, insight, luck, morale, profane, sacred, trait]
        sum-of: [levels, ancestry, circumstance, untyped, penalty]
      - add-query: query-negative-level-penalty
      - at-least: 0
  - id: query-hunter-caster-level-for
    name: "Hunter Caster Level For"
    tags: [query]
    overrides: query-caster-level-for
    params: [casting]
    steps:
      - count-cards-by-tags: [spellcasting/hunter, $casting]
      - at-most: 1
      - multiply-query: query-hunter-caster-level
  - id: query-hunter-casts-spell-level
    name: "Hunter Casts Spell Level"
    tags: [query]
    overrides: query-casts-spell-level
    params: [casting, spell-level]
    steps:
      - count-cards-by-tags: [spellcasting/hunter, $casting]
      - at-most: 1
      - multiply-query: query-spell-level-reached
        query-params:
          highest-spell-level: Hunter Highest Spell Level
          lowest-spell-level: 0
          spell-level: $spell-level
      - multiply-query: query-spell-level-score-met
        query-params:
          class: spellcasting/hunter
          ability-for: spellcasting-ability-for/hunter
          spell-level: $spell-level
  - id: query-hunter-on-spell-list
    name: "Hunter On Spell List"
    tags: [query]
    overrides: query-on-spell-list
    params: [casting]
    steps:
      - count-subject-tags: spell-level/hunter-0
      - count-subject-tags: spell-level/hunter-1
      - count-subject-tags: spell-level/hunter-2
      - count-subject-tags: spell-level/hunter-3
      - count-subject-tags: spell-level/hunter-4
      - count-subject-tags: spell-level/hunter-5
      - count-subject-tags: spell-level/hunter-6
      - at-most: 1
      - multiply-query: query-casts-as
        query-params:
          class: spellcasting/hunter
          casting: $casting
  - id: hunter-spellcasting-1
    base: hunter-spellcasting
    name: "Hunter Spellcasting 1"
    decks: [hunter-spell-levels]
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/hunter
        minimum: 1
    effects:
      - on: Hunter Highest Spell Level
        type: base
        magnitude: 1
      - on: Hunter Spells per Day (1st)
        type: base
        magnitude: 1
      - on: Hunter Spells Known (0)
        type: base
        magnitude: 4
      - on: Hunter Spells Known (1st)
        type: base
        magnitude: 2
  - id: hunter-spellcasting-2
    base: hunter-spellcasting
    name: "Hunter Spellcasting 2"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/hunter
        minimum: 1
    effects:
      - on: Hunter Spells per Day (1st)
        type: base
        magnitude: 2
      - on: Hunter Spells Known (0)
        type: base
        magnitude: 5
      - on: Hunter Spells Known (1st)
        type: base
        magnitude: 3
  - id: hunter-spellcasting-3
    base: hunter-spellcasting
    name: "Hunter Spellcasting 3"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/hunter
        minimum: 2
    effects:
      - on: Hunter Spells per Day (1st)
        type: base
        magnitude: 3
      - on: Hunter Spells Known (0)
        type: base
        magnitude: 6
      - on: Hunter Spells Known (1st)
        type: base
        magnitude: 4
  - id: hunter-spellcasting-4
    base: hunter-spellcasting
    name: "Hunter Spellcasting 4"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/hunter
        minimum: 3
    effects:
      - on: Hunter Highest Spell Level
        type: base
        magnitude: 2
      - on: Hunter Spells per Day (2nd)
        type: base
        magnitude: 1
      - on: Hunter Spells Known (2nd)
        type: base
        magnitude: 2
  - id: hunter-spellcasting-5
    base: hunter-spellcasting
    name: "Hunter Spellcasting 5"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/hunter
        minimum: 4
    effects:
      - on: Hunter Spells per Day (1st)
        type: base
        magnitude: 4
      - on: Hunter Spells per Day (2nd)
        type: base
        magnitude: 2
      - on: Hunter Spells Known (2nd)
        type: base
        magnitude: 3
  - id: hunter-spellcasting-6
    base: hunter-spellcasting
    name: "Hunter Spellcasting 6"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/hunter
        minimum: 5
    effects:
      - on: Hunter Spells per Day (2nd)
        type: base
        magnitude: 3
      - on: Hunter Spells Known (2nd)
        type: base
        magnitude: 4
  - id: hunter-spellcasting-7
    base: hunter-spellcasting
    name: "Hunter Spellcasting 7"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/hunter
        minimum: 6
    effects:
      - on: Hunter Highest Spell Level
        type: base
        magnitude: 3
      - on: Hunter Spells per Day (3rd)
        type: base
        magnitude: 1
      - on: Hunter Spells Known (1st)
        type: base
        magnitude: 5
      - on: Hunter Spells Known (3rd)
        type: base
        magnitude: 2
  - id: hunter-spellcasting-8
    base: hunter-spellcasting
    name: "Hunter Spellcasting 8"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/hunter
        minimum: 7
    effects:
      - on: Hunter Spells per Day (2nd)
        type: base
        magnitude: 4
      - on: Hunter Spells per Day (3rd)
        type: base
        magnitude: 2
      - on: Hunter Spells Known (3rd)
        type: base
        magnitude: 3
  - id: hunter-spellcasting-9
    base: hunter-spellcasting
    name: "Hunter Spellcasting 9"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/hunter
        minimum: 8
    effects:
      - on: Hunter Spells per Day (1st)
        type: base
        magnitude: 5
      - on: Hunter Spells per Day (3rd)
        type: base
        magnitude: 3
      - on: Hunter Spells Known (3rd)
        type: base
        magnitude: 4
  - id: hunter-spellcasting-10
    base: hunter-spellcasting
    name: "Hunter Spellcasting 10"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/hunter
        minimum: 9
    effects:
      - on: Hunter Highest Spell Level
        type: base
        magnitude: 4
      - on: Hunter Spells per Day (4th)
        type: base
        magnitude: 1
      - on: Hunter Spells Known (2nd)
        type: base
        magnitude: 5
      - on: Hunter Spells Known (4th)
        type: base
        magnitude: 2
  - id: hunter-spellcasting-11
    base: hunter-spellcasting
    name: "Hunter Spellcasting 11"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/hunter
        minimum: 10
    effects:
      - on: Hunter Spells per Day (3rd)
        type: base
        magnitude: 4
      - on: Hunter Spells per Day (4th)
        type: base
        magnitude: 2
      - on: Hunter Spells Known (1st)
        type: base
        magnitude: 6
      - on: Hunter Spells Known (4th)
        type: base
        magnitude: 3
  - id: hunter-spellcasting-12
    base: hunter-spellcasting
    name: "Hunter Spellcasting 12"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/hunter
        minimum: 11
    effects:
      - on: Hunter Spells per Day (2nd)
        type: base
        magnitude: 5
      - on: Hunter Spells per Day (4th)
        type: base
        magnitude: 3
      - on: Hunter Spells Known (4th)
        type: base
        magnitude: 4
  - id: hunter-spellcasting-13
    base: hunter-spellcasting
    name: "Hunter Spellcasting 13"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/hunter
        minimum: 12
    effects:
      - on: Hunter Highest Spell Level
        type: base
        magnitude: 5
      - on: Hunter Spells per Day (5th)
        type: base
        magnitude: 1
      - on: Hunter Spells Known (3rd)
        type: base
        magnitude: 5
      - on: Hunter Spells Known (5th)
        type: base
        magnitude: 2
  - id: hunter-spellcasting-14
    base: hunter-spellcasting
    name: "Hunter Spellcasting 14"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/hunter
        minimum: 13
    effects:
      - on: Hunter Spells per Day (4th)
        type: base
        magnitude: 4
      - on: Hunter Spells per Day (5th)
        type: base
        magnitude: 2
      - on: Hunter Spells Known (2nd)
        type: base
        magnitude: 6
      - on: Hunter Spells Known (5th)
        type: base
        magnitude: 3
  - id: hunter-spellcasting-15
    base: hunter-spellcasting
    name: "Hunter Spellcasting 15"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/hunter
        minimum: 14
    effects:
      - on: Hunter Spells per Day (3rd)
        type: base
        magnitude: 5
      - on: Hunter Spells per Day (5th)
        type: base
        magnitude: 3
      - on: Hunter Spells Known (5th)
        type: base
        magnitude: 4
  - id: hunter-spellcasting-16
    base: hunter-spellcasting
    name: "Hunter Spellcasting 16"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/hunter
        minimum: 15
    effects:
      - on: Hunter Highest Spell Level
        type: base
        magnitude: 6
      - on: Hunter Spells per Day (6th)
        type: base
        magnitude: 1
      - on: Hunter Spells Known (4th)
        type: base
        magnitude: 5
      - on: Hunter Spells Known (6th)
        type: base
        magnitude: 2
  - id: hunter-spellcasting-17
    base: hunter-spellcasting
    name: "Hunter Spellcasting 17"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/hunter
        minimum: 16
    effects:
      - on: Hunter Spells per Day (5th)
        type: base
        magnitude: 4
      - on: Hunter Spells per Day (6th)
        type: base
        magnitude: 2
      - on: Hunter Spells Known (3rd)
        type: base
        magnitude: 6
      - on: Hunter Spells Known (6th)
        type: base
        magnitude: 3
  - id: hunter-spellcasting-18
    base: hunter-spellcasting
    name: "Hunter Spellcasting 18"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/hunter
        minimum: 17
    effects:
      - on: Hunter Spells per Day (4th)
        type: base
        magnitude: 5
      - on: Hunter Spells per Day (6th)
        type: base
        magnitude: 3
      - on: Hunter Spells Known (6th)
        type: base
        magnitude: 4
  - id: hunter-spellcasting-19
    base: hunter-spellcasting
    name: "Hunter Spellcasting 19"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/hunter
        minimum: 18
    effects:
      - on: Hunter Spells per Day (5th)
        type: base
        magnitude: 5
      - on: Hunter Spells per Day (6th)
        type: base
        magnitude: 4
      - on: Hunter Spells Known (5th)
        type: base
        magnitude: 5
  - id: hunter-spellcasting-20
    base: hunter-spellcasting
    name: "Hunter Spellcasting 20"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/hunter
        minimum: 19
    effects:
      - on: Hunter Spells per Day (6th)
        type: base
        magnitude: 5
      - on: Hunter Spells Known (4th)
        type: base
        magnitude: 6
      - on: Hunter Spells Known (6th)
        type: base
        magnitude: 5
  - id: hunter-level-0
    name: "Hunter"
    tags: [class-level, class-level/hunter, level-slot, abstract, unique]
    decks: [hunter-features, hunter-spellcasting-level]
  - id: hunter-level-1
    base: hunter-level-0
    name: "Hunter 1"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/hunter
        maximum: 0
        as-of: levels
    decks:
      - id: hunter-features
        cards: [fortitude-good-bonus, reflex-good-bonus, hunter-animal-companion, hunter-animal-focus, hunter-nature-training, hunter-orisons, hunter-wild-empathy]
      - id: hunter-class-skills
        name: "Class Skills"
        cards: [class-skill-arcana, class-skill-athletics, class-skill-dungeoneering, class-skill-fieldcraft, class-skill-intimidation, class-skill-investigation, class-skill-medicine, class-skill-mysticism, class-skill-nature, class-skill-perception, class-skill-society, class-skill-stealth]
      - id: proficiencies
        name: "Proficiencies"
        cards: [simple-weapon-proficiency, martial-weapon-proficiency, armor-proficiency-light, armor-proficiency-medium, shield-proficiency]
  - id: hunter-level-2
    base: hunter-level-0
    name: "Hunter 2"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/hunter
        minimum: 1
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/hunter
        maximum: 1
        as-of: levels
    decks:
      - id: hunter-features
        cards: [hunter-precise-companion, hunter-track]
      - id: hunter-track-feat
        name: "Track"
        granted: true
        cards: [track]
  - id: hunter-level-3
    base: hunter-level-0
    name: "Hunter 3"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/hunter
        minimum: 2
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/hunter
        maximum: 2
        as-of: levels
    decks:
      - hunter-teamwork-feat
      - id: hunter-features
        cards: [hunter-tactics]
  - id: hunter-level-4
    base: hunter-level-0
    name: "Hunter 4"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/hunter
        minimum: 3
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/hunter
        maximum: 3
        as-of: levels
    decks:
      - id: hunter-features
        cards: [hunter-improved-empathic-link]
  - id: hunter-level-5
    base: hunter-level-0
    name: "Hunter 5"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/hunter
        minimum: 4
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/hunter
        maximum: 4
        as-of: levels
    decks:
      - id: hunter-features
        cards: [hunter-woodland-stride]
  - id: hunter-level-6
    base: hunter-level-0
    name: "Hunter 6"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/hunter
        minimum: 5
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/hunter
        maximum: 5
        as-of: levels
    decks:
      - hunter-teamwork-feat
  - id: hunter-level-7
    base: hunter-level-0
    name: "Hunter 7"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/hunter
        minimum: 6
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/hunter
        maximum: 6
        as-of: levels
    decks:
      - id: hunter-features
        cards: [hunter-bonus-trick]
  - id: hunter-level-8
    base: hunter-level-0
    name: "Hunter 8"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/hunter
        minimum: 7
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/hunter
        maximum: 7
        as-of: levels
    decks:
      - id: hunter-features
        cards: [hunter-second-animal-focus, hunter-swift-tracker]
  - id: hunter-level-9
    base: hunter-level-0
    name: "Hunter 9"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/hunter
        minimum: 8
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/hunter
        maximum: 8
        as-of: levels
    decks:
      - hunter-teamwork-feat
  - id: hunter-level-10
    base: hunter-level-0
    name: "Hunter 10"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/hunter
        minimum: 9
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/hunter
        maximum: 9
        as-of: levels
    decks:
      - id: hunter-features
        cards: [hunter-raise-animal-companion]
  - id: hunter-level-11
    base: hunter-level-0
    name: "Hunter 11"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/hunter
        minimum: 10
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/hunter
        maximum: 10
        as-of: levels
    decks:
      - id: hunter-features
        cards: [hunter-speak-with-master]
  - id: hunter-level-12
    base: hunter-level-0
    name: "Hunter 12"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/hunter
        minimum: 11
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/hunter
        maximum: 11
        as-of: levels
    decks:
      - hunter-teamwork-feat
  - id: hunter-level-13
    base: hunter-level-0
    name: "Hunter 13"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/hunter
        minimum: 12
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/hunter
        maximum: 12
        as-of: levels
    decks:
      - id: hunter-features
        cards: [hunter-bonus-trick]
  - id: hunter-level-14
    base: hunter-level-0
    name: "Hunter 14"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/hunter
        minimum: 13
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/hunter
        maximum: 13
        as-of: levels
    decks:
      - id: hunter-features
        cards: [hunter-greater-empathic-link]
  - id: hunter-level-15
    base: hunter-level-0
    name: "Hunter 15"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/hunter
        minimum: 14
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/hunter
        maximum: 14
        as-of: levels
    decks:
      - hunter-teamwork-feat
  - id: hunter-level-16
    base: hunter-level-0
    name: "Hunter 16"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/hunter
        minimum: 15
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/hunter
        maximum: 15
        as-of: levels
  - id: hunter-level-17
    base: hunter-level-0
    name: "Hunter 17"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/hunter
        minimum: 16
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/hunter
        maximum: 16
        as-of: levels
    decks:
      - id: hunter-features
        cards: [hunter-one-with-the-wild]
  - id: hunter-level-18
    base: hunter-level-0
    name: "Hunter 18"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/hunter
        minimum: 17
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/hunter
        maximum: 17
        as-of: levels
    decks:
      - hunter-teamwork-feat
  - id: hunter-level-19
    base: hunter-level-0
    name: "Hunter 19"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/hunter
        minimum: 18
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/hunter
        maximum: 18
        as-of: levels
    decks:
      - id: hunter-features
        cards: [hunter-bonus-trick]
  - id: hunter-level-20
    base: hunter-level-0
    name: "Hunter 20"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/hunter
        minimum: 19
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/hunter
        maximum: 19
        as-of: levels
    decks:
      - id: hunter-features
        cards: [hunter-master-hunter]
  - id: hunter-level-point
    name: "Hunter Level +1"
    on: Hunter Level
    type: levels
    magnitude: 1
  - id: query-hunter-level
    name: "Hunter Level"
    tags: [query]
    steps:
      - add-value: Hunter Level
        sum-of: [levels]
  - id: hunter-animal-companion
    name: "Animal Companion"
    on: Animal Companion Link
    type: base
    magnitude: 1
  - id: hunter-animal-focus
    name: "Animal Focus"
    scalars:
      - id: minutes-spent
        max: query-hunter-level
  - id: hunter-nature-training
    name: "Nature Training"
  - id: hunter-orisons
    name: "Orisons"
  - id: hunter-wild-empathy
    name: "Wild Empathy"
    effects:
      - override: query-wild-empathy-by-animal-handling
      - override: query-wild-empathy-animal-companion-by-animal-handling
  - id: query-wild-empathy-level-hunter
    name: "Wild Empathy Level (Hunter)"
    tags: [query]
    steps:
      - count-cards-by-template: hunter-wild-empathy
      - multiply-query: query-hunter-level
  - id: hunter-tactics
    name: "Hunter Tactics"
  - id: hunter-improved-empathic-link
    name: "Improved Empathic Link"
  - id: hunter-woodland-stride
    name: "Woodland Stride"
  - id: hunter-bonus-trick
    name: "Bonus Trick"
  - id: hunter-second-animal-focus
    name: "Second Animal Focus"
  - id: hunter-swift-tracker
    name: "Swift Tracker"
  - id: hunter-raise-animal-companion
    name: "Raise Animal Companion"
  - id: hunter-speak-with-master
    name: "Speak with Master"
  - id: hunter-greater-empathic-link
    name: "Greater Empathic Link"
  - id: hunter-one-with-the-wild
    name: "One with the Wild"
  - id: hunter-master-hunter
    name: "Master Hunter"
  - id: hunter-track
    name: "Track (Hunter)"
    effects:
      - on: Fieldcraft to follow tracks
        type: untyped
        magnitude: 1
        conditional-when-query: query-hunter-level
        conditional-minimum: 2
      - on: Fieldcraft to follow tracks
        type: untyped
        magnitude: 1
        conditional-when-query: query-hunter-level
        conditional-minimum: 4
      - on: Fieldcraft to follow tracks
        type: untyped
        magnitude: 1
        conditional-when-query: query-hunter-level
        conditional-minimum: 6
      - on: Fieldcraft to follow tracks
        type: untyped
        magnitude: 1
        conditional-when-query: query-hunter-level
        conditional-minimum: 8
      - on: Fieldcraft to follow tracks
        type: untyped
        magnitude: 1
        conditional-when-query: query-hunter-level
        conditional-minimum: 10
      - on: Fieldcraft to follow tracks
        type: untyped
        magnitude: 1
        conditional-when-query: query-hunter-level
        conditional-minimum: 12
      - on: Fieldcraft to follow tracks
        type: untyped
        magnitude: 1
        conditional-when-query: query-hunter-level
        conditional-minimum: 14
      - on: Fieldcraft to follow tracks
        type: untyped
        magnitude: 1
        conditional-when-query: query-hunter-level
        conditional-minimum: 16
      - on: Fieldcraft to follow tracks
        type: untyped
        magnitude: 1
        conditional-when-query: query-hunter-level
        conditional-minimum: 18
      - on: Fieldcraft to follow tracks
        type: untyped
        magnitude: 1
        conditional-when-query: query-hunter-level
        conditional-minimum: 20
  - id: hunter-precise-companion
    name: "Precise Companion"
    decks:
      - id: hunter-precise-companion-feat
        name: "Bonus Feat"
        capacity:
          - tag: hunter-choice/precise-companion
            value: 1
  - id: hunter-precise-companion-precise-shot
    name: "Precise Shot (Hunter)"
    tags: [hunter-choice/precise-companion]
    decks:
      - id: hunter-precise-companion-precise-shot-feat
        name: "Bonus Feat"
        granted: true
        cards: [precise-shot]
  - id: hunter-precise-companion-outflank
    name: "Outflank (Hunter)"
    tags: [hunter-choice/precise-companion]
    decks:
      - id: hunter-precise-companion-outflank-feat
        name: "Bonus Feat"
        granted: true
        cards: [outflank]
  - id: hunter-spells-0
    name: "Hunter Spells (0)"
    tags: [action]
    decks:
      - id: hunter-known-0
        name: "Known (0)"
        capacity:
          - tag: spell-level/hunter-0
            value: query-spells-known
            query-params:
              spells-known: Hunter Spells Known (0)
    do:
      - id: cast
        cast: hunter-known-0
        spell-levels:
          - level: 0
            tag: spell-level/hunter-0
        caster-level: query-hunter-caster-level
        query-params:
          class: spellcasting/hunter
          ability-for: spellcasting-ability-for/hunter
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
  - id: hunter-spells-1
    name: "Hunter Spells (1st)"
    tags: [action]
    decks:
      - id: hunter-known-1
        name: "Known (1st)"
        capacity:
          - tag: spell-level/hunter-1
            value: query-spells-known
            query-params:
              spells-known: Hunter Spells Known (1st)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/hunter
          ability-for: spellcasting-ability-for/hunter
          spells-per-day: Hunter Spells per Day (1st)
          highest-spell-level: Hunter Highest Spell Level
          spell-level: 1
    do:
      - id: cast
        cast: [hunter-known-0, hunter-known-1]
        spell-levels:
          - level: 0
            tag: spell-level/hunter-0
          - level: 1
            tag: spell-level/hunter-1
        caster-level: query-hunter-caster-level
        query-params:
          class: spellcasting/hunter
          ability-for: spellcasting-ability-for/hunter
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: spent
  - id: hunter-spells-2
    name: "Hunter Spells (2nd)"
    tags: [action]
    decks:
      - id: hunter-known-2
        name: "Known (2nd)"
        capacity:
          - tag: spell-level/hunter-2
            value: query-spells-known
            query-params:
              spells-known: Hunter Spells Known (2nd)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/hunter
          ability-for: spellcasting-ability-for/hunter
          spells-per-day: Hunter Spells per Day (2nd)
          highest-spell-level: Hunter Highest Spell Level
          spell-level: 2
    do:
      - id: cast
        cast: [hunter-known-0, hunter-known-1, hunter-known-2]
        spell-levels:
          - level: 0
            tag: spell-level/hunter-0
          - level: 1
            tag: spell-level/hunter-1
          - level: 2
            tag: spell-level/hunter-2
        caster-level: query-hunter-caster-level
        query-params:
          class: spellcasting/hunter
          ability-for: spellcasting-ability-for/hunter
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: spent
  - id: hunter-spells-3
    name: "Hunter Spells (3rd)"
    tags: [action]
    decks:
      - id: hunter-known-3
        name: "Known (3rd)"
        capacity:
          - tag: spell-level/hunter-3
            value: query-spells-known
            query-params:
              spells-known: Hunter Spells Known (3rd)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/hunter
          ability-for: spellcasting-ability-for/hunter
          spells-per-day: Hunter Spells per Day (3rd)
          highest-spell-level: Hunter Highest Spell Level
          spell-level: 3
    do:
      - id: cast
        cast: [hunter-known-0, hunter-known-1, hunter-known-2, hunter-known-3]
        spell-levels:
          - level: 0
            tag: spell-level/hunter-0
          - level: 1
            tag: spell-level/hunter-1
          - level: 2
            tag: spell-level/hunter-2
          - level: 3
            tag: spell-level/hunter-3
        caster-level: query-hunter-caster-level
        query-params:
          class: spellcasting/hunter
          ability-for: spellcasting-ability-for/hunter
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: spent
  - id: hunter-spells-4
    name: "Hunter Spells (4th)"
    tags: [action]
    decks:
      - id: hunter-known-4
        name: "Known (4th)"
        capacity:
          - tag: spell-level/hunter-4
            value: query-spells-known
            query-params:
              spells-known: Hunter Spells Known (4th)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/hunter
          ability-for: spellcasting-ability-for/hunter
          spells-per-day: Hunter Spells per Day (4th)
          highest-spell-level: Hunter Highest Spell Level
          spell-level: 4
    do:
      - id: cast
        cast: [hunter-known-0, hunter-known-1, hunter-known-2, hunter-known-3, hunter-known-4]
        spell-levels:
          - level: 0
            tag: spell-level/hunter-0
          - level: 1
            tag: spell-level/hunter-1
          - level: 2
            tag: spell-level/hunter-2
          - level: 3
            tag: spell-level/hunter-3
          - level: 4
            tag: spell-level/hunter-4
        caster-level: query-hunter-caster-level
        query-params:
          class: spellcasting/hunter
          ability-for: spellcasting-ability-for/hunter
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: spent
  - id: hunter-spells-5
    name: "Hunter Spells (5th)"
    tags: [action]
    decks:
      - id: hunter-known-5
        name: "Known (5th)"
        capacity:
          - tag: spell-level/hunter-5
            value: query-spells-known
            query-params:
              spells-known: Hunter Spells Known (5th)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/hunter
          ability-for: spellcasting-ability-for/hunter
          spells-per-day: Hunter Spells per Day (5th)
          highest-spell-level: Hunter Highest Spell Level
          spell-level: 5
    do:
      - id: cast
        cast: [hunter-known-0, hunter-known-1, hunter-known-2, hunter-known-3, hunter-known-4, hunter-known-5]
        spell-levels:
          - level: 0
            tag: spell-level/hunter-0
          - level: 1
            tag: spell-level/hunter-1
          - level: 2
            tag: spell-level/hunter-2
          - level: 3
            tag: spell-level/hunter-3
          - level: 4
            tag: spell-level/hunter-4
          - level: 5
            tag: spell-level/hunter-5
        caster-level: query-hunter-caster-level
        query-params:
          class: spellcasting/hunter
          ability-for: spellcasting-ability-for/hunter
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: spent
  - id: hunter-spells-6
    name: "Hunter Spells (6th)"
    tags: [action]
    decks:
      - id: hunter-known-6
        name: "Known (6th)"
        capacity:
          - tag: spell-level/hunter-6
            value: query-spells-known
            query-params:
              spells-known: Hunter Spells Known (6th)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/hunter
          ability-for: spellcasting-ability-for/hunter
          spells-per-day: Hunter Spells per Day (6th)
          highest-spell-level: Hunter Highest Spell Level
          spell-level: 6
    do:
      - id: cast
        cast: [hunter-known-0, hunter-known-1, hunter-known-2, hunter-known-3, hunter-known-4, hunter-known-5, hunter-known-6]
        spell-levels:
          - level: 0
            tag: spell-level/hunter-0
          - level: 1
            tag: spell-level/hunter-1
          - level: 2
            tag: spell-level/hunter-2
          - level: 3
            tag: spell-level/hunter-3
          - level: 4
            tag: spell-level/hunter-4
          - level: 5
            tag: spell-level/hunter-5
          - level: 6
            tag: spell-level/hunter-6
        caster-level: query-hunter-caster-level
        query-params:
          class: spellcasting/hunter
          ability-for: spellcasting-ability-for/hunter
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: spent
---

# Hunter

_Class_

![[rangoric-art/pictures/class-default.png|300]]

- **Hit Die** d8
- **[[rangoric-srd/rules/Base Attack Bonus|Attack Bonus]]** 3/4
- **[[rangoric-srd/rules/Saving Throws|Good Saves]]** Fortitude, Reflex
- **Skill Points** 6 + Int
- **Alignment** Any neutral

Hunters are warriors of the wilds that have forged close bonds with trusted animal companions. They focus their tactics on fighting alongside their companion animals as a formidable team of two. Able to cast a wide variety of nature spells and take on the abilities and attributes of beasts, hunters magically improve both themselves and their animal companions.

**Role**: Hunters can adapt their tactics to many kinds of opponents, and cherish their highly trained animal companions. As a team, the hunter and her companion can react to danger with incredible speed, making them excellent scouts, explorers, and saboteurs.

**Parent Classes**: [[rangoric-srd/classes/Druid|Druid]] and [[rangoric-srd/classes/Ranger|ranger]].

## Class Skills

The hunter’s class skills (and the key ability for each skill) are [[rangoric-srd/skills/Arcana|Arcana]] (Int), [[rangoric-srd/skills/Athletics|Athletics]] (Str), [[rangoric-srd/skills/Dungeoneering|Dungeoneering]] (Int), [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] (Wis), [[rangoric-srd/skills/Intimidation|Intimidation]] (Cha), [[rangoric-srd/skills/Investigation|Investigation]] (Int), [[rangoric-srd/skills/Medicine|Medicine]] (Int), [[rangoric-srd/skills/Mysticism|Mysticism]] (Int), [[rangoric-srd/skills/Nature|Nature]] (Int), [[rangoric-srd/skills/Perception|Perception]] (Wis), [[rangoric-srd/skills/Society|Society]] (Int), and [[rangoric-srd/skills/Stealth|Stealth]] (Dex).

**Table: The Hunter** ^table-the-hunter

| Level | Special                                                                | Spells per Day: 1st | Spells per Day: 2nd | Spells per Day: 3rd | Spells per Day: 4th | Spells per Day: 5th | Spells per Day: 6th |
| ----- | ---------------------------------------------------------------------- | ------------------- | ------------------- | ------------------- | ------------------- | ------------------- | ------------------- |
| 1st   | Animal companion, animal focus, nature training, orisons, wild empathy | 1                   | —                   | —                   | —                   | —                   | —                   |
| 2nd   | Precise companion, track                                               | 2                   | —                   | —                   | —                   | —                   | —                   |
| 3rd   | Hunter tactics, teamwork feat                                          | 3                   | —                   | —                   | —                   | —                   | —                   |
| 4th   | Improved empathic link                                                 | 3                   | 1                   | —                   | —                   | —                   | —                   |
| 5th   | Woodland stride                                                        | 4                   | 2                   | —                   | —                   | —                   | —                   |
| 6th   | Teamwork feat                                                          | 4                   | 3                   | —                   | —                   | —                   | —                   |
| 7th   | Bonus trick                                                            | 4                   | 3                   | 1                   | —                   | —                   | —                   |
| 8th   | Second animal focus, swift tracker                                     | 4                   | 4                   | 2                   | —                   | —                   | —                   |
| 9th   | Teamwork feat                                                          | 5                   | 4                   | 3                   | —                   | —                   | —                   |
| 10th  | Raise animal companion                                                 | 5                   | 4                   | 3                   | 1                   | —                   | —                   |
| 11th  | Speak with master                                                      | 5                   | 4                   | 4                   | 2                   | —                   | —                   |
| 12th  | Teamwork feat                                                          | 5                   | 5                   | 4                   | 3                   | —                   | —                   |
| 13th  | Bonus trick                                                            | 5                   | 5                   | 4                   | 3                   | 1                   | —                   |
| 14th  | Greater empathic link                                                  | 5                   | 5                   | 4                   | 4                   | 2                   | —                   |
| 15th  | Teamwork feat                                                          | 5                   | 5                   | 5                   | 4                   | 3                   | —                   |
| 16th  | —                                                                      | 5                   | 5                   | 5                   | 4                   | 3                   | 1                   |
| 17th  | One with the wild                                                      | 5                   | 5                   | 5                   | 4                   | 4                   | 2                   |
| 18th  | Teamwork feat                                                          | 5                   | 5                   | 5                   | 5                   | 4                   | 3                   |
| 19th  | Bonus trick                                                            | 5                   | 5                   | 5                   | 5                   | 5                   | 4                   |
| 20th  | Master hunter                                                          | 5                   | 5                   | 5                   | 5                   | 5                   | 5                   |

**Table: Hunter Spells Known** ^table-hunter-spells-known

| Level | 0   | 1st | 2nd | 3rd | 4th | 5th | 6th |
| ----- | --- | --- | --- | --- | --- | --- | --- |
| 1st   | 4   | 2   | —   | —   | —   | —   | —   |
| 2nd   | 5   | 3   | —   | —   | —   | —   | —   |
| 3rd   | 6   | 4   | —   | —   | —   | —   | —   |
| 4th   | 6   | 4   | 2   | —   | —   | —   | —   |
| 5th   | 6   | 4   | 3   | —   | —   | —   | —   |
| 6th   | 6   | 4   | 4   | —   | —   | —   | —   |
| 7th   | 6   | 5   | 4   | 2   | —   | —   | —   |
| 8th   | 6   | 5   | 4   | 3   | —   | —   | —   |
| 9th   | 6   | 5   | 4   | 4   | —   | —   | —   |
| 10th  | 6   | 5   | 5   | 4   | 2   | —   | —   |
| 11th  | 6   | 6   | 5   | 4   | 3   | —   | —   |
| 12th  | 6   | 6   | 5   | 4   | 4   | —   | —   |
| 13th  | 6   | 6   | 5   | 5   | 4   | 2   | —   |
| 14th  | 6   | 6   | 6   | 5   | 4   | 3   | —   |
| 15th  | 6   | 6   | 6   | 5   | 4   | 4   | —   |
| 16th  | 6   | 6   | 6   | 5   | 5   | 4   | 2   |
| 17th  | 6   | 6   | 6   | 6   | 5   | 4   | 3   |
| 18th  | 6   | 6   | 6   | 6   | 5   | 4   | 4   |
| 19th  | 6   | 6   | 6   | 6   | 5   | 5   | 4   |
| 20th  | 6   | 6   | 6   | 6   | 6   | 5   | 5   |

## Class Features

All of the following are class features of the hunter.

**Weapon and Armor Proficiency**: A hunter is proficient with all simple and martial weapons and with light armor, medium armor, and shields (except tower shields).

**Spells**: A hunter casts divine spells drawn from the [[rangoric-srd/spells/Druid Spell List|druid]] and [[rangoric-srd/spells/Ranger Spell List|ranger]] spell lists. Only druid spells of 6th level and lower and ranger spells are considered to be part of the hunter spell list. If a spell appears on both the druid and ranger spell lists, the hunter uses the lower of the two spell levels listed for the spell. For instance, _[[rangoric-srd/spells/Reduce Animal|reduce animal]]_ is a 2nd-level druid spell and a 3rd-level ranger spell, making it a 2nd-level hunter spell. Likewise, _[[rangoric-srd/spells/Detect Poison|detect poison]]_ is a 0-level druid spell and a 1st-level ranger spell, making it a 0-level hunter spell. The [[rangoric-srd/spells/Hunter Spell List|Hunter Spell List]] collects them. ^hunter-spells

The hunter can cast any spell she knows without preparing it ahead of time. To learn or cast a spell, a hunter must have a Wisdom score equal to at least 10 + the spell's level. The attack bonus of a hunter's spell is the spell's level + the hunter's Wisdom modifier.

A hunter cannot use spell completion or spell trigger magic items (without making a successful [[rangoric-srd/skills/Emulation|Emulation]] check) of druid spells of 7th level or higher. Her alignment may restrict her from casting certain spells opposed to her moral or ethical beliefs; see Chaotic, Evil, Good, and Lawful Spells, below.

Like other spellcasters, a hunter can cast only a certain number of spells of each spell level per day. Her base daily spell allotment is given on Table: The Hunter. In addition, she receives bonus spells per day if she has a high Wisdom score.

Unlike druids and rangers, a hunter's selection of spells is extremely limited. A hunter begins play knowing four 0-level spells and two 1st-level spells of her choice. At each new hunter level, she gains one or more new spells, as indicated on Table: Hunter Spells Known. Unlike spells per day, the number of spells a hunter knows is not affected by her Wisdom score; the numbers on Table: Hunter Spells Known are fixed.

In addition to the spells gained by hunters as they gain levels, each hunter also automatically adds all _[[rangoric-srd/spells/Summon Nature’s Ally I|summon nature’s ally]]_ spells to her list of spells known. These spells are added as soon as the hunter is capable of casting them.

At 5th level and at every 3 levels thereafter, a hunter can choose to learn a new spell in place of one she already knows. In effect, the hunter loses the old spell in exchange for the new one. The new spell's level must be the same as that of the spell being exchanged. A hunter may swap only a single spell at any given level, and must choose whether or not to swap the spell at the same time that she gains new spells known for the level. She cannot swap any _summon nature's ally_ spells.

Unlike a druid or ranger, a hunter need not prepare her spells in advance. She can cast any spell she knows at any time, assuming she has not yet used up her spells per day for that spell level.

**Orisons**: Hunters learn a number of orisons, or 0-level spells, as noted on Table: Hunter Spells Known. These spells are cast like any other spell, but they do not consume any slots and may be used again. ^hunter-orisons

**Chaotic, Evil, Good, and Lawful Spells**: A hunter can't cast spells of an alignment opposed to her own or her deity's (if she has one). Spells associated with particular alignments are indicated by the chaotic, evil, good, and lawful descriptors in their spell descriptions.

**Animal Companion (Ex)**: At 1st level, a hunter forms a bond with an animal companion. A hunter may begin play with any of the animals available to a [[rangoric-srd/classes/Druid#^druid-animal-companion|druid]]. This animal is a loyal companion that accompanies the hunter on her adventures. This ability functions like the druid [[rangoric-srd/classes/Druid#The Druid’s Animal Companion|animal companion]] ability (which is part of the [[rangoric-srd/classes/Druid#^druid-nature-bond|nature bond]] class feature). The hunter's effective druid level is equal to her hunter level. If a character receives an animal companion from more than one source, her effective druid levels stack for the purposes of determining the companion's statistics and abilities. A hunter may teach her companion [[rangoric-srd/class-options/hunters-tricks/Hunter's Tricks|hunter’s tricks]] from the [[rangoric-srd/class-options/archetypes/ranger/Skirmisher (Archetype)|skirmisher]] ranger archetype instead of standard tricks. ^hunter-animal-companion

If a hunter releases her companion from service or her animal companion perishes, she may gain a new one by performing a ceremony requiring 24 uninterrupted hours of prayer in the environment where the new companion typically lives. While the hunter's animal companion is dead, any animal she summons with a _[[rangoric-srd/spells/Summon Nature’s Ally I|summon nature’s ally]]_ spell remains for 1 minute per level instead of 1 round per level. A hunter cannot have more than one _summon nature's ally_ spell active in this way at one time. If this ability is used again, any existing _summon nature's ally_ immediately ends.

**Animal Focus (Su)**: At 1st level, a hunter can take on the aspect of an animal as a swift action. She must select one type of animal to emulate, gaining a bonus or special ability based on the type of animal emulated and her hunter level. The hunter can use this ability for a number of minutes per day equal to her level. This duration does not need to be consecutive, but must be spent in 1-minute increments. The hunter can emulate only one animal at a time. ^hunter-animal-focus

The hunter can also apply one of these aspects to her animal companion. Unlike with the hunter herself, there is no duration on the animal aspect applied to her animal companion. An aspect applied in this way does not count against the hunter's minutes of duration per day—it remains in effect until the hunter changes it. The companion's aspect can be the same aspect the hunter has taken on or a different one. The hunter can select or change the animal foci on both herself and her animal companion as part of the same swift action.

If the hunter's animal companion is dead, the hunter can apply her companion's animal focus to herself instead of her animal companion. This is in addition to the normal one she can choose, and (as with a companion's focus) remains in effect until the hunter changes it instead of counting against her minutes per day.

The animals a hunter can emulate are below; each has its own note in [[rangoric-srd/class-options/animal-foci/Animal Foci|Animal Foci]].

![[rangoric-srd/class-options/animal-foci/Bat (Animal Focus)]]

![[rangoric-srd/class-options/animal-foci/Bear (Animal Focus)]]

![[rangoric-srd/class-options/animal-foci/Bull (Animal Focus)]]

![[rangoric-srd/class-options/animal-foci/Falcon (Animal Focus)]]

![[rangoric-srd/class-options/animal-foci/Frog (Animal Focus)]]

![[rangoric-srd/class-options/animal-foci/Monkey (Animal Focus)]]

![[rangoric-srd/class-options/animal-foci/Mouse (Animal Focus)]]

![[rangoric-srd/class-options/animal-foci/Owl (Animal Focus)]]

![[rangoric-srd/class-options/animal-foci/Snake (Animal Focus)]]

![[rangoric-srd/class-options/animal-foci/Stag (Animal Focus)]]

![[rangoric-srd/class-options/animal-foci/Tiger (Animal Focus)]]

![[rangoric-srd/class-options/animal-foci/Wolf (Animal Focus)]]

**Nature Training (Ex)**: A hunter counts her total hunter level as both [[rangoric-srd/classes/Druid|druid]] levels and [[rangoric-srd/classes/Ranger|ranger]] levels for the purpose of qualifying for feats, traits, and options that modify or improve an animal companion. ^hunter-nature-training

**Wild Empathy (Ex)**: A hunter can improve the attitude of an animal, as the druid’s [[rangoric-srd/classes/Druid#^druid-wild-empathy|wild empathy]] ability, adding her hunter level and her Charisma modifier to the check. ^hunter-wild-empathy

**Precise Companion (Ex)**: At 2nd level, a hunter chooses either [[rangoric-srd/feats/Precise Shot|Precise Shot]] or [[rangoric-srd/feats/Outflank|Outflank]] as a bonus feat. She does not need to meet the prerequisites for this feat. If she chooses Outflank, she automatically grants this feat to her [[rangoric-srd/classes/Hunter#^hunter-animal-companion|animal companion]] as well. ^hunter-precise-companion

**Track (Ex)**: At 2nd level, a hunter gains [[rangoric-srd/feats/Track|Track]] as a bonus feat, and adds 1/2 her level to [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] checks made to follow tracks. ^hunter-track

**Hunter Tactics (Ex)**: At 3rd level, the hunter automatically grants her [[rangoric-srd/feats/Feats Overview#^teamwork-feats|teamwork feats]] to her [[rangoric-srd/classes/Hunter#^hunter-animal-companion|animal companion]]. The companion doesn't need to meet the prerequisites of these teamwork feats. ^hunter-tactics

**Teamwork Feat**: At 3rd level and every 3 levels thereafter, the hunter gains a bonus [[rangoric-srd/feats/Feats Overview#^teamwork-feats|teamwork feat]] in addition to those gained from normal advancement. The hunter must meet the prerequisites of the selected bonus teamwork feat. ^hunter-teamwork-feat

As a standard action, the hunter can choose to learn a new bonus teamwork feat in place of the most recent bonus teamwork feat she has already learned. In effect, the hunter loses the bonus feat in exchange for the new one. She can change only the most recent teamwork feat gained, and must meet the prerequisites for the newly selected feat. A hunter can change her most recent teamwork feat a number of times per day equal to her Wisdom modifier (minimum 1). Whenever she gains a new teamwork feat, her previous teamwork feats become permanent.

**Improved Empathic Link (Su)**: At 4th level, the hunter gains an empathic link with her animal companion. This functions like an [[rangoric-srd/class-options/familiars/Familiars#^familiar-empathic-link|empathic link]] with a familiar, except the hunter can also see through a companion's eyes as a swift action, maintaining this connection as long as she likes (as long as the companion is within 1 mile) and ending it as a free action. The hunter is [[rangoric-srd/rules/conditions/Blinded (Condition)|blinded]] while maintaining this connection. ^hunter-improved-empathic-link

**Woodland Stride (Ex)**: At 5th level, a hunter and her animal companion may move through any sort of undergrowth (such as natural thorns, briars, overgrown areas, and similar terrain) at their normal speed and without taking damage or suffering any other impairment. ^hunter-woodland-stride

Thorns, briars, and overgrown areas that are enchanted or magically manipulated to impede motion will still affect the hunter and her animal companion.

**Bonus Tricks (Ex)**: At 7th level and every 6 levels thereafter, a hunter’s animal companion learns a bonus [[rangoric-srd/skills/Animal Handling|trick]] (in addition to the [[rangoric-srd/classes/Druid#^animal-companion-bonus-tricks|bonus tricks]] gained from the hunter’s effective druid level). ^hunter-bonus-tricks

**Second Animal Focus (Su)**: At 8th level, whenever a hunter uses her [[rangoric-srd/classes/Hunter#^hunter-animal-focus|animal focus]] ability, she selects two different animal aspects for herself instead of one, and can assign two aspects to her companion instead of one. As with the companion's previous aspect, the second one does not count against the minutes per day a hunter can take on an aspect. ^hunter-second-animal-focus

If the hunter's animal companion is dead and the hunter has applied the companion's animal aspect to herself, that aspect does not count toward her maximum of two aspects at once. The hunter can still apply only one of her dead companion's aspects to herself, not both.

**Swift Tracker (Ex)**: At 8th level, a hunter can move at her normal speed while using [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] to follow tracks without taking the normal –5 penalty. She takes only a –10 penalty (instead of the normal –20) when moving at up to twice normal speed while tracking. ^hunter-swift-tracker

**Raise Animal Companion (Sp)**: At 10th level, a hunter gains _[[rangoric-srd/spells/Raise Animal Companion|raise animal companion]]_ as a spell-like ability; this is not restricted to raising only her own animal companion. Using this spell-like ability gives the hunter a permanent [[rangoric-srd/rules/Special Abilities and Conditions#Energy Drain and Negative Levels|negative level]]. This negative level cannot be overcome in any way (including by _[[rangoric-srd/spells/Restoration|restoration]]_), but automatically ends after 24 hours. At 16th level, this functions as _[[rangoric-srd/spells/Resurrection|resurrection]]_ instead of _[[rangoric-srd/spells/Raise Dead|raise dead]]_, but otherwise operates as normal. ^hunter-raise-animal-companion

**Speak with Master (Ex)**: At 11th level, a hunter and her animal companion can communicate verbally, as if they were using a common language. Other creatures cannot understand the communication without magical aid. ^hunter-speak-with-master

**Greater Empathic Link (Su)**: At 14th level, the range of the hunter’s [[rangoric-srd/classes/Hunter#^hunter-improved-empathic-link|empathic link]] with her animal companion increases to 10 miles. If the animal companion is within 1 mile, the hunter can communicate with it telepathically. ^hunter-greater-empathic-link

**One with the Wild (Ex)**: At 17th level, the hunter and her animal companion are respected or even feared by other animals, so long as the animals are approximately of the same type as any of the hunter’s current [[rangoric-srd/class-options/animal-foci/Animal Foci|animal foci]]: bat for bats, tiger with felines, falcon for birds, snake for reptiles, and so on. No animal in this category (including dire varieties) willingly attacks the hunter or her companion unless magically compelled to or if the hunter or companion attacks it first. ^hunter-one-with-the-wild

The hunter and her companion can attempt to [[rangoric-srd/skills/Intimidation|demoralize]] animals in the appropriate category as a swift action, rolling 1d20 and adding the hunter's level and her Charisma modifier to determine the [[rangoric-srd/skills/Intimidation|Intimidation]] check result.

**Master Hunter (Ex)**: At 20th level, a hunter becomes a master hunter, able to track down foes with ease. She can always move at full speed while using [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] to follow tracks without penalty. ^hunter-master-hunter

Additionally, each day when the hunter regains her spells, she chooses one [[rangoric-srd/classes/Hunter#^hunter-animal-focus|animal focus]] to be active on herself for the entire day. This focus is in addition to using her animal focus class ability (including the additional focus ability she is able to use on herself if her animal companion is dead).

**Archetypes**: A hunter can take one or more [[rangoric-srd/class-options/archetypes/Archetypes|archetypes]], which replace some of the class features above with others. The hunter’s archetypes, with what each replaces: ^hunter-archetypes

![[rangoric-srd/class-options/archetypes/Archetypes Index.base#Hunter]]

**Class Bonuses**: Members of some ancestries gain a [[rangoric-srd/ancestries/PC Ancestries#^class-bonuses|class bonus]] for each level they have in this class. The hunter’s class bonuses, by ancestry: ^hunter-class-bonuses

![[rangoric-srd/ancestries/class-bonuses/Class Bonuses.base#Hunter]]
