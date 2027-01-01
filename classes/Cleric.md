---
srd-type: "class"
section: "Classes"
alignment: "A cleric’s alignment must be within one step of his deity’s (that is, it may be one step away on either the lawful–chaotic axis or the good–evil axis, but not both). A cleric may not be neutral unless his deity’s alignment is also neutral"
hit-die: "d8"
bab: medium
fort: good
ref: poor
will: good
skill-points: "2 + Int modifier"
status: draft
pi-review: 2026-11-07
kind: "Class"
image: "[[rangoric-art/pictures/class-default.png]]"
cssclasses: [srd-card, srd-class]
decks:
  - id: cleric-spellcasting-level
    name: "Spellcasting"
    capacity:
      - tag: spellcasting/cleric
        value: 1
  - id: cleric-features
    name: "Class Features"
    cards: [hit-die-d8, bab-medium, fortitude-good, reflex-poor, will-good, skill-points-2, cleric-level-point]
  - id: cleric-domains
    name: "Domains"
    capacity:
      - tag: cleric-domain
        value: 2
      - tag: domain/air
        value: 1
      - tag: domain/animal
        value: 1
      - tag: domain/artifice
        value: 1
      - tag: domain/chaos
        value: 1
      - tag: domain/charm
        value: 1
      - tag: domain/community
        value: 1
      - tag: domain/creation
        value: 1
      - tag: domain/darkness
        value: 1
      - tag: domain/death
        value: 1
      - tag: domain/destruction
        value: 1
      - tag: domain/dream
        value: 1
      - tag: domain/earth
        value: 1
      - tag: domain/enchantment
        value: 1
      - tag: domain/evil
        value: 1
      - tag: domain/fey
        value: 1
      - tag: domain/fey-roads
        value: 1
      - tag: domain/fire
        value: 1
      - tag: domain/glory
        value: 1
      - tag: domain/good
        value: 1
      - tag: domain/healing
        value: 1
      - tag: domain/illusion
        value: 1
      - tag: domain/knowledge
        value: 1
      - tag: domain/law
        value: 1
      - tag: domain/liberation
        value: 1
      - tag: domain/luck
        value: 1
      - tag: domain/madness
        value: 1
      - tag: domain/magic
        value: 1
      - tag: domain/nobility
        value: 1
      - tag: domain/plant
        value: 1
      - tag: domain/protection
        value: 1
      - tag: domain/repose
        value: 1
      - tag: domain/rune
        value: 1
      - tag: domain/skalykind
        value: 1
      - tag: domain/strength
        value: 1
      - tag: domain/sun
        value: 1
      - tag: domain/travel
        value: 1
      - tag: domain/trickery
        value: 1
      - tag: domain/war
        value: 1
      - tag: domain/water
        value: 1
      - tag: domain/weather
        value: 1
  - id: cleric-spell-levels
    name: "Spell Levels"
    cards: [cleric-spells-0, cleric-spells-1, cleric-spells-2, cleric-spells-3, cleric-spells-4, cleric-spells-5, cleric-spells-6, cleric-spells-7, cleric-spells-8, cleric-spells-9]
