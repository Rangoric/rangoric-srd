---
srd-type: "class"
section: "Classes"
alignment: "Lawful good"
hit-die: "d10"
bab: full
fort: good
ref: poor
will: good
skill-points: "2 + Int modifier"
status: draft
pi-review: 2026-11-02
kind: "Class"
image: "[[rangoric-art/pictures/class-default.png]]"
cssclasses: [srd-card, srd-class]
decks:
  - id: paladin-spellcasting-level
    name: "Spellcasting"
    capacity:
      - tag: spellcasting/paladin
        value: 1
  - id: paladin-features
    name: "Class Features"
    cards: [hit-die-d10, bab-full, fortitude-good, reflex-poor, will-good, skill-points-2, paladin-level-point]
  - id: paladin-mercy-3
    name: "Mercy"
    capacity:
      - tag: option-type/mercy
        value: 1
      - tag: mercy-level/6
        value: 0
      - tag: mercy-level/9
        value: 0
      - tag: mercy-level/12
        value: 0
  - id: paladin-mercy-6
    name: "Mercy"
    capacity:
      - tag: option-type/mercy
        value: 1
      - tag: mercy-level/9
        value: 0
      - tag: mercy-level/12
        value: 0
  - id: paladin-mercy-9
    name: "Mercy"
    capacity:
      - tag: option-type/mercy
        value: 1
      - tag: mercy-level/12
        value: 0
  - id: paladin-mercy
    name: "Mercy"
    capacity:
      - tag: option-type/mercy
        value: 1
  - id: paladin-spell-levels
    name: "Spell Levels"
    cards: [paladin-spells-1, paladin-spells-2, paladin-spells-3, paladin-spells-4]
