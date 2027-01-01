---
srd-type: "class"
section: "Classes"
alignment: "Any"
hit-die: "d10"
bab: full
fort: good
ref: poor
will: poor
skill-points: "2 + Int modifier"
status: draft
pi-review: 2026-11-02
image: "[[rangoric-art/pictures/fighter-human-helmet.png]]"
kind: "Class"
cssclasses: [srd-card, srd-class]
decks:
  - id: fighter-features
    name: "Class Features"
    cards: [hit-die-d10, bab-full, fortitude-good, reflex-poor, will-poor, skill-points-2, fighter-level-point]
  - id: fighter-bonus-feat
    name: "Fighter Bonus Feat"
    capacity:
      - tag: fighter-bonus
        value: 1
cards:
  - id: fighter-level-0
    name: "Fighter"
    tags: [class-level, class-level/fighter, level-slot, abstract, unique]
    decks: [fighter-features]
  - id: fighter-level-1
    base: fighter-level-0
    name: "Fighter 1"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/fighter
        maximum: 0
        as-of: levels
    decks:
      - fighter-bonus-feat
      - id: fighter-features
        cards: [fortitude-good-bonus]
      - id: fighter-class-skills
        name: "Class Skills"
        cards: [class-skill-athletics, class-skill-dungeoneering, class-skill-engineering, class-skill-fieldcraft, class-skill-intimidation, class-skill-tactics]
      - id: proficiencies
        name: "Proficiencies"
        cards: [simple-weapon-proficiency, martial-weapon-proficiency, armor-proficiency-light, armor-proficiency-medium, armor-proficiency-heavy, shield-proficiency, tower-shield-proficiency]
  - id: fighter-level-2
    base: fighter-level-0
    name: "Fighter 2"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/fighter
        minimum: 1
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/fighter
        maximum: 1
        as-of: levels
    decks:
      - fighter-bonus-feat
      - id: fighter-features
        cards: [fighter-bravery-1]
  - id: fighter-level-3
    base: fighter-level-0
    name: "Fighter 3"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/fighter
        minimum: 2
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/fighter
        maximum: 2
        as-of: levels
    decks:
      - id: fighter-features
        cards: [fighter-armor-training-1]
  - id: fighter-level-4
    base: fighter-level-0
    name: "Fighter 4"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/fighter
        minimum: 3
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/fighter
        maximum: 3
        as-of: levels
    decks:
      - fighter-bonus-feat
  - id: fighter-level-5
    base: fighter-level-0
    name: "Fighter 5"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/fighter
        minimum: 4
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/fighter
        maximum: 4
        as-of: levels
    decks:
      - id: fighter-features
        cards: [fighter-weapon-training-1]
  - id: fighter-level-6
    base: fighter-level-0
    name: "Fighter 6"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/fighter
        minimum: 5
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/fighter
        maximum: 5
        as-of: levels
    decks:
      - fighter-bonus-feat
      - id: fighter-features
        cards: [fighter-bravery-2]
  - id: fighter-level-7
    base: fighter-level-0
    name: "Fighter 7"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/fighter
        minimum: 6
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/fighter
        maximum: 6
        as-of: levels
    decks:
      - id: fighter-features
        cards: [fighter-armor-training-2]
  - id: fighter-level-8
    base: fighter-level-0
    name: "Fighter 8"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/fighter
        minimum: 7
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/fighter
        maximum: 7
        as-of: levels
    decks:
      - fighter-bonus-feat
  - id: fighter-level-9
    base: fighter-level-0
    name: "Fighter 9"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/fighter
        minimum: 8
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/fighter
        maximum: 8
        as-of: levels
    decks:
      - id: fighter-features
        cards: [fighter-weapon-training-2]
  - id: fighter-level-10
    base: fighter-level-0
    name: "Fighter 10"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/fighter
        minimum: 9
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/fighter
        maximum: 9
        as-of: levels
    decks:
      - fighter-bonus-feat
      - id: fighter-features
        cards: [fighter-bravery-3]
  - id: fighter-level-11
    base: fighter-level-0
    name: "Fighter 11"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/fighter
        minimum: 10
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/fighter
        maximum: 10
        as-of: levels
    decks:
      - id: fighter-features
        cards: [fighter-armor-training-3]
  - id: fighter-level-12
    base: fighter-level-0
    name: "Fighter 12"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/fighter
        minimum: 11
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/fighter
        maximum: 11
        as-of: levels
    decks:
      - fighter-bonus-feat
  - id: fighter-level-13
    base: fighter-level-0
    name: "Fighter 13"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/fighter
        minimum: 12
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/fighter
        maximum: 12
        as-of: levels
    decks:
      - id: fighter-features
        cards: [fighter-weapon-training-3]
  - id: fighter-level-14
    base: fighter-level-0
    name: "Fighter 14"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/fighter
        minimum: 13
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/fighter
        maximum: 13
        as-of: levels
    decks:
      - fighter-bonus-feat
      - id: fighter-features
        cards: [fighter-bravery-4]
  - id: fighter-level-15
    base: fighter-level-0
    name: "Fighter 15"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/fighter
        minimum: 14
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/fighter
        maximum: 14
        as-of: levels
    decks:
      - id: fighter-features
        cards: [fighter-armor-training-4]
  - id: fighter-level-16
    base: fighter-level-0
    name: "Fighter 16"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/fighter
        minimum: 15
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/fighter
        maximum: 15
        as-of: levels
    decks:
      - fighter-bonus-feat
  - id: fighter-level-17
    base: fighter-level-0
    name: "Fighter 17"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/fighter
        minimum: 16
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/fighter
        maximum: 16
        as-of: levels
    decks:
      - id: fighter-features
        cards: [fighter-weapon-training-4]
  - id: fighter-level-18
    base: fighter-level-0
    name: "Fighter 18"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/fighter
        minimum: 17
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/fighter
        maximum: 17
        as-of: levels
    decks:
      - fighter-bonus-feat
      - id: fighter-features
        cards: [fighter-bravery-5]
  - id: fighter-level-19
    base: fighter-level-0
    name: "Fighter 19"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/fighter
        minimum: 18
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/fighter
        maximum: 18
        as-of: levels
    decks:
      - id: fighter-features
        cards: [fighter-armor-mastery]
  - id: fighter-level-20
    base: fighter-level-0
    name: "Fighter 20"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/fighter
        minimum: 19
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/fighter
        maximum: 19
        as-of: levels
    decks:
      - fighter-bonus-feat
      - id: fighter-features
        cards: [fighter-weapon-mastery]
  - id: fighter-level-point
    name: "Fighter Level +1"
    on: Fighter Level
    type: levels
    magnitude: 1
  - id: query-fighter-level
    name: "Fighter Level"
    tags: [query]
    steps:
      - add-value: Fighter Level
        sum-of: [levels]
  - id: query-feat-fighter-level # fighter levels, plus the class levels counted as fighter levels for feat prerequisites
    name: "Fighter Level for Feats"
    tags: [query]
    steps:
      - add-value: [Fighter Level, Fighter Level for Feats] # one pool: a fighter level and a stand-in each add 1
        sum-of: [levels]
  - id: query-attack-bonus-or-fighter-level # max(fighter level − fighter, BAB − attack) + 1: 1 or more when either is met
    name: "Base Attack Bonus or Fighter Level"
    tags: [query]
    params: [attack, fighter]
    steps:
      - add-query: query-feat-fighter-level
      - subtract: $fighter
      - subtract-query: query-base-attack-bonus
      - add: $attack
      - at-least: 0
      - add-query: query-base-attack-bonus
      - subtract: $attack
      - add: 1
  - id: query-fighter-armor-training # armor training steps held, 0 to 4
    name: "Armor Training"
    tags: [query]
    steps:
      - count-cards-by-template: fighter-armor-training-1
      - count-cards-by-template: fighter-armor-training-2
      - count-cards-by-template: fighter-armor-training-3
      - count-cards-by-template: fighter-armor-training-4
  - id: query-weapon-training
    name: "Weapon Training"
    tags: [query]
    steps:
      - add-value: Weapon Training
        best-of: [weapon-training]
  - id: query-weapon-mastery
    name: "Weapon Mastery"
    tags: [query]
    steps:
      - add-value: Weapon Mastery
        best-of: [weapon-mastery]
  - id: query-fighter-weapon-groups
    name: "Fighter Weapon Groups"
    tags: [query]
    params: [group]
    steps:
      - count-cards-by-tags: [$group]
  - id: fighter-bravery-1
    name: "Bravery +1"
  - id: fighter-armor-training-1
    name: "Armor Training 1"
    effects:
      - on: AC
        limit: query-dexterity-modifier
        raise: 1
        raise-tags: [armor]
      - on: Armor Check Penalty
        type: armor-reduction
        magnitude: 1
      - on: Normal Speed In Armor
        type: base
        magnitude: 1
  - id: fighter-weapon-training-1
    name: "Weapon Training 1"
    tags: [fighter-weapon-training/1]
    decks:
      - id: weapon-training-group
        name: "Weapon Group"
        capacity:
          - tag: fighter-weapon-training/1
            value: 1
  - id: fighter-bravery-2
    name: "Bravery +2"
  - id: fighter-armor-training-2
    name: "Armor Training 2"
    effects:
      - on: AC
        limit: query-dexterity-modifier
        raise: 1
        raise-tags: [armor]
      - on: Armor Check Penalty
        type: armor-reduction
        magnitude: 1
      - on: Normal Speed In Armor
        type: base
        magnitude: 2
  - id: fighter-weapon-training-2
    name: "Weapon Training 2"
    tags: [fighter-weapon-training/2]
    decks:
      - id: weapon-training-group
        name: "Weapon Group"
        capacity:
          - tag: fighter-weapon-training/2
            value: 1
  - id: fighter-bravery-3
    name: "Bravery +3"
  - id: fighter-armor-training-3
    name: "Armor Training 3"
    effects:
      - on: AC
        limit: query-dexterity-modifier
        raise: 1
        raise-tags: [armor]
      - on: Armor Check Penalty
        type: armor-reduction
        magnitude: 1
  - id: fighter-weapon-training-3
    name: "Weapon Training 3"
    tags: [fighter-weapon-training/3]
    decks:
      - id: weapon-training-group
        name: "Weapon Group"
        capacity:
          - tag: fighter-weapon-training/3
            value: 1
  - id: fighter-bravery-4
    name: "Bravery +4"
  - id: fighter-armor-training-4
    name: "Armor Training 4"
    effects:
      - on: AC
        limit: query-dexterity-modifier
        raise: 1
        raise-tags: [armor]
      - on: Armor Check Penalty
        type: armor-reduction
        magnitude: 1
  - id: fighter-weapon-training-4
    name: "Weapon Training 4"
    tags: [fighter-weapon-training/4]
    decks:
      - id: weapon-training-group
        name: "Weapon Group"
        capacity:
          - tag: fighter-weapon-training/4
            value: 1
  - id: fighter-bravery-5
    name: "Bravery +5"
  - id: fighter-armor-mastery
    name: "Armor Mastery"
  - id: fighter-weapon-mastery
    name: "Weapon Mastery"
    pick-tags: [weapon]
    on: Weapon Mastery
    type: weapon-mastery
    magnitude: 1
    for: pick
  - id: fighter-weapon-group-axes
    name: "Weapon Training: Axes"
    short-name: "Axes"
    tags: [abstract, fighter-weapon-group/axes]
    prerequisites:
      - query: query-fighter-weapon-groups
        query-params:
          group: fighter-weapon-group/axes
        maximum: 0
    on: Weapon Training
    type: weapon-training
    magnitude: 1
    for-tags: weapon-group/axes
  - id: fighter-weapon-group-bows
    name: "Weapon Training: Bows"
    short-name: "Bows"
    tags: [abstract, fighter-weapon-group/bows]
    prerequisites:
      - query: query-fighter-weapon-groups
        query-params:
          group: fighter-weapon-group/bows
        maximum: 0
    on: Weapon Training
    type: weapon-training
    magnitude: 1
    for-tags: weapon-group/bows
  - id: fighter-weapon-group-close
    name: "Weapon Training: Close"
    short-name: "Close"
    tags: [abstract, fighter-weapon-group/close]
    prerequisites:
      - query: query-fighter-weapon-groups
        query-params:
          group: fighter-weapon-group/close
        maximum: 0
    on: Weapon Training
    type: weapon-training
    magnitude: 1
    for-tags: weapon-group/close
  - id: fighter-weapon-group-crossbows
    name: "Weapon Training: Crossbows"
    short-name: "Crossbows"
    tags: [abstract, fighter-weapon-group/crossbows]
    prerequisites:
      - query: query-fighter-weapon-groups
        query-params:
          group: fighter-weapon-group/crossbows
        maximum: 0
    on: Weapon Training
    type: weapon-training
    magnitude: 1
    for-tags: weapon-group/crossbows
  - id: fighter-weapon-group-double
    name: "Weapon Training: Double"
    short-name: "Double"
    tags: [abstract, fighter-weapon-group/double]
    prerequisites:
      - query: query-fighter-weapon-groups
        query-params:
          group: fighter-weapon-group/double
        maximum: 0
    on: Weapon Training
    type: weapon-training
    magnitude: 1
    for-tags: weapon-group/double
  - id: fighter-weapon-group-firearms
    name: "Weapon Training: Firearms"
    short-name: "Firearms"
    tags: [abstract, fighter-weapon-group/firearms]
    prerequisites:
      - query: query-fighter-weapon-groups
        query-params:
          group: fighter-weapon-group/firearms
        maximum: 0
    on: Weapon Training
    type: weapon-training
    magnitude: 1
    for-tags: weapon-group/firearms
  - id: fighter-weapon-group-flails
    name: "Weapon Training: Flails"
    short-name: "Flails"
    tags: [abstract, fighter-weapon-group/flails]
    prerequisites:
      - query: query-fighter-weapon-groups
        query-params:
          group: fighter-weapon-group/flails
        maximum: 0
    on: Weapon Training
    type: weapon-training
    magnitude: 1
    for-tags: weapon-group/flails
  - id: fighter-weapon-group-hammers
    name: "Weapon Training: Hammers"
    short-name: "Hammers"
    tags: [abstract, fighter-weapon-group/hammers]
    prerequisites:
      - query: query-fighter-weapon-groups
        query-params:
          group: fighter-weapon-group/hammers
        maximum: 0
    on: Weapon Training
    type: weapon-training
    magnitude: 1
    for-tags: weapon-group/hammers
  - id: fighter-weapon-group-heavy-blades
    name: "Weapon Training: Blades, Heavy"
    short-name: "Blades, Heavy"
    tags: [abstract, fighter-weapon-group/heavy-blades]
    prerequisites:
      - query: query-fighter-weapon-groups
        query-params:
          group: fighter-weapon-group/heavy-blades
        maximum: 0
    on: Weapon Training
    type: weapon-training
    magnitude: 1
    for-tags: weapon-group/heavy-blades
  - id: fighter-weapon-group-kobold-tail-attachments
    name: "Weapon Training: Kobold Tail Attachments"
    short-name: "Kobold Tail Attachments"
    tags: [abstract, fighter-weapon-group/kobold-tail-attachments]
    prerequisites:
      - query: query-fighter-weapon-groups
        query-params:
          group: fighter-weapon-group/kobold-tail-attachments
        maximum: 0
    on: Weapon Training
    type: weapon-training
    magnitude: 1
    for-tags: weapon-group/kobold-tail-attachments
  - id: fighter-weapon-group-light-blades
    name: "Weapon Training: Blades, Light"
    short-name: "Blades, Light"
    tags: [abstract, fighter-weapon-group/light-blades]
    prerequisites:
      - query: query-fighter-weapon-groups
        query-params:
          group: fighter-weapon-group/light-blades
        maximum: 0
    on: Weapon Training
    type: weapon-training
    magnitude: 1
    for-tags: weapon-group/light-blades
  - id: fighter-weapon-group-monk
    name: "Weapon Training: Monk"
    short-name: "Monk"
    tags: [abstract, fighter-weapon-group/monk]
    prerequisites:
      - query: query-fighter-weapon-groups
        query-params:
          group: fighter-weapon-group/monk
        maximum: 0
    on: Weapon Training
    type: weapon-training
    magnitude: 1
    for-tags: weapon-group/monk
  - id: fighter-weapon-group-natural
    name: "Weapon Training: Natural"
    short-name: "Natural"
    tags: [abstract, fighter-weapon-group/natural]
    prerequisites:
      - query: query-fighter-weapon-groups
        query-params:
          group: fighter-weapon-group/natural
        maximum: 0
    on: Weapon Training
    type: weapon-training
    magnitude: 1
    for-tags: weapon-group/natural
  - id: fighter-weapon-group-pole-arms
    name: "Weapon Training: Pole Arms"
    short-name: "Pole Arms"
    tags: [abstract, fighter-weapon-group/pole-arms]
    prerequisites:
      - query: query-fighter-weapon-groups
        query-params:
          group: fighter-weapon-group/pole-arms
        maximum: 0
    on: Weapon Training
    type: weapon-training
    magnitude: 1
    for-tags: weapon-group/pole-arms
  - id: fighter-weapon-group-siege-engines
    name: "Weapon Training: Siege Engines"
    short-name: "Siege Engines"
    tags: [abstract, fighter-weapon-group/siege-engines]
    prerequisites:
      - query: query-fighter-weapon-groups
        query-params:
          group: fighter-weapon-group/siege-engines
        maximum: 0
    on: Weapon Training
    type: weapon-training
    magnitude: 1
    for-tags: weapon-group/siege-engines
  - id: fighter-weapon-group-spears
    name: "Weapon Training: Spears"
    short-name: "Spears"
    tags: [abstract, fighter-weapon-group/spears]
    prerequisites:
      - query: query-fighter-weapon-groups
        query-params:
          group: fighter-weapon-group/spears
        maximum: 0
    on: Weapon Training
    type: weapon-training
    magnitude: 1
    for-tags: weapon-group/spears
  - id: fighter-weapon-group-thrown
    name: "Weapon Training: Thrown"
    short-name: "Thrown"
    tags: [abstract, fighter-weapon-group/thrown]
    prerequisites:
      - query: query-fighter-weapon-groups
        query-params:
          group: fighter-weapon-group/thrown
        maximum: 0
    on: Weapon Training
    type: weapon-training
    magnitude: 1
    for-tags: weapon-group/thrown
  - id: fighter-weapon-training-1-axes
    base: fighter-weapon-group-axes
    tags: [fighter-weapon-training/1]
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 2
        for-tags: weapon-group/axes
        conditional-when-tags: fighter-weapon-training/2
      - on: Weapon Training
        type: weapon-training
        magnitude: 3
        for-tags: weapon-group/axes
        conditional-when-tags: fighter-weapon-training/3
      - on: Weapon Training
        type: weapon-training
        magnitude: 4
        for-tags: weapon-group/axes
        conditional-when-tags: fighter-weapon-training/4
  - id: fighter-weapon-training-1-bows
    base: fighter-weapon-group-bows
    tags: [fighter-weapon-training/1]
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 2
        for-tags: weapon-group/bows
        conditional-when-tags: fighter-weapon-training/2
      - on: Weapon Training
        type: weapon-training
        magnitude: 3
        for-tags: weapon-group/bows
        conditional-when-tags: fighter-weapon-training/3
      - on: Weapon Training
        type: weapon-training
        magnitude: 4
        for-tags: weapon-group/bows
        conditional-when-tags: fighter-weapon-training/4
  - id: fighter-weapon-training-1-close
    base: fighter-weapon-group-close
    tags: [fighter-weapon-training/1]
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 2
        for-tags: weapon-group/close
        conditional-when-tags: fighter-weapon-training/2
      - on: Weapon Training
        type: weapon-training
        magnitude: 3
        for-tags: weapon-group/close
        conditional-when-tags: fighter-weapon-training/3
      - on: Weapon Training
        type: weapon-training
        magnitude: 4
        for-tags: weapon-group/close
        conditional-when-tags: fighter-weapon-training/4
  - id: fighter-weapon-training-1-crossbows
    base: fighter-weapon-group-crossbows
    tags: [fighter-weapon-training/1]
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 2
        for-tags: weapon-group/crossbows
        conditional-when-tags: fighter-weapon-training/2
      - on: Weapon Training
        type: weapon-training
        magnitude: 3
        for-tags: weapon-group/crossbows
        conditional-when-tags: fighter-weapon-training/3
      - on: Weapon Training
        type: weapon-training
        magnitude: 4
        for-tags: weapon-group/crossbows
        conditional-when-tags: fighter-weapon-training/4
  - id: fighter-weapon-training-1-double
    base: fighter-weapon-group-double
    tags: [fighter-weapon-training/1]
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 2
        for-tags: weapon-group/double
        conditional-when-tags: fighter-weapon-training/2
      - on: Weapon Training
        type: weapon-training
        magnitude: 3
        for-tags: weapon-group/double
        conditional-when-tags: fighter-weapon-training/3
      - on: Weapon Training
        type: weapon-training
        magnitude: 4
        for-tags: weapon-group/double
        conditional-when-tags: fighter-weapon-training/4
  - id: fighter-weapon-training-1-firearms
    base: fighter-weapon-group-firearms
    tags: [fighter-weapon-training/1]
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 2
        for-tags: weapon-group/firearms
        conditional-when-tags: fighter-weapon-training/2
      - on: Weapon Training
        type: weapon-training
        magnitude: 3
        for-tags: weapon-group/firearms
        conditional-when-tags: fighter-weapon-training/3
      - on: Weapon Training
        type: weapon-training
        magnitude: 4
        for-tags: weapon-group/firearms
        conditional-when-tags: fighter-weapon-training/4
  - id: fighter-weapon-training-1-flails
    base: fighter-weapon-group-flails
    tags: [fighter-weapon-training/1]
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 2
        for-tags: weapon-group/flails
        conditional-when-tags: fighter-weapon-training/2
      - on: Weapon Training
        type: weapon-training
        magnitude: 3
        for-tags: weapon-group/flails
        conditional-when-tags: fighter-weapon-training/3
      - on: Weapon Training
        type: weapon-training
        magnitude: 4
        for-tags: weapon-group/flails
        conditional-when-tags: fighter-weapon-training/4
  - id: fighter-weapon-training-1-hammers
    base: fighter-weapon-group-hammers
    tags: [fighter-weapon-training/1]
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 2
        for-tags: weapon-group/hammers
        conditional-when-tags: fighter-weapon-training/2
      - on: Weapon Training
        type: weapon-training
        magnitude: 3
        for-tags: weapon-group/hammers
        conditional-when-tags: fighter-weapon-training/3
      - on: Weapon Training
        type: weapon-training
        magnitude: 4
        for-tags: weapon-group/hammers
        conditional-when-tags: fighter-weapon-training/4
  - id: fighter-weapon-training-1-heavy-blades
    base: fighter-weapon-group-heavy-blades
    tags: [fighter-weapon-training/1]
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 2
        for-tags: weapon-group/heavy-blades
        conditional-when-tags: fighter-weapon-training/2
      - on: Weapon Training
        type: weapon-training
        magnitude: 3
        for-tags: weapon-group/heavy-blades
        conditional-when-tags: fighter-weapon-training/3
      - on: Weapon Training
        type: weapon-training
        magnitude: 4
        for-tags: weapon-group/heavy-blades
        conditional-when-tags: fighter-weapon-training/4
  - id: fighter-weapon-training-1-kobold-tail-attachments
    base: fighter-weapon-group-kobold-tail-attachments
    tags: [fighter-weapon-training/1]
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 2
        for-tags: weapon-group/kobold-tail-attachments
        conditional-when-tags: fighter-weapon-training/2
      - on: Weapon Training
        type: weapon-training
        magnitude: 3
        for-tags: weapon-group/kobold-tail-attachments
        conditional-when-tags: fighter-weapon-training/3
      - on: Weapon Training
        type: weapon-training
        magnitude: 4
        for-tags: weapon-group/kobold-tail-attachments
        conditional-when-tags: fighter-weapon-training/4
  - id: fighter-weapon-training-1-light-blades
    base: fighter-weapon-group-light-blades
    tags: [fighter-weapon-training/1]
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 2
        for-tags: weapon-group/light-blades
        conditional-when-tags: fighter-weapon-training/2
      - on: Weapon Training
        type: weapon-training
        magnitude: 3
        for-tags: weapon-group/light-blades
        conditional-when-tags: fighter-weapon-training/3
      - on: Weapon Training
        type: weapon-training
        magnitude: 4
        for-tags: weapon-group/light-blades
        conditional-when-tags: fighter-weapon-training/4
  - id: fighter-weapon-training-1-monk
    base: fighter-weapon-group-monk
    tags: [fighter-weapon-training/1]
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 2
        for-tags: weapon-group/monk
        conditional-when-tags: fighter-weapon-training/2
      - on: Weapon Training
        type: weapon-training
        magnitude: 3
        for-tags: weapon-group/monk
        conditional-when-tags: fighter-weapon-training/3
      - on: Weapon Training
        type: weapon-training
        magnitude: 4
        for-tags: weapon-group/monk
        conditional-when-tags: fighter-weapon-training/4
  - id: fighter-weapon-training-1-natural
    base: fighter-weapon-group-natural
    tags: [fighter-weapon-training/1]
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 2
        for-tags: weapon-group/natural
        conditional-when-tags: fighter-weapon-training/2
      - on: Weapon Training
        type: weapon-training
        magnitude: 3
        for-tags: weapon-group/natural
        conditional-when-tags: fighter-weapon-training/3
      - on: Weapon Training
        type: weapon-training
        magnitude: 4
        for-tags: weapon-group/natural
        conditional-when-tags: fighter-weapon-training/4
  - id: fighter-weapon-training-1-pole-arms
    base: fighter-weapon-group-pole-arms
    tags: [fighter-weapon-training/1]
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 2
        for-tags: weapon-group/pole-arms
        conditional-when-tags: fighter-weapon-training/2
      - on: Weapon Training
        type: weapon-training
        magnitude: 3
        for-tags: weapon-group/pole-arms
        conditional-when-tags: fighter-weapon-training/3
      - on: Weapon Training
        type: weapon-training
        magnitude: 4
        for-tags: weapon-group/pole-arms
        conditional-when-tags: fighter-weapon-training/4
  - id: fighter-weapon-training-1-siege-engines
    base: fighter-weapon-group-siege-engines
    tags: [fighter-weapon-training/1]
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 2
        for-tags: weapon-group/siege-engines
        conditional-when-tags: fighter-weapon-training/2
      - on: Weapon Training
        type: weapon-training
        magnitude: 3
        for-tags: weapon-group/siege-engines
        conditional-when-tags: fighter-weapon-training/3
      - on: Weapon Training
        type: weapon-training
        magnitude: 4
        for-tags: weapon-group/siege-engines
        conditional-when-tags: fighter-weapon-training/4
  - id: fighter-weapon-training-1-spears
    base: fighter-weapon-group-spears
    tags: [fighter-weapon-training/1]
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 2
        for-tags: weapon-group/spears
        conditional-when-tags: fighter-weapon-training/2
      - on: Weapon Training
        type: weapon-training
        magnitude: 3
        for-tags: weapon-group/spears
        conditional-when-tags: fighter-weapon-training/3
      - on: Weapon Training
        type: weapon-training
        magnitude: 4
        for-tags: weapon-group/spears
        conditional-when-tags: fighter-weapon-training/4
  - id: fighter-weapon-training-1-thrown
    base: fighter-weapon-group-thrown
    tags: [fighter-weapon-training/1]
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 2
        for-tags: weapon-group/thrown
        conditional-when-tags: fighter-weapon-training/2
      - on: Weapon Training
        type: weapon-training
        magnitude: 3
        for-tags: weapon-group/thrown
        conditional-when-tags: fighter-weapon-training/3
      - on: Weapon Training
        type: weapon-training
        magnitude: 4
        for-tags: weapon-group/thrown
        conditional-when-tags: fighter-weapon-training/4
  - id: fighter-weapon-training-2-axes
    base: fighter-weapon-group-axes
    tags: [fighter-weapon-training/2]
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 2
        for-tags: weapon-group/axes
        conditional-when-tags: fighter-weapon-training/3
      - on: Weapon Training
        type: weapon-training
        magnitude: 3
        for-tags: weapon-group/axes
        conditional-when-tags: fighter-weapon-training/4
  - id: fighter-weapon-training-2-bows
    base: fighter-weapon-group-bows
    tags: [fighter-weapon-training/2]
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 2
        for-tags: weapon-group/bows
        conditional-when-tags: fighter-weapon-training/3
      - on: Weapon Training
        type: weapon-training
        magnitude: 3
        for-tags: weapon-group/bows
        conditional-when-tags: fighter-weapon-training/4
  - id: fighter-weapon-training-2-close
    base: fighter-weapon-group-close
    tags: [fighter-weapon-training/2]
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 2
        for-tags: weapon-group/close
        conditional-when-tags: fighter-weapon-training/3
      - on: Weapon Training
        type: weapon-training
        magnitude: 3
        for-tags: weapon-group/close
        conditional-when-tags: fighter-weapon-training/4
  - id: fighter-weapon-training-2-crossbows
    base: fighter-weapon-group-crossbows
    tags: [fighter-weapon-training/2]
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 2
        for-tags: weapon-group/crossbows
        conditional-when-tags: fighter-weapon-training/3
      - on: Weapon Training
        type: weapon-training
        magnitude: 3
        for-tags: weapon-group/crossbows
        conditional-when-tags: fighter-weapon-training/4
  - id: fighter-weapon-training-2-double
    base: fighter-weapon-group-double
    tags: [fighter-weapon-training/2]
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 2
        for-tags: weapon-group/double
        conditional-when-tags: fighter-weapon-training/3
      - on: Weapon Training
        type: weapon-training
        magnitude: 3
        for-tags: weapon-group/double
        conditional-when-tags: fighter-weapon-training/4
  - id: fighter-weapon-training-2-firearms
    base: fighter-weapon-group-firearms
    tags: [fighter-weapon-training/2]
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 2
        for-tags: weapon-group/firearms
        conditional-when-tags: fighter-weapon-training/3
      - on: Weapon Training
        type: weapon-training
        magnitude: 3
        for-tags: weapon-group/firearms
        conditional-when-tags: fighter-weapon-training/4
  - id: fighter-weapon-training-2-flails
    base: fighter-weapon-group-flails
    tags: [fighter-weapon-training/2]
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 2
        for-tags: weapon-group/flails
        conditional-when-tags: fighter-weapon-training/3
      - on: Weapon Training
        type: weapon-training
        magnitude: 3
        for-tags: weapon-group/flails
        conditional-when-tags: fighter-weapon-training/4
  - id: fighter-weapon-training-2-hammers
    base: fighter-weapon-group-hammers
    tags: [fighter-weapon-training/2]
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 2
        for-tags: weapon-group/hammers
        conditional-when-tags: fighter-weapon-training/3
      - on: Weapon Training
        type: weapon-training
        magnitude: 3
        for-tags: weapon-group/hammers
        conditional-when-tags: fighter-weapon-training/4
  - id: fighter-weapon-training-2-heavy-blades
    base: fighter-weapon-group-heavy-blades
    tags: [fighter-weapon-training/2]
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 2
        for-tags: weapon-group/heavy-blades
        conditional-when-tags: fighter-weapon-training/3
      - on: Weapon Training
        type: weapon-training
        magnitude: 3
        for-tags: weapon-group/heavy-blades
        conditional-when-tags: fighter-weapon-training/4
  - id: fighter-weapon-training-2-kobold-tail-attachments
    base: fighter-weapon-group-kobold-tail-attachments
    tags: [fighter-weapon-training/2]
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 2
        for-tags: weapon-group/kobold-tail-attachments
        conditional-when-tags: fighter-weapon-training/3
      - on: Weapon Training
        type: weapon-training
        magnitude: 3
        for-tags: weapon-group/kobold-tail-attachments
        conditional-when-tags: fighter-weapon-training/4
  - id: fighter-weapon-training-2-light-blades
    base: fighter-weapon-group-light-blades
    tags: [fighter-weapon-training/2]
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 2
        for-tags: weapon-group/light-blades
        conditional-when-tags: fighter-weapon-training/3
      - on: Weapon Training
        type: weapon-training
        magnitude: 3
        for-tags: weapon-group/light-blades
        conditional-when-tags: fighter-weapon-training/4
  - id: fighter-weapon-training-2-monk
    base: fighter-weapon-group-monk
    tags: [fighter-weapon-training/2]
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 2
        for-tags: weapon-group/monk
        conditional-when-tags: fighter-weapon-training/3
      - on: Weapon Training
        type: weapon-training
        magnitude: 3
        for-tags: weapon-group/monk
        conditional-when-tags: fighter-weapon-training/4
  - id: fighter-weapon-training-2-natural
    base: fighter-weapon-group-natural
    tags: [fighter-weapon-training/2]
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 2
        for-tags: weapon-group/natural
        conditional-when-tags: fighter-weapon-training/3
      - on: Weapon Training
        type: weapon-training
        magnitude: 3
        for-tags: weapon-group/natural
        conditional-when-tags: fighter-weapon-training/4
  - id: fighter-weapon-training-2-pole-arms
    base: fighter-weapon-group-pole-arms
    tags: [fighter-weapon-training/2]
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 2
        for-tags: weapon-group/pole-arms
        conditional-when-tags: fighter-weapon-training/3
      - on: Weapon Training
        type: weapon-training
        magnitude: 3
        for-tags: weapon-group/pole-arms
        conditional-when-tags: fighter-weapon-training/4
  - id: fighter-weapon-training-2-siege-engines
    base: fighter-weapon-group-siege-engines
    tags: [fighter-weapon-training/2]
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 2
        for-tags: weapon-group/siege-engines
        conditional-when-tags: fighter-weapon-training/3
      - on: Weapon Training
        type: weapon-training
        magnitude: 3
        for-tags: weapon-group/siege-engines
        conditional-when-tags: fighter-weapon-training/4
  - id: fighter-weapon-training-2-spears
    base: fighter-weapon-group-spears
    tags: [fighter-weapon-training/2]
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 2
        for-tags: weapon-group/spears
        conditional-when-tags: fighter-weapon-training/3
      - on: Weapon Training
        type: weapon-training
        magnitude: 3
        for-tags: weapon-group/spears
        conditional-when-tags: fighter-weapon-training/4
  - id: fighter-weapon-training-2-thrown
    base: fighter-weapon-group-thrown
    tags: [fighter-weapon-training/2]
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 2
        for-tags: weapon-group/thrown
        conditional-when-tags: fighter-weapon-training/3
      - on: Weapon Training
        type: weapon-training
        magnitude: 3
        for-tags: weapon-group/thrown
        conditional-when-tags: fighter-weapon-training/4
  - id: fighter-weapon-training-3-axes
    base: fighter-weapon-group-axes
    tags: [fighter-weapon-training/3]
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 2
        for-tags: weapon-group/axes
        conditional-when-tags: fighter-weapon-training/4
  - id: fighter-weapon-training-3-bows
    base: fighter-weapon-group-bows
    tags: [fighter-weapon-training/3]
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 2
        for-tags: weapon-group/bows
        conditional-when-tags: fighter-weapon-training/4
  - id: fighter-weapon-training-3-close
    base: fighter-weapon-group-close
    tags: [fighter-weapon-training/3]
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 2
        for-tags: weapon-group/close
        conditional-when-tags: fighter-weapon-training/4
  - id: fighter-weapon-training-3-crossbows
    base: fighter-weapon-group-crossbows
    tags: [fighter-weapon-training/3]
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 2
        for-tags: weapon-group/crossbows
        conditional-when-tags: fighter-weapon-training/4
  - id: fighter-weapon-training-3-double
    base: fighter-weapon-group-double
    tags: [fighter-weapon-training/3]
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 2
        for-tags: weapon-group/double
        conditional-when-tags: fighter-weapon-training/4
  - id: fighter-weapon-training-3-firearms
    base: fighter-weapon-group-firearms
    tags: [fighter-weapon-training/3]
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 2
        for-tags: weapon-group/firearms
        conditional-when-tags: fighter-weapon-training/4
  - id: fighter-weapon-training-3-flails
    base: fighter-weapon-group-flails
    tags: [fighter-weapon-training/3]
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 2
        for-tags: weapon-group/flails
        conditional-when-tags: fighter-weapon-training/4
  - id: fighter-weapon-training-3-hammers
    base: fighter-weapon-group-hammers
    tags: [fighter-weapon-training/3]
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 2
        for-tags: weapon-group/hammers
        conditional-when-tags: fighter-weapon-training/4
  - id: fighter-weapon-training-3-heavy-blades
    base: fighter-weapon-group-heavy-blades
    tags: [fighter-weapon-training/3]
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 2
        for-tags: weapon-group/heavy-blades
        conditional-when-tags: fighter-weapon-training/4
  - id: fighter-weapon-training-3-kobold-tail-attachments
    base: fighter-weapon-group-kobold-tail-attachments
    tags: [fighter-weapon-training/3]
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 2
        for-tags: weapon-group/kobold-tail-attachments
        conditional-when-tags: fighter-weapon-training/4
  - id: fighter-weapon-training-3-light-blades
    base: fighter-weapon-group-light-blades
    tags: [fighter-weapon-training/3]
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 2
        for-tags: weapon-group/light-blades
        conditional-when-tags: fighter-weapon-training/4
  - id: fighter-weapon-training-3-monk
    base: fighter-weapon-group-monk
    tags: [fighter-weapon-training/3]
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 2
        for-tags: weapon-group/monk
        conditional-when-tags: fighter-weapon-training/4
  - id: fighter-weapon-training-3-natural
    base: fighter-weapon-group-natural
    tags: [fighter-weapon-training/3]
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 2
        for-tags: weapon-group/natural
        conditional-when-tags: fighter-weapon-training/4
  - id: fighter-weapon-training-3-pole-arms
    base: fighter-weapon-group-pole-arms
    tags: [fighter-weapon-training/3]
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 2
        for-tags: weapon-group/pole-arms
        conditional-when-tags: fighter-weapon-training/4
  - id: fighter-weapon-training-3-siege-engines
    base: fighter-weapon-group-siege-engines
    tags: [fighter-weapon-training/3]
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 2
        for-tags: weapon-group/siege-engines
        conditional-when-tags: fighter-weapon-training/4
  - id: fighter-weapon-training-3-spears
    base: fighter-weapon-group-spears
    tags: [fighter-weapon-training/3]
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 2
        for-tags: weapon-group/spears
        conditional-when-tags: fighter-weapon-training/4
  - id: fighter-weapon-training-3-thrown
    base: fighter-weapon-group-thrown
    tags: [fighter-weapon-training/3]
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 2
        for-tags: weapon-group/thrown
        conditional-when-tags: fighter-weapon-training/4
  - id: fighter-weapon-training-4-axes
    base: fighter-weapon-group-axes
    tags: [fighter-weapon-training/4]
  - id: fighter-weapon-training-4-bows
    base: fighter-weapon-group-bows
    tags: [fighter-weapon-training/4]
  - id: fighter-weapon-training-4-close
    base: fighter-weapon-group-close
    tags: [fighter-weapon-training/4]
  - id: fighter-weapon-training-4-crossbows
    base: fighter-weapon-group-crossbows
    tags: [fighter-weapon-training/4]
  - id: fighter-weapon-training-4-double
    base: fighter-weapon-group-double
    tags: [fighter-weapon-training/4]
  - id: fighter-weapon-training-4-firearms
    base: fighter-weapon-group-firearms
    tags: [fighter-weapon-training/4]
  - id: fighter-weapon-training-4-flails
    base: fighter-weapon-group-flails
    tags: [fighter-weapon-training/4]
  - id: fighter-weapon-training-4-hammers
    base: fighter-weapon-group-hammers
    tags: [fighter-weapon-training/4]
  - id: fighter-weapon-training-4-heavy-blades
    base: fighter-weapon-group-heavy-blades
    tags: [fighter-weapon-training/4]
  - id: fighter-weapon-training-4-kobold-tail-attachments
    base: fighter-weapon-group-kobold-tail-attachments
    tags: [fighter-weapon-training/4]
  - id: fighter-weapon-training-4-light-blades
    base: fighter-weapon-group-light-blades
    tags: [fighter-weapon-training/4]
  - id: fighter-weapon-training-4-monk
    base: fighter-weapon-group-monk
    tags: [fighter-weapon-training/4]
  - id: fighter-weapon-training-4-natural
    base: fighter-weapon-group-natural
    tags: [fighter-weapon-training/4]
  - id: fighter-weapon-training-4-pole-arms
    base: fighter-weapon-group-pole-arms
    tags: [fighter-weapon-training/4]
  - id: fighter-weapon-training-4-siege-engines
    base: fighter-weapon-group-siege-engines
    tags: [fighter-weapon-training/4]
  - id: fighter-weapon-training-4-spears
    base: fighter-weapon-group-spears
    tags: [fighter-weapon-training/4]
  - id: fighter-weapon-training-4-thrown
    base: fighter-weapon-group-thrown
    tags: [fighter-weapon-training/4]