cards:
  - id: cleric-bonus-languages
    name: "Bonus Languages"
    effects:
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-celestial
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-abyssal
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-infernal
  - id: cleric-spellcasting
    name: "Cleric Spellcasting"
    tags: [spellcasting, spellcasting/cleric, spellcasting-ability/wisdom, spell-type/divine, unique, abstract]
    effects:
      - on: Cleric Caster Level
        type: levels
        magnitude: 1
      - override: query-cleric-caster-level
      - override: query-cleric-caster-level-for
      - override: query-cleric-casts-spell-level
      - override: query-cleric-on-spell-list
  - id: query-cleric-caster-level
    name: "Cleric Caster Level"
    tags: [query]
    overrides: query-caster-level
    steps:
      - add-value: [Cleric Caster Level, Caster Level]
        best-of: [alchemical, competence, enhancement, inherent, insight, luck, morale, profane, sacred, trait]
        sum-of: [levels, ancestry, circumstance, untyped, penalty]
      - add-query: query-negative-level-penalty
      - at-least: 0
  - id: query-cleric-caster-level-for
    name: "Cleric Caster Level For"
    tags: [query]
    overrides: query-caster-level-for
    params: [casting]
    steps:
      - count-cards-by-tags: [spellcasting/cleric, $casting]
      - at-most: 1
      - multiply-query: query-cleric-caster-level
  - id: query-cleric-casts-spell-level
    name: "Cleric Casts Spell Level"
    tags: [query]
    overrides: query-casts-spell-level
    params: [casting, spell-level]
    steps:
      - count-cards-by-tags: [spellcasting/cleric, $casting]
      - at-most: 1
      - multiply-query: query-spell-level-reached
        query-params:
          highest-spell-level: Cleric Highest Spell Level
          lowest-spell-level: 0
          spell-level: $spell-level
      - multiply-query: query-spell-level-score-met
        query-params:
          class: spellcasting/cleric
          ability-for: spellcasting-ability-for/cleric
          spell-level: $spell-level
  - id: query-cleric-on-spell-list
    name: "Cleric On Spell List"
    tags: [query]
    overrides: query-on-spell-list
    params: [casting]
    steps:
      - count-subject-tags: spell-level/cleric-0
      - count-subject-tags: spell-level/cleric-1
      - count-subject-tags: spell-level/cleric-2
      - count-subject-tags: spell-level/cleric-3
      - count-subject-tags: spell-level/cleric-4
      - count-subject-tags: spell-level/cleric-5
      - count-subject-tags: spell-level/cleric-6
      - count-subject-tags: spell-level/cleric-7
      - count-subject-tags: spell-level/cleric-8
      - count-subject-tags: spell-level/cleric-9
      - at-most: 1
      - multiply-query: query-casts-as
        query-params:
          class: spellcasting/cleric
          casting: $casting
  - id: cleric-spellcasting-1
    base: cleric-spellcasting
    name: "Cleric Spellcasting 1"
    decks: [cleric-spell-levels]
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/cleric
        minimum: 1
    effects:
      - on: Cleric Highest Spell Level
        type: base
        magnitude: 1
      - on: Cleric Spells per Day (0)
        type: base
        magnitude: 3
      - on: Cleric Spells per Day (1st)
        type: base
        magnitude: 1
  - id: cleric-spellcasting-2
    base: cleric-spellcasting
    name: "Cleric Spellcasting 2"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/cleric
        minimum: 1
    effects:
      - on: Cleric Spells per Day (0)
        type: base
        magnitude: 4
      - on: Cleric Spells per Day (1st)
        type: base
        magnitude: 2
  - id: cleric-spellcasting-3
    base: cleric-spellcasting
    name: "Cleric Spellcasting 3"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/cleric
        minimum: 2
    effects:
      - on: Cleric Highest Spell Level
        type: base
        magnitude: 2
      - on: Cleric Spells per Day (2nd)
        type: base
        magnitude: 1
  - id: cleric-spellcasting-4
    base: cleric-spellcasting
    name: "Cleric Spellcasting 4"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/cleric
        minimum: 3
    effects:
      - on: Cleric Spells per Day (0)
        type: base
        magnitude: 5
      - on: Cleric Spells per Day (1st)
        type: base
        magnitude: 3
      - on: Cleric Spells per Day (2nd)
        type: base
        magnitude: 2
  - id: cleric-spellcasting-5
    base: cleric-spellcasting
    name: "Cleric Spellcasting 5"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/cleric
        minimum: 4
    effects:
      - on: Cleric Highest Spell Level
        type: base
        magnitude: 3
      - on: Cleric Spells per Day (3rd)
        type: base
        magnitude: 1
  - id: cleric-spellcasting-6
    base: cleric-spellcasting
    name: "Cleric Spellcasting 6"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/cleric
        minimum: 5
    effects:
      - on: Cleric Spells per Day (2nd)
        type: base
        magnitude: 3
      - on: Cleric Spells per Day (3rd)
        type: base
        magnitude: 2
  - id: cleric-spellcasting-7
    base: cleric-spellcasting
    name: "Cleric Spellcasting 7"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/cleric
        minimum: 6
    effects:
      - on: Cleric Highest Spell Level
        type: base
        magnitude: 4
      - on: Cleric Spells per Day (0)
        type: base
        magnitude: 6
      - on: Cleric Spells per Day (1st)
        type: base
        magnitude: 4
      - on: Cleric Spells per Day (4th)
        type: base
        magnitude: 1
  - id: cleric-spellcasting-8
    base: cleric-spellcasting
    name: "Cleric Spellcasting 8"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/cleric
        minimum: 7
    effects:
      - on: Cleric Spells per Day (3rd)
        type: base
        magnitude: 3
      - on: Cleric Spells per Day (4th)
        type: base
        magnitude: 2
  - id: cleric-spellcasting-9
    base: cleric-spellcasting
    name: "Cleric Spellcasting 9"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/cleric
        minimum: 8
    effects:
      - on: Cleric Highest Spell Level
        type: base
        magnitude: 5
      - on: Cleric Spells per Day (2nd)
        type: base
        magnitude: 4
      - on: Cleric Spells per Day (5th)
        type: base
        magnitude: 1
  - id: cleric-spellcasting-10
    base: cleric-spellcasting
    name: "Cleric Spellcasting 10"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/cleric
        minimum: 9
    effects:
      - on: Cleric Spells per Day (4th)
        type: base
        magnitude: 3
      - on: Cleric Spells per Day (5th)
        type: base
        magnitude: 2
  - id: cleric-spellcasting-11
    base: cleric-spellcasting
    name: "Cleric Spellcasting 11"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/cleric
        minimum: 10
    effects:
      - on: Cleric Highest Spell Level
        type: base
        magnitude: 6
      - on: Cleric Spells per Day (1st)
        type: base
        magnitude: 5
      - on: Cleric Spells per Day (3rd)
        type: base
        magnitude: 4
      - on: Cleric Spells per Day (6th)
        type: base
        magnitude: 1
  - id: cleric-spellcasting-12
    base: cleric-spellcasting
    name: "Cleric Spellcasting 12"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/cleric
        minimum: 11
    effects:
      - on: Cleric Spells per Day (5th)
        type: base
        magnitude: 3
      - on: Cleric Spells per Day (6th)
        type: base
        magnitude: 2
  - id: cleric-spellcasting-13
    base: cleric-spellcasting
    name: "Cleric Spellcasting 13"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/cleric
        minimum: 12
    effects:
      - on: Cleric Highest Spell Level
        type: base
        magnitude: 7
      - on: Cleric Spells per Day (2nd)
        type: base
        magnitude: 5
      - on: Cleric Spells per Day (4th)
        type: base
        magnitude: 4
      - on: Cleric Spells per Day (7th)
        type: base
        magnitude: 1
  - id: cleric-spellcasting-14
    base: cleric-spellcasting
    name: "Cleric Spellcasting 14"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/cleric
        minimum: 13
    effects:
      - on: Cleric Spells per Day (6th)
        type: base
        magnitude: 3
      - on: Cleric Spells per Day (7th)
        type: base
        magnitude: 2
  - id: cleric-spellcasting-15
    base: cleric-spellcasting
    name: "Cleric Spellcasting 15"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/cleric
        minimum: 14
    effects:
      - on: Cleric Highest Spell Level
        type: base
        magnitude: 8
      - on: Cleric Spells per Day (3rd)
        type: base
        magnitude: 5
      - on: Cleric Spells per Day (5th)
        type: base
        magnitude: 4
      - on: Cleric Spells per Day (8th)
        type: base
        magnitude: 1
  - id: cleric-spellcasting-16
    base: cleric-spellcasting
    name: "Cleric Spellcasting 16"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/cleric
        minimum: 15
    effects:
      - on: Cleric Spells per Day (7th)
        type: base
        magnitude: 3
      - on: Cleric Spells per Day (8th)
        type: base
        magnitude: 2
  - id: cleric-spellcasting-17
    base: cleric-spellcasting
    name: "Cleric Spellcasting 17"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/cleric
        minimum: 16
    effects:
      - on: Cleric Highest Spell Level
        type: base
        magnitude: 9
      - on: Cleric Spells per Day (4th)
        type: base
        magnitude: 5
      - on: Cleric Spells per Day (6th)
        type: base
        magnitude: 4
      - on: Cleric Spells per Day (9th)
        type: base
        magnitude: 1
  - id: cleric-spellcasting-18
    base: cleric-spellcasting
    name: "Cleric Spellcasting 18"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/cleric
        minimum: 17
    effects:
      - on: Cleric Spells per Day (8th)
        type: base
        magnitude: 3
      - on: Cleric Spells per Day (9th)
        type: base
        magnitude: 2
  - id: cleric-spellcasting-19
    base: cleric-spellcasting
    name: "Cleric Spellcasting 19"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/cleric
        minimum: 18
    effects:
      - on: Cleric Spells per Day (5th)
        type: base
        magnitude: 5
      - on: Cleric Spells per Day (7th)
        type: base
        magnitude: 4
      - on: Cleric Spells per Day (9th)
        type: base
        magnitude: 3
  - id: cleric-spellcasting-20
    base: cleric-spellcasting
    name: "Cleric Spellcasting 20"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/cleric
        minimum: 19
    effects:
      - on: Cleric Spells per Day (8th)
        type: base
        magnitude: 4
      - on: Cleric Spells per Day (9th)
        type: base
        magnitude: 4
  - id: cleric-level-0
    name: "Cleric"
    tags: [class-level, class-level/cleric, level-slot, abstract, unique]
    decks: [cleric-features, cleric-spellcasting-level]
  - id: cleric-level-1
    base: cleric-level-0
    name: "Cleric 1"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/cleric
        maximum: 0
        as-of: levels
    decks:
      - id: cleric-features
        cards: [fortitude-good-bonus, will-good-bonus, cleric-bonus-languages, cleric-aura, cleric-channel-energy, cleric-domain-spells, cleric-orisons, cleric-spontaneous-casting]
      - id: cleric-class-skills
        name: "Class Skills"
        cards: [class-skill-arcana, class-skill-fieldcraft, class-skill-medicine, class-skill-mysticism, class-skill-persuasion, class-skill-sense-motive, class-skill-society, class-skill-theology]
      - id: proficiencies
        name: "Proficiencies"
        cards: [simple-weapon-proficiency, armor-proficiency-light, armor-proficiency-medium, armor-proficiency-heavy, shield-proficiency]
      - cleric-domains
  - id: cleric-level-2
    base: cleric-level-0
    name: "Cleric 2"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/cleric
        minimum: 1
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/cleric
        maximum: 1
        as-of: levels
  - id: cleric-level-3
    base: cleric-level-0
    name: "Cleric 3"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/cleric
        minimum: 2
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/cleric
        maximum: 2
        as-of: levels
  - id: cleric-level-4
    base: cleric-level-0
    name: "Cleric 4"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/cleric
        minimum: 3
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/cleric
        maximum: 3
        as-of: levels
  - id: cleric-level-5
    base: cleric-level-0
    name: "Cleric 5"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/cleric
        minimum: 4
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/cleric
        maximum: 4
        as-of: levels
  - id: cleric-level-6
    base: cleric-level-0
    name: "Cleric 6"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/cleric
        minimum: 5
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/cleric
        maximum: 5
        as-of: levels
  - id: cleric-level-7
    base: cleric-level-0
    name: "Cleric 7"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/cleric
        minimum: 6
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/cleric
        maximum: 6
        as-of: levels
  - id: cleric-level-8
    base: cleric-level-0
    name: "Cleric 8"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/cleric
        minimum: 7
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/cleric
        maximum: 7
        as-of: levels
  - id: cleric-level-9
    base: cleric-level-0
    name: "Cleric 9"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/cleric
        minimum: 8
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/cleric
        maximum: 8
        as-of: levels
  - id: cleric-level-10
    base: cleric-level-0
    name: "Cleric 10"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/cleric
        minimum: 9
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/cleric
        maximum: 9
        as-of: levels
  - id: cleric-level-11
    base: cleric-level-0
    name: "Cleric 11"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/cleric
        minimum: 10
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/cleric
        maximum: 10
        as-of: levels
  - id: cleric-level-12
    base: cleric-level-0
    name: "Cleric 12"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/cleric
        minimum: 11
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/cleric
        maximum: 11
        as-of: levels
  - id: cleric-level-13
    base: cleric-level-0
    name: "Cleric 13"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/cleric
        minimum: 12
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/cleric
        maximum: 12
        as-of: levels
  - id: cleric-level-14
    base: cleric-level-0
    name: "Cleric 14"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/cleric
        minimum: 13
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/cleric
        maximum: 13
        as-of: levels
  - id: cleric-level-15
    base: cleric-level-0
    name: "Cleric 15"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/cleric
        minimum: 14
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/cleric
        maximum: 14
        as-of: levels
  - id: cleric-level-16
    base: cleric-level-0
    name: "Cleric 16"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/cleric
        minimum: 15
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/cleric
        maximum: 15
        as-of: levels
  - id: cleric-level-17
    base: cleric-level-0
    name: "Cleric 17"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/cleric
        minimum: 16
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/cleric
        maximum: 16
        as-of: levels
  - id: cleric-level-18
    base: cleric-level-0
    name: "Cleric 18"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/cleric
        minimum: 17
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/cleric
        maximum: 17
        as-of: levels
  - id: cleric-level-19
    base: cleric-level-0
    name: "Cleric 19"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/cleric
        minimum: 18
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/cleric
        maximum: 18
        as-of: levels
  - id: cleric-level-20
    base: cleric-level-0
    name: "Cleric 20"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/cleric
        minimum: 19
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/cleric
        maximum: 19
        as-of: levels
  - id: cleric-level-point
    name: "Cleric Level +1"
    on: Cleric Level
    type: levels
    magnitude: 1
  - id: query-cleric-level
    name: "Cleric Level"
    tags: [query]
    steps:
      - add-value: Cleric Level
        sum-of: [levels]
  - id: query-cleric-domain-slots
    name: "Cleric Domain Slots"
    tags: [query]
    params: [spell-level]
    steps:
      - add-value: Cleric Domain Slots
        best-of: [base]
      - multiply-query: query-bonus-spells-apply
        query-params:
          highest-spell-level: Cleric Highest Spell Level
          spell-level: $spell-level
  - id: cleric-aura
    name: "Aura"
  - id: cleric-channel-energy
    name: "Channel Energy"
    decks:
      - id: cleric-channel-energy-kind
        name: "Energy"
        capacity:
          - tag: channel-energy-kind/cleric
            value: 1
  - id: cleric-channel-positive-energy
    base: channel-positive-energy
    name: "Channel Positive Energy"
    tags: [channel-energy-kind/cleric]
    scalars:
      - id: uses-spent
        max: query-cleric-channel-uses
    decks:
      - id: actions
        name: "Actions"
        cards: [cleric-channel-positive-energy-heal, cleric-channel-positive-energy-harm]
  - id: cleric-channel-negative-energy
    base: channel-negative-energy
    name: "Channel Negative Energy"
    tags: [channel-energy-kind/cleric]
    scalars:
      - id: uses-spent
        max: query-cleric-channel-uses
    decks:
      - id: actions
        name: "Actions"
        cards: [cleric-channel-negative-energy-harm, cleric-channel-negative-energy-heal]
  - id: cleric-channel-positive-energy-heal
    name: "Channel Positive Energy: Heal the Living"
    tags: [action]
    action-type: standard
    target: area
    actor-may-be-target: true
    target-prerequisites:
      - query: query-channel-living
        minimum: 1
    do:
      - id: dice
        roll: query-cleric-channel-dice
        die-sides: 6
    apply:
      - heal: dice
    recoil:
      - spend: uses-spent
        of: cleric-channel-positive-energy
  - id: cleric-channel-positive-energy-harm
    name: "Channel Positive Energy: Harm Undead"
    tags: [action]
    action-type: standard
    target: area
    actor-may-be-target: true
    target-prerequisites:
      - query: query-channel-undead
        minimum: 1
    do:
      - id: dice
        roll: query-cleric-channel-dice
        die-sides: 6
        damage-types: positive-energy
      - id: will
        attack-defense: query-will
        attack-query: query-cleric-channel-attack
    apply:
      - damage: dice
        half-on-miss: will
    recoil:
      - spend: uses-spent
        of: cleric-channel-positive-energy
  - id: cleric-channel-negative-energy-harm
    name: "Channel Negative Energy: Harm the Living"
    tags: [action]
    action-type: standard
    target: area
    actor-may-be-target: true
    target-prerequisites:
      - query: query-channel-living
        minimum: 1
    do:
      - id: dice
        roll: query-cleric-channel-dice
        die-sides: 6
        damage-types: negative-energy
      - id: will
        attack-defense: query-will
        attack-query: query-cleric-channel-attack
    apply:
      - damage: dice
        half-on-miss: will
    recoil:
      - spend: uses-spent
        of: cleric-channel-negative-energy
  - id: cleric-channel-negative-energy-heal
    name: "Channel Negative Energy: Heal Undead"
    tags: [action]
    action-type: standard
    target: area
    actor-may-be-target: true
    target-prerequisites:
      - query: query-channel-undead
        minimum: 1
    do:
      - id: dice
        roll: query-cleric-channel-dice
        die-sides: 6
    apply:
      - heal: dice
    recoil:
      - spend: uses-spent
        of: cleric-channel-negative-energy
  - id: query-cleric-channel-uses
    name: "Cleric Channel Energy Uses"
    tags: [query]
    steps:
      - add: 3
      - add-query: query-charisma-modifier
      - add-value: Channel Energy Uses
        sum-of: [untyped]
      - at-least: 0
  - id: query-cleric-channel-dice
    name: "Cleric Channel Energy Dice"
    tags: [query]
    steps:
      - add-query: query-cleric-level
      - add: 1
      - divide: 2
  - id: query-cleric-channel-attack
    name: "Cleric Channel Energy Attack"
    tags: [query]
    steps:
      - add-query: query-cleric-level
      - divide: 2
      - add-query: query-charisma-modifier
      - add-value: Channel Energy Attack
        sum-of: [untyped]
  - id: cleric-domain-spells
    name: "Domain Spells"
    on: Cleric Domain Slots
    type: base
    magnitude: 1
  - id: cleric-orisons
    name: "Orisons"
  - id: cleric-spontaneous-casting
    name: "Spontaneous Casting"
  - id: cleric-spells-0
    name: "Cleric Spells (0)"
    tags: [action]
    decks:
      - id: cleric-prepared-0
        name: "Prepared (0)"
        capacity:
          - tag: spell-level/cleric-0
            value: query-spells-per-day
            query-params:
              class: spellcasting/cleric
              ability-for: spellcasting-ability-for/cleric
              spells-per-day: Cleric Spells per Day (0)
              highest-spell-level: Cleric Highest Spell Level
              spell-level: 0
    do:
      - id: cast
        cast: cleric-prepared-0
        spell-levels:
          - level: 0
            tag: spell-level/cleric-0
        caster-level: query-cleric-caster-level
        query-params:
          class: spellcasting/cleric
          ability-for: spellcasting-ability-for/cleric
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2
            minimum: 0
  - id: cleric-spells-1
    name: "Cleric Spells (1st)"
    tags: [action]
    decks:
      - id: cleric-prepared-1
        name: "Prepared (1st)"
        capacity:
          - tag: [spell-level/cleric-0, spell-level/cleric-1]
            value: query-spells-per-day
            query-params:
              class: spellcasting/cleric
              ability-for: spellcasting-ability-for/cleric
              spells-per-day: Cleric Spells per Day (1st)
              highest-spell-level: Cleric Highest Spell Level
              spell-level: 1
    do:
      - id: cast
        cast: cleric-prepared-1
        spell-levels:
          - level: 0
            tag: spell-level/cleric-0
          - level: 1
            tag: spell-level/cleric-1
        caster-level: query-cleric-caster-level
        query-params:
          class: spellcasting/cleric
          ability-for: spellcasting-ability-for/cleric
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
  - id: cleric-spells-2
    name: "Cleric Spells (2nd)"
    tags: [action]
    decks:
      - id: cleric-prepared-2
        name: "Prepared (2nd)"
        capacity:
          - tag: [spell-level/cleric-0, spell-level/cleric-1, spell-level/cleric-2]
            value: query-spells-per-day
            query-params:
              class: spellcasting/cleric
              ability-for: spellcasting-ability-for/cleric
              spells-per-day: Cleric Spells per Day (2nd)
              highest-spell-level: Cleric Highest Spell Level
              spell-level: 2
    do:
      - id: cast
        cast: cleric-prepared-2
        spell-levels:
          - level: 0
            tag: spell-level/cleric-0
          - level: 1
            tag: spell-level/cleric-1
          - level: 2
            tag: spell-level/cleric-2
        caster-level: query-cleric-caster-level
        query-params:
          class: spellcasting/cleric
          ability-for: spellcasting-ability-for/cleric
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
  - id: cleric-spells-3
    name: "Cleric Spells (3rd)"
    tags: [action]
    decks:
      - id: cleric-prepared-3
        name: "Prepared (3rd)"
        capacity:
          - tag: [spell-level/cleric-0, spell-level/cleric-1, spell-level/cleric-2, spell-level/cleric-3]
            value: query-spells-per-day
            query-params:
              class: spellcasting/cleric
              ability-for: spellcasting-ability-for/cleric
              spells-per-day: Cleric Spells per Day (3rd)
              highest-spell-level: Cleric Highest Spell Level
              spell-level: 3
    do:
      - id: cast
        cast: cleric-prepared-3
        spell-levels:
          - level: 0
            tag: spell-level/cleric-0
          - level: 1
            tag: spell-level/cleric-1
          - level: 2
            tag: spell-level/cleric-2
          - level: 3
            tag: spell-level/cleric-3
        caster-level: query-cleric-caster-level
        query-params:
          class: spellcasting/cleric
          ability-for: spellcasting-ability-for/cleric
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
  - id: cleric-spells-4
    name: "Cleric Spells (4th)"
    tags: [action]
    decks:
      - id: cleric-prepared-4
        name: "Prepared (4th)"
        capacity:
          - tag: [spell-level/cleric-0, spell-level/cleric-1, spell-level/cleric-2, spell-level/cleric-3, spell-level/cleric-4]
            value: query-spells-per-day
            query-params:
              class: spellcasting/cleric
              ability-for: spellcasting-ability-for/cleric
              spells-per-day: Cleric Spells per Day (4th)
              highest-spell-level: Cleric Highest Spell Level
              spell-level: 4
    do:
      - id: cast
        cast: cleric-prepared-4
        spell-levels:
          - level: 0
            tag: spell-level/cleric-0
          - level: 1
            tag: spell-level/cleric-1
          - level: 2
            tag: spell-level/cleric-2
          - level: 3
            tag: spell-level/cleric-3
          - level: 4
            tag: spell-level/cleric-4
        caster-level: query-cleric-caster-level
        query-params:
          class: spellcasting/cleric
          ability-for: spellcasting-ability-for/cleric
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
  - id: cleric-spells-5
    name: "Cleric Spells (5th)"
    tags: [action]
    decks:
      - id: cleric-prepared-5
        name: "Prepared (5th)"
        capacity:
          - tag: [spell-level/cleric-0, spell-level/cleric-1, spell-level/cleric-2, spell-level/cleric-3, spell-level/cleric-4, spell-level/cleric-5]
            value: query-spells-per-day
            query-params:
              class: spellcasting/cleric
              ability-for: spellcasting-ability-for/cleric
              spells-per-day: Cleric Spells per Day (5th)
              highest-spell-level: Cleric Highest Spell Level
              spell-level: 5
    do:
      - id: cast
        cast: cleric-prepared-5
        spell-levels:
          - level: 0
            tag: spell-level/cleric-0
          - level: 1
            tag: spell-level/cleric-1
          - level: 2
            tag: spell-level/cleric-2
          - level: 3
            tag: spell-level/cleric-3
          - level: 4
            tag: spell-level/cleric-4
          - level: 5
            tag: spell-level/cleric-5
        caster-level: query-cleric-caster-level
        query-params:
          class: spellcasting/cleric
          ability-for: spellcasting-ability-for/cleric
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
  - id: cleric-spells-6
    name: "Cleric Spells (6th)"
    tags: [action]
    decks:
      - id: cleric-prepared-6
        name: "Prepared (6th)"
        capacity:
          - tag: [spell-level/cleric-0, spell-level/cleric-1, spell-level/cleric-2, spell-level/cleric-3, spell-level/cleric-4, spell-level/cleric-5, spell-level/cleric-6]
            value: query-spells-per-day
            query-params:
              class: spellcasting/cleric
              ability-for: spellcasting-ability-for/cleric
              spells-per-day: Cleric Spells per Day (6th)
              highest-spell-level: Cleric Highest Spell Level
              spell-level: 6
    do:
      - id: cast
        cast: cleric-prepared-6
        spell-levels:
          - level: 0
            tag: spell-level/cleric-0
          - level: 1
            tag: spell-level/cleric-1
          - level: 2
            tag: spell-level/cleric-2
          - level: 3
            tag: spell-level/cleric-3
          - level: 4
            tag: spell-level/cleric-4
          - level: 5
            tag: spell-level/cleric-5
          - level: 6
            tag: spell-level/cleric-6
        caster-level: query-cleric-caster-level
        query-params:
          class: spellcasting/cleric
          ability-for: spellcasting-ability-for/cleric
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
  - id: cleric-spells-7
    name: "Cleric Spells (7th)"
    tags: [action]
    decks:
      - id: cleric-prepared-7
        name: "Prepared (7th)"
        capacity:
          - tag: [spell-level/cleric-0, spell-level/cleric-1, spell-level/cleric-2, spell-level/cleric-3, spell-level/cleric-4, spell-level/cleric-5, spell-level/cleric-6, spell-level/cleric-7]
            value: query-spells-per-day
            query-params:
              class: spellcasting/cleric
              ability-for: spellcasting-ability-for/cleric
              spells-per-day: Cleric Spells per Day (7th)
              highest-spell-level: Cleric Highest Spell Level
              spell-level: 7
    do:
      - id: cast
        cast: cleric-prepared-7
        spell-levels:
          - level: 0
            tag: spell-level/cleric-0
          - level: 1
            tag: spell-level/cleric-1
          - level: 2
            tag: spell-level/cleric-2
          - level: 3
            tag: spell-level/cleric-3
          - level: 4
            tag: spell-level/cleric-4
          - level: 5
            tag: spell-level/cleric-5
          - level: 6
            tag: spell-level/cleric-6
          - level: 7
            tag: spell-level/cleric-7
        caster-level: query-cleric-caster-level
        query-params:
          class: spellcasting/cleric
          ability-for: spellcasting-ability-for/cleric
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
  - id: cleric-spells-8
    name: "Cleric Spells (8th)"
    tags: [action]
    decks:
      - id: cleric-prepared-8
        name: "Prepared (8th)"
        capacity:
          - tag: [spell-level/cleric-0, spell-level/cleric-1, spell-level/cleric-2, spell-level/cleric-3, spell-level/cleric-4, spell-level/cleric-5, spell-level/cleric-6, spell-level/cleric-7, spell-level/cleric-8]
            value: query-spells-per-day
            query-params:
              class: spellcasting/cleric
              ability-for: spellcasting-ability-for/cleric
              spells-per-day: Cleric Spells per Day (8th)
              highest-spell-level: Cleric Highest Spell Level
              spell-level: 8
    do:
      - id: cast
        cast: cleric-prepared-8
        spell-levels:
          - level: 0
            tag: spell-level/cleric-0
          - level: 1
            tag: spell-level/cleric-1
          - level: 2
            tag: spell-level/cleric-2
          - level: 3
            tag: spell-level/cleric-3
          - level: 4
            tag: spell-level/cleric-4
          - level: 5
            tag: spell-level/cleric-5
          - level: 6
            tag: spell-level/cleric-6
          - level: 7
            tag: spell-level/cleric-7
          - level: 8
            tag: spell-level/cleric-8
        caster-level: query-cleric-caster-level
        query-params:
          class: spellcasting/cleric
          ability-for: spellcasting-ability-for/cleric
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
  - id: cleric-spells-9
    name: "Cleric Spells (9th)"
    tags: [action]
    decks:
      - id: cleric-prepared-9
        name: "Prepared (9th)"
        capacity:
          - tag: [spell-level/cleric-0, spell-level/cleric-1, spell-level/cleric-2, spell-level/cleric-3, spell-level/cleric-4, spell-level/cleric-5, spell-level/cleric-6, spell-level/cleric-7, spell-level/cleric-8, spell-level/cleric-9]
            value: query-spells-per-day
            query-params:
              class: spellcasting/cleric
              ability-for: spellcasting-ability-for/cleric
              spells-per-day: Cleric Spells per Day (9th)
              highest-spell-level: Cleric Highest Spell Level
              spell-level: 9
    do:
      - id: cast
        cast: cleric-prepared-9
        spell-levels:
          - level: 0
            tag: spell-level/cleric-0
          - level: 1
            tag: spell-level/cleric-1
          - level: 2
            tag: spell-level/cleric-2
          - level: 3
            tag: spell-level/cleric-3
          - level: 4
            tag: spell-level/cleric-4
          - level: 5
            tag: spell-level/cleric-5
          - level: 6
            tag: spell-level/cleric-6
          - level: 7
            tag: spell-level/cleric-7
          - level: 8
            tag: spell-level/cleric-8
          - level: 9
            tag: spell-level/cleric-9
        caster-level: query-cleric-caster-level
        query-params:
          class: spellcasting/cleric
          ability-for: spellcasting-ability-for/cleric
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-2
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
---