cards:
  - id: paladin-spellcasting
    name: "Paladin Spellcasting"
    tags: [spellcasting, spellcasting/paladin, spellcasting-ability/charisma, spell-type/divine, unique, abstract]
    effects:
      - on: Paladin Caster Level
        type: levels
        magnitude: 1
      - override: query-paladin-caster-level
      - override: query-paladin-caster-level-for
      - override: query-paladin-casts-spell-level
      - override: query-paladin-on-spell-list
  - id: query-paladin-caster-level
    name: "Paladin Caster Level"
    tags: [query]
    overrides: query-caster-level
    steps:
      - add-value: [Paladin Caster Level, Caster Level]
        best-of: [alchemical, competence, enhancement, inherent, insight, luck, morale, profane, sacred, trait]
        sum-of: [levels, ancestry, circumstance, untyped, penalty]
      - add-query: query-negative-level-penalty
      - at-least: 0
  - id: query-paladin-caster-level-for
    name: "Paladin Caster Level For"
    tags: [query]
    overrides: query-caster-level-for
    params: [casting]
    steps:
      - count-cards-by-tags: [spellcasting/paladin, $casting]
      - at-most: 1
      - multiply-query: query-paladin-caster-level
  - id: query-paladin-casts-spell-level
    name: "Paladin Casts Spell Level"
    tags: [query]
    overrides: query-casts-spell-level
    params: [casting, spell-level]
    steps:
      - count-cards-by-tags: [spellcasting/paladin, $casting]
      - at-most: 1
      - multiply-query: query-spell-level-reached
        query-params:
          highest-spell-level: Paladin Highest Spell Level
          lowest-spell-level: 1
          spell-level: $spell-level
      - multiply-query: query-spell-level-score-met
        query-params:
          class: spellcasting/paladin
          ability-for: spellcasting-ability-for/paladin
          spell-level: $spell-level
  - id: query-paladin-on-spell-list
    name: "Paladin On Spell List"
    tags: [query]
    overrides: query-on-spell-list
    params: [casting]
    steps:
      - count-subject-tags: spell-level/paladin-1
      - count-subject-tags: spell-level/paladin-2
      - count-subject-tags: spell-level/paladin-3
      - count-subject-tags: spell-level/paladin-4
      - at-most: 1
      - multiply-query: query-casts-as
        query-params:
          class: spellcasting/paladin
          casting: $casting
  - id: paladin-spellcasting-1 # rows 1 to 3 give no spells and no caster level, so they aren't built on the Spellcasting card
    name: "Paladin Spellcasting 1"
    tags: [spellcasting, spellcasting/paladin, unique]
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/paladin
        minimum: 1
  - id: paladin-spellcasting-2
    name: "Paladin Spellcasting 2"
    tags: [spellcasting, spellcasting/paladin, unique]
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/paladin
        minimum: 1
  - id: paladin-spellcasting-3
    name: "Paladin Spellcasting 3"
    tags: [spellcasting, spellcasting/paladin, unique]
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/paladin
        minimum: 2
  - id: paladin-spellcasting-4
    base: paladin-spellcasting
    name: "Paladin Spellcasting 4"
    decks: [paladin-spell-levels]
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/paladin
        minimum: 3
    effects:
      - on: Paladin Highest Spell Level
        type: base
        magnitude: 1
  - id: paladin-spellcasting-5
    base: paladin-spellcasting
    name: "Paladin Spellcasting 5"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/paladin
        minimum: 4
    effects:
      - on: Paladin Spells per Day (1st)
        type: base
        magnitude: 1
  - id: paladin-spellcasting-6
    base: paladin-spellcasting
    name: "Paladin Spellcasting 6"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/paladin
        minimum: 5
  - id: paladin-spellcasting-7
    base: paladin-spellcasting
    name: "Paladin Spellcasting 7"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/paladin
        minimum: 6
    effects:
      - on: Paladin Highest Spell Level
        type: base
        magnitude: 2
  - id: paladin-spellcasting-8
    base: paladin-spellcasting
    name: "Paladin Spellcasting 8"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/paladin
        minimum: 7
    effects:
      - on: Paladin Spells per Day (2nd)
        type: base
        magnitude: 1
  - id: paladin-spellcasting-9
    base: paladin-spellcasting
    name: "Paladin Spellcasting 9"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/paladin
        minimum: 8
    effects:
      - on: Paladin Spells per Day (1st)
        type: base
        magnitude: 2
  - id: paladin-spellcasting-10
    base: paladin-spellcasting
    name: "Paladin Spellcasting 10"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/paladin
        minimum: 9
    effects:
      - on: Paladin Highest Spell Level
        type: base
        magnitude: 3
  - id: paladin-spellcasting-11
    base: paladin-spellcasting
    name: "Paladin Spellcasting 11"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/paladin
        minimum: 10
    effects:
      - on: Paladin Spells per Day (3rd)
        type: base
        magnitude: 1
  - id: paladin-spellcasting-12
    base: paladin-spellcasting
    name: "Paladin Spellcasting 12"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/paladin
        minimum: 11
    effects:
      - on: Paladin Spells per Day (2nd)
        type: base
        magnitude: 2
  - id: paladin-spellcasting-13
    base: paladin-spellcasting
    name: "Paladin Spellcasting 13"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/paladin
        minimum: 12
    effects:
      - on: Paladin Highest Spell Level
        type: base
        magnitude: 4
      - on: Paladin Spells per Day (1st)
        type: base
        magnitude: 3
  - id: paladin-spellcasting-14
    base: paladin-spellcasting
    name: "Paladin Spellcasting 14"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/paladin
        minimum: 13
    effects:
      - on: Paladin Spells per Day (4th)
        type: base
        magnitude: 1
  - id: paladin-spellcasting-15
    base: paladin-spellcasting
    name: "Paladin Spellcasting 15"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/paladin
        minimum: 14
    effects:
      - on: Paladin Spells per Day (3rd)
        type: base
        magnitude: 2
  - id: paladin-spellcasting-16
    base: paladin-spellcasting
    name: "Paladin Spellcasting 16"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/paladin
        minimum: 15
    effects:
      - on: Paladin Spells per Day (2nd)
        type: base
        magnitude: 3
  - id: paladin-spellcasting-17
    base: paladin-spellcasting
    name: "Paladin Spellcasting 17"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/paladin
        minimum: 16
    effects:
      - on: Paladin Spells per Day (1st)
        type: base
        magnitude: 4
  - id: paladin-spellcasting-18
    base: paladin-spellcasting
    name: "Paladin Spellcasting 18"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/paladin
        minimum: 17
    effects:
      - on: Paladin Spells per Day (4th)
        type: base
        magnitude: 2
  - id: paladin-spellcasting-19
    base: paladin-spellcasting
    name: "Paladin Spellcasting 19"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/paladin
        minimum: 18
    effects:
      - on: Paladin Spells per Day (3rd)
        type: base
        magnitude: 3
  - id: paladin-spellcasting-20
    base: paladin-spellcasting
    name: "Paladin Spellcasting 20"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/paladin
        minimum: 19
    effects:
      - on: Paladin Spells per Day (2nd)
        type: base
        magnitude: 4
      - on: Paladin Spells per Day (4th)
        type: base
        magnitude: 3
  - id: paladin-level-0
    name: "Paladin"
    tags: [class-level, class-level/paladin, level-slot, abstract, unique]
    decks: [paladin-features, paladin-spellcasting-level]
  - id: paladin-level-1
    base: paladin-level-0
    name: "Paladin 1"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/paladin
        maximum: 0
        as-of: levels
    decks:
      - id: paladin-features
        cards: [fortitude-good-bonus, will-good-bonus, paladin-aura-of-good, paladin-detect-evil, paladin-smite-evil]
      - id: paladin-class-skills
        name: "Class Skills"
        cards: [class-skill-arcana, class-skill-fieldcraft, class-skill-medicine, class-skill-mysticism, class-skill-persuasion, class-skill-sense-motive, class-skill-society, class-skill-tactics, class-skill-theology]
      - id: proficiencies
        name: "Proficiencies"
        cards: [simple-weapon-proficiency, martial-weapon-proficiency, armor-proficiency-light, armor-proficiency-medium, armor-proficiency-heavy, shield-proficiency]
  - id: paladin-level-2
    base: paladin-level-0
    name: "Paladin 2"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/paladin
        minimum: 1
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/paladin
        maximum: 1
        as-of: levels
    decks:
      - id: paladin-features
        cards: [paladin-divine-grace, paladin-lay-on-hands]
  - id: paladin-level-3
    base: paladin-level-0
    name: "Paladin 3"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/paladin
        minimum: 2
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/paladin
        maximum: 2
        as-of: levels
    decks:
      - paladin-mercy-3
      - id: paladin-features
        cards: [paladin-aura-of-courage, paladin-divine-health]
  - id: paladin-level-4
    base: paladin-level-0
    name: "Paladin 4"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/paladin
        minimum: 3
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/paladin
        maximum: 3
        as-of: levels
    decks:
      - id: paladin-features
        cards: [paladin-channel-positive-energy]
  - id: paladin-level-5
    base: paladin-level-0
    name: "Paladin 5"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/paladin
        minimum: 4
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/paladin
        maximum: 4
        as-of: levels
    decks:
      - id: paladin-features
        cards: [paladin-divine-bond]
  - id: paladin-level-6
    base: paladin-level-0
    name: "Paladin 6"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/paladin
        minimum: 5
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/paladin
        maximum: 5
        as-of: levels
    decks:
      - paladin-mercy-6
  - id: paladin-level-7
    base: paladin-level-0
    name: "Paladin 7"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/paladin
        minimum: 6
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/paladin
        maximum: 6
        as-of: levels
  - id: paladin-level-8
    base: paladin-level-0
    name: "Paladin 8"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/paladin
        minimum: 7
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/paladin
        maximum: 7
        as-of: levels
    decks:
      - id: paladin-features
        cards: [paladin-aura-of-resolve]
  - id: paladin-level-9
    base: paladin-level-0
    name: "Paladin 9"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/paladin
        minimum: 8
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/paladin
        maximum: 8
        as-of: levels
    decks:
      - paladin-mercy-9
  - id: paladin-level-10
    base: paladin-level-0
    name: "Paladin 10"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/paladin
        minimum: 9
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/paladin
        maximum: 9
        as-of: levels
  - id: paladin-level-11
    base: paladin-level-0
    name: "Paladin 11"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/paladin
        minimum: 10
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/paladin
        maximum: 10
        as-of: levels
    decks:
      - id: paladin-features
        cards: [paladin-aura-of-justice]
  - id: paladin-level-12
    base: paladin-level-0
    name: "Paladin 12"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/paladin
        minimum: 11
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/paladin
        maximum: 11
        as-of: levels
    decks:
      - paladin-mercy
  - id: paladin-level-13
    base: paladin-level-0
    name: "Paladin 13"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/paladin
        minimum: 12
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/paladin
        maximum: 12
        as-of: levels
  - id: paladin-level-14
    base: paladin-level-0
    name: "Paladin 14"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/paladin
        minimum: 13
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/paladin
        maximum: 13
        as-of: levels
    decks:
      - id: paladin-features
        cards: [paladin-aura-of-faith]
  - id: paladin-level-15
    base: paladin-level-0
    name: "Paladin 15"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/paladin
        minimum: 14
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/paladin
        maximum: 14
        as-of: levels
    decks:
      - paladin-mercy
  - id: paladin-level-16
    base: paladin-level-0
    name: "Paladin 16"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/paladin
        minimum: 15
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/paladin
        maximum: 15
        as-of: levels
  - id: paladin-level-17
    base: paladin-level-0
    name: "Paladin 17"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/paladin
        minimum: 16
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/paladin
        maximum: 16
        as-of: levels
    decks:
      - id: paladin-features
        cards: [paladin-aura-of-righteousness]
  - id: paladin-level-18
    base: paladin-level-0
    name: "Paladin 18"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/paladin
        minimum: 17
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/paladin
        maximum: 17
        as-of: levels
    decks:
      - paladin-mercy
  - id: paladin-level-19
    base: paladin-level-0
    name: "Paladin 19"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/paladin
        minimum: 18
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/paladin
        maximum: 18
        as-of: levels
  - id: paladin-level-20
    base: paladin-level-0
    name: "Paladin 20"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/paladin
        minimum: 19
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/paladin
        maximum: 19
        as-of: levels
    decks:
      - id: paladin-features
        cards: [paladin-holy-champion]
  - id: paladin-level-point
    name: "Paladin Level +1"
    on: Paladin Level
    type: levels
    magnitude: 1
  - id: query-paladin-level
    name: "Paladin Level"
    tags: [query]
    steps:
      - add-value: Paladin Level
        sum-of: [levels]
  - id: paladin-aura-of-good
    name: "Aura of Good"
  - id: paladin-detect-evil
    name: "Detect Evil"
  - id: paladin-smite-evil
    name: "Smite Evil"
    scalars:
      - id: uses-spent
        max: query-paladin-smite-evil-uses
  - id: query-paladin-smite-evil-uses
    name: "Smite Evil Uses"
    tags: [query]
    steps:
      - add-query: query-paladin-level
      - add: 2
      - divide: 3
  - id: paladin-divine-grace
    name: "Divine Grace"
    on: Charisma To Defenses
    type: base
    magnitude: 1
  - id: query-charisma-to-defenses
    name: "Charisma Bonus to Defenses"
    tags: [query]
    steps:
      - add-query: query-charisma-modifier
      - at-least: 0
      - multiply-value: Charisma To Defenses
        best-of: [base]
  - id: paladin-lay-on-hands
    name: "Lay on Hands"
    scalars:
      - id: uses-spent
        max: query-paladin-lay-on-hands-uses
    decks:
      - id: actions
        name: "Actions"
        cards: [paladin-lay-on-hands-heal, paladin-lay-on-hands-heal-self]
  - id: paladin-lay-on-hands-heal
    name: "Lay on Hands: Heal"
    tags: [action]
    action-type: standard
    target: other # never the paladin herself: healing herself is the swift card below
    target-prerequisites:
      - query: query-channel-living
        minimum: 1
    do:
      - id: dice
        roll: query-paladin-lay-on-hands-dice
        die-sides: 6
    apply:
      - heal: dice
    recoil:
      - spend: uses-spent
        of: paladin-lay-on-hands
  - id: paladin-lay-on-hands-heal-self
    base: paladin-lay-on-hands-heal
    name: "Lay on Hands: Heal Yourself"
    action-type: swift # a swift action when the paladin targets herself
    target: self
  - id: query-paladin-lay-on-hands-uses
    name: "Lay on Hands Uses"
    tags: [query]
    steps:
      - add-query: query-paladin-level
      - divide: 2
      - add-query: query-charisma-modifier
      - at-least: 0
  - id: query-paladin-lay-on-hands-dice
    name: "Lay on Hands Dice"
    tags: [query]
    steps:
      - add-query: query-paladin-level
      - divide: 2
  - id: paladin-aura-of-courage
    name: "Aura of Courage"
  - id: paladin-divine-health
    name: "Divine Health"
  - id: paladin-channel-positive-energy
    base: channel-positive-energy
    name: "Channel Positive Energy"
    tags: [channel-energy-kind/paladin]
    scalars:
      - id: uses-spent
        max: query-paladin-channel-uses
    decks:
      - id: actions
        name: "Actions"
        cards: [paladin-channel-positive-energy-heal, paladin-channel-positive-energy-harm, paladin-channel-positive-energy-heal-lay-on-hands, paladin-channel-positive-energy-harm-lay-on-hands]
  - id: paladin-channel-positive-energy-heal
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
        roll: query-paladin-channel-dice
        die-sides: 6
    apply:
      - heal: dice
    recoil:
      - spend: uses-spent
        of: paladin-channel-positive-energy
  - id: paladin-channel-positive-energy-harm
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
        roll: query-paladin-channel-dice
        die-sides: 6
        damage-types: positive-energy
      - id: will
        attack-defense: query-will
        attack-query: query-paladin-channel-attack
    apply:
      - damage: dice
        half-on-miss: will
    recoil:
      - spend: uses-spent
        of: paladin-channel-positive-energy
  - id: paladin-channel-positive-energy-heal-lay-on-hands
    name: "Channel Positive Energy: Heal the Living (Lay on Hands)"
    tags: [action]
    action-type: standard
    target: area
    actor-may-be-target: true
    target-prerequisites:
      - query: query-channel-living
        minimum: 1
    do:
      - id: dice
        roll: query-paladin-channel-dice
        die-sides: 6
    apply:
      - heal: dice
    recoil:
      - spend: uses-spent
        of: paladin-lay-on-hands
        amount: 2
  - id: paladin-channel-positive-energy-harm-lay-on-hands
    name: "Channel Positive Energy: Harm Undead (Lay on Hands)"
    tags: [action]
    action-type: standard
    target: area
    actor-may-be-target: true
    target-prerequisites:
      - query: query-channel-undead
        minimum: 1
    do:
      - id: dice
        roll: query-paladin-channel-dice
        die-sides: 6
        damage-types: positive-energy
      - id: will
        attack-defense: query-will
        attack-query: query-paladin-channel-attack
    apply:
      - damage: dice
        half-on-miss: will
    recoil:
      - spend: uses-spent
        of: paladin-lay-on-hands
        amount: 2
  - id: query-paladin-channel-uses
    name: "Paladin Channel Energy Uses"
    tags: [query]
    steps:
      - add: 3
      - add-query: query-charisma-modifier
      - add-value: Channel Energy Uses
        sum-of: [untyped]
      - at-least: 0
  - id: query-paladin-channel-dice
    name: "Paladin Channel Energy Dice"
    tags: [query]
    steps:
      - add-query: query-paladin-level
      - add: 1
      - divide: 2
  - id: query-paladin-channel-attack
    name: "Paladin Channel Energy Attack"
    tags: [query]
    steps:
      - add-query: query-paladin-level
      - divide: 2
      - add-query: query-charisma-modifier
      - add-value: Channel Energy Attack
        sum-of: [untyped]
  - id: paladin-divine-bond
    name: "Divine Bond"
    decks:
      - id: paladin-divine-bond-form
        name: "Bond"
        capacity:
          - tag: paladin-choice/divine-bond
            value: 1
  - id: paladin-divine-bond-weapon
    name: "Celestial Spirit"
    tags: [paladin-choice/divine-bond]
  - id: paladin-divine-bond-mount
    name: "Mount"
    tags: [paladin-choice/divine-bond]
  - id: paladin-aura-of-resolve
    name: "Aura of Resolve"
  - id: paladin-aura-of-justice
    name: "Aura of Justice"
  - id: paladin-aura-of-faith
    name: "Aura of Faith"
  - id: paladin-aura-of-righteousness
    name: "Aura of Righteousness"
  - id: paladin-holy-champion
    name: "Holy Champion"
  - id: paladin-spells-1
    name: "Paladin Spells (1st)"
    tags: [action]
    decks:
      - id: paladin-prepared-1
        name: "Prepared (1st)"
        capacity:
          - tag: spell-level/paladin-1
            value: query-spells-per-day
            query-params:
              class: spellcasting/paladin
              ability-for: spellcasting-ability-for/paladin
              spells-per-day: Paladin Spells per Day (1st)
              highest-spell-level: Paladin Highest Spell Level
              spell-level: 1
    do:
      - id: cast
        cast: paladin-prepared-1
        spell-levels:
          - level: 1
            tag: spell-level/paladin-1
        caster-level: query-paladin-caster-level
        query-params:
          class: spellcasting/paladin
          ability-for: spellcasting-ability-for/paladin
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
  - id: paladin-spells-2
    name: "Paladin Spells (2nd)"
    tags: [action]
    decks:
      - id: paladin-prepared-2
        name: "Prepared (2nd)"
        capacity:
          - tag: [spell-level/paladin-1, spell-level/paladin-2]
            value: query-spells-per-day
            query-params:
              class: spellcasting/paladin
              ability-for: spellcasting-ability-for/paladin
              spells-per-day: Paladin Spells per Day (2nd)
              highest-spell-level: Paladin Highest Spell Level
              spell-level: 2
    do:
      - id: cast
        cast: paladin-prepared-2
        spell-levels:
          - level: 1
            tag: spell-level/paladin-1
          - level: 2
            tag: spell-level/paladin-2
        caster-level: query-paladin-caster-level
        query-params:
          class: spellcasting/paladin
          ability-for: spellcasting-ability-for/paladin
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
  - id: paladin-spells-3
    name: "Paladin Spells (3rd)"
    tags: [action]
    decks:
      - id: paladin-prepared-3
        name: "Prepared (3rd)"
        capacity:
          - tag: [spell-level/paladin-1, spell-level/paladin-2, spell-level/paladin-3]
            value: query-spells-per-day
            query-params:
              class: spellcasting/paladin
              ability-for: spellcasting-ability-for/paladin
              spells-per-day: Paladin Spells per Day (3rd)
              highest-spell-level: Paladin Highest Spell Level
              spell-level: 3
    do:
      - id: cast
        cast: paladin-prepared-3
        spell-levels:
          - level: 1
            tag: spell-level/paladin-1
          - level: 2
            tag: spell-level/paladin-2
          - level: 3
            tag: spell-level/paladin-3
        caster-level: query-paladin-caster-level
        query-params:
          class: spellcasting/paladin
          ability-for: spellcasting-ability-for/paladin
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
  - id: paladin-spells-4
    name: "Paladin Spells (4th)"
    tags: [action]
    decks:
      - id: paladin-prepared-4
        name: "Prepared (4th)"
        capacity:
          - tag: [spell-level/paladin-1, spell-level/paladin-2, spell-level/paladin-3, spell-level/paladin-4]
            value: query-spells-per-day
            query-params:
              class: spellcasting/paladin
              ability-for: spellcasting-ability-for/paladin
              spells-per-day: Paladin Spells per Day (4th)
              highest-spell-level: Paladin Highest Spell Level
              spell-level: 4
    do:
      - id: cast
        cast: paladin-prepared-4
        spell-levels:
          - level: 1
            tag: spell-level/paladin-1
          - level: 2
            tag: spell-level/paladin-2
          - level: 3
            tag: spell-level/paladin-3
          - level: 4
            tag: spell-level/paladin-4
        caster-level: query-paladin-caster-level
        query-params:
          class: spellcasting/paladin
          ability-for: spellcasting-ability-for/paladin
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
---