---

# Fighter

_Class_

![[rangoric-art/pictures/fighter-human-helmet.png|300]]

- **Hit Die** d10
- **[[rangoric-srd/rules/Base Attack Bonus|Attack Bonus]]** Full
- **[[rangoric-srd/rules/Saving Throws|Good Saves]]** Fortitude
- **Skill Points** 2 + Int
- **Alignment** Any

Some take up arms for glory, wealth, or revenge. Others do battle to prove themselves, to protect others, or because they know nothing else. Still others learn the ways of weaponcraft to hone their bodies in battle and prove their mettle in the forge of war. Lords of the battlefield, fighters are a disparate lot, training with many weapons or just one, perfecting the uses of armor, learning the fighting techniques of exotic masters, and studying the art of combat, all to shape themselves into living weapons. Far more than mere thugs, these skilled warriors reveal the true deadliness of their weapons, turning hunks of metal into arms capable of taming kingdoms, slaughtering monsters, and rousing the hearts of armies. Soldiers, knights, hunters, and artists of war, fighters are unparalleled champions, and woe to those who dare stand against them.

**Role**: Fighters excel at combat—defeating their enemies, controlling the flow of battle, and surviving such sorties themselves. While their specific weapons and methods grant them a wide variety of tactics, few can match fighters for sheer battle prowess.