# Cleric

_Class_

![[rangoric-art/pictures/class-default.png|300]]

- **Hit Die** d8
- **[[rangoric-srd/rules/Base Attack Bonus|Attack Bonus]]** 3/4
- **[[rangoric-srd/rules/Saving Throws|Good Saves]]** Fortitude, Will
- **Skill Points** 2 + Int
- **Alignment** A cleric’s alignment must be within one step of his deity’s (that is, it may be one step away on either the lawful–chaotic axis or the good–evil axis, but not both). A cleric may not be neutral unless his deity’s alignment is also neutral

In faith and the miracles of the divine, many find a greater purpose. Called to serve powers beyond most mortal understanding, all priests preach wonders and provide for the spiritual needs of their people. Clerics are more than mere priests, though; these emissaries of the divine work the will of their deities through strength of arms and the magic of their gods. Devoted to the tenets of the religions and philosophies that inspire them, these ecclesiastics quest to spread the knowledge and influence of their faith. Yet while they might share similar abilities, clerics prove as different from one another as the divinities they serve, with some offering healing and redemption, others judging law and truth, and still others spreading conflict and corruption. The ways of the cleric are varied, yet all who tread these paths walk with the mightiest of allies and bear the arms of the gods themselves.

**Role**: More than capable of upholding the honor of their deities in battle, clerics often prove stalwart and capable combatants. Their true strength lies in their capability to draw upon the power of their deities, whether to increase their own and their allies' prowess in battle, to vex their foes with divine magic, or to lend healing to companions in need.

