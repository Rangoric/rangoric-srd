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
      - query: query-class-levels
        query-params:
          class: class-level/fighter
        maximum: 1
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
      - query: query-class-levels
        query-params:
          class: class-level/fighter
        maximum: 2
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
      - query: query-class-levels
        query-params:
          class: class-level/fighter
        maximum: 3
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
      - query: query-class-levels
        query-params:
          class: class-level/fighter
        maximum: 4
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
      - query: query-class-levels
        query-params:
          class: class-level/fighter
        maximum: 5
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
      - query: query-class-levels
        query-params:
          class: class-level/fighter
        maximum: 6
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
      - query: query-class-levels
        query-params:
          class: class-level/fighter
        maximum: 7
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
      - query: query-class-levels
        query-params:
          class: class-level/fighter
        maximum: 8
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
      - query: query-class-levels
        query-params:
          class: class-level/fighter
        maximum: 9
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
      - query: query-class-levels
        query-params:
          class: class-level/fighter
        maximum: 10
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
      - query: query-class-levels
        query-params:
          class: class-level/fighter
        maximum: 11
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
      - query: query-class-levels
        query-params:
          class: class-level/fighter
        maximum: 12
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
      - query: query-class-levels
        query-params:
          class: class-level/fighter
        maximum: 13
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
      - query: query-class-levels
        query-params:
          class: class-level/fighter
        maximum: 14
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
      - query: query-class-levels
        query-params:
          class: class-level/fighter
        maximum: 15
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
      - query: query-class-levels
        query-params:
          class: class-level/fighter
        maximum: 16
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
      - query: query-class-levels
        query-params:
          class: class-level/fighter
        maximum: 17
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
      - query: query-class-levels
        query-params:
          class: class-level/fighter
        maximum: 18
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
      - query: query-class-levels
        query-params:
          class: class-level/fighter
        maximum: 19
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
    decks:
      - id: weapon-mastery-weapon
        name: "Mastered Weapon"
        capacity:
          - tag: fighter-weapon-mastery
            value: 1
  - id: fighter-weapon-group-axes
    name: "Weapon Training: Axes"
    tags: [abstract, fighter-weapon-group/axes]
    prerequisites:
      - query: query-fighter-weapon-groups
        query-params:
          group: fighter-weapon-group/axes
        maximum: 0
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 1
        for-tags: weapon-group/axes
  - id: fighter-weapon-group-bows
    name: "Weapon Training: Bows"
    tags: [abstract, fighter-weapon-group/bows]
    prerequisites:
      - query: query-fighter-weapon-groups
        query-params:
          group: fighter-weapon-group/bows
        maximum: 0
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 1
        for-tags: weapon-group/bows
  - id: fighter-weapon-group-close
    name: "Weapon Training: Close"
    tags: [abstract, fighter-weapon-group/close]
    prerequisites:
      - query: query-fighter-weapon-groups
        query-params:
          group: fighter-weapon-group/close
        maximum: 0
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 1
        for-tags: weapon-group/close
  - id: fighter-weapon-group-crossbows
    name: "Weapon Training: Crossbows"
    tags: [abstract, fighter-weapon-group/crossbows]
    prerequisites:
      - query: query-fighter-weapon-groups
        query-params:
          group: fighter-weapon-group/crossbows
        maximum: 0
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 1
        for-tags: weapon-group/crossbows
  - id: fighter-weapon-group-double
    name: "Weapon Training: Double"
    tags: [abstract, fighter-weapon-group/double]
    prerequisites:
      - query: query-fighter-weapon-groups
        query-params:
          group: fighter-weapon-group/double
        maximum: 0
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 1
        for-tags: weapon-group/double
  - id: fighter-weapon-group-firearms
    name: "Weapon Training: Firearms"
    tags: [abstract, fighter-weapon-group/firearms]
    prerequisites:
      - query: query-fighter-weapon-groups
        query-params:
          group: fighter-weapon-group/firearms
        maximum: 0
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 1
        for-tags: weapon-group/firearms
  - id: fighter-weapon-group-flails
    name: "Weapon Training: Flails"
    tags: [abstract, fighter-weapon-group/flails]
    prerequisites:
      - query: query-fighter-weapon-groups
        query-params:
          group: fighter-weapon-group/flails
        maximum: 0
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 1
        for-tags: weapon-group/flails
  - id: fighter-weapon-group-hammers
    name: "Weapon Training: Hammers"
    tags: [abstract, fighter-weapon-group/hammers]
    prerequisites:
      - query: query-fighter-weapon-groups
        query-params:
          group: fighter-weapon-group/hammers
        maximum: 0
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 1
        for-tags: weapon-group/hammers
  - id: fighter-weapon-group-heavy-blades
    name: "Weapon Training: Blades, Heavy"
    tags: [abstract, fighter-weapon-group/heavy-blades]
    prerequisites:
      - query: query-fighter-weapon-groups
        query-params:
          group: fighter-weapon-group/heavy-blades
        maximum: 0
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 1
        for-tags: weapon-group/heavy-blades
  - id: fighter-weapon-group-kobold-tail-attachments
    name: "Weapon Training: Kobold Tail Attachments"
    tags: [abstract, fighter-weapon-group/kobold-tail-attachments]
    prerequisites:
      - query: query-fighter-weapon-groups
        query-params:
          group: fighter-weapon-group/kobold-tail-attachments
        maximum: 0
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 1
        for-tags: weapon-group/kobold-tail-attachments
  - id: fighter-weapon-group-light-blades
    name: "Weapon Training: Blades, Light"
    tags: [abstract, fighter-weapon-group/light-blades]
    prerequisites:
      - query: query-fighter-weapon-groups
        query-params:
          group: fighter-weapon-group/light-blades
        maximum: 0
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 1
        for-tags: weapon-group/light-blades
  - id: fighter-weapon-group-monk
    name: "Weapon Training: Monk"
    tags: [abstract, fighter-weapon-group/monk]
    prerequisites:
      - query: query-fighter-weapon-groups
        query-params:
          group: fighter-weapon-group/monk
        maximum: 0
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 1
        for-tags: weapon-group/monk
  - id: fighter-weapon-group-natural
    name: "Weapon Training: Natural"
    tags: [abstract, fighter-weapon-group/natural]
    prerequisites:
      - query: query-fighter-weapon-groups
        query-params:
          group: fighter-weapon-group/natural
        maximum: 0
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 1
        for-tags: weapon-group/natural
  - id: fighter-weapon-group-pole-arms
    name: "Weapon Training: Pole Arms"
    tags: [abstract, fighter-weapon-group/pole-arms]
    prerequisites:
      - query: query-fighter-weapon-groups
        query-params:
          group: fighter-weapon-group/pole-arms
        maximum: 0
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 1
        for-tags: weapon-group/pole-arms
  - id: fighter-weapon-group-siege-engines
    name: "Weapon Training: Siege Engines"
    tags: [abstract, fighter-weapon-group/siege-engines]
    prerequisites:
      - query: query-fighter-weapon-groups
        query-params:
          group: fighter-weapon-group/siege-engines
        maximum: 0
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 1
        for-tags: weapon-group/siege-engines
  - id: fighter-weapon-group-spears
    name: "Weapon Training: Spears"
    tags: [abstract, fighter-weapon-group/spears]
    prerequisites:
      - query: query-fighter-weapon-groups
        query-params:
          group: fighter-weapon-group/spears
        maximum: 0
    effects:
      - on: Weapon Training
        type: weapon-training
        magnitude: 1
        for-tags: weapon-group/spears
  - id: fighter-weapon-group-thrown
    name: "Weapon Training: Thrown"
    tags: [abstract, fighter-weapon-group/thrown]
    prerequisites:
      - query: query-fighter-weapon-groups
        query-params:
          group: fighter-weapon-group/thrown
        maximum: 0
    effects:
      - on: Weapon Training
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
  - id: fighter-weapon-mastery-aklys
    name: "Weapon Mastery: Aklys"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: aklys
  - id: fighter-weapon-mastery-amentum
    name: "Weapon Mastery: Amentum"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: amentum
  - id: fighter-weapon-mastery-angels-blade
    name: "Weapon Mastery: Angel's Blade"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: angels-blade
  - id: fighter-weapon-mastery-angon
    name: "Weapon Mastery: Angon"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: angon
  - id: fighter-weapon-mastery-atlatl
    name: "Weapon Mastery: Atlatl"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: atlatl
  - id: fighter-weapon-mastery-axe-musket
    name: "Weapon Mastery: Axe Musket"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: axe-musket
  - id: fighter-weapon-mastery-axe-hammer
    name: "Weapon Mastery: Axe-Hammer"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: axe-hammer
  - id: fighter-weapon-mastery-balled-chain
    name: "Weapon Mastery: Balled Chain"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: balled-chain
  - id: fighter-weapon-mastery-bane-spear
    name: "Weapon Mastery: Bane Spear"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: bane-spear
  - id: fighter-weapon-mastery-bardiche
    name: "Weapon Mastery: Bardiche"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: bardiche
  - id: fighter-weapon-mastery-basket-hilted-backsword
    name: "Weapon Mastery: Basket-Hilted Backsword"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: basket-hilted-backsword
  - id: fighter-weapon-mastery-bastard-sword
    name: "Weapon Mastery: Bastard Sword"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: bastard-sword
  - id: fighter-weapon-mastery-battering-axe
    name: "Weapon Mastery: Battering Axe"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: battering-axe
  - id: fighter-weapon-mastery-battle-aspergillum
    name: "Weapon Mastery: Battle Aspergillum"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: battle-aspergillum
  - id: fighter-weapon-mastery-battle-gauntlet
    name: "Weapon Mastery: Battle Gauntlet"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: battle-gauntlet
  - id: fighter-weapon-mastery-battle-staff
    name: "Weapon Mastery: Battle Staff"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: battle-staff
  - id: fighter-weapon-mastery-battleaxe
    name: "Weapon Mastery: Battleaxe"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: battleaxe
  - id: fighter-weapon-mastery-bayonet
    name: "Weapon Mastery: Bayonet"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: bayonet
  - id: fighter-weapon-mastery-beak-dagger
    name: "Weapon Mastery: Beak Dagger"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: beak-dagger
  - id: fighter-weapon-mastery-bec-de-corbin
    name: "Weapon Mastery: Bec de Corbin"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: bec-de-corbin
  - id: fighter-weapon-mastery-bill
    name: "Weapon Mastery: Bill"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: bill
  - id: fighter-weapon-mastery-black-knife
    name: "Weapon Mastery: Black Knife"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: black-knife
  - id: fighter-weapon-mastery-bladed-buckler
    name: "Weapon Mastery: Bladed Buckler"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: bladed-buckler
  - id: fighter-weapon-mastery-bladed-maul
    name: "Weapon Mastery: Bladed Maul"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: bladed-maul
  - id: fighter-weapon-mastery-bladeharp
    name: "Weapon Mastery: Bladeharp"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: bladeharp
  - id: fighter-weapon-mastery-bladestaff
    name: "Weapon Mastery: Bladestaff"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: bladestaff
  - id: fighter-weapon-mastery-bloodaxe
    name: "Weapon Mastery: Bloodaxe"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: bloodaxe
  - id: fighter-weapon-mastery-blowgun
    name: "Weapon Mastery: Blowgun"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: blowgun
  - id: fighter-weapon-mastery-blunderbuss
    name: "Weapon Mastery: Blunderbuss"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: blunderbuss
  - id: fighter-weapon-mastery-bo-staff
    name: "Weapon Mastery: Bo Staff"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: bo-staff
  - id: fighter-weapon-mastery-boar-spear
    name: "Weapon Mastery: Boar Spear"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: boar-spear
  - id: fighter-weapon-mastery-bolas
    name: "Weapon Mastery: Bolas"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: bolas
  - id: fighter-weapon-mastery-boomerang
    name: "Weapon Mastery: Boomerang"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: boomerang
  - id: fighter-weapon-mastery-bracerblade
    name: "Weapon Mastery: Bracerblade"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: bracerblade
  - id: fighter-weapon-mastery-brass-knuckles
    name: "Weapon Mastery: Brass Knuckles"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: brass-knuckles
  - id: fighter-weapon-mastery-buckler-gun
    name: "Weapon Mastery: Buckler Gun"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: buckler-gun
  - id: fighter-weapon-mastery-buckler-blade
    name: "Weapon Mastery: Buckler-Blade"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: buckler-blade
  - id: fighter-weapon-mastery-bushknife
    name: "Weapon Mastery: Bushknife"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: bushknife
  - id: fighter-weapon-mastery-butterfly-sword
    name: "Weapon Mastery: Butterfly Sword"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: butterfly-sword
  - id: fighter-weapon-mastery-cat-glove
    name: "Weapon Mastery: Cat Glove"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: cat-glove
  - id: fighter-weapon-mastery-cestus
    name: "Weapon Mastery: Cestus"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: cestus
  - id: fighter-weapon-mastery-chain-spear
    name: "Weapon Mastery: Chain Spear"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: chain-spear
  - id: fighter-weapon-mastery-chainblade
    name: "Weapon Mastery: Chainblade"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: chainblade
  - id: fighter-weapon-mastery-chained-axe
    name: "Weapon Mastery: Chained Axe"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: chained-axe
  - id: fighter-weapon-mastery-chained-mace
    name: "Weapon Mastery: Chained Mace"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: chained-mace
  - id: fighter-weapon-mastery-chakram
    name: "Weapon Mastery: Chakram"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: chakram
  - id: fighter-weapon-mastery-cicada-wing-sword
    name: "Weapon Mastery: Cicada Wing Sword"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: cicada-wing-sword
  - id: fighter-weapon-mastery-cinqueda
    name: "Weapon Mastery: Cinqueda"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: cinqueda
  - id: fighter-weapon-mastery-claw-blades
    name: "Weapon Mastery: Claw Blades"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: claw-blades
  - id: fighter-weapon-mastery-claws-of-the-weasel
    name: "Weapon Mastery: Claws of the Weasel"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: claws-of-the-weasel
  - id: fighter-weapon-mastery-claymore
    name: "Weapon Mastery: Claymore"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: claymore
  - id: fighter-weapon-mastery-club
    name: "Weapon Mastery: Club"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: club
  - id: fighter-weapon-mastery-coat-pistol
    name: "Weapon Mastery: Coat Pistol"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: coat-pistol
  - id: fighter-weapon-mastery-combat-hook
    name: "Weapon Mastery: Combat Hook"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: combat-hook
  - id: fighter-weapon-mastery-crushing-axe
    name: "Weapon Mastery: Crushing Axe"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: crushing-axe
  - id: fighter-weapon-mastery-culverin
    name: "Weapon Mastery: Culverin"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: culverin
  - id: fighter-weapon-mastery-dadao
    name: "Weapon Mastery: Dadao"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: dadao
  - id: fighter-weapon-mastery-dagger
    name: "Weapon Mastery: Dagger"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: dagger
  - id: fighter-weapon-mastery-dagger-pistol
    name: "Weapon Mastery: Dagger Pistol"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: dagger-pistol
  - id: fighter-weapon-mastery-dan-bong
    name: "Weapon Mastery: Dan Bong"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: dan-bong
  - id: fighter-weapon-mastery-dart
    name: "Weapon Mastery: Dart"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: dart
  - id: fighter-weapon-mastery-deggar
    name: "Weapon Mastery: Deggar"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: deggar
  - id: fighter-weapon-mastery-dire-flail
    name: "Weapon Mastery: Dire Flail"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: dire-flail
  - id: fighter-weapon-mastery-dogslicer
    name: "Weapon Mastery: Dogslicer"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: dogslicer
  - id: fighter-weapon-mastery-double-chicken-saber
    name: "Weapon Mastery: Double Chicken Saber"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: double-chicken-saber
  - id: fighter-weapon-mastery-double-crossbow
    name: "Weapon Mastery: Double Crossbow"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: double-crossbow
  - id: fighter-weapon-mastery-double-flying-claw
    name: "Weapon Mastery: Double Flying Claw"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: double-flying-claw
  - id: fighter-weapon-mastery-double-hackbut
    name: "Weapon Mastery: Double Hackbut"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: double-hackbut
  - id: fighter-weapon-mastery-double-hammer
    name: "Weapon Mastery: Double Hammer"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: double-hammer
  - id: fighter-weapon-mastery-double-mace
    name: "Weapon Mastery: Double Mace"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: double-mace
  - id: fighter-weapon-mastery-double-recurve-bow
    name: "Weapon Mastery: Double Recurve Bow"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: double-recurve-bow
  - id: fighter-weapon-mastery-double-short-sword
    name: "Weapon Mastery: Double Short Sword"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: double-short-sword
  - id: fighter-weapon-mastery-double-walking-stick-katana
    name: "Weapon Mastery: Double Walking Stick Katana"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: double-walking-stick-katana
  - id: fighter-weapon-mastery-double-barreled-musket
    name: "Weapon Mastery: Double-Barreled Musket"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: double-barreled-musket
  - id: fighter-weapon-mastery-double-barreled-pistol
    name: "Weapon Mastery: Double-Barreled Pistol"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: double-barreled-pistol
  - id: fighter-weapon-mastery-double-barreled-shotgun
    name: "Weapon Mastery: Double-Barreled Shotgun"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: double-barreled-shotgun
  - id: fighter-weapon-mastery-double-bladed-sword
    name: "Weapon Mastery: Double-Bladed Sword"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: double-bladed-sword
  - id: fighter-weapon-mastery-double-chained-axe
    name: "Weapon Mastery: Double-Chained Axe"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: double-chained-axe
  - id: fighter-weapon-mastery-double-chained-kama
    name: "Weapon Mastery: Double-Chained Kama"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: double-chained-kama
  - id: fighter-weapon-mastery-double-headed-axe
    name: "Weapon Mastery: Double-Headed Axe"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: double-headed-axe
  - id: fighter-weapon-mastery-double-headed-spear
    name: "Weapon Mastery: Double-Headed Spear"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: double-headed-spear
  - id: fighter-weapon-mastery-dragon-head-chain
    name: "Weapon Mastery: Dragon Head Chain"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: dragon-head-chain
  - id: fighter-weapon-mastery-dragon-pistol
    name: "Weapon Mastery: Dragon Pistol"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: dragon-pistol
  - id: fighter-weapon-mastery-dragon-whisker-fork
    name: "Weapon Mastery: Dragon Whisker Fork"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: dragon-whisker-fork
  - id: fighter-weapon-mastery-dual-crossbow
    name: "Weapon Mastery: Dual Crossbow"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: dual-crossbow
  - id: fighter-weapon-mastery-duck-blade
    name: "Weapon Mastery: Duck Blade"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: duck-blade
  - id: fighter-weapon-mastery-duck-spade
    name: "Weapon Mastery: Duck Spade"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: duck-spade
  - id: fighter-weapon-mastery-dueling-cloak
    name: "Weapon Mastery: Dueling Cloak"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: dueling-cloak
  - id: fighter-weapon-mastery-dwarven-battlehammer
    name: "Weapon Mastery: Dwarven Battlehammer"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: dwarven-battlehammer
  - id: fighter-weapon-mastery-dwarven-boulder-helmet
    name: "Weapon Mastery: Dwarven Boulder Helmet"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: dwarven-boulder-helmet
  - id: fighter-weapon-mastery-dwarven-charge-breaker-pike
    name: "Weapon Mastery: Dwarven Charge Breaker Pike"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: dwarven-charge-breaker-pike
  - id: fighter-weapon-mastery-dwarven-double-waraxe
    name: "Weapon Mastery: Dwarven Double Waraxe"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: dwarven-double-waraxe
  - id: fighter-weapon-mastery-dwarven-longaxe
    name: "Weapon Mastery: Dwarven Longaxe"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: dwarven-longaxe
  - id: fighter-weapon-mastery-dwarven-longhammer
    name: "Weapon Mastery: Dwarven Longhammer"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: dwarven-longhammer
  - id: fighter-weapon-mastery-dwarven-urgrosh
    name: "Weapon Mastery: Dwarven Urgrosh"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: dwarven-urgrosh
  - id: fighter-weapon-mastery-dwarven-waraxe
    name: "Weapon Mastery: Dwarven Waraxe"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: dwarven-waraxe
  - id: fighter-weapon-mastery-earth-breaker
    name: "Weapon Mastery: Earth Breaker"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: earth-breaker
  - id: fighter-weapon-mastery-elephant-axe
    name: "Weapon Mastery: Elephant Axe"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: elephant-axe
  - id: fighter-weapon-mastery-elven-curve-blade
    name: "Weapon Mastery: Elven Curve Blade"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: elven-curve-blade
  - id: fighter-weapon-mastery-elven-light-spear
    name: "Weapon Mastery: Elven Light Spear"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: elven-light-spear
  - id: fighter-weapon-mastery-elven-long-knife
    name: "Weapon Mastery: Elven Long Knife"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: elven-long-knife
  - id: fighter-weapon-mastery-emei-piercer
    name: "Weapon Mastery: Emei Piercer"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: emei-piercer
  - id: fighter-weapon-mastery-executioners-sword
    name: "Weapon Mastery: Executioner's Sword"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: executioners-sword
  - id: fighter-weapon-mastery-extended-rafters-pick
    name: "Weapon Mastery: Extended Rafter's Pick"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: extended-rafters-pick
  - id: fighter-weapon-mastery-falcata
    name: "Weapon Mastery: Falcata"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: falcata
  - id: fighter-weapon-mastery-falchion
    name: "Weapon Mastery: Falchion"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: falchion
  - id: fighter-weapon-mastery-fanged-blade
    name: "Weapon Mastery: Fanged Blade"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: fanged-blade
  - id: fighter-weapon-mastery-fencing-saber
    name: "Weapon Mastery: Fencing Saber"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: fencing-saber
  - id: fighter-weapon-mastery-fighting-claw
    name: "Weapon Mastery: Fighting Claw"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: fighting-claw
  - id: fighter-weapon-mastery-fighting-fan
    name: "Weapon Mastery: Fighting Fan"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: fighting-fan
  - id: fighter-weapon-mastery-fire-lance
    name: "Weapon Mastery: Fire Lance"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: fire-lance
  - id: fighter-weapon-mastery-fixed-razor
    name: "Weapon Mastery: Fixed Razor"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: fixed-razor
  - id: fighter-weapon-mastery-flail
    name: "Weapon Mastery: Flail"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: flail
  - id: fighter-weapon-mastery-flindbar
    name: "Weapon Mastery: Flindbar"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: flindbar
  - id: fighter-weapon-mastery-flying-blade
    name: "Weapon Mastery: Flying Blade"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: flying-blade
  - id: fighter-weapon-mastery-flying-weight
    name: "Weapon Mastery: Flying Weight"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: flying-weight
  - id: fighter-weapon-mastery-four-section-sickle
    name: "Weapon Mastery: Four-Section Sickle"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: four-section-sickle
  - id: fighter-weapon-mastery-gae-bolga
    name: "Weapon Mastery: Gae Bolga"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: gae-bolga
  - id: fighter-weapon-mastery-gaff
    name: "Weapon Mastery: Gaff"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: gaff
  - id: fighter-weapon-mastery-gauntlet
    name: "Weapon Mastery: Gauntlet"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: gauntlet
  - id: fighter-weapon-mastery-ghost-head-sword
    name: "Weapon Mastery: Ghost Head Sword"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: ghost-head-sword
  - id: fighter-weapon-mastery-gladius
    name: "Weapon Mastery: Gladius"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: gladius
  - id: fighter-weapon-mastery-glaive
    name: "Weapon Mastery: Glaive"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: glaive
  - id: fighter-weapon-mastery-glaive-guisarme
    name: "Weapon Mastery: Glaive-Guisarme"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: glaive-guisarme
  - id: fighter-weapon-mastery-gnome-hooked-hammer
    name: "Weapon Mastery: Gnome Hooked Hammer"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: gnome-hooked-hammer
  - id: fighter-weapon-mastery-gold-coin-spade
    name: "Weapon Mastery: Gold Coin Spade"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: gold-coin-spade
  - id: fighter-weapon-mastery-golden-melon-hammer
    name: "Weapon Mastery: Golden Melon Hammer"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: golden-melon-hammer
  - id: fighter-weapon-mastery-great-poleaxe
    name: "Weapon Mastery: Great Poleaxe"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: great-poleaxe
  - id: fighter-weapon-mastery-greataxe
    name: "Weapon Mastery: Greataxe"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: greataxe
  - id: fighter-weapon-mastery-greatbow
    name: "Weapon Mastery: Greatbow"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: greatbow
  - id: fighter-weapon-mastery-greatclub
    name: "Weapon Mastery: Greatclub"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: greatclub
  - id: fighter-weapon-mastery-greatsword
    name: "Weapon Mastery: Greatsword"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: greatsword
  - id: fighter-weapon-mastery-guisarme
    name: "Weapon Mastery: Guisarme"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: guisarme
  - id: fighter-weapon-mastery-gutblade
    name: "Weapon Mastery: Gutblade"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: gutblade
  - id: fighter-weapon-mastery-halberd
    name: "Weapon Mastery: Halberd"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: halberd
  - id: fighter-weapon-mastery-halfling-sling-staff
    name: "Weapon Mastery: Halfling Sling Staff"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: halfling-sling-staff
  - id: fighter-weapon-mastery-halfling-slingstick
    name: "Weapon Mastery: Halfling Slingstick"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: halfling-slingstick
  - id: fighter-weapon-mastery-hand-crossbow
    name: "Weapon Mastery: Hand Crossbow"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: hand-crossbow
  - id: fighter-weapon-mastery-handaxe
    name: "Weapon Mastery: Handaxe"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: handaxe
  - id: fighter-weapon-mastery-harpoon
    name: "Weapon Mastery: Harpoon"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: harpoon
  - id: fighter-weapon-mastery-heaven-and-earth-sun-and-moon-sword
    name: "Weapon Mastery: Heaven and Earth, Sun and Moon Sword"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: heaven-and-earth-sun-and-moon-sword
  - id: fighter-weapon-mastery-heaven-lotus-phoenix-tail-polearm
    name: "Weapon Mastery: Heaven Lotus Phoenix Tail Polearm"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: heaven-lotus-phoenix-tail-polearm
  - id: fighter-weapon-mastery-heavy-cleaver
    name: "Weapon Mastery: Heavy Cleaver"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: heavy-cleaver
  - id: fighter-weapon-mastery-heavy-crossbow
    name: "Weapon Mastery: Heavy Crossbow"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: heavy-crossbow
  - id: fighter-weapon-mastery-heavy-flail
    name: "Weapon Mastery: Heavy Flail"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: heavy-flail
  - id: fighter-weapon-mastery-heavy-mace
    name: "Weapon Mastery: Heavy Mace"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: heavy-mace
  - id: fighter-weapon-mastery-heavy-pick
    name: "Weapon Mastery: Heavy Pick"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: heavy-pick
  - id: fighter-weapon-mastery-heavy-repeating-crossbow
    name: "Weapon Mastery: Heavy Repeating Crossbow"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: heavy-repeating-crossbow
  - id: fighter-weapon-mastery-heavy-shield-bash
    name: "Weapon Mastery: Heavy Shield"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: heavy-shield-bash
  - id: fighter-weapon-mastery-heavy-slavers-crossbow
    name: "Weapon Mastery: Heavy Slaver's Crossbow"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: heavy-slavers-crossbow
  - id: fighter-weapon-mastery-heavy-spiked-shield-bash
    name: "Weapon Mastery: Heavy Spiked Shield"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: heavy-spiked-shield-bash
  - id: fighter-weapon-mastery-hokk
    name: "Weapon Mastery: Hokk"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: hokk
  - id: fighter-weapon-mastery-hook-flail
    name: "Weapon Mastery: Hook Flail"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: hook-flail
  - id: fighter-weapon-mastery-hooked-axe
    name: "Weapon Mastery: Hooked Axe"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: hooked-axe
  - id: fighter-weapon-mastery-hooked-axe-gladiator
    name: "Weapon Mastery: Hooked Axe (Gladiator)"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: hooked-axe-gladiator
  - id: fighter-weapon-mastery-hooked-lance
    name: "Weapon Mastery: Hooked Lance"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: hooked-lance
  - id: fighter-weapon-mastery-hooked-spear
    name: "Weapon Mastery: Hooked Spear"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: hooked-spear
  - id: fighter-weapon-mastery-horse-archers-longbow
    name: "Weapon Mastery: Horse Archer's Longbow"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: horse-archers-longbow
  - id: fighter-weapon-mastery-horse-archers-shortbow
    name: "Weapon Mastery: Horse Archer's Shortbow"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: horse-archers-shortbow
  - id: fighter-weapon-mastery-horse-hacking-polearm
    name: "Weapon Mastery: Horse Hacking Polearm"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: horse-hacking-polearm
  - id: fighter-weapon-mastery-horse-halberd
    name: "Weapon Mastery: Horse Halberd"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: horse-halberd
  - id: fighter-weapon-mastery-horsechopper
    name: "Weapon Mastery: Horsechopper"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: horsechopper
  - id: fighter-weapon-mastery-hunga-munga
    name: "Weapon Mastery: Hunga Munga"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: hunga-munga
  - id: fighter-weapon-mastery-iron-brush
    name: "Weapon Mastery: Iron Brush"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: iron-brush
  - id: fighter-weapon-mastery-iron-comb
    name: "Weapon Mastery: Iron Comb"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: iron-comb
  - id: fighter-weapon-mastery-iron-flute
    name: "Weapon Mastery: Iron Flute"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: iron-flute
  - id: fighter-weapon-mastery-iron-pipe
    name: "Weapon Mastery: Iron Pipe"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: iron-pipe
  - id: fighter-weapon-mastery-javelin
    name: "Weapon Mastery: Javelin"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: javelin
  - id: fighter-weapon-mastery-jolting-dart
    name: "Weapon Mastery: Jolting Dart"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: jolting-dart
  - id: fighter-weapon-mastery-judges-brush
    name: "Weapon Mastery: Judge's Brush"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: judges-brush
  - id: fighter-weapon-mastery-jump-spear
    name: "Weapon Mastery: Jump Spear"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: jump-spear
  - id: fighter-weapon-mastery-jutte
    name: "Weapon Mastery: Jutte"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: jutte
  - id: fighter-weapon-mastery-kama
    name: "Weapon Mastery: Kama"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: kama
  - id: fighter-weapon-mastery-katana
    name: "Weapon Mastery: Katana"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: katana
  - id: fighter-weapon-mastery-kerambit
    name: "Weapon Mastery: Kerambit"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: kerambit
  - id: fighter-weapon-mastery-kestros
    name: "Weapon Mastery: Kestros"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: kestros
  - id: fighter-weapon-mastery-khopesh
    name: "Weapon Mastery: Khopesh"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: khopesh
  - id: fighter-weapon-mastery-knuckle-axe
    name: "Weapon Mastery: Knuckle Axe"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: knuckle-axe
  - id: fighter-weapon-mastery-kobold-tail-attachment-long-lash
    name: "Weapon Mastery: Kobold Tail Attachment, Long Lash"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: kobold-tail-attachment-long-lash
  - id: fighter-weapon-mastery-kobold-tail-attachment-pounder
    name: "Weapon Mastery: Kobold Tail Attachment, Pounder"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: kobold-tail-attachment-pounder
  - id: fighter-weapon-mastery-kobold-tail-attachment-razored
    name: "Weapon Mastery: Kobold Tail Attachment, Razored"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: kobold-tail-attachment-razored
  - id: fighter-weapon-mastery-kobold-tail-attachment-spiked
    name: "Weapon Mastery: Kobold Tail Attachment, Spiked"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: kobold-tail-attachment-spiked
  - id: fighter-weapon-mastery-kobold-tail-attachment-sweeper
    name: "Weapon Mastery: Kobold Tail Attachment, Sweeper"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: kobold-tail-attachment-sweeper
  - id: fighter-weapon-mastery-kukri
    name: "Weapon Mastery: Kukri"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: kukri
  - id: fighter-weapon-mastery-kusarigama
    name: "Weapon Mastery: Kusarigama"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: kusarigama
  - id: fighter-weapon-mastery-kyoketsu-shoge
    name: "Weapon Mastery: Kyoketsu Shoge"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: kyoketsu-shoge
  - id: fighter-weapon-mastery-ladies-chain
    name: "Weapon Mastery: Ladies' Chain"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: ladies-chain
  - id: fighter-weapon-mastery-lance
    name: "Weapon Mastery: Lance"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: lance
  - id: fighter-weapon-mastery-lashing-staff
    name: "Weapon Mastery: Lashing Staff"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: lashing-staff
  - id: fighter-weapon-mastery-lasso
    name: "Weapon Mastery: Lasso"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: lasso
  - id: fighter-weapon-mastery-leeching-dagger
    name: "Weapon Mastery: Leeching Dagger"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: leeching-dagger
  - id: fighter-weapon-mastery-light-crossbow
    name: "Weapon Mastery: Light Crossbow"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: light-crossbow
  - id: fighter-weapon-mastery-light-hammer
    name: "Weapon Mastery: Light Hammer"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: light-hammer
  - id: fighter-weapon-mastery-light-mace
    name: "Weapon Mastery: Light Mace"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: light-mace
  - id: fighter-weapon-mastery-light-pick
    name: "Weapon Mastery: Light Pick"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: light-pick
  - id: fighter-weapon-mastery-light-repeating-crossbow
    name: "Weapon Mastery: Light Repeating Crossbow"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: light-repeating-crossbow
  - id: fighter-weapon-mastery-light-shield-bash
    name: "Weapon Mastery: Light Shield"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: light-shield-bash
  - id: fighter-weapon-mastery-light-slavers-crossbow
    name: "Weapon Mastery: Light Slaver's Crossbow"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: light-slavers-crossbow
  - id: fighter-weapon-mastery-light-spiked-shield-bash
    name: "Weapon Mastery: Light Spiked Shield"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: light-spiked-shield-bash
  - id: fighter-weapon-mastery-light-war-bow
    name: "Weapon Mastery: Light War Bow"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: light-war-bow
  - id: fighter-weapon-mastery-longbow
    name: "Weapon Mastery: Longbow"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: longbow
  - id: fighter-weapon-mastery-longspear
    name: "Weapon Mastery: Longspear"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: longspear
  - id: fighter-weapon-mastery-longsword
    name: "Weapon Mastery: Longsword"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: longsword
  - id: fighter-weapon-mastery-lucerne-hammer
    name: "Weapon Mastery: Lucerne Hammer"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: lucerne-hammer
  - id: fighter-weapon-mastery-lungchuan-tamo
    name: "Weapon Mastery: Lungchuan Tamo"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: lungchuan-tamo
  - id: fighter-weapon-mastery-machete
    name: "Weapon Mastery: Machete"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: machete
  - id: fighter-weapon-mastery-madu-leather
    name: "Weapon Mastery: Madu, Leather"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: madu-leather
  - id: fighter-weapon-mastery-madu-steel
    name: "Weapon Mastery: Madu, Steel"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: madu-steel
  - id: fighter-weapon-mastery-mancatcher
    name: "Weapon Mastery: Mancatcher"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: mancatcher
  - id: fighter-weapon-mastery-manticore-tail-whip
    name: "Weapon Mastery: Manticore Tail Whip"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: manticore-tail-whip
  - id: fighter-weapon-mastery-mattock
    name: "Weapon Mastery: Mattock"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: mattock
  - id: fighter-weapon-mastery-mere-club
    name: "Weapon Mastery: Mere Club"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: mere-club
  - id: fighter-weapon-mastery-meteor-hammer
    name: "Weapon Mastery: Meteor Hammer"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: meteor-hammer
  - id: fighter-weapon-mastery-monks-cudgel
    name: "Weapon Mastery: Monk's Cudgel"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: monks-cudgel
  - id: fighter-weapon-mastery-monks-spade
    name: "Weapon Mastery: Monk's Spade"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: monks-spade
  - id: fighter-weapon-mastery-morningstar
    name: "Weapon Mastery: Morningstar"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: morningstar
  - id: fighter-weapon-mastery-mother-and-son-hammer
    name: "Weapon Mastery: Mother and Son Hammer"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: mother-and-son-hammer
  - id: fighter-weapon-mastery-musket
    name: "Weapon Mastery: Musket"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: musket
  - id: fighter-weapon-mastery-naginata
    name: "Weapon Mastery: Naginata"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: naginata
  - id: fighter-weapon-mastery-net
    name: "Weapon Mastery: Net"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: net
  - id: fighter-weapon-mastery-nine-teeth-hook
    name: "Weapon Mastery: Nine Teeth Hook"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: nine-teeth-hook
  - id: fighter-weapon-mastery-nine-ring-broadsword
    name: "Weapon Mastery: Nine-Ring Broadsword"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: nine-ring-broadsword
  - id: fighter-weapon-mastery-nine-section-whip
    name: "Weapon Mastery: Nine-Section Whip"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: nine-section-whip
  - id: fighter-weapon-mastery-nodachi
    name: "Weapon Mastery: Nodachi"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: nodachi
  - id: fighter-weapon-mastery-nunchaku
    name: "Weapon Mastery: Nunchaku"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: nunchaku
  - id: fighter-weapon-mastery-ogre-hook
    name: "Weapon Mastery: Ogre Hook"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: ogre-hook
  - id: fighter-weapon-mastery-ogre-maul
    name: "Weapon Mastery: Ogre Maul"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: ogre-maul
  - id: fighter-weapon-mastery-orc-double-axe
    name: "Weapon Mastery: Orc Double Axe"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: orc-double-axe
  - id: fighter-weapon-mastery-ox-head-mace
    name: "Weapon Mastery: Ox Head Mace"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: ox-head-mace
  - id: fighter-weapon-mastery-pata
    name: "Weapon Mastery: Pata"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: pata
  - id: fighter-weapon-mastery-pen-polearm
    name: "Weapon Mastery: Pen Polearm"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: pen-polearm
  - id: fighter-weapon-mastery-pepperbox
    name: "Weapon Mastery: Pepperbox"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: pepperbox
  - id: fighter-weapon-mastery-pepperbox-rifle
    name: "Weapon Mastery: Pepperbox Rifle"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: pepperbox-rifle
  - id: fighter-weapon-mastery-pike
    name: "Weapon Mastery: Pike"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: pike
  - id: fighter-weapon-mastery-pilam
    name: "Weapon Mastery: Pilam"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: pilam
  - id: fighter-weapon-mastery-pilum
    name: "Weapon Mastery: Pilum"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: pilum
  - id: fighter-weapon-mastery-pistol
    name: "Weapon Mastery: Pistol"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: pistol
  - id: fighter-weapon-mastery-poisoned-hairpin
    name: "Weapon Mastery: Poisoned Hairpin"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: poisoned-hairpin
  - id: fighter-weapon-mastery-pole-sword
    name: "Weapon Mastery: Pole Sword"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: pole-sword
  - id: fighter-weapon-mastery-poleaxe
    name: "Weapon Mastery: Poleaxe"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: poleaxe
  - id: fighter-weapon-mastery-punching-dagger
    name: "Weapon Mastery: Punching Dagger"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: punching-dagger
  - id: fighter-weapon-mastery-push-knife
    name: "Weapon Mastery: Push Knife"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: push-knife
  - id: fighter-weapon-mastery-quadrens
    name: "Weapon Mastery: Quadrens"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: quadrens
  - id: fighter-weapon-mastery-quarterstaff
    name: "Weapon Mastery: Quarterstaff"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: quarterstaff
  - id: fighter-weapon-mastery-rafters-pick
    name: "Weapon Mastery: Rafter's Pick"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: rafters-pick
  - id: fighter-weapon-mastery-rake
    name: "Weapon Mastery: Rake"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: rake
  - id: fighter-weapon-mastery-rang-blade
    name: "Weapon Mastery: Rang Blade"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: rang-blade
  - id: fighter-weapon-mastery-ranseur
    name: "Weapon Mastery: Ranseur"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: ranseur
  - id: fighter-weapon-mastery-rapier
    name: "Weapon Mastery: Rapier"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: rapier
  - id: fighter-weapon-mastery-razor-disk-launcher
    name: "Weapon Mastery: Razor Disk Launcher"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: razor-disk-launcher
  - id: fighter-weapon-mastery-repeating-hand-crossbow
    name: "Weapon Mastery: Repeating Hand Crossbow"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: repeating-hand-crossbow
  - id: fighter-weapon-mastery-revolver
    name: "Weapon Mastery: Revolver"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: revolver
  - id: fighter-weapon-mastery-rhoka-sword
    name: "Weapon Mastery: Rhoka Sword"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: rhoka-sword
  - id: fighter-weapon-mastery-rhomphaia
    name: "Weapon Mastery: Rhomphaia"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: rhomphaia
  - id: fighter-weapon-mastery-ribbon-dagger
    name: "Weapon Mastery: Ribbon Dagger"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: ribbon-dagger
  - id: fighter-weapon-mastery-ribbon-sword
    name: "Weapon Mastery: Ribbon Sword"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: ribbon-sword
  - id: fighter-weapon-mastery-rifle
    name: "Weapon Mastery: Rifle"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: rifle
  - id: fighter-weapon-mastery-ring-blade
    name: "Weapon Mastery: Ring Blade"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: ring-blade
  - id: fighter-weapon-mastery-rooster-blade
    name: "Weapon Mastery: Rooster Blade"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: rooster-blade
  - id: fighter-weapon-mastery-rope-dart
    name: "Weapon Mastery: Rope Dart"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: rope-dart
  - id: fighter-weapon-mastery-sai
    name: "Weapon Mastery: Sai"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: sai
  - id: fighter-weapon-mastery-sansetsukon
    name: "Weapon Mastery: Sansetsukon"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: sansetsukon
  - id: fighter-weapon-mastery-sap
    name: "Weapon Mastery: Sap"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: sap
  - id: fighter-weapon-mastery-sawtooth-sabre
    name: "Weapon Mastery: Sawtooth Sabre"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: sawtooth-sabre
  - id: fighter-weapon-mastery-scarf-chain
    name: "Weapon Mastery: Scarf Chain"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: scarf-chain
  - id: fighter-weapon-mastery-schiavona
    name: "Weapon Mastery: Schiavona"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: schiavona
  - id: fighter-weapon-mastery-scimitar
    name: "Weapon Mastery: Scimitar"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: scimitar
  - id: fighter-weapon-mastery-scizore
    name: "Weapon Mastery: Scizore"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: scizore
  - id: fighter-weapon-mastery-scorpion-whip
    name: "Weapon Mastery: Scorpion Whip"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: scorpion-whip
  - id: fighter-weapon-mastery-scythe
    name: "Weapon Mastery: Scythe"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: scythe
  - id: fighter-weapon-mastery-sea-knife
    name: "Weapon Mastery: Sea-Knife"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: sea-knife
  - id: fighter-weapon-mastery-serrated-horncaps
    name: "Weapon Mastery: Serrated Horncaps"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: serrated-horncaps
  - id: fighter-weapon-mastery-seven-branched-sword
    name: "Weapon Mastery: Seven-Branched Sword"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: seven-branched-sword
  - id: fighter-weapon-mastery-shang-gou
    name: "Weapon Mastery: Shang Gou"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: shang-gou
  - id: fighter-weapon-mastery-short-sword
    name: "Weapon Mastery: Short Sword"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: short-sword
  - id: fighter-weapon-mastery-shortbow
    name: "Weapon Mastery: Shortbow"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: shortbow
  - id: fighter-weapon-mastery-shortspear
    name: "Weapon Mastery: Shortspear"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: shortspear
  - id: fighter-weapon-mastery-shotel
    name: "Weapon Mastery: Shotel"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: shotel
  - id: fighter-weapon-mastery-shotgun
    name: "Weapon Mastery: Shotgun"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: shotgun
  - id: fighter-weapon-mastery-shuriken
    name: "Weapon Mastery: Shuriken"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: shuriken
  - id: fighter-weapon-mastery-siangham
    name: "Weapon Mastery: Siangham"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: siangham
  - id: fighter-weapon-mastery-sibat
    name: "Weapon Mastery: Sibat"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: sibat
  - id: fighter-weapon-mastery-sica
    name: "Weapon Mastery: Sica"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: sica
  - id: fighter-weapon-mastery-sickle
    name: "Weapon Mastery: Sickle"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: sickle
  - id: fighter-weapon-mastery-sky-lance
    name: "Weapon Mastery: Sky Lance"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: sky-lance
  - id: fighter-weapon-mastery-slave-catcher
    name: "Weapon Mastery: Slave Catcher"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: slave-catcher
  - id: fighter-weapon-mastery-sling
    name: "Weapon Mastery: Sling"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: sling
  - id: fighter-weapon-mastery-snag-net
    name: "Weapon Mastery: Snag Net"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: snag-net
  - id: fighter-weapon-mastery-snake-ring
    name: "Weapon Mastery: Snake Ring"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: snake-ring
  - id: fighter-weapon-mastery-spear
    name: "Weapon Mastery: Spear"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: spear
  - id: fighter-weapon-mastery-spiked-armor-bash
    name: "Weapon Mastery: Spiked Armor"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: spiked-armor-bash
  - id: fighter-weapon-mastery-spiked-chain
    name: "Weapon Mastery: Spiked Chain"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: spiked-chain
  - id: fighter-weapon-mastery-spiked-gauntlet
    name: "Weapon Mastery: Spiked Gauntlet"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: spiked-gauntlet
  - id: fighter-weapon-mastery-staff-spear
    name: "Weapon Mastery: Staff-Spear"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: staff-spear
  - id: fighter-weapon-mastery-star-bite-javelin
    name: "Weapon Mastery: Star-Bite Javelin"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: star-bite-javelin
  - id: fighter-weapon-mastery-starknife
    name: "Weapon Mastery: Starknife"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: starknife
  - id: fighter-weapon-mastery-stiletto
    name: "Weapon Mastery: Stiletto"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: stiletto
  - id: fighter-weapon-mastery-straightsword
    name: "Weapon Mastery: Straightsword"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: straightsword
  - id: fighter-weapon-mastery-sword-cane
    name: "Weapon Mastery: Sword Cane"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: sword-cane
  - id: fighter-weapon-mastery-sword-cane-pistol
    name: "Weapon Mastery: Sword Cane Pistol"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: sword-cane-pistol
  - id: fighter-weapon-mastery-sword-gauntlet
    name: "Weapon Mastery: Sword Gauntlet"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: sword-gauntlet
  - id: fighter-weapon-mastery-swordbreaker-dagger
    name: "Weapon Mastery: Swordbreaker Dagger"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: swordbreaker-dagger
  - id: fighter-weapon-mastery-ta-mo-dagger
    name: "Weapon Mastery: Ta Mo Dagger"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: ta-mo-dagger
  - id: fighter-weapon-mastery-taiaha
    name: "Weapon Mastery: Taiaha"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: taiaha
  - id: fighter-weapon-mastery-tailblade
    name: "Weapon Mastery: Tailblade"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: tailblade
  - id: fighter-weapon-mastery-tekko-kagi
    name: "Weapon Mastery: Tekko-Kagi"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: tekko-kagi
  - id: fighter-weapon-mastery-telescopic-staff
    name: "Weapon Mastery: Telescopic Staff"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: telescopic-staff
  - id: fighter-weapon-mastery-temple-sword
    name: "Weapon Mastery: Temple Sword"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: temple-sword
  - id: fighter-weapon-mastery-tepoztopilli
    name: "Weapon Mastery: Tepoztopilli"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: tepoztopilli
  - id: fighter-weapon-mastery-terbutje
    name: "Weapon Mastery: Terbutje"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: terbutje
  - id: fighter-weapon-mastery-terbutje-great
    name: "Weapon Mastery: Terbutje, Great"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: terbutje-great
  - id: fighter-weapon-mastery-tetsubo
    name: "Weapon Mastery: Tetsubo"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: tetsubo
  - id: fighter-weapon-mastery-throwing-axe
    name: "Weapon Mastery: Throwing Axe"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: throwing-axe
  - id: fighter-weapon-mastery-throwing-knife
    name: "Weapon Mastery: Throwing Knife"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: throwing-knife
  - id: fighter-weapon-mastery-throwing-shield
    name: "Weapon Mastery: Throwing Shield"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: throwing-shield
  - id: fighter-weapon-mastery-tiger-fork
    name: "Weapon Mastery: Tiger Fork"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: tiger-fork
  - id: fighter-weapon-mastery-tiger-hook-sword
    name: "Weapon Mastery: Tiger Hook Sword"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: tiger-hook-sword
  - id: fighter-weapon-mastery-tonfa
    name: "Weapon Mastery: Tonfa"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: tonfa
  - id: fighter-weapon-mastery-training-whip
    name: "Weapon Mastery: Training Whip"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: training-whip
  - id: fighter-weapon-mastery-tri-point-double-edged-sword
    name: "Weapon Mastery: Tri-Point Double-Edged Sword"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: tri-point-double-edged-sword
  - id: fighter-weapon-mastery-trident
    name: "Weapon Mastery: Trident"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: trident
  - id: fighter-weapon-mastery-triple-bladed-dagger
    name: "Weapon Mastery: Triple-Bladed Dagger"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: triple-bladed-dagger
  - id: fighter-weapon-mastery-triple-threat-crossbow
    name: "Weapon Mastery: Triple-Threat Crossbow"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: triple-threat-crossbow
  - id: fighter-weapon-mastery-tube-arrow-shooter
    name: "Weapon Mastery: Tube Arrow Shooter"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: tube-arrow-shooter
  - id: fighter-weapon-mastery-two-bladed-sword
    name: "Weapon Mastery: Two-Bladed Sword"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: two-bladed-sword
  - id: fighter-weapon-mastery-two-handed-mace
    name: "Weapon Mastery: Two-Handed Mace"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: two-handed-mace
  - id: fighter-weapon-mastery-unarmed-strike
    name: "Weapon Mastery: Unarmed Strike"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: unarmed-strike
  - id: fighter-weapon-mastery-unicorn-horn-sword
    name: "Weapon Mastery: Unicorn Horn Sword"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: unicorn-horn-sword
  - id: fighter-weapon-mastery-urumi
    name: "Weapon Mastery: Urumi"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: urumi
  - id: fighter-weapon-mastery-wahaika
    name: "Weapon Mastery: Wahaika"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: wahaika
  - id: fighter-weapon-mastery-wakizashi
    name: "Weapon Mastery: Wakizashi"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: wakizashi
  - id: fighter-weapon-mastery-war-cleaver
    name: "Weapon Mastery: War Cleaver"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: war-cleaver
  - id: fighter-weapon-mastery-war-fork
    name: "Weapon Mastery: War Fork"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: war-fork
  - id: fighter-weapon-mastery-war-maul
    name: "Weapon Mastery: War Maul"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: war-maul
  - id: fighter-weapon-mastery-warhammer
    name: "Weapon Mastery: Warhammer"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: warhammer
  - id: fighter-weapon-mastery-warhammer-musket
    name: "Weapon Mastery: Warhammer Musket"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: warhammer-musket
  - id: fighter-weapon-mastery-water-parting-blade
    name: "Weapon Mastery: Water Parting Blade"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: water-parting-blade
  - id: fighter-weapon-mastery-weighted-greatsword
    name: "Weapon Mastery: Weighted Greatsword"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: weighted-greatsword
  - id: fighter-weapon-mastery-whip
    name: "Weapon Mastery: Whip"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: whip
  - id: fighter-weapon-mastery-widowmaker-axe
    name: "Weapon Mastery: Widowmaker Axe"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: widowmaker-axe
  - id: fighter-weapon-mastery-wind-and-fire-wheel
    name: "Weapon Mastery: Wind and Fire Wheel"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: wind-and-fire-wheel
  - id: fighter-weapon-mastery-wire-garrote
    name: "Weapon Mastery: Wire Garrote"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: wire-garrote
  - id: fighter-weapon-mastery-wolf-spear
    name: "Weapon Mastery: Wolf Spear"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: wolf-spear
  - id: fighter-weapon-mastery-wolf-teeth-club
    name: "Weapon Mastery: Wolf Teeth Club"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: wolf-teeth-club
  - id: fighter-weapon-mastery-wooden-stake
    name: "Weapon Mastery: Wooden Stake"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: wooden-stake
  - id: fighter-weapon-mastery-wushu-dart
    name: "Weapon Mastery: Wushu Dart"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: wushu-dart
  - id: fighter-weapon-mastery-zhua-claw
    name: "Weapon Mastery: Zhua Claw"
    tags: [fighter-weapon-mastery]
    effects:
      - on: Weapon Mastery
        type: weapon-mastery
        magnitude: 1
        for: zhua-claw
