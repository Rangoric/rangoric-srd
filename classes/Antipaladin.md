---
srd-type: "class"
section: "Classes"
alignment: "Chaotic evil"
hit-die: "d10"
bab: full
fort: good
ref: poor
will: good
skill-points: "2 + Int modifier"
status: draft
pi-review: 2026-11-08
kind: "Class"
image: "[[rangoric-art/pictures/class-antipaladin.png]]"
cssclasses: [srd-card, srd-class]
decks:
  - id: antipaladin-spellcasting-level
    name: "Spellcasting"
    capacity:
      - tag: spellcasting/antipaladin
        value: 1
  - id: antipaladin-features
    name: "Class Features"
    cards: [hit-die-d10, bab-full, fortitude-good, reflex-poor, will-good, skill-points-2, antipaladin-level-point]
  - id: antipaladin-cruelty-3
    name: "Cruelty"
    capacity:
      - tag: option-type/cruelty
        value: 1
      - tag: cruelty-level/6
        value: 0
      - tag: cruelty-level/9
        value: 0
      - tag: cruelty-level/12
        value: 0
  - id: antipaladin-cruelty-6
    name: "Cruelty"
    capacity:
      - tag: option-type/cruelty
        value: 1
      - tag: cruelty-level/9
        value: 0
      - tag: cruelty-level/12
        value: 0
  - id: antipaladin-cruelty-9
    name: "Cruelty"
    capacity:
      - tag: option-type/cruelty
        value: 1
      - tag: cruelty-level/12
        value: 0
  - id: antipaladin-cruelty
    name: "Cruelty"
    capacity:
      - tag: option-type/cruelty
        value: 1
  - id: antipaladin-spell-levels
    name: "Spell Levels"
    cards: [antipaladin-spells-1, antipaladin-spells-2, antipaladin-spells-3, antipaladin-spells-4]