As their powers are influenced by their faith, all clerics must focus their worship upon a divine source. While the vast majority of clerics revere a specific deity, a small number dedicate themselves to a divine concept worthy of devotion—such as battle, death, justice, or knowledge—free of a deific abstraction.

**Alignment**: A cleric’s alignment must be within one step of his deity’s (that is, it may be one step away on either the lawful–chaotic axis or the good–evil axis, but not both). A cleric may not be neutral unless his deity’s alignment is also neutral.

## Class Skills

The cleric’s class skills (and the key ability for each skill) are [[rangoric-srd/skills/Arcana|Arcana]] (Int), [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] (Wis), [[rangoric-srd/skills/Medicine|Medicine]] (Int), [[rangoric-srd/skills/Mysticism|Mysticism]] (Int), [[rangoric-srd/skills/Persuasion|Persuasion]] (Cha), [[rangoric-srd/skills/Sense Motive|Sense Motive]] (Wis), [[rangoric-srd/skills/Society|Society]] (Int), and [[rangoric-srd/skills/Theology|Theology]] (Int).

**Table: The Cleric** ^table-the-cleric

| Level | Special                                    | Spells per Day (1): 0 | Spells per Day (1): 1st | Spells per Day (1): 2nd | Spells per Day (1): 3rd | Spells per Day (1): 4th | Spells per Day (1): 5th | Spells per Day (1): 6th | Spells per Day (1): 7th | Spells per Day (1): 8th | Spells per Day (1): 9th |
| ----- | ------------------------------------------ | --------------------- | ----------------------- | ----------------------- | ----------------------- | ----------------------- | ----------------------- | ----------------------- | ----------------------- | ----------------------- | ----------------------- |
| 1st   | Aura, channel energy 1d6, domains, orisons | 3                     | 1+1                     | —                       | —                       | —                       | —                       | —                       | —                       | —                       | —                       |
| 2nd   | —                                          | 4                     | 2+1                     | —                       | —                       | —                       | —                       | —                       | —                       | —                       | —                       |
| 3rd   | Channel energy 2d6                         | 4                     | 2+1                     | 1+1                     | —                       | —                       | —                       | —                       | —                       | —                       | —                       |
| 4th   | —                                          | 5                     | 3+1                     | 2+1                     | —                       | —                       | —                       | —                       | —                       | —                       | —                       |
| 5th   | Channel energy 3d6                         | 5                     | 3+1                     | 2+1                     | 1+1                     | —                       | —                       | —                       | —                       | —                       | —                       |
| 6th   | —                                          | 5                     | 3+1                     | 3+1                     | 2+1                     | —                       | —                       | —                       | —                       | —                       | —                       |
| 7th   | Channel energy 4d6                         | 6                     | 4+1                     | 3+1                     | 2+1                     | 1+1                     | —                       | —                       | —                       | —                       | —                       |
| 8th   | —                                          | 6                     | 4+1                     | 3+1                     | 3+1                     | 2+1                     | —                       | —                       | —                       | —                       | —                       |
| 9th   | Channel energy 5d6                         | 6                     | 4+1                     | 4+1                     | 3+1                     | 2+1                     | 1+1                     | —                       | —                       | —                       | —                       |
| 10th  | —                                          | 6                     | 4+1                     | 4+1                     | 3+1                     | 3+1                     | 2+1                     | —                       | —                       | —                       | —                       |
| 11th  | Channel energy 6d6                         | 6                     | 5+1                     | 4+1                     | 4+1                     | 3+1                     | 2+1                     | 1+1                     | —                       | —                       | —                       |
| 12th  | —                                          | 6                     | 5+1                     | 4+1                     | 4+1                     | 3+1                     | 3+1                     | 2+1                     | —                       | —                       | —                       |
| 13th  | Channel energy 7d6                         | 6                     | 5+1                     | 5+1                     | 4+1                     | 4+1                     | 3+1                     | 2+1                     | 1+1                     | —                       | —                       |
| 14th  | —                                          | 6                     | 5+1                     | 5+1                     | 4+1                     | 4+1                     | 3+1                     | 3+1                     | 2+1                     | —                       | —                       |
| 15th  | Channel energy 8d6                         | 6                     | 5+1                     | 5+1                     | 5+1                     | 4+1                     | 4+1                     | 3+1                     | 2+1                     | 1+1                     | —                       |
| 16th  | —                                          | 6                     | 5+1                     | 5+1                     | 5+1                     | 4+1                     | 4+1                     | 3+1                     | 3+1                     | 2+1                     | —                       |
| 17th  | Channel energy 9d6                         | 6                     | 5+1                     | 5+1                     | 5+1                     | 5+1                     | 4+1                     | 4+1                     | 3+1                     | 2+1                     | 1+1                     |
| 18th  | —                                          | 6                     | 5+1                     | 5+1                     | 5+1                     | 5+1                     | 4+1                     | 4+1                     | 3+1                     | 3+1                     | 2+1                     |
| 19th  | Channel energy 10d6                        | 6                     | 5+1                     | 5+1                     | 5+1                     | 5+1                     | 5+1                     | 4+1                     | 4+1                     | 3+1                     | 3+1                     |
| 20th  | —                                          | 6                     | 5+1                     | 5+1                     | 5+1                     | 5+1                     | 5+1                     | 4+1                     | 4+1                     | 4+1                     | 4+1                     |