# Paladin

_Class_

![[rangoric-art/pictures/class-default.png|300]]

- **Hit Die** d10
- **[[rangoric-srd/rules/Base Attack Bonus|Attack Bonus]]** Full
- **[[rangoric-srd/rules/Saving Throws|Good Saves]]** Fortitude, Will
- **Skill Points** 2 + Int
- **Alignment** Lawful good

Through a select, worthy few shines the power of the divine. Called paladins, these noble souls dedicate their swords and lives to the battle against evil. Knights, crusaders, and law-bringers, paladins seek not just to spread divine justice but to embody the teachings of the virtuous deities they serve. In pursuit of their lofty goals, they adhere to ironclad laws of morality and discipline. As reward for their righteousness, these holy champions are blessed with boons to aid them in their quests: powers to banish evil, heal the innocent, and inspire the faithful. Although their convictions might lead them into conflict with the very souls they would save, paladins weather endless challenges of faith and dark temptations, risking their lives to do right and fighting to bring about a brighter future.

**Role**: Paladins serve as beacons for their allies within the chaos of battle. While deadly opponents of evil, they can also empower goodly souls to aid in their crusades. Their magic and martial skills also make them well suited to defending others and blessing the fallen with the strength to continue fighting.

## Class Skills

The paladin’s class skills (and the key ability for each skill) are [[rangoric-srd/skills/Arcana|Arcana]] (Int), [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] (Wis), [[rangoric-srd/skills/Medicine|Medicine]] (Int), [[rangoric-srd/skills/Mysticism|Mysticism]] (Int), [[rangoric-srd/skills/Persuasion|Persuasion]] (Cha), [[rangoric-srd/skills/Sense Motive|Sense Motive]] (Wis), [[rangoric-srd/skills/Society|Society]] (Int), [[rangoric-srd/skills/Tactics|Tactics]] (Int), and [[rangoric-srd/skills/Theology|Theology]] (Int).