---

## Character Classes

### Fighter

Some take up arms for glory, wealth, or revenge. Others do battle to prove themselves, to protect others, or because they know nothing else. Still others learn the ways of weaponcraft to hone their bodies in battle and prove their mettle in the forge of war. Lords of the battlefield, fighters are a disparate lot, training with many weapons or just one, perfecting the uses of armor, learning the fighting techniques of exotic masters, and studying the art of combat, all to shape themselves into living weapons. Far more than mere thugs, these skilled warriors reveal the true deadliness of their weapons, turning hunks of metal into arms capable of taming kingdoms, slaughtering monsters, and rousing the hearts of armies. Soldiers, knights, hunters, and artists of war, fighters are unparalleled champions, and woe to those who dare stand against them.

**Role**: Fighters excel at combat—defeating their enemies, controlling the flow of battle, and surviving such sorties themselves. While their specific weapons and methods grant them a wide variety of tactics, few can match fighters for sheer battle prowess.

**Alignment**: Any.

**Hit Die**: d10.

**[[rangoric-srd/rules/Base Attack Bonus|Base Attack Bonus]]**: Full (1 per level).

**[[rangoric-srd/rules/Saving Throws|Saving Throws]]**: Good Fortitude, poor Reflex and Will.

###### Class Skills

The fighter’s class skills (and the key ability for each skill) are [[rangoric-srd/skills/Athletics|Athletics]] (Str), [[rangoric-srd/skills/Dungeoneering|Dungeoneering]] (Int), [[rangoric-srd/skills/Engineering|Engineering]] (Int), [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] (Wis), [[rangoric-srd/skills/Intimidation|Intimidation]] (Cha), and [[rangoric-srd/skills/Tactics|Tactics]] (Int).

**Skill Points at Each Level**: 2 + Int modifier.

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

###### Class Features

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