1 _In addition to the stated number of spells per day for 1st- through 9th-level spells, a cleric gets a domain spell for each spell level, starting at 1st.  
The “+1” in the entries on this table represents that spell. Domain spells are in addition to any bonus spells the cleric may receive for having a high Wisdom score._

## Class Features

All of the following are class features of the cleric.

**Weapon and Armor Proficiency**: Clerics are proficient with all simple weapons, with all types of armor (light, medium, and heavy), and with shields (except tower shields). Clerics are also proficient with the favored weapon of their deity. ^cleric-weapon-and-armor-proficiency

**Aura (Ex)**: A cleric of a chaotic, evil, good, or lawful deity has a particularly powerful aura corresponding to the deity’s alignment (see the detect evil spell for details). Clerics who don’t worship a specific deity but choose the Chaotic, Evil, Good, or Lawful domain have a similarly powerful aura of the corresponding alignment. ^cleric-aura

**Spells**: A cleric casts divine spells, which are drawn from the [[rangoric-srd/spells/Cleric Spell List|cleric spell list]]. However, his alignment may restrict him from casting certain spells opposed to his moral or ethical beliefs; see Chaotic, Evil, Good, and Lawful Spells, below. A cleric must choose and prepare his spells in advance (see below). ^cleric-spells

To prepare or cast a spell, a cleric must have a Wisdom score equal to at least 10 + the spell level. The attack bonus of a cleric’s spell is the spell level + the cleric’s Wisdom modifier.