cards:
  - id: antipaladin-spellcasting
    name: "Antipaladin Spellcasting"
    tags: [spellcasting, spellcasting/antipaladin, spellcasting-ability/charisma, spell-type/divine, unique, abstract]
    effects:
      - on: Antipaladin Caster Level
        type: levels
        magnitude: 1
      - override: query-antipaladin-caster-level
      - override: query-antipaladin-caster-level-for
      - override: query-antipaladin-casts-spell-level
      - override: query-antipaladin-on-spell-list
  - id: query-antipaladin-caster-level
    name: "Antipaladin Caster Level"
    tags: [query]
    overrides: query-caster-level
    steps:
      - add-value: [Antipaladin Caster Level, Caster Level]
        best-of: [alchemical, competence, enhancement, inherent, insight, luck, morale, profane, sacred, trait]
        sum-of: [levels, ancestry, circumstance, untyped, penalty]
      - add-query: query-negative-level-penalty
      - at-least: 0
  - id: query-antipaladin-caster-level-for
    name: "Antipaladin Caster Level For"
    tags: [query]
    overrides: query-caster-level-for
    params: [casting]
    steps:
      - count-cards-by-tags: [spellcasting/antipaladin, $casting]
      - at-most: 1
      - multiply-query: query-antipaladin-caster-level
  - id: query-antipaladin-casts-spell-level
    name: "Antipaladin Casts Spell Level"
    tags: [query]
    overrides: query-casts-spell-level
    params: [casting, spell-level]
    steps:
      - count-cards-by-tags: [spellcasting/antipaladin, $casting]
      - at-most: 1
      - multiply-query: query-spell-level-reached
        query-params:
          highest-spell-level: Antipaladin Highest Spell Level
          lowest-spell-level: 1
          spell-level: $spell-level
      - multiply-query: query-spell-level-score-met
        query-params:
          class: spellcasting/antipaladin
          ability-for: spellcasting-ability-for/antipaladin
          spell-level: $spell-level
  - id: query-antipaladin-on-spell-list
    name: "Antipaladin On Spell List"
    tags: [query]
    overrides: query-on-spell-list
    params: [casting]
    steps:
      - count-subject-tags: spell-level/antipaladin-1
      - count-subject-tags: spell-level/antipaladin-2
      - count-subject-tags: spell-level/antipaladin-3
      - count-subject-tags: spell-level/antipaladin-4
      - at-most: 1
      - multiply-query: query-casts-as
        query-params:
          class: spellcasting/antipaladin
          casting: $casting
  - id: antipaladin-spellcasting-1 # rows 1 to 3 give no spells and no caster level, so they aren't built on the Spellcasting card
    name: "Antipaladin Spellcasting 1"
    tags: [spellcasting, spellcasting/antipaladin, unique]
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/antipaladin
        minimum: 1
  - id: antipaladin-spellcasting-2
    name: "Antipaladin Spellcasting 2"
    tags: [spellcasting, spellcasting/antipaladin, unique]
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/antipaladin
        minimum: 1
  - id: antipaladin-spellcasting-3
    name: "Antipaladin Spellcasting 3"
    tags: [spellcasting, spellcasting/antipaladin, unique]
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/antipaladin
        minimum: 2
  - id: antipaladin-spellcasting-4
    base: antipaladin-spellcasting
    name: "Antipaladin Spellcasting 4"
    decks: [antipaladin-spell-levels]
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/antipaladin
        minimum: 3
    effects:
      - on: Antipaladin Highest Spell Level
        type: base
        magnitude: 1
  - id: antipaladin-spellcasting-5
    base: antipaladin-spellcasting
    name: "Antipaladin Spellcasting 5"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/antipaladin
        minimum: 4
    effects:
      - on: Antipaladin Spells per Day (1st)
        type: base
        magnitude: 1
  - id: antipaladin-spellcasting-6
    base: antipaladin-spellcasting
    name: "Antipaladin Spellcasting 6"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/antipaladin
        minimum: 5
  - id: antipaladin-spellcasting-7
    base: antipaladin-spellcasting
    name: "Antipaladin Spellcasting 7"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/antipaladin
        minimum: 6
    effects:
      - on: Antipaladin Highest Spell Level
        type: base
        magnitude: 2
  - id: antipaladin-spellcasting-8
    base: antipaladin-spellcasting
    name: "Antipaladin Spellcasting 8"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/antipaladin
        minimum: 7
    effects:
      - on: Antipaladin Spells per Day (2nd)
        type: base
        magnitude: 1
  - id: antipaladin-spellcasting-9
    base: antipaladin-spellcasting
    name: "Antipaladin Spellcasting 9"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/antipaladin
        minimum: 8
    effects:
      - on: Antipaladin Spells per Day (1st)
        type: base
        magnitude: 2
  - id: antipaladin-spellcasting-10
    base: antipaladin-spellcasting
    name: "Antipaladin Spellcasting 10"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/antipaladin
        minimum: 9
    effects:
      - on: Antipaladin Highest Spell Level
        type: base
        magnitude: 3
  - id: antipaladin-spellcasting-11
    base: antipaladin-spellcasting
    name: "Antipaladin Spellcasting 11"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/antipaladin
        minimum: 10
    effects:
      - on: Antipaladin Spells per Day (3rd)
        type: base
        magnitude: 1
  - id: antipaladin-spellcasting-12
    base: antipaladin-spellcasting
    name: "Antipaladin Spellcasting 12"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/antipaladin
        minimum: 11
    effects:
      - on: Antipaladin Spells per Day (2nd)
        type: base
        magnitude: 2
  - id: antipaladin-spellcasting-13
    base: antipaladin-spellcasting
    name: "Antipaladin Spellcasting 13"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/antipaladin
        minimum: 12
    effects:
      - on: Antipaladin Highest Spell Level
        type: base
        magnitude: 4
      - on: Antipaladin Spells per Day (1st)
        type: base
        magnitude: 3
  - id: antipaladin-spellcasting-14
    base: antipaladin-spellcasting
    name: "Antipaladin Spellcasting 14"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/antipaladin
        minimum: 13
    effects:
      - on: Antipaladin Spells per Day (4th)
        type: base
        magnitude: 1
  - id: antipaladin-spellcasting-15
    base: antipaladin-spellcasting
    name: "Antipaladin Spellcasting 15"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/antipaladin
        minimum: 14
    effects:
      - on: Antipaladin Spells per Day (3rd)
        type: base
        magnitude: 2
  - id: antipaladin-spellcasting-16
    base: antipaladin-spellcasting
    name: "Antipaladin Spellcasting 16"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/antipaladin
        minimum: 15
    effects:
      - on: Antipaladin Spells per Day (2nd)
        type: base
        magnitude: 3
  - id: antipaladin-spellcasting-17
    base: antipaladin-spellcasting
    name: "Antipaladin Spellcasting 17"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/antipaladin
        minimum: 16
    effects:
      - on: Antipaladin Spells per Day (1st)
        type: base
        magnitude: 4
  - id: antipaladin-spellcasting-18
    base: antipaladin-spellcasting
    name: "Antipaladin Spellcasting 18"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/antipaladin
        minimum: 17
    effects:
      - on: Antipaladin Spells per Day (4th)
        type: base
        magnitude: 2
  - id: antipaladin-spellcasting-19
    base: antipaladin-spellcasting
    name: "Antipaladin Spellcasting 19"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/antipaladin
        minimum: 18
    effects:
      - on: Antipaladin Spells per Day (3rd)
        type: base
        magnitude: 3
  - id: antipaladin-spellcasting-20
    base: antipaladin-spellcasting
    name: "Antipaladin Spellcasting 20"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/antipaladin
        minimum: 19
    effects:
      - on: Antipaladin Spells per Day (2nd)
        type: base
        magnitude: 4
      - on: Antipaladin Spells per Day (4th)
        type: base
        magnitude: 3
  - id: antipaladin-level-0
    name: "Antipaladin"
    tags: [class-level, class-level/antipaladin, level-slot, abstract, unique]
    decks: [antipaladin-features, antipaladin-spellcasting-level]
  - id: antipaladin-level-1
    base: antipaladin-level-0
    name: "Antipaladin 1"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/antipaladin
        maximum: 0
        as-of: levels
    decks:
      - id: antipaladin-features
        cards: [fortitude-good-bonus, will-good-bonus, antipaladin-aura-of-evil, antipaladin-detect-good, antipaladin-smite-good]
      - id: antipaladin-class-skills
        name: "Class Skills"
        cards: [class-skill-arcana, class-skill-deception, class-skill-imitation, class-skill-intimidation, class-skill-mysticism, class-skill-sense-motive, class-skill-stealth, class-skill-theology]
      - id: proficiencies
        name: "Proficiencies"
        cards: [simple-weapon-proficiency, martial-weapon-proficiency, armor-proficiency-light, armor-proficiency-medium, armor-proficiency-heavy, shield-proficiency]
  - id: antipaladin-level-2
    base: antipaladin-level-0
    name: "Antipaladin 2"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/antipaladin
        minimum: 1
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/antipaladin
        maximum: 1
        as-of: levels
    decks:
      - id: antipaladin-features
        cards: [antipaladin-touch-of-corruption, antipaladin-unholy-resilience]
  - id: antipaladin-level-3
    base: antipaladin-level-0
    name: "Antipaladin 3"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/antipaladin
        minimum: 2
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/antipaladin
        maximum: 2
        as-of: levels
    decks:
      - antipaladin-cruelty-3
      - id: antipaladin-features
        cards: [antipaladin-aura-of-cowardice, antipaladin-plague-bringer]
  - id: antipaladin-level-4
    base: antipaladin-level-0
    name: "Antipaladin 4"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/antipaladin
        minimum: 3
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/antipaladin
        maximum: 3
        as-of: levels
    decks:
      - id: antipaladin-features
        cards: [antipaladin-channel-negative-energy]
  - id: antipaladin-level-5
    base: antipaladin-level-0
    name: "Antipaladin 5"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/antipaladin
        minimum: 4
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/antipaladin
        maximum: 4
        as-of: levels
    decks:
      - id: antipaladin-features
        cards: [antipaladin-fiendish-boon]
  - id: antipaladin-level-6
    base: antipaladin-level-0
    name: "Antipaladin 6"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/antipaladin
        minimum: 5
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/antipaladin
        maximum: 5
        as-of: levels
    decks:
      - antipaladin-cruelty-6
  - id: antipaladin-level-7
    base: antipaladin-level-0
    name: "Antipaladin 7"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/antipaladin
        minimum: 6
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/antipaladin
        maximum: 6
        as-of: levels
  - id: antipaladin-level-8
    base: antipaladin-level-0
    name: "Antipaladin 8"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/antipaladin
        minimum: 7
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/antipaladin
        maximum: 7
        as-of: levels
    decks:
      - id: antipaladin-features
        cards: [antipaladin-aura-of-despair]
  - id: antipaladin-level-9
    base: antipaladin-level-0
    name: "Antipaladin 9"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/antipaladin
        minimum: 8
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/antipaladin
        maximum: 8
        as-of: levels
    decks:
      - antipaladin-cruelty-9
  - id: antipaladin-level-10
    base: antipaladin-level-0
    name: "Antipaladin 10"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/antipaladin
        minimum: 9
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/antipaladin
        maximum: 9
        as-of: levels
  - id: antipaladin-level-11
    base: antipaladin-level-0
    name: "Antipaladin 11"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/antipaladin
        minimum: 10
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/antipaladin
        maximum: 10
        as-of: levels
    decks:
      - id: antipaladin-features
        cards: [antipaladin-aura-of-vengeance]
  - id: antipaladin-level-12
    base: antipaladin-level-0
    name: "Antipaladin 12"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/antipaladin
        minimum: 11
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/antipaladin
        maximum: 11
        as-of: levels
    decks:
      - antipaladin-cruelty
  - id: antipaladin-level-13
    base: antipaladin-level-0
    name: "Antipaladin 13"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/antipaladin
        minimum: 12
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/antipaladin
        maximum: 12
        as-of: levels
  - id: antipaladin-level-14
    base: antipaladin-level-0
    name: "Antipaladin 14"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/antipaladin
        minimum: 13
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/antipaladin
        maximum: 13
        as-of: levels
    decks:
      - id: antipaladin-features
        cards: [antipaladin-aura-of-sin]
  - id: antipaladin-level-15
    base: antipaladin-level-0
    name: "Antipaladin 15"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/antipaladin
        minimum: 14
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/antipaladin
        maximum: 14
        as-of: levels
    decks:
      - antipaladin-cruelty
  - id: antipaladin-level-16
    base: antipaladin-level-0
    name: "Antipaladin 16"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/antipaladin
        minimum: 15
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/antipaladin
        maximum: 15
        as-of: levels
  - id: antipaladin-level-17
    base: antipaladin-level-0
    name: "Antipaladin 17"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/antipaladin
        minimum: 16
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/antipaladin
        maximum: 16
        as-of: levels
    decks:
      - id: antipaladin-features
        cards: [antipaladin-aura-of-depravity]
  - id: antipaladin-level-18
    base: antipaladin-level-0
    name: "Antipaladin 18"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/antipaladin
        minimum: 17
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/antipaladin
        maximum: 17
        as-of: levels
    decks:
      - antipaladin-cruelty
  - id: antipaladin-level-19
    base: antipaladin-level-0
    name: "Antipaladin 19"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/antipaladin
        minimum: 18
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/antipaladin
        maximum: 18
        as-of: levels
  - id: antipaladin-level-20
    base: antipaladin-level-0
    name: "Antipaladin 20"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/antipaladin
        minimum: 19
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/antipaladin
        maximum: 19
        as-of: levels
    decks:
      - id: antipaladin-features
        cards: [antipaladin-unholy-champion]
  - id: antipaladin-level-point
    name: "Antipaladin Level +1"
    on: Antipaladin Level
    type: levels
    magnitude: 1
  - id: query-antipaladin-level
    name: "Antipaladin Level"
    tags: [query]
    steps:
      - add-value: Antipaladin Level
        sum-of: [levels]
  - id: antipaladin-aura-of-evil
    name: "Aura of Evil"
  - id: antipaladin-detect-good
    name: "Detect Good"
  - id: antipaladin-smite-good
    name: "Smite Good"
    scalars:
      - id: uses-spent
        max: query-antipaladin-smite-good-uses
  - id: query-antipaladin-smite-good-uses
    name: "Smite Good Uses"
    tags: [query]
    steps:
      - add-query: query-antipaladin-level
      - add: 2
      - divide: 3
  - id: antipaladin-unholy-resilience
    name: "Unholy Resilience"
    on: Charisma To Defenses
    type: base
    magnitude: 1
  - id: antipaladin-touch-of-corruption
    name: "Touch of Corruption"
    scalars:
      - id: uses-spent
        max: query-antipaladin-touch-of-corruption-uses
    decks:
      - id: actions
        name: "Actions"
        cards: [antipaladin-touch-of-corruption-heal]
  - id: antipaladin-touch-of-corruption-heal
    name: "Touch of Corruption: Heal Undead"
    tags: [action]
    action-type: standard
    target-prerequisites:
      - query: query-channel-undead
        minimum: 1
    do:
      - id: dice
        roll: query-antipaladin-touch-of-corruption-dice
        die-sides: 6
    apply:
      - heal: dice
    recoil:
      - spend: uses-spent
        of: antipaladin-touch-of-corruption
  - id: query-antipaladin-touch-of-corruption-uses
    name: "Touch of Corruption Uses"
    tags: [query]
    steps:
      - add-query: query-antipaladin-level
      - divide: 2
      - add-query: query-charisma-modifier
      - at-least: 0
  - id: query-antipaladin-touch-of-corruption-dice
    name: "Touch of Corruption Dice"
    tags: [query]
    steps:
      - add-query: query-antipaladin-level
      - divide: 2
  - id: antipaladin-aura-of-cowardice
    name: "Aura of Cowardice"
  - id: antipaladin-plague-bringer
    name: "Plague Bringer"
  - id: antipaladin-channel-negative-energy
    base: channel-negative-energy
    name: "Channel Negative Energy"
    tags: [channel-energy-kind/antipaladin]
    scalars:
      - id: uses-spent
        max: query-antipaladin-channel-uses
    decks:
      - id: actions
        name: "Actions"
        cards: [antipaladin-channel-negative-energy-harm, antipaladin-channel-negative-energy-heal, antipaladin-channel-negative-energy-harm-touch-of-corruption, antipaladin-channel-negative-energy-heal-touch-of-corruption]
  - id: antipaladin-channel-negative-energy-harm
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
        roll: query-antipaladin-channel-dice
        die-sides: 6
        damage-types: negative-energy
      - id: will
        attack-defense: query-will
        attack-query: query-antipaladin-channel-attack
    apply:
      - damage: dice
        half-on-miss: will
    recoil:
      - spend: uses-spent
        of: antipaladin-channel-negative-energy
  - id: antipaladin-channel-negative-energy-heal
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
        roll: query-antipaladin-channel-dice
        die-sides: 6
    apply:
      - heal: dice
    recoil:
      - spend: uses-spent
        of: antipaladin-channel-negative-energy
  - id: antipaladin-channel-negative-energy-harm-touch-of-corruption
    name: "Channel Negative Energy: Harm the Living (Touch of Corruption)"
    tags: [action]
    action-type: standard
    target: area
    actor-may-be-target: true
    target-prerequisites:
      - query: query-channel-living
        minimum: 1
    do:
      - id: dice
        roll: query-antipaladin-channel-dice
        die-sides: 6
        damage-types: negative-energy
      - id: will
        attack-defense: query-will
        attack-query: query-antipaladin-channel-attack
    apply:
      - damage: dice
        half-on-miss: will
    recoil:
      - spend: uses-spent
        of: antipaladin-touch-of-corruption
        amount: 2
  - id: antipaladin-channel-negative-energy-heal-touch-of-corruption
    name: "Channel Negative Energy: Heal Undead (Touch of Corruption)"
    tags: [action]
    action-type: standard
    target: area
    actor-may-be-target: true
    target-prerequisites:
      - query: query-channel-undead
        minimum: 1
    do:
      - id: dice
        roll: query-antipaladin-channel-dice
        die-sides: 6
    apply:
      - heal: dice
    recoil:
      - spend: uses-spent
        of: antipaladin-touch-of-corruption
        amount: 2
  - id: query-antipaladin-channel-uses
    name: "Antipaladin Channel Energy Uses"
    tags: [query]
    steps:
      - add-value: Channel Energy Uses
        sum-of: [untyped]
      - at-least: 0
  - id: query-antipaladin-channel-dice
    name: "Antipaladin Channel Energy Dice"
    tags: [query]
    steps:
      - add-query: query-antipaladin-level
      - add: 1
      - divide: 2
  - id: query-antipaladin-channel-attack
    name: "Antipaladin Channel Energy Attack"
    tags: [query]
    steps:
      - add-query: query-antipaladin-level
      - divide: 2
      - add-query: query-charisma-modifier
      - add-value: Channel Energy Attack
        sum-of: [untyped]
  - id: antipaladin-fiendish-boon
    name: "Fiendish Boon"
    decks:
      - id: antipaladin-fiendish-boon-form
        name: "Boon"
        capacity:
          - tag: antipaladin-choice/fiendish-boon
            value: 1
  - id: antipaladin-fiendish-boon-weapon
    name: "Fiendish Spirit"
    tags: [antipaladin-choice/fiendish-boon]
  - id: antipaladin-fiendish-boon-servant
    name: "Fiendish Servant"
    tags: [antipaladin-choice/fiendish-boon]
  - id: antipaladin-aura-of-despair
    name: "Aura of Despair"
  - id: antipaladin-aura-of-vengeance
    name: "Aura of Vengeance"
  - id: antipaladin-aura-of-sin
    name: "Aura of Sin"
  - id: antipaladin-aura-of-depravity
    name: "Aura of Depravity"
  - id: antipaladin-unholy-champion
    name: "Unholy Champion"
  - id: antipaladin-spells-1
    name: "Antipaladin Spells (1st)"
    tags: [action]
    decks:
      - id: antipaladin-prepared-1
        name: "Prepared (1st)"
        capacity:
          - tag: spell-level/antipaladin-1
            value: query-spells-per-day
            query-params:
              class: spellcasting/antipaladin
              ability-for: spellcasting-ability-for/antipaladin
              spells-per-day: Antipaladin Spells per Day (1st)
              highest-spell-level: Antipaladin Highest Spell Level
              spell-level: 1
    do:
      - id: cast
        cast: antipaladin-prepared-1
        spell-levels:
          - level: 1
            tag: spell-level/antipaladin-1
        caster-level: query-antipaladin-caster-level
        query-params:
          class: spellcasting/antipaladin
          ability-for: spellcasting-ability-for/antipaladin
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
  - id: antipaladin-spells-2
    name: "Antipaladin Spells (2nd)"
    tags: [action]
    decks:
      - id: antipaladin-prepared-2
        name: "Prepared (2nd)"
        capacity:
          - tag: [spell-level/antipaladin-1, spell-level/antipaladin-2]
            value: query-spells-per-day
            query-params:
              class: spellcasting/antipaladin
              ability-for: spellcasting-ability-for/antipaladin
              spells-per-day: Antipaladin Spells per Day (2nd)
              highest-spell-level: Antipaladin Highest Spell Level
              spell-level: 2
    do:
      - id: cast
        cast: antipaladin-prepared-2
        spell-levels:
          - level: 1
            tag: spell-level/antipaladin-1
          - level: 2
            tag: spell-level/antipaladin-2
        caster-level: query-antipaladin-caster-level
        query-params:
          class: spellcasting/antipaladin
          ability-for: spellcasting-ability-for/antipaladin
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
  - id: antipaladin-spells-3
    name: "Antipaladin Spells (3rd)"
    tags: [action]
    decks:
      - id: antipaladin-prepared-3
        name: "Prepared (3rd)"
        capacity:
          - tag: [spell-level/antipaladin-1, spell-level/antipaladin-2, spell-level/antipaladin-3]
            value: query-spells-per-day
            query-params:
              class: spellcasting/antipaladin
              ability-for: spellcasting-ability-for/antipaladin
              spells-per-day: Antipaladin Spells per Day (3rd)
              highest-spell-level: Antipaladin Highest Spell Level
              spell-level: 3
    do:
      - id: cast
        cast: antipaladin-prepared-3
        spell-levels:
          - level: 1
            tag: spell-level/antipaladin-1
          - level: 2
            tag: spell-level/antipaladin-2
          - level: 3
            tag: spell-level/antipaladin-3
        caster-level: query-antipaladin-caster-level
        query-params:
          class: spellcasting/antipaladin
          ability-for: spellcasting-ability-for/antipaladin
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
  - id: antipaladin-spells-4
    name: "Antipaladin Spells (4th)"
    tags: [action]
    decks:
      - id: antipaladin-prepared-4
        name: "Prepared (4th)"
        capacity:
          - tag: [spell-level/antipaladin-1, spell-level/antipaladin-2, spell-level/antipaladin-3, spell-level/antipaladin-4]
            value: query-spells-per-day
            query-params:
              class: spellcasting/antipaladin
              ability-for: spellcasting-ability-for/antipaladin
              spells-per-day: Antipaladin Spells per Day (4th)
              highest-spell-level: Antipaladin Highest Spell Level
              spell-level: 4
    do:
      - id: cast
        cast: antipaladin-prepared-4
        spell-levels:
          - level: 1
            tag: spell-level/antipaladin-1
          - level: 2
            tag: spell-level/antipaladin-2
          - level: 3
            tag: spell-level/antipaladin-3
          - level: 4
            tag: spell-level/antipaladin-4
        caster-level: query-antipaladin-caster-level
        query-params:
          class: spellcasting/antipaladin
          ability-for: spellcasting-ability-for/antipaladin
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
---