## Class Skills

The fighter’s class skills (and the key ability for each skill) are [[rangoric-srd/skills/Athletics|Athletics]] (Str), [[rangoric-srd/skills/Dungeoneering|Dungeoneering]] (Int), [[rangoric-srd/skills/Engineering|Engineering]] (Int), [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] (Wis), [[rangoric-srd/skills/Intimidation|Intimidation]] (Cha), and [[rangoric-srd/skills/Tactics|Tactics]] (Int).

**Table: The Fighter** ^table-the-fighter

| Level | Special                    |
| ----- | -------------------------- |
| 1st   | Bonus feat                 |
| 2nd   | Bonus feat, bravery +1     |
| 3rd   | Armor training 1           |
| 4th   | Bonus feat                 |
| 5th   | Weapon training 1          |
| 6th   | Bonus feat, bravery +2     |
| 7th   | Armor training 2           |
| 8th   | Bonus feat                 |
| 9th   | Weapon training 2          |
| 10th  | Bonus feat, bravery +3     |
| 11th  | Armor training 3           |
| 12th  | Bonus feat                 |
| 13th  | Weapon training 3          |
| 14th  | Bonus feat, bravery +4     |
| 15th  | Armor training 4           |
| 16th  | Bonus feat                 |
| 17th  | Weapon training 4          |
| 18th  | Bonus feat, bravery +5     |
| 19th  | Armor mastery              |
| 20th  | Bonus feat, weapon mastery |