Like other spellcasters, a cleric can cast only a certain number of spells of each spell level per day. His base daily spell allotment is given on Table: The Cleric. In addition, he receives bonus spells per day if he has a high Wisdom score. A cleric also gets one domain spell of each spell level he can cast, starting at 1st level. When a cleric prepares a spell in a domain spell slot, it must come from one of his two domains (see Deities, Domains, and Domain Spells, below).

Clerics meditate or pray for their spells. Each cleric must choose a time at which he must spend 1 hour each day in quiet contemplation or supplication to regain his daily allotment of spells. Time spent resting has no effect on whether a cleric can prepare spells. A cleric may prepare and cast any spell on the cleric spell list, provided that he can cast spells of that level, but he must choose which spells to prepare during his daily meditation.

**Orisons**: Clerics can prepare a number of orisons, or 0-level spells, each day, as noted on Table: The Cleric under “Spells per Day.” These spells are cast like any other spell, but they are not expended when cast and may be used again. ^cleric-orisons

**Deity, Domains, and Domain Spells**: A cleric’s deity influences his alignment, what magic he can perform, his values, and how others see him. A cleric chooses two [[rangoric-srd/class-options/domains/Domains|domains]] from among those belonging to his deity. A cleric can select an alignment domain (Chaos, Evil, Good, or Law) only if his alignment matches that domain. ^cleric-domains