# Antipaladin

_Class_

![[rangoric-art/pictures/class-antipaladin.png|300]]

- **Hit Die** d10
- **[[rangoric-srd/rules/Base Attack Bonus|Attack Bonus]]** Full
- **[[rangoric-srd/rules/Saving Throws|Good Saves]]** Fortitude, Will
- **Skill Points** 2 + Int
- **Alignment** Chaotic evil

Although it is a rare occurrence, paladins do sometimes stray from the path of righteousness. Most of these wayward holy warriors seek out redemption and forgiveness for their misdeeds, regaining their powers through piety, charity, and powerful magic. Yet there are others, the dark and disturbed few, who turn actively to evil, courting the dark powers they once railed against in order to take vengeance on their former brothers. It’s said that those who climb the farthest have the farthest to fall, and antipaladins are living proof of this fact, their pride and hatred blinding them to the glory of their forsaken patrons.

Antipaladins become the antithesis of their former selves. They make pacts with fiends, take the lives of the innocent, and put nothing ahead of their personal power and wealth. Champions of evil, they often lead armies of evil creatures and work with other villains to bring ruin to the holy and tyranny to the weak. Not surprisingly, paladins stop at nothing to put an end to such nefarious antiheroes.

The antipaladin is an alternate class of the [[rangoric-srd/classes/Paladin|paladin]]: it uses and twists many of the paladin’s features, turning them toward the opposite theme. It can be taken like any other base class.