**Table: The Paladin** ^table-the-paladin

| Level | Special                                     | Spells per Day: 1st | Spells per Day: 2nd | Spells per Day: 3rd | Spells per Day: 4th |
| ----- | ------------------------------------------- | ------------------- | ------------------- | ------------------- | ------------------- |
| 1st   | Aura of good, detect evil, smite evil 1/day | —                   | —                   | —                   | —                   |
| 2nd   | Divine grace, lay on hands                  | —                   | —                   | —                   | —                   |
| 3rd   | Aura of courage, divine health, mercy       | —                   | —                   | —                   | —                   |
| 4th   | Channel positive energy, smite evil 2/day   | 0                   | —                   | —                   | —                   |
| 5th   | Divine bond                                 | 1                   | —                   | —                   | —                   |
| 6th   | Mercy                                       | 1                   | —                   | —                   | —                   |
| 7th   | Smite evil 3/day                            | 1                   | 0                   | —                   | —                   |
| 8th   | Aura of resolve                             | 1                   | 1                   | —                   | —                   |
| 9th   | Mercy                                       | 2                   | 1                   | —                   | —                   |
| 10th  | Smite evil 4/day                            | 2                   | 1                   | 0                   | —                   |
| 11th  | Aura of justice                             | 2                   | 1                   | 1                   | —                   |
| 12th  | Mercy                                       | 2                   | 2                   | 1                   | —                   |
| 13th  | Smite evil 5/day                            | 3                   | 2                   | 1                   | 0                   |
| 14th  | Aura of faith                               | 3                   | 2                   | 1                   | 1                   |
| 15th  | Mercy                                       | 3                   | 2                   | 2                   | 1                   |
| 16th  | Smite evil 6/day                            | 3                   | 3                   | 2                   | 1                   |
| 17th  | Aura of righteousness                       | 4                   | 3                   | 2                   | 1                   |
| 18th  | Mercy                                       | 4                   | 3                   | 2                   | 2                   |
| 19th  | Smite evil 7/day                            | 4                   | 3                   | 3                   | 2                   |
| 20th  | Holy champion                               | 4                   | 4                   | 3                   | 3                   |