If a cleric is not devoted to a particular deity, he still selects two domains to represent his spiritual inclinations and abilities. The restriction on alignment domains still applies.

Each domain gives the cleric access to a domain spell at each spell level he can cast, from 1st on up, as well as granted powers, some of which depend on the cleric’s level. The cleric gets the granted powers of both the domains selected, once he is of a high enough level. Unless otherwise noted, using a domain power is a standard action. With access to two domain spells at a given spell level, a cleric prepares one or the other each day in his domain spell slot. If a domain spell is not on the cleric spell list, a cleric can prepare it only in his domain spell slot. Domain spells can’t be used to cast spells spontaneously.

**Spontaneous Casting**: A good cleric (or a neutral cleric of a good deity) can channel stored spell energy into healing spells that the cleric did not prepare ahead of time. The cleric can “lose” any prepared spell that is not an orison or domain spell in order to cast any cure spell of the same spell level or lower (a cure spell is any spell with “cure” in its name). ^cleric-spontaneous-casting

An evil cleric (or a neutral cleric of an evil deity), can’t convert prepared spells to cure spells but can convert them to inflict spells (an inflict spell is one with “inflict” in its name).

A cleric who is neither good nor evil and whose deity is neither good nor evil can convert spells to either cure spells or inflict spells (player’s choice). Once the player makes this choice, it cannot be reversed. This choice also determines whether the cleric channels positive or negative energy (see below).