**Role**: Antipaladins are villains at their most dangerous. They care nothing for the lives of others and actively seek to bring death and destruction to ordered society. They rarely travel with those that they do not subjugate, unless as part of a ruse to bring ruin from within.

## Class Skills

The antipaladin’s class skills (and the key ability for each skill) are [[rangoric-srd/skills/Arcana|Arcana]] (Int), [[rangoric-srd/skills/Deception|Deception]] (Cha), [[rangoric-srd/skills/Imitation|Imitation]] (Cha), [[rangoric-srd/skills/Intimidation|Intimidation]] (Cha), [[rangoric-srd/skills/Mysticism|Mysticism]] (Int), [[rangoric-srd/skills/Sense Motive|Sense Motive]] (Wis), [[rangoric-srd/skills/Stealth|Stealth]] (Dex), and [[rangoric-srd/skills/Theology|Theology]] (Int).

**Table: The Antipaladin** ^table-the-antipaladin

| Level | Special                                     | Spells per Day: 1st | Spells per Day: 2nd | Spells per Day: 3rd | Spells per Day: 4th |
| ----- | ------------------------------------------- | ------------------- | ------------------- | ------------------- | ------------------- |
| 1st   | Aura of evil, detect good, smite good 1/day | —                   | —                   | —                   | —                   |
| 2nd   | Touch of corruption, unholy resilience      | —                   | —                   | —                   | —                   |
| 3rd   | Aura of cowardice, cruelty, plague bringer  | —                   | —                   | —                   | —                   |
| 4th   | Channel negative energy, smite good 2/day   | 0                   | —                   | —                   | —                   |
| 5th   | Fiendish boon                               | 1                   | —                   | —                   | —                   |
| 6th   | Cruelty                                     | 1                   | —                   | —                   | —                   |
| 7th   | Smite good 3/day                            | 1                   | 0                   | —                   | —                   |
| 8th   | Aura of despair                             | 1                   | 1                   | —                   | —                   |
| 9th   | Cruelty                                     | 2                   | 1                   | —                   | —                   |
| 10th  | Smite good 4/day                            | 2                   | 1                   | 0                   | —                   |
| 11th  | Aura of vengeance                           | 2                   | 1                   | 1                   | —                   |
| 12th  | Cruelty                                     | 2                   | 2                   | 1                   | —                   |
| 13th  | Smite good 5/day                            | 3                   | 2                   | 1                   | 0                   |
| 14th  | Aura of sin                                 | 3                   | 2                   | 1                   | 1                   |
| 15th  | Cruelty                                     | 3                   | 2                   | 2                   | 1                   |
| 16th  | Smite good 6/day                            | 3                   | 3                   | 2                   | 1                   |
| 17th  | Aura of depravity                           | 4                   | 3                   | 2                   | 1                   |
| 18th  | Cruelty                                     | 4                   | 3                   | 2                   | 2                   |
| 19th  | Smite good 7/day                            | 4                   | 3                   | 3                   | 2                   |
| 20th  | Unholy champion                             | 4                   | 4                   | 3                   | 3                   |