## Class Features

All of the following are class features of the paladin.

**Weapon and Armor Proficiency**: Paladins are proficient with all simple and martial weapons, with all types of armor (heavy, medium, and light), and with shields (except tower shields). ^paladin-weapon-and-armor-proficiency

**Aura of Good (Ex)**: The power of a paladin’s aura of good (see the _[[rangoric-srd/spells/Detect Good|detect good]]_ spell) is equal to her paladin level.

**Detect Evil (Sp)**: At will, a paladin can use _[[rangoric-srd/spells/Detect Evil|detect evil]]_, as the spell. A paladin can, as a move action, concentrate on a single item or individual within 60 feet and determine if it is evil, learning the strength of its aura as if having studied it for 3 rounds. While focusing on one individual or object, the paladin does not detect evil in any other object or individual within range. ^paladin-detect-evil

**Smite Evil (Su)**: Once per day, a paladin can call out to the powers of good to aid her in her struggle against evil. As a swift action, the paladin chooses one target within sight to smite. If this target is evil, the paladin adds her Charisma bonus (if any) to her attack rolls and adds her paladin level to all damage rolls made against the target of her smite. If the target of smite evil is an outsider with the evil subtype, an evil-aligned dragon, or an undead creature, the bonus to damage on the first successful attack increases to 2 points of damage per level the paladin possesses. Regardless of the target, smite evil attacks automatically bypass any DR the creature might possess. ^paladin-smite-evil

In addition, while smite evil is in effect, the paladin gains a deflection bonus equal to her Charisma modifier (if any) to her AC against attacks made by the target of the smite. If the paladin targets a creature that is not evil, the smite is wasted with no effect.