**Chaotic, Evil, Good, and Lawful Spells**: A cleric can’t cast spells of an alignment opposed to his own or his deity’s (if he has one). Spells associated with particular alignments are indicated by the chaotic, evil, good, and lawful descriptors in their spell descriptions. ^cleric-chaotic-evil-good-and-lawful-spells

**Channel Energy (Su)**: Regardless of alignment, any cleric can release a wave of energy by channeling the power of his faith through his holy (or unholy) symbol (see [[rangoric-srd/combat/Combat Special Attacks#Channel Energy|channel energy]]). A good cleric (or one who worships a good deity) channels positive energy; an evil cleric (or one who worships an evil deity) channels negative energy. A neutral cleric who worships a neutral deity (or one who is not devoted to a particular deity) must choose whether he channels positive or negative energy; once this choice is made, it cannot be reversed, and it also determines whether he casts spontaneous cure or inflict spells. A cleric may channel energy a number of times per day equal to 3 + his Charisma modifier, and his effective cleric level is his cleric level. ^cleric-channel-energy

**Bonus Languages**: A cleric’s bonus language options include Celestial, Abyssal, and Infernal (the languages of good, chaotic evil, and lawful evil outsiders, respectively). These choices are in addition to the bonus languages available to the character because of his ancestry. ^cleric-bonus-languages

**Archetypes**: A cleric can take one or more [[rangoric-srd/class-options/archetypes/Archetypes|archetypes]], which replace some of the class features above with others. The cleric’s archetypes, with what each replaces: ^cleric-archetypes

![[rangoric-srd/class-options/archetypes/Archetypes Index.base#Cleric]]

**Class Bonuses**: Members of some ancestries gain a [[rangoric-srd/ancestries/PC Ancestries#^class-bonuses|class bonus]] for each level they have in this class. The cleric’s class bonuses, by ancestry: ^cleric-class-bonuses

![[rangoric-srd/ancestries/class-bonuses/Class Bonuses.base#Cleric]]

### Ex-Clerics

A cleric who grossly violates the code of conduct required by his god loses all spells and class features, except for armor and shield proficiencies and proficiency with simple weapons. He cannot thereafter gain levels as a cleric of that god until he atones (see the _[[rangoric-srd/spells/Atonement|atonement]]_ spell description).