## Class Features

All of the following are class features of the fighter.

**Weapon and Armor Proficiency**: A fighter is proficient with all simple and martial weapons and with all armor (heavy, medium, and light) and shields (including tower shields). ^fighter-weapon-and-armor-proficiency

**Bonus Feats**: At 1st level, a fighter gets a bonus combat-oriented feat in addition to the feat that any 1st-level character gets and the bonus feat granted to a human character. The fighter gains an additional bonus feat at 2nd level and every two fighter levels thereafter (4th, 6th, 8th, 10th, 12th, 14th, 16th, 18th, and 20th). These bonus feats must be [[rangoric-srd/feats/Feats Overview#Fighter Bonus Feats|fighter bonus feats]] (the tag _fighter-bonus_). A fighter must still meet all prerequisites for a bonus feat, including ability score and base attack bonus minimums. ^fighter-bonus-feats

These bonus feats are in addition to the feat that a character of any class gets from advancing levels. A fighter is not limited to the [[rangoric-srd/feats/Feats Fighter Bonus|list of fighter bonus feats]] when choosing these feats.

Upon reaching 4th level, and every four levels thereafter (8th, 12th, and so on), a fighter can choose to learn a new bonus feat in place of a bonus feat he has already learned. In effect, the fighter loses the bonus feat in exchange for the new one. The old feat cannot be one that was used as a prerequisite for another feat, prestige class, or other ability. A fighter can only change one feat at any given level and must choose whether or not to swap the feat at the time he gains a new bonus feat for the level.

**Bravery (Ex)**: Starting at 2nd level, a fighter gains a +1 bonus on Will Defense against fear. This bonus increases by +1 for every four levels beyond 2nd. ^fighter-bravery

**Armor Training (Ex)**: Starting at 3rd level, a fighter learns to be more maneuverable while wearing armor. Whenever he is wearing armor, he reduces the armor check penalty by 1 (to a minimum of 0) and increases the maximum Dexterity bonus allowed by his armor by 1. Every four levels thereafter (7th, 11th, and 15th), these bonuses increase by +1 each time, to a maximum –4 reduction of the armor check penalty and a +4 increase of the maximum Dexterity bonus allowed.

In addition, a fighter can also move at his normal speed while wearing medium armor. At 7th level, a fighter can move at his normal speed while wearing heavy armor. ^fighter-armor-training

Beginning at 7th level, a fighter can choose an [[rangoric-srd/class-options/advanced-armor-training/Advanced Armor Training|advanced armor training]] option instead of increasing the benefits of his armor training.

**Weapon Training (Ex)**: Starting at 5th level, a fighter can select one group of weapons from the [[rangoric-srd/equipment/Equipment Weapons#^weapon-groups|weapon groups]]. Whenever he attacks with a weapon from this group, he gains a +1 bonus on attack and damage rolls.

Every four levels thereafter (9th, 13th, and 17th), a fighter becomes further trained in another group of weapons. He gains a +1 bonus on attack and damage rolls when using a weapon from this group. In addition, the bonuses granted by previous weapon groups increase by +1 each. For example, when a fighter reaches 9th level, he receives a +1 bonus on attack and damage rolls with one weapon group and a +2 bonus on attack and damage rolls with the weapon group selected at 5th level. Bonuses granted from overlapping groups do not stack. Take the highest bonus granted for a weapon if it resides in two or more groups.

A fighter also adds this bonus to any [[rangoric-srd/combat/Combat Maneuvers|combat maneuver]] checks made with weapons from this group. This bonus also applies to the fighter's Combat Maneuver Defense when defending against disarm and sunder attempts made against weapons from this group. ^fighter-weapon-training

Beginning at 9th level, a fighter can choose an [[rangoric-srd/class-options/advanced-weapon-training/Advanced Weapon Training|advanced weapon training]] option instead of a new weapon group.

**Armor Mastery (Ex)**: At 19th level, a fighter gains DR 5/— whenever he is wearing armor or using a shield. It is not an [[rangoric-srd/feats/Feats Overview#^armor-mastery-feats|armor mastery feat]]. ^fighter-armor-mastery

**Weapon Mastery (Ex)**: At 20th level, a fighter chooses one weapon, such as the longsword, greataxe, or longbow. Any attacks made with that weapon automatically confirm all critical threats and have their damage multiplier increased by 1 (×2 becomes ×3, for example). In addition, he cannot be disarmed while wielding a weapon of this type. It is not a [[rangoric-srd/feats/Feats Overview#^weapon-mastery-feats|weapon mastery feat]]. ^fighter-weapon-mastery

**Archetypes**: A fighter can take one or more [[rangoric-srd/class-options/archetypes/Archetypes|archetypes]], which replace some of the class features above with others. The fighter’s archetypes, with what each replaces: ^fighter-archetypes

![[rangoric-srd/class-options/archetypes/Archetypes Index.base#Fighter]]

**Class Bonuses**: Members of some ancestries gain a [[rangoric-srd/ancestries/PC Ancestries#^class-bonuses|class bonus]] for each level they have in this class. The fighter’s class bonuses, by ancestry: ^fighter-class-bonuses

![[rangoric-srd/ancestries/class-bonuses/Class Bonuses.base#Fighter]]