The smite evil effect remains until the target of the smite is dead or the next time the paladin rests and regains her uses of this ability. At 4th level, and at every three levels thereafter, the paladin may smite evil one additional time per day, as indicated on Table: Paladin, to a maximum of seven times per day at 19th level.

**Divine Grace (Su)**: At 2nd level, a paladin gains a bonus equal to her Charisma bonus (if any) on all defenses. ^paladin-divine-grace

**Lay on Hands (Su)**: Beginning at 2nd level, a paladin can heal wounds (her own or those of others) by touch. Each day she can use this ability a number of times equal to 1/2 her paladin level plus her Charisma modifier. With one use of this ability, a paladin can heal 1d6 hit points of damage for every two paladin levels she possesses. Using this ability is a standard action, unless the paladin targets herself, in which case it is a swift action. Despite the name of this ability, a paladin only needs one free hand to use this ability. ^paladin-lay-on-hands

Alternatively, a paladin can use this healing power to deal damage to undead creatures, dealing 1d6 points of damage for every two levels the paladin possesses. Using lay on hands in this way requires a successful melee touch attack and doesn't provoke an attack of opportunity. Undead have no defense against this damage.

**Aura of Courage (Su)**: Beginning at 3rd level, a paladin is immune to fear (magical or otherwise). Each ally within 10 feet of her gains a +4 morale bonus on defenses against fear effects. This ability functions while the paladin is conscious, but not if she is [[rangoric-srd/rules/conditions/Unconscious (Condition)|unconscious]] or [[rangoric-srd/rules/conditions/Dead (Condition)|dead]]. ^paladin-aura-of-courage

**Divine Health (Ex)**: At 3rd level, a paladin gains immunity to all diseases, including supernatural and magical diseases, including [[rangoric-srd/rules/afflictions/Mummy Rot|mummy rot]]. ^paladin-divine-health

**Mercy (Su)**: At 3rd level, and every three levels thereafter, a paladin can select one mercy. Each mercy adds an effect to the paladin's lay on hands ability. Whenever the paladin uses lay on hands to heal damage to one target, the target also receives the additional effects from all of the mercies possessed by the paladin. A mercy can remove a condition caused by a curse, disease, or poison without curing the affliction. Such conditions return after 1 hour unless the mercy actually removes the affliction that causes the condition. ^paladin-mercy

The mercies, by the level from which each can be selected (see [[rangoric-srd/class-options/mercies/Mercies|Mercies]]): 3rd level, [[rangoric-srd/class-options/mercies/Fatigued (Mercy)|fatigued]], [[rangoric-srd/class-options/mercies/Shaken (Mercy)|shaken]], [[rangoric-srd/class-options/mercies/Sickened (Mercy)|sickened]]; 6th level, [[rangoric-srd/class-options/mercies/Dazed (Mercy)|dazed]], [[rangoric-srd/class-options/mercies/Diseased (Mercy)|diseased]], [[rangoric-srd/class-options/mercies/Staggered (Mercy)|staggered]]; 9th level, [[rangoric-srd/class-options/mercies/Cursed (Mercy)|cursed]], [[rangoric-srd/class-options/mercies/Exhausted (Mercy)|exhausted]], [[rangoric-srd/class-options/mercies/Frightened (Mercy)|frightened]], [[rangoric-srd/class-options/mercies/Nauseated (Mercy)|nauseated]], [[rangoric-srd/class-options/mercies/Poisoned (Mercy)|poisoned]]; 12th level, [[rangoric-srd/class-options/mercies/Blinded (Mercy)|blinded]], [[rangoric-srd/class-options/mercies/Deafened (Mercy)|deafened]], [[rangoric-srd/class-options/mercies/Paralyzed (Mercy)|paralyzed]], [[rangoric-srd/class-options/mercies/Stunned (Mercy)|stunned]]. The exhausted, frightened and nauseated mercies need the fatigued, shaken and sickened mercies first.

These abilities are cumulative. For example, a 12th-level paladin's lay on hands ability heals 6d6 points of damage and might also cure fatigued and exhausted conditions as well as removing diseases and neutralizing poisons. Once a condition or spell effect is chosen, it can't be changed.