## Class Features

All of the following are class features of the antipaladin.

**Weapon and Armor Proficiency**: Antipaladins are proficient with all simple and martial weapons, with all types of armor (heavy, medium, and light), and with shields (except tower shields).

**Aura of Evil (Ex)**: The power of an antipaladin’s aura of evil (see the _[[rangoric-srd/spells/Detect Evil|detect evil]]_ spell) is equal to his antipaladin level. A paladin who uses [[rangoric-srd/classes/Paladin#^paladin-smite-evil|smite evil]] on an antipaladin deals 2 points of damage per paladin level on his first successful attack. ^antipaladin-aura-of-evil

**Detect Good (Sp)**: At will, an antipaladin can use _[[rangoric-srd/spells/Detect Good|detect good]]_, as the spell. An antipaladin can, as a move action, concentrate on a single item or individual within 60 feet and determine if it is good, learning the strength of its aura as if having studied it for 3 rounds. While focusing on one individual or object, the antipaladin does not detect good in any other object or individual within range. ^antipaladin-detect-good

**Smite Good (Su)**: Once per day, an antipaladin can call out to the dark powers to crush the forces of good. As a swift action, the antipaladin chooses one target within sight to smite. If this target is good, the antipaladin adds his Charisma bonus (if any) on his attack rolls and adds his antipaladin level on all damage rolls made against the target of his smite. If the target of smite good is an outsider with the good subtype, a good-aligned dragon, or a good creature with levels of cleric or paladin, the bonus to damage on the first successful attack increases to 2 points of damage per level the antipaladin possesses. Regardless of the target, smite good attacks automatically bypass any DR the creature might possess. ^antipaladin-smite-good

In addition, while smite good is in effect, the antipaladin gains a deflection bonus equal to his Charisma modifier (if any) to his AC against attacks made by the target of the smite. If the antipaladin targets a creature that is not good, the smite is wasted with no effect.

The smite good effect remains until the target of the smite is dead or the next time the antipaladin rests and regains his uses of this ability. At 4th level, and at every three levels thereafter, the antipaladin may smite good one additional time per day, as indicated on Table: The Antipaladin, to a maximum of seven times per day at 19th level.

**Unholy Resilience (Su)**: At 2nd level, an antipaladin gains a bonus equal to his Charisma bonus (if any) on all defenses. ^antipaladin-unholy-resilience

**Touch of Corruption (Su)**: Beginning at 2nd level, an antipaladin surrounds his hand with a fiendish flame, causing terrible wounds to open on those he touches. Each day he can use this ability a number of times equal to 1/2 his antipaladin level + his Charisma modifier. As a touch attack, an antipaladin can cause 1d6 points of damage for every two antipaladin levels he possesses. Using this ability is a standard action that does not provoke attacks of opportunity. ^antipaladin-touch-of-corruption

Alternatively, an antipaladin can use this power to heal undead creatures, restoring 1d6 hit points for every two levels the antipaladin possesses. This ability is modified by any feat, spell, or effect that specifically works with the paladin’s [[rangoric-srd/classes/Paladin#^paladin-lay-on-hands|lay on hands]] class feature. For example, the [[rangoric-srd/feats/Extra Lay On Hands|Extra Lay On Hands]] feat grants an antipaladin 2 additional uses of touch of corruption.

**Aura of Cowardice (Su)**: At 3rd level, an antipaladin radiates a palpably daunting aura that causes all enemies within 10 feet to take a –4 penalty on defenses against fear effects. Creatures that are normally immune to fear lose that immunity while within 10 feet of an antipaladin with this ability. This ability functions only while the antipaladin remains conscious, not if he is [[rangoric-srd/rules/conditions/Unconscious (Condition)|unconscious]] or [[rangoric-srd/rules/conditions/Dead (Condition)|dead]]. ^antipaladin-aura-of-cowardice

**Plague Bringer (Ex)**: At 3rd level, the powers of darkness make an antipaladin a beacon of corruption and disease. An antipaladin does not take any damage or take any penalty from diseases. He can still contract diseases and spread them to others, but he is otherwise immune to their effects. ^antipaladin-plague-bringer

**Cruelty (Su)**: At 3rd level, and every three levels thereafter, an antipaladin can select one cruelty. Each cruelty adds an effect to the antipaladin’s touch of corruption ability. Whenever the antipaladin uses touch of corruption to deal damage to one target, the target also receives the additional effect from one of the cruelties possessed by the antipaladin. This choice is made when the touch is used. The cruelty attacks the target’s Fortitude, its attack bonus 1/2 the antipaladin’s level + the antipaladin’s Charisma modifier. On a miss, the target takes the damage as normal, but not the effects of the cruelty. ^antipaladin-cruelty

The cruelties, by the level from which each can be selected (see [[rangoric-srd/class-options/cruelties/Cruelties|Cruelties]]): 3rd level, [[rangoric-srd/class-options/cruelties/Fatigued (Cruelty)|fatigued]], [[rangoric-srd/class-options/cruelties/Shaken (Cruelty)|shaken]], [[rangoric-srd/class-options/cruelties/Sickened (Cruelty)|sickened]]; 6th level, [[rangoric-srd/class-options/cruelties/Dazed (Cruelty)|dazed]], [[rangoric-srd/class-options/cruelties/Diseased (Cruelty)|diseased]], [[rangoric-srd/class-options/cruelties/Staggered (Cruelty)|staggered]]; 9th level, [[rangoric-srd/class-options/cruelties/Cursed (Cruelty)|cursed]], [[rangoric-srd/class-options/cruelties/Exhausted (Cruelty)|exhausted]], [[rangoric-srd/class-options/cruelties/Frightened (Cruelty)|frightened]], [[rangoric-srd/class-options/cruelties/Nauseated (Cruelty)|nauseated]], [[rangoric-srd/class-options/cruelties/Poisoned (Cruelty)|poisoned]]; 12th level, [[rangoric-srd/class-options/cruelties/Blinded (Cruelty)|blinded]], [[rangoric-srd/class-options/cruelties/Deafened (Cruelty)|deafened]], [[rangoric-srd/class-options/cruelties/Paralyzed (Cruelty)|paralyzed]], [[rangoric-srd/class-options/cruelties/Stunned (Cruelty)|stunned]]. The exhausted, frightened and nauseated cruelties need the fatigued, shaken and sickened cruelties first.

These abilities are not cumulative. For example, a 12th-level antipaladin’s touch of corruption ability deals 6d6 points of damage and might also cause the target to become fatigued, dazed, poisoned, or diseased. Once a cruelty is chosen, it can’t be changed.

**Channel Negative Energy (Su)**: When an antipaladin reaches 4th level, he gains the supernatural ability to channel negative energy like a cleric (see [[rangoric-srd/combat/Combat Special Attacks#Channel Energy|channel energy]]). Using this ability consumes two uses of his touch of corruption ability. An antipaladin uses his level as his effective cleric level when channeling negative energy. This is a Charisma-based ability. ^antipaladin-channel-negative-energy

**Spells**: Beginning at 4th level, an antipaladin gains the ability to cast a small number of divine spells, which are drawn from the [[rangoric-srd/spells/Antipaladin Spell List|antipaladin spell list]]. An antipaladin must choose and prepare his spells in advance. With a _[[rangoric-srd/spells/Summon Monster I|summon monster]]_ spell, he can summon only evil creatures. ^antipaladin-spells

To prepare or cast a spell, an antipaladin must have a Charisma score equal to at least 10 + the spell level. The attack bonus of an antipaladin’s spell is the spell level + the antipaladin’s Charisma modifier.

Like other spellcasters, an antipaladin can cast only a certain number of spells of each spell level per day. His base daily spell allotment is the same as that of a paladin and is given on Table: The Antipaladin. In addition, he receives bonus spells per day if he has a high Charisma score (see [[rangoric-srd/rules/Ability Scores#^table-ability-modifiers-and-bonus-spells|Table: Ability Modifiers and Bonus Spells]]). When Table: The Antipaladin indicates that the antipaladin gets 0 spells per day of a given spell level, he gains only the bonus spells he would be entitled to based on his Charisma score for that spell level.

An antipaladin must spend 1 hour each day in quiet prayer and meditation to regain his daily allotment of spells. An antipaladin may prepare and cast any spell on the antipaladin spell list, provided that he can cast spells of that level, but he must choose which spells to prepare during his daily meditation.

While his antipaladin [[rangoric-srd/spells/Magic Overview#^spellcasting-level|spellcasting level]] is 3 or lower, an antipaladin has no caster level. At 4 or higher, his caster level is equal to his antipaladin spellcasting level – 3.

**Fiendish Boon (Sp)**: Upon reaching 5th level, an antipaladin receives a boon from his dark patrons. This boon can take one of two forms. Once the form is chosen, it cannot be changed. ^antipaladin-fiendish-boon

The first type of bond allows the antipaladin to enhance his weapon as a standard action by calling upon the aid of a fiendish spirit for 1 minute per antipaladin level. When called, the spirit causes the weapon to shed unholy light as a torch. At 5th level, this spirit grants the weapon a +1 enhancement bonus. For every three levels beyond 5th, the weapon gains another +1 enhancement bonus, to a maximum of +6 at 20th level. These bonuses can be added to the weapon, stacking with existing weapon bonuses to a maximum of +5, or they can be used to add any of the following weapon properties: _[[rangoric-srd/magic-items/weapon-abilities/Anarchic|anarchic]]_, _[[rangoric-srd/magic-items/weapon-abilities/Flaming|flaming]]_, _[[rangoric-srd/magic-items/weapon-abilities/Flaming Burst|flaming burst]]_, _[[rangoric-srd/magic-items/weapon-abilities/Keen|keen]]_, _[[rangoric-srd/magic-items/weapon-abilities/Speed|speed]]_, _[[rangoric-srd/magic-items/weapon-abilities/Unholy|unholy]]_, _[[rangoric-srd/magic-items/weapon-abilities/Vicious|vicious]]_, _[[rangoric-srd/magic-items/weapon-abilities/Vorpal|vorpal]]_, and _[[rangoric-srd/magic-items/weapon-abilities/Wounding|wounding]]_. Adding these properties consumes an amount of bonus equal to the property’s cost (see [[rangoric-srd/magic-items/Magic Armor and Weapons|Magic Armor and Weapons]]). These bonuses are added to any properties the weapon already has, but duplicate abilities do not stack. If the weapon is not magical, at least a +1 enhancement bonus must be added before any other properties can be added. The bonus and properties granted by the spirit are determined when the spirit is called and cannot be changed until the spirit is called again. The fiendish spirit imparts no bonuses if the weapon is held by anyone other than the antipaladin but resumes giving bonuses if returned to the antipaladin. These bonuses apply to only one end of a double weapon. An antipaladin can use this ability once per day at 5th level, and one additional time per day for every four levels beyond 5th, to a total of four times per day at 17th level.

If a weapon bonded with a fiendish spirit is destroyed, the antipaladin loses the use of this ability for 30 days, or until he gains a level, whichever comes first. During this 30-day period, the antipaladin takes a –1 penalty on attack and weapon damage rolls.

The second type of bond allows an antipaladin to gain the service of a fiendish servant. This functions as _[[rangoric-srd/spells/Summon Monster III|summon monster III]]_, except the duration is permanent and the antipaladin can only gain the service of a single creature and that creature must either have the chaotic and evil subtypes or it must be a [[rangoric-srd/monsters/fiendish-creatures/Alternate Fiendish Creature|fiendish]] animal. Once selected, the choice is set, but it may be changed whenever the antipaladin gains a level. Upon reaching 7th level, and every two levels thereafter, the level of the _summon monster_ spell increases by one, to a maximum of _[[rangoric-srd/spells/Summon Monster IX|summon monster IX]]_ at 17th level.

Once per day, as a full action, an antipaladin may magically call his servant to his side. This ability is the equivalent of a spell of a level equal to one-third the antipaladin’s level. The servant immediately appears adjacent to the antipaladin. An antipaladin can use this ability once per day at 5th level, and one additional time per day for every four levels thereafter, for a total of four times per day at 17th level.

At 11th level, the servant gains the [[rangoric-srd/monsters/simple-templates/Advanced Creature|advanced]] template. At 15th level, an antipaladin’s servant gains spell resistance equal to the antipaladin’s level + 11.

Should the antipaladin’s fiendish servant die or be banished, the antipaladin may not summon another servant for 30 days or until he gains an antipaladin level, whichever comes first. During this 30-day period, the antipaladin takes a –1 penalty on attack and weapon damage rolls.

**Aura of Despair (Su)**: At 8th level, enemies within 10 feet of an antipaladin take a –2 penalty on all defenses. This penalty does not stack with the penalty from aura of cowardice. This ability functions only while the antipaladin is conscious, not if he is unconscious or dead. ^antipaladin-aura-of-despair

**Aura of Vengeance (Su)**: At 11th level, an antipaladin can expend two uses of his smite good ability to grant the ability to smite good to all allies within 10 feet, using his bonuses. Allies must use this smite good ability by the start of the antipaladin’s next turn and the bonuses last for 1 minute. Using this ability is a free action. Good creatures gain no benefit from this ability. ^antipaladin-aura-of-vengeance

**Aura of Sin (Su)**: At 14th level, an antipaladin’s weapons are treated as evil-aligned for the purposes of overcoming damage reduction. Any attack made against an enemy within 10 feet of him is treated as evil-aligned for the purposes of overcoming damage reduction. This ability functions only while the antipaladin is conscious, not if he is unconscious or dead. ^antipaladin-aura-of-sin

**Aura of Depravity (Su)**: At 17th level, an antipaladin gains DR 5/good. Each enemy within 10 feet takes a –4 penalty on defenses against compulsion effects. This ability functions only while the antipaladin is conscious, not if he is unconscious or dead. ^antipaladin-aura-of-depravity

**Unholy Champion (Su)**: At 20th level, an antipaladin becomes a conduit for the might of the dark powers. His DR increases to 10/good. Whenever he uses smite good and successfully strikes a good outsider, the outsider is also subject to a _[[rangoric-srd/spells/Banishment|banishment]]_, using his antipaladin level as the caster level (his weapon and unholy symbol automatically count as objects that the subject hates). After the _banishment_ effect and the damage from the attack is resolved, the smite immediately ends. In addition, whenever he channels negative energy or uses touch of corruption to damage a creature, he deals the maximum possible amount. ^antipaladin-unholy-champion

**Code of Conduct**: An antipaladin must be of chaotic evil alignment and loses all class features except proficiencies if he willingly and altruistically commits good acts. This does not mean that an antipaladin cannot take actions someone else might qualify as good, only that such actions must always be in service of his own dark ends. An antipaladin’s code requires that he place his own interests and desires above all else, as well as impose tyranny, take advantage whenever possible, and punish the good and just, provided such actions don’t interfere with his goals. ^antipaladin-code-of-conduct

**Associates**: While he may adventure with evil or neutral allies, an antipaladin avoids working with good characters or with anyone who consistently attempts to do good deeds. Under exceptional circumstances, an antipaladin can ally with good associates, but only to defeat them from within and bring ruin to their ranks. An antipaladin does not need an _[[rangoric-srd/spells/Atonement|atonement]]_ spell during such an unusual alliance as long as his nefarious goals are met in the end—evil cares only about results. An antipaladin may accept only henchmen, followers, or cohorts who are chaotic evil. ^antipaladin-associates

**Archetypes**: An antipaladin can take one or more [[rangoric-srd/class-options/archetypes/Archetypes|archetypes]], which replace some of the class features above with others. The antipaladin’s archetypes, with what each replaces: ^antipaladin-archetypes

![[rangoric-srd/class-options/archetypes/Archetypes Index.base#Antipaladin]]

**Class Bonuses**: Members of some ancestries gain a [[rangoric-srd/ancestries/PC Ancestries#^class-bonuses|class bonus]] for each level they have in this class. The antipaladin’s class bonuses, by ancestry: ^antipaladin-class-bonuses

![[rangoric-srd/ancestries/class-bonuses/Class Bonuses.base#Antipaladin]]

### Ex-Antipaladins

An antipaladin who ceases to be chaotic evil, who willfully commits a good act, or who violates the code of conduct loses all antipaladin spells and class features (including the fiendish boon, but not weapon, armor, and shield proficiencies). He may not progress any further in levels as an antipaladin. He regains his abilities and advancement potential if he atones for his violations (see the _[[rangoric-srd/spells/Atonement|atonement]]_ spell), as appropriate.

### Fallen Paladins

Not all paladins that fall become antipaladins. In fact, the transformation is quite rare. Most paladins spend months or even years regaining their paladinhood, but they never stray so far from the path as to become irredeemable. Rarely, a paladin turns from the light and seeks instead to make a pact with the dark powers. Often this is through temptation or some sort of ruse, but once the deal is struck, the paladin finds himself on the path to damnation.

When such a fall occurs, the transformation can be swift. The paladin trades in all of his paladin levels for antipaladin levels on a 1-for-1 basis. This is usually a traumatic experience, involving a complex ritual that involves a living sacrifice and dark oaths made to foul powers (who sometimes send minions to bear witness). Once complete, the antipaladin emerges, ready to bring ruin to the world.

It should be noted that not all antipaladins are fallen heroes. Some warriors are trained from a young age to assume the mantle of antipaladin, forged through pain and trauma into exemplars of evil. These cruel warriors know nothing of compassion or loyalty, but they can teach a great deal about pain and suffering.

A fallen paladin can take another road instead: the [[rangoric-srd/prestige-classes/Blackguard|blackguard]] prestige class, which grants fallen paladins abilities of its own.