**Channel Positive Energy (Su)**: When a paladin reaches 4th level, she gains the supernatural ability to channel positive energy like a cleric (see [[rangoric-srd/combat/Combat Special Attacks#Channel Energy|channel energy]]). She may use this ability a number of times per day equal to 3 + her Charisma modifier, and she can also channel by spending two uses of her lay on hands ability. A paladin uses her level as her effective cleric level when channeling positive energy. This is a Charisma-based ability. ^paladin-channel-positive-energy

**Spells**: Beginning at 4th level, a paladin gains the ability to cast a small number of divine spells, which are drawn from the [[rangoric-srd/spells/Paladin Spell List|paladin spell list]]. A paladin must choose and prepare her spells in advance. ^paladin-spells

To prepare or cast a spell, a paladin must have a Charisma score equal to at least 10 + the spell level. The attack bonus of a paladin’s spell is the spell level + the paladin’s Charisma modifier.

Like other spellcasters, a paladin can cast only a certain number of spells of each spell level per day. Her base daily spell allotment is given on Table: The Paladin. In addition, she receives bonus spells per day if she has a high Charisma score. When Table: The Paladin indicates that the paladin gets 0 spells per day of a given spell level, she gains only the bonus spells she would be entitled to based on her Charisma score for that spell level. The paladin does not have access to any domain spells or granted powers, as a cleric does.

A paladin prepares and casts spells the way a cleric does, though she cannot lose a prepared spell to spontaneously cast a cure spell in its place. A paladin may prepare and cast any spell on the paladin spell list, provided that she can cast spells of that level, but she must choose which spells to prepare during her daily meditation.

While her paladin [[rangoric-srd/spells/Magic Overview#^spellcasting-level|spellcasting level]] is 3 or lower, a paladin has no caster level. At 4 or higher, her caster level is equal to her paladin spellcasting level – 3.

**Divine Bond (Sp)**: Upon reaching 5th level, a paladin forms a divine bond with her god. This bond can take one of two forms. Once the form is chosen, it cannot be changed. ^paladin-divine-bond

The first type of bond allows the paladin to enhance her weapon as a standard action by calling upon the aid of a celestial spirit for 1 minute per paladin level. When called, the spirit causes the weapon to shed light as a torch. At 5th level, this spirit grants the weapon a +1 enhancement bonus. For every three levels beyond 5th, the weapon gains another +1 enhancement bonus, to a maximum of +6 at 20th level. These bonuses can be added to the weapon, stacking with existing weapon bonuses to a maximum of +5, or they can be used to add any of the following weapon properties: _[[rangoric-srd/magic-items/weapon-abilities/Axiomatic|axiomatic]]_, _[[rangoric-srd/magic-items/weapon-abilities/Brilliant Energy|brilliant energy]]_, _[[rangoric-srd/magic-items/weapon-abilities/Defending|defending]]_, _[[rangoric-srd/magic-items/weapon-abilities/Disruption|disruption]]_, _[[rangoric-srd/magic-items/weapon-abilities/Flaming|flaming]]_, _[[rangoric-srd/magic-items/weapon-abilities/Flaming Burst|flaming burst]]_, _[[rangoric-srd/magic-items/weapon-abilities/Holy|holy]]_, _[[rangoric-srd/magic-items/weapon-abilities/Keen|keen]]_, _[[rangoric-srd/magic-items/weapon-abilities/Merciful|merciful]]_, and _[[rangoric-srd/magic-items/weapon-abilities/Speed|speed]]_. Adding these properties consumes an amount of bonus equal to the property's cost (see [[rangoric-srd/magic-items/Magic Armor and Weapons|Magic Armor and Weapons]]). These bonuses are added to any properties the weapon already has, but duplicate abilities do not stack. If the weapon is not magical, at least a +1 enhancement bonus must be added before any other properties can be added. The bonus and properties granted by the spirit are determined when the spirit is called and cannot be changed until the spirit is called again. The celestial spirit imparts no bonuses if the weapon is held by anyone other than the paladin but resumes giving bonuses if returned to the paladin. These bonuses apply to only one end of a double weapon. A paladin can use this ability once per day at 5th level, and one additional time per day for every four levels beyond 5th, to a total of four times per day at 17th level.

If a weapon bonded with a celestial spirit is destroyed, the paladin loses the use of this ability for 30 days, or until she gains a level, whichever comes first. During this 30-day period, the paladin takes a –1 penalty on attack and weapon damage rolls.

The second type of bond allows a paladin to gain the service of an unusually intelligent, strong, and loyal steed to serve her in her crusade against evil (see below). This mount is usually a heavy warhorse (for a Medium paladin) or a warpony (for a Small paladin).

Once per day, as a full action, a paladin may magically call her mount from the celestial realms in which it resides. This ability is the equivalent of a spell of a level equal to one-third the paladin’s class level. The mount immediately appears adjacent to the paladin and remains for 2 hours per paladin level; it may be dismissed at any time as a free action. The mount is the same creature each time it is summoned, though the paladin may release a particular mount from service.

Each time the mount is called, it appears in full health, regardless of any damage it may have taken previously. The mount also appears wearing or carrying any gear it had when it was last dismissed. Calling a mount is a conjuration (calling) effect.

Should the paladin’s mount die, it immediately disappears, leaving behind any equipment it was carrying. The paladin may not summon another mount for thirty days or until she gains a paladin level, whichever comes first, even if the mount is somehow returned from the dead. During this thirty-day period, the paladin takes a –1 penalty on attack and weapon damage rolls.

**Aura of Resolve (Su)**: At 8th level, a paladin is immune to charm spells and spell-like abilities. Each ally within 10 feet of her gains a +4 morale bonus on defenses against charm effects. This ability functions only while the paladin is conscious, not if she is unconscious or dead. ^paladin-aura-of-resolve

**Aura of Justice (Su)**: At 11th level, a paladin can expend two uses of her smite evil ability to grant the ability to smite evil to all allies within 10 feet, using her bonuses. Allies must use this smite evil ability by the start of the paladin's next turn and the bonuses last for 1 minute. Using this ability is a free action. Evil creatures gain no benefit from this ability. ^paladin-aura-of-justice

**Aura of Faith (Su)**: At 14th level, a paladin's weapons are treated as good-aligned for the purposes of overcoming damage reduction. Any attack made against an enemy within 10 feet of her is treated as good-aligned for the purposes of overcoming damage reduction. This ability functions only while the paladin is conscious, not if she is unconscious or dead. ^paladin-aura-of-faith

**Aura of Righteousness (Su)**: At 17th level, a paladin gains DR 5/evil and immunity to compulsion spells and spell-like abilities. Each ally within 10 feet of her gains a +4 morale bonus on defenses against compulsion effects. This ability functions only while the paladin is conscious, not if she is unconscious or dead. ^paladin-aura-of-righteousness

**Holy Champion (Su)**: At 20th level, a paladin becomes a conduit for the power of her god. Her DR increases to 10/evil. Whenever she uses smite evil and successfully strikes an evil outsider, the outsider is also subject to a _[[rangoric-srd/spells/Banishment|banishment]]_, using her paladin level as the caster level (her weapon and holy symbol automatically count as objects that the subject hates). After the _[[rangoric-srd/spells/Banishment|banishment]]_ effect and the damage from the attack is resolved, the smite immediately ends. In addition, whenever she channels positive energy or uses lay on hands to heal a creature, she heals the maximum possible amount. ^paladin-holy-champion

**Code of Conduct**: A paladin must be of lawful good alignment and loses all class features except proficiencies if she ever willingly commits an evil act. Additionally, a paladin’s code requires that she respect legitimate authority, act with honor (not lying, not cheating, not using poison, and so forth), help those in need (provided they do not use the help for evil or chaotic ends), and punish those who harm or threaten innocents. ^paladin-code-of-conudct

**Associates**: While she may adventure with good or neutral allies, a paladin avoids working with evil characters or with anyone who consistently offends her moral code. Under exceptional circumstances, a paladin can ally with evil associates, but only to defeat what she believes to be a greater evil. A paladin should seek an _[[rangoric-srd/spells/Atonement|atonement]]_ spell periodically during such an unusual alliance, and should end the alliance immediately should she feel it is doing more harm than good. A paladin may accept only henchmen, followers, or cohorts who are lawful good. ^paladin-associates

**Archetypes**: A paladin can take one or more [[rangoric-srd/class-options/archetypes/Archetypes|archetypes]], which replace some of the class features above with others. The paladin’s archetypes, with what each replaces: ^paladin-archetypes

![[rangoric-srd/class-options/archetypes/Archetypes Index.base#Paladin]]

**Class Bonuses**: Members of some ancestries gain a [[rangoric-srd/ancestries/PC Ancestries#^class-bonuses|class bonus]] for each level they have in this class. The paladin’s class bonuses, by ancestry: ^paladin-class-bonuses

![[rangoric-srd/ancestries/class-bonuses/Class Bonuses.base#Paladin]]

### Ex-Paladins

A paladin who ceases to be lawful good, who willfully commits an evil act, or who grossly violates the code of conduct loses all paladin spells and class features (including the service of the paladin’s mount and her divine bond, but not weapon, armor, and shield proficiencies). She may not progress any farther in levels as a paladin. She regains her abilities and advancement potential if she atones for her violations (see the _[[rangoric-srd/spells/Atonement|atonement]]_ spell description), as appropriate.

### The Paladin’s Mount

The paladin’s mount is superior to a normal mount of its kind and has special powers, as described below. The standard mount for a Medium paladin is a heavy warhorse, and the standard mount for a Small paladin is a warpony. Another kind of mount, such as a riding dog (for a halfling paladin) or a Large shark (for a paladin in an aquatic campaign) may be allowed as well. A paladin’s mount is treated as a magical beast, not an animal, for the purpose of all effects that depend on its type (though it retains an animal’s HD, base attack bonus, saves, skill points, and feats).

| Paladin Level | Bonus HD | Natural Armor Adj. | Str Adj. | Int | Special                                                       |
| ------------- | -------- | ------------------ | -------- | --- | ------------------------------------------------------------- |
| 5th–7th       | +2       | +4                 | +1       | 6   | Empathic link, improved evasion, share spells, share defenses |
| 8th–10th      | +4       | +6                 | +2       | 7   | Improved speed                                                |
| 11th–14th     | +6       | +8                 | +3       | 8   | Command creatures of its kind                                 |
| 15th–20th     | +8       | +10                | +4       | 9   | Spell resistance                                              |

**Paladin’s Mount Basics**: Use the base statistics for a creature of the mount’s kind, but make changes to take into account the attributes and characteristics summarized on the table and described below. ^paladins-mount-basics

_Bonus HD_: Extra eight-sided (d8) Hit Dice, each of which gains a Constitution modifier, as normal. Extra Hit Dice improve the mount’s base attack and base save bonuses. The mount’s base attack bonus is equal to that of a cleric of a level equal to the mount’s HD. A mount has good Fortitude and Reflex saves (treat it as a character whose level equals the animal’s HD). The mount gains additional skill points or feats for bonus HD as normal for advancing a monster’s Hit Dice.

_Natural Armor Adj._: The number on the table is an improvement to the mount’s existing natural armor bonus.

_Str Adj._: Add this figure to the mount’s Strength score.

_Int_: The mount’s Intelligence score.

_Empathic Link (Su)_: The paladin has an empathic link with her mount out to a distance of up to 1 mile. The paladin cannot see through the mount’s eyes, but they can communicate empathically. Note that even intelligent mounts see the world differently from humans, so misunderstandings are always possible. ^paladins-mount-empathic-link

Because of this empathic link, the paladin has the same connection to an item or place that her mount does, just as with a master and his familiar (see Familiars).

_Improved Evasion (Ex)_: When subjected to an attack against its Reflex Defense that normally deals half damage on a miss, a mount takes no damage on a miss and half damage on a hit. ^paladins-mount-imporved-evasion

_Share Spells_: At the paladin’s option, she may have any spell (but not any spell-like ability) she casts on herself also affect her mount. The mount must be within 5 feet at the time of casting to receive the benefit. If the spell or effect has a duration other than instantaneous, it stops affecting the mount if it moves farther than 5 feet away and will not affect the mount again even if it returns to the paladin before the duration expires. Additionally, the paladin may cast a spell with a target of “You” on her mount (as a touch range spell) instead of on herself. A paladin and her mount can share spells even if the spells normally do not affect creatures of the mount’s type (magical beast). ^paladins-mount-share-spells

_Share Defenses_: For each of its Fortitude, Reflex and Will Defenses, the mount uses its own base save bonus or the paladin’s, whichever is higher. The mount applies its own ability modifiers to these defenses, and it doesn’t share any other bonuses on defenses that the master might have. ^paladins-mount-share-saving-throws

_Improved Speed (Ex)_: The mount’s speed increases by 10 feet. ^paladins-mount-improved-speed

_Command (Sp)_: Once per day per two paladin levels of its master, a mount can use this ability to command any other normal animal of approximately the same kind as itself (for warhorses and warponies, this category includes donkeys, mules, and ponies), as long as the target creature has fewer Hit Dice than the mount. This ability functions like the command spell, but the mount must make a DC 21 Concentration check to succeed if it’s being ridden at the time. If the check fails, the ability does not work that time, but it still counts against the mount’s daily uses. The command attacks each target's Will, its attack bonus 1/2 the paladin’s level + the paladin’s Cha modifier. ^paladins-mount-command

_Spell Resistance (Ex)_: A mount’s spell resistance equals its master’s paladin level + 5. To affect the mount with a spell, a spellcaster must get a result on a caster level check (1d20 + caster level) that equals or exceeds the mount’s spell resistance.
