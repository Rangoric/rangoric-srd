---
srd-type: "class"
section: "Classes"
alignment: "Any"
hit-die: "d10"
bab: full
fort: good
ref: good
will: poor
skill-points: "6 + Int modifier"
status: draft
pi-review: 2026-11-02
kind: "Class"
image: "[[rangoric-art/pictures/class-default.png]]"
cssclasses: [srd-card, srd-class]
decks:
  - id: ranger-spellcasting-level
    name: "Spellcasting"
    capacity:
      - tag: spellcasting/ranger
        value: 1
  - id: ranger-features
    name: "Class Features"
    cards: [hit-die-d10, bab-full, fortitude-good, reflex-good, will-poor, skill-points-6, ranger-level-point]
  - id: ranger-favored-enemy
    name: "Favored Enemy"
    capacity:
      - tag: ranger-choice/favored-enemy
        value: 1
  - id: ranger-favored-enemy-bonus
    name: "Favored Enemy Bonus"
    capacity:
      - tag: ranger-choice/favored-enemy-bonus
        value: 1
  - id: ranger-favored-terrain
    name: "Favored Terrain"
    capacity:
      - tag: ranger-choice/favored-terrain
        value: 1
  - id: ranger-favored-terrain-bonus
    name: "Favored Terrain Bonus"
    capacity:
      - tag: ranger-choice/favored-terrain-bonus
        value: 1
  - id: ranger-spell-levels
    name: "Spell Levels"
    cards: [ranger-spells-1, ranger-spells-2, ranger-spells-3, ranger-spells-4]
cards:
  - id: ranger-spellcasting
    name: "Ranger Spellcasting"
    tags: [spellcasting, spellcasting/ranger, spellcasting-ability/wisdom, spell-type/divine, unique, abstract]
    effects:
      - on: Ranger Caster Level
        type: levels
        magnitude: 1
      - override: query-ranger-caster-level
      - override: query-ranger-caster-level-for
      - override: query-ranger-casts-spell-level
      - override: query-ranger-on-spell-list
  - id: query-ranger-caster-level
    name: "Ranger Caster Level"
    tags: [query]
    overrides: query-caster-level
    steps:
      - add-value: [Ranger Caster Level, Caster Level]
        best-of: [alchemical, competence, enhancement, inherent, insight, luck, morale, profane, sacred, trait]
        sum-of: [levels, ancestry, circumstance, untyped, penalty]
      - add-query: query-negative-level-penalty
      - at-least: 0
  - id: query-ranger-caster-level-for
    name: "Ranger Caster Level For"
    tags: [query]
    overrides: query-caster-level-for
    params: [casting]
    steps:
      - count-cards-by-tags: [spellcasting/ranger, $casting]
      - at-most: 1
      - multiply-query: query-ranger-caster-level
  - id: query-ranger-casts-spell-level
    name: "Ranger Casts Spell Level"
    tags: [query]
    overrides: query-casts-spell-level
    params: [casting, spell-level]
    steps:
      - count-cards-by-tags: [spellcasting/ranger, $casting]
      - at-most: 1
      - multiply-query: query-spell-level-reached
        query-params:
          highest-spell-level: Ranger Highest Spell Level
          lowest-spell-level: 1
          spell-level: $spell-level
      - multiply-query: query-spell-level-score-met
        query-params:
          class: spellcasting/ranger
          ability-for: spellcasting-ability-for/ranger
          spell-level: $spell-level
  - id: query-ranger-on-spell-list
    name: "Ranger On Spell List"
    tags: [query]
    overrides: query-on-spell-list
    params: [casting]
    steps:
      - count-subject-tags: spell-level/ranger-1
      - count-subject-tags: spell-level/ranger-2
      - count-subject-tags: spell-level/ranger-3
      - count-subject-tags: spell-level/ranger-4
      - at-most: 1
      - multiply-query: query-casts-as
        query-params:
          class: spellcasting/ranger
          casting: $casting
  - id: ranger-spellcasting-1 # rows 1 to 3 give no spells and no caster level, so they aren't built on the Spellcasting card
    name: "Ranger Spellcasting 1"
    tags: [spellcasting, spellcasting/ranger, unique]
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/ranger
        minimum: 1
  - id: ranger-spellcasting-2
    name: "Ranger Spellcasting 2"
    tags: [spellcasting, spellcasting/ranger, unique]
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/ranger
        minimum: 1
  - id: ranger-spellcasting-3
    name: "Ranger Spellcasting 3"
    tags: [spellcasting, spellcasting/ranger, unique]
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/ranger
        minimum: 2
  - id: ranger-spellcasting-4
    base: ranger-spellcasting
    name: "Ranger Spellcasting 4"
    decks: [ranger-spell-levels]
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/ranger
        minimum: 3
    effects:
      - on: Ranger Highest Spell Level
        type: base
        magnitude: 1
  - id: ranger-spellcasting-5
    base: ranger-spellcasting
    name: "Ranger Spellcasting 5"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/ranger
        minimum: 4
    effects:
      - on: Ranger Spells per Day (1st)
        type: base
        magnitude: 1
  - id: ranger-spellcasting-6
    base: ranger-spellcasting
    name: "Ranger Spellcasting 6"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/ranger
        minimum: 5
  - id: ranger-spellcasting-7
    base: ranger-spellcasting
    name: "Ranger Spellcasting 7"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/ranger
        minimum: 6
    effects:
      - on: Ranger Highest Spell Level
        type: base
        magnitude: 2
  - id: ranger-spellcasting-8
    base: ranger-spellcasting
    name: "Ranger Spellcasting 8"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/ranger
        minimum: 7
    effects:
      - on: Ranger Spells per Day (2nd)
        type: base
        magnitude: 1
  - id: ranger-spellcasting-9
    base: ranger-spellcasting
    name: "Ranger Spellcasting 9"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/ranger
        minimum: 8
    effects:
      - on: Ranger Spells per Day (1st)
        type: base
        magnitude: 2
  - id: ranger-spellcasting-10
    base: ranger-spellcasting
    name: "Ranger Spellcasting 10"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/ranger
        minimum: 9
    effects:
      - on: Ranger Highest Spell Level
        type: base
        magnitude: 3
  - id: ranger-spellcasting-11
    base: ranger-spellcasting
    name: "Ranger Spellcasting 11"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/ranger
        minimum: 10
    effects:
      - on: Ranger Spells per Day (3rd)
        type: base
        magnitude: 1
  - id: ranger-spellcasting-12
    base: ranger-spellcasting
    name: "Ranger Spellcasting 12"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/ranger
        minimum: 11
    effects:
      - on: Ranger Spells per Day (2nd)
        type: base
        magnitude: 2
  - id: ranger-spellcasting-13
    base: ranger-spellcasting
    name: "Ranger Spellcasting 13"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/ranger
        minimum: 12
    effects:
      - on: Ranger Highest Spell Level
        type: base
        magnitude: 4
      - on: Ranger Spells per Day (1st)
        type: base
        magnitude: 3
  - id: ranger-spellcasting-14
    base: ranger-spellcasting
    name: "Ranger Spellcasting 14"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/ranger
        minimum: 13
    effects:
      - on: Ranger Spells per Day (4th)
        type: base
        magnitude: 1
  - id: ranger-spellcasting-15
    base: ranger-spellcasting
    name: "Ranger Spellcasting 15"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/ranger
        minimum: 14
    effects:
      - on: Ranger Spells per Day (3rd)
        type: base
        magnitude: 2
  - id: ranger-spellcasting-16
    base: ranger-spellcasting
    name: "Ranger Spellcasting 16"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/ranger
        minimum: 15
    effects:
      - on: Ranger Spells per Day (2nd)
        type: base
        magnitude: 3
  - id: ranger-spellcasting-17
    base: ranger-spellcasting
    name: "Ranger Spellcasting 17"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/ranger
        minimum: 16
    effects:
      - on: Ranger Spells per Day (1st)
        type: base
        magnitude: 4
  - id: ranger-spellcasting-18
    base: ranger-spellcasting
    name: "Ranger Spellcasting 18"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/ranger
        minimum: 17
    effects:
      - on: Ranger Spells per Day (4th)
        type: base
        magnitude: 2
  - id: ranger-spellcasting-19
    base: ranger-spellcasting
    name: "Ranger Spellcasting 19"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/ranger
        minimum: 18
    effects:
      - on: Ranger Spells per Day (3rd)
        type: base
        magnitude: 3
  - id: ranger-spellcasting-20
    base: ranger-spellcasting
    name: "Ranger Spellcasting 20"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/ranger
        minimum: 19
    effects:
      - on: Ranger Spells per Day (2nd)
        type: base
        magnitude: 4
      - on: Ranger Spells per Day (4th)
        type: base
        magnitude: 3
  - id: ranger-level-0
    name: "Ranger"
    tags: [class-level, class-level/ranger, level-slot, abstract, unique]
    decks: [ranger-features, ranger-spellcasting-level]
  - id: ranger-level-1
    base: ranger-level-0
    name: "Ranger 1"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/ranger
        maximum: 0
        as-of: levels
    decks:
      - id: ranger-features
        cards: [fortitude-good-bonus, reflex-good-bonus, ranger-track, ranger-wild-empathy]
      - id: ranger-track-feat
        name: "Track"
        granted: true
        cards: [track]
      - id: ranger-class-skills
        name: "Class Skills"
        cards: [class-skill-arcana, class-skill-athletics, class-skill-dungeoneering, class-skill-fieldcraft, class-skill-intimidation, class-skill-investigation, class-skill-medicine, class-skill-mysticism, class-skill-nature, class-skill-perception, class-skill-society, class-skill-stealth, class-skill-tactics]
      - id: proficiencies
        name: "Proficiencies"
        cards: [simple-weapon-proficiency, martial-weapon-proficiency, armor-proficiency-light, armor-proficiency-medium, shield-proficiency]
      - ranger-favored-enemy
  - id: ranger-level-2
    base: ranger-level-0
    name: "Ranger 2"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/ranger
        minimum: 1
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/ranger
        maximum: 1
        as-of: levels
    decks:
      - id: ranger-features
        cards: [ranger-combat-style]
  - id: ranger-level-3
    base: ranger-level-0
    name: "Ranger 3"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/ranger
        minimum: 2
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/ranger
        maximum: 2
        as-of: levels
    decks:
      - ranger-favored-terrain
      - id: ranger-endurance-feat
        name: "Endurance"
        granted: true
        cards: [endurance]
  - id: ranger-level-4
    base: ranger-level-0
    name: "Ranger 4"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/ranger
        minimum: 3
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/ranger
        maximum: 3
        as-of: levels
    decks:
      - id: ranger-features
        cards: [ranger-hunters-bond]
  - id: ranger-level-5
    base: ranger-level-0
    name: "Ranger 5"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/ranger
        minimum: 4
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/ranger
        maximum: 4
        as-of: levels
    decks:
      - ranger-favored-enemy
      - ranger-favored-enemy-bonus
  - id: ranger-level-6
    base: ranger-level-0
    name: "Ranger 6"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/ranger
        minimum: 5
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/ranger
        maximum: 5
        as-of: levels
  - id: ranger-level-7
    base: ranger-level-0
    name: "Ranger 7"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/ranger
        minimum: 6
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/ranger
        maximum: 6
        as-of: levels
    decks:
      - id: ranger-features
        cards: [ranger-woodland-stride]
  - id: ranger-level-8
    base: ranger-level-0
    name: "Ranger 8"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/ranger
        minimum: 7
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/ranger
        maximum: 7
        as-of: levels
    decks:
      - ranger-favored-terrain
      - ranger-favored-terrain-bonus
      - id: ranger-features
        cards: [ranger-swift-tracker]
  - id: ranger-level-9
    base: ranger-level-0
    name: "Ranger 9"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/ranger
        minimum: 8
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/ranger
        maximum: 8
        as-of: levels
    decks:
      - id: ranger-features
        cards: [ranger-evasion]
  - id: ranger-level-10
    base: ranger-level-0
    name: "Ranger 10"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/ranger
        minimum: 9
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/ranger
        maximum: 9
        as-of: levels
    decks:
      - ranger-favored-enemy
      - ranger-favored-enemy-bonus
  - id: ranger-level-11
    base: ranger-level-0
    name: "Ranger 11"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/ranger
        minimum: 10
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/ranger
        maximum: 10
        as-of: levels
    decks:
      - id: ranger-features
        cards: [ranger-quarry]
  - id: ranger-level-12
    base: ranger-level-0
    name: "Ranger 12"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/ranger
        minimum: 11
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/ranger
        maximum: 11
        as-of: levels
    decks:
      - id: ranger-features
        cards: [ranger-camouflage]
  - id: ranger-level-13
    base: ranger-level-0
    name: "Ranger 13"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/ranger
        minimum: 12
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/ranger
        maximum: 12
        as-of: levels
    decks:
      - ranger-favored-terrain
      - ranger-favored-terrain-bonus
  - id: ranger-level-14
    base: ranger-level-0
    name: "Ranger 14"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/ranger
        minimum: 13
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/ranger
        maximum: 13
        as-of: levels
  - id: ranger-level-15
    base: ranger-level-0
    name: "Ranger 15"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/ranger
        minimum: 14
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/ranger
        maximum: 14
        as-of: levels
    decks:
      - ranger-favored-enemy
      - ranger-favored-enemy-bonus
  - id: ranger-level-16
    base: ranger-level-0
    name: "Ranger 16"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/ranger
        minimum: 15
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/ranger
        maximum: 15
        as-of: levels
    decks:
      - id: ranger-features
        cards: [ranger-improved-evasion]
  - id: ranger-level-17
    base: ranger-level-0
    name: "Ranger 17"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/ranger
        minimum: 16
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/ranger
        maximum: 16
        as-of: levels
    decks:
      - id: ranger-features
        cards: [ranger-hide-in-plain-sight]
  - id: ranger-level-18
    base: ranger-level-0
    name: "Ranger 18"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/ranger
        minimum: 17
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/ranger
        maximum: 17
        as-of: levels
    decks:
      - ranger-favored-terrain
      - ranger-favored-terrain-bonus
  - id: ranger-level-19
    base: ranger-level-0
    name: "Ranger 19"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/ranger
        minimum: 18
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/ranger
        maximum: 18
        as-of: levels
    decks:
      - id: ranger-features
        cards: [ranger-improved-quarry]
  - id: ranger-level-20
    base: ranger-level-0
    name: "Ranger 20"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/ranger
        minimum: 19
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/ranger
        maximum: 19
        as-of: levels
    decks:
      - ranger-favored-enemy
      - ranger-favored-enemy-bonus
      - id: ranger-features
        cards: [ranger-master-hunter]
  - id: ranger-level-point
    name: "Ranger Level +1"
    on: Ranger Level
    type: levels
    magnitude: 1
  - id: query-ranger-level
    name: "Ranger Level"
    tags: [query]
    steps:
      - add-value: Ranger Level
        sum-of: [levels]
  - id: ranger-track
    name: "Track (Ranger)"
    effects:
      - on: Fieldcraft to follow tracks
        type: untyped
        magnitude: 1
        conditional-when-query: query-ranger-level
        conditional-minimum: 1
      - on: Fieldcraft to follow tracks
        type: untyped
        magnitude: 1
        conditional-when-query: query-ranger-level
        conditional-minimum: 4
      - on: Fieldcraft to follow tracks
        type: untyped
        magnitude: 1
        conditional-when-query: query-ranger-level
        conditional-minimum: 6
      - on: Fieldcraft to follow tracks
        type: untyped
        magnitude: 1
        conditional-when-query: query-ranger-level
        conditional-minimum: 8
      - on: Fieldcraft to follow tracks
        type: untyped
        magnitude: 1
        conditional-when-query: query-ranger-level
        conditional-minimum: 10
      - on: Fieldcraft to follow tracks
        type: untyped
        magnitude: 1
        conditional-when-query: query-ranger-level
        conditional-minimum: 12
      - on: Fieldcraft to follow tracks
        type: untyped
        magnitude: 1
        conditional-when-query: query-ranger-level
        conditional-minimum: 14
      - on: Fieldcraft to follow tracks
        type: untyped
        magnitude: 1
        conditional-when-query: query-ranger-level
        conditional-minimum: 16
      - on: Fieldcraft to follow tracks
        type: untyped
        magnitude: 1
        conditional-when-query: query-ranger-level
        conditional-minimum: 18
      - on: Fieldcraft to follow tracks
        type: untyped
        magnitude: 1
        conditional-when-query: query-ranger-level
        conditional-minimum: 20
  - id: ranger-wild-empathy
    name: "Wild Empathy"
    effects:
      - override: query-wild-empathy-by-animal-handling
      - override: query-wild-empathy-animal-companion-by-animal-handling
  - id: query-wild-empathy-level-ranger
    name: "Wild Empathy Level (Ranger)"
    tags: [query]
    steps:
      - count-cards-by-template: ranger-wild-empathy
      - multiply-query: query-ranger-level
  - id: ranger-combat-style
    name: "Combat Style"
    applies-when-query: query-no-heavy-armor
    decks:
      - id: ranger-combat-style-choice
        name: "Combat Style"
        capacity:
          - tag: option-type/combat-style
            value: 1
          - tag: slayer-combat-style
            value: 0
  - id: query-ranger-combat-style-feats
    name: "Ranger Combat Style Feats"
    tags: [query]
    steps:
      - add-query: query-ranger-level
      - add: 2
      - divide: 4
  - id: query-ranger-combat-style-feats-from-6
    name: "Ranger Combat Style Feats from 6th Level"
    tags: [query]
    steps:
      - add-query: query-ranger-combat-style-feats
      - subtract: 1
      - at-least: 0
  - id: query-ranger-combat-style-feats-from-10
    name: "Ranger Combat Style Feats from 10th Level"
    tags: [query]
    steps:
      - add-query: query-ranger-combat-style-feats
      - subtract: 2
      - at-least: 0
  - id: ranger-hunters-bond
    name: "Hunter’s Bond"
    decks:
      - id: ranger-hunters-bond-form
        name: "Bond"
        capacity:
          - tag: ranger-choice/hunters-bond
            value: 1
  - id: ranger-hunters-bond-companions
    name: "Bond to Companions"
    tags: [ranger-choice/hunters-bond]
  - id: ranger-hunters-bond-animal-companion
    name: "Animal Companion"
    tags: [ranger-choice/hunters-bond]
    on: Animal Companion Link
    type: base
    magnitude: 1
  - id: ranger-woodland-stride
    name: "Woodland Stride"
  - id: ranger-swift-tracker
    name: "Swift Tracker"
  - id: ranger-evasion
    name: "Evasion"
    on: Evasion
    type: base
    magnitude: 1
    conditional-when-query: query-no-heavy-armor
  - id: ranger-improved-evasion
    name: "Improved Evasion"
    on: Improved Evasion
    type: base
    magnitude: 1
    conditional-when-query: query-no-heavy-armor
  - id: ranger-quarry
    name: "Quarry"
  - id: ranger-camouflage
    name: "Camouflage"
  - id: ranger-hide-in-plain-sight
    name: "Hide in Plain Sight"
  - id: ranger-improved-quarry
    name: "Improved Quarry"
  - id: ranger-master-hunter
    name: "Master Hunter"
  - id: ranger-favored-enemy-aberration
    name: "Favored Enemy: Aberration"
    short-name: "Aberration"
    tags: [ranger-choice/favored-enemy, unique, identified-by/dungeoneering]
  - id: ranger-favored-enemy-animal
    name: "Favored Enemy: Animal"
    short-name: "Animal"
    tags: [ranger-choice/favored-enemy, unique, identified-by/nature]
  - id: ranger-favored-enemy-construct
    name: "Favored Enemy: Construct"
    short-name: "Construct"
    tags: [ranger-choice/favored-enemy, unique, identified-by/arcana]
  - id: ranger-favored-enemy-dragon
    name: "Favored Enemy: Dragon"
    short-name: "Dragon"
    tags: [ranger-choice/favored-enemy, unique, identified-by/arcana]
  - id: ranger-favored-enemy-elemental
    name: "Favored Enemy: Elemental"
    short-name: "Elemental"
    tags: [ranger-choice/favored-enemy, unique, identified-by/theology]
  - id: ranger-favored-enemy-fey
    name: "Favored Enemy: Fey"
    short-name: "Fey"
    tags: [ranger-choice/favored-enemy, unique, identified-by/nature]
  - id: ranger-favored-enemy-giant
    name: "Favored Enemy: Giant"
    short-name: "Giant"
    tags: [ranger-choice/favored-enemy, unique, identified-by/nature]
  - id: ranger-favored-enemy-humanoid-aquatic
    name: "Favored Enemy: Humanoid (aquatic)"
    short-name: "Humanoid (aquatic)"
    tags: [ranger-choice/favored-enemy, unique, identified-by/society]
  - id: ranger-favored-enemy-humanoid-dwarf
    name: "Favored Enemy: Humanoid (dwarf)"
    short-name: "Humanoid (dwarf)"
    tags: [ranger-choice/favored-enemy, unique, identified-by/society]
  - id: ranger-favored-enemy-humanoid-elf
    name: "Favored Enemy: Humanoid (elf)"
    short-name: "Humanoid (elf)"
    tags: [ranger-choice/favored-enemy, unique, identified-by/society]
  - id: ranger-favored-enemy-humanoid-goblinoid
    name: "Favored Enemy: Humanoid (goblinoid)"
    short-name: "Humanoid (goblinoid)"
    tags: [ranger-choice/favored-enemy, unique, identified-by/society]
  - id: ranger-favored-enemy-humanoid-gnoll
    name: "Favored Enemy: Humanoid (gnoll)"
    short-name: "Humanoid (gnoll)"
    tags: [ranger-choice/favored-enemy, unique, identified-by/society]
  - id: ranger-favored-enemy-humanoid-gnome
    name: "Favored Enemy: Humanoid (gnome)"
    short-name: "Humanoid (gnome)"
    tags: [ranger-choice/favored-enemy, unique, identified-by/society]
  - id: ranger-favored-enemy-humanoid-halfling
    name: "Favored Enemy: Humanoid (halfling)"
    short-name: "Humanoid (halfling)"
    tags: [ranger-choice/favored-enemy, unique, identified-by/society]
  - id: ranger-favored-enemy-humanoid-human
    name: "Favored Enemy: Humanoid (human)"
    short-name: "Humanoid (human)"
    tags: [ranger-choice/favored-enemy, unique, identified-by/society]
  - id: ranger-favored-enemy-humanoid-orc
    name: "Favored Enemy: Humanoid (orc)"
    short-name: "Humanoid (orc)"
    tags: [ranger-choice/favored-enemy, unique, identified-by/society]
  - id: ranger-favored-enemy-humanoid-reptilian
    name: "Favored Enemy: Humanoid (reptilian)"
    short-name: "Humanoid (reptilian)"
    tags: [ranger-choice/favored-enemy, unique, identified-by/society]
  - id: ranger-favored-enemy-humanoid-adlet
    name: "Favored Enemy: Humanoid (adlet)"
    short-name: "Humanoid (adlet)"
    tags: [ranger-choice/favored-enemy, unique, identified-by/society]
  - id: ranger-favored-enemy-humanoid-avian
    name: "Favored Enemy: Humanoid (avian)"
    short-name: "Humanoid (avian)"
    tags: [ranger-choice/favored-enemy, unique, identified-by/society]
  - id: ranger-favored-enemy-humanoid-boggard
    name: "Favored Enemy: Humanoid (boggard)"
    short-name: "Humanoid (boggard)"
    tags: [ranger-choice/favored-enemy, unique, identified-by/society]
  - id: ranger-favored-enemy-humanoid-canine
    name: "Favored Enemy: Humanoid (canine)"
    short-name: "Humanoid (canine)"
    tags: [ranger-choice/favored-enemy, unique, identified-by/society]
  - id: ranger-favored-enemy-humanoid-caprine
    name: "Favored Enemy: Humanoid (caprine)"
    short-name: "Humanoid (caprine)"
    tags: [ranger-choice/favored-enemy, unique, identified-by/society]
  - id: ranger-favored-enemy-humanoid-catfolk
    name: "Favored Enemy: Humanoid (catfolk)"
    short-name: "Humanoid (catfolk)"
    tags: [ranger-choice/favored-enemy, unique, identified-by/society]
  - id: ranger-favored-enemy-humanoid-changeling
    name: "Favored Enemy: Humanoid (changeling)"
    short-name: "Humanoid (changeling)"
    tags: [ranger-choice/favored-enemy, unique, identified-by/society]
  - id: ranger-favored-enemy-humanoid-dark-folk
    name: "Favored Enemy: Humanoid (dark folk)"
    short-name: "Humanoid (dark folk)"
    tags: [ranger-choice/favored-enemy, unique, identified-by/society]
  - id: ranger-favored-enemy-humanoid-deep-one
    name: "Favored Enemy: Humanoid (deep one)"
    short-name: "Humanoid (deep one)"
    tags: [ranger-choice/favored-enemy, unique, identified-by/society]
  - id: ranger-favored-enemy-humanoid-derro
    name: "Favored Enemy: Humanoid (derro)"
    short-name: "Humanoid (derro)"
    tags: [ranger-choice/favored-enemy, unique, identified-by/society]
  - id: ranger-favored-enemy-humanoid-dhampir
    name: "Favored Enemy: Humanoid (dhampir)"
    short-name: "Humanoid (dhampir)"
    tags: [ranger-choice/favored-enemy, unique, identified-by/society]
  - id: ranger-favored-enemy-humanoid-feline
    name: "Favored Enemy: Humanoid (feline)"
    short-name: "Humanoid (feline)"
    tags: [ranger-choice/favored-enemy, unique, identified-by/society]
  - id: ranger-favored-enemy-humanoid-grippli
    name: "Favored Enemy: Humanoid (grippli)"
    short-name: "Humanoid (grippli)"
    tags: [ranger-choice/favored-enemy, unique, identified-by/society]
  - id: ranger-favored-enemy-humanoid-kasatha
    name: "Favored Enemy: Humanoid (kasatha)"
    short-name: "Humanoid (kasatha)"
    tags: [ranger-choice/favored-enemy, unique, identified-by/society]
  - id: ranger-favored-enemy-humanoid-kitsune
    name: "Favored Enemy: Humanoid (kitsune)"
    short-name: "Humanoid (kitsune)"
    tags: [ranger-choice/favored-enemy, unique, identified-by/society]
  - id: ranger-favored-enemy-humanoid-nightling
    name: "Favored Enemy: Humanoid (nightling)"
    short-name: "Humanoid (nightling)"
    tags: [ranger-choice/favored-enemy, unique, identified-by/society]
  - id: ranger-favored-enemy-humanoid-ratfolk
    name: "Favored Enemy: Humanoid (ratfolk)"
    short-name: "Humanoid (ratfolk)"
    tags: [ranger-choice/favored-enemy, unique, identified-by/society]
  - id: ranger-favored-enemy-humanoid-sasquatch
    name: "Favored Enemy: Humanoid (sasquatch)"
    short-name: "Humanoid (sasquatch)"
    tags: [ranger-choice/favored-enemy, unique, identified-by/society]
  - id: ranger-favored-enemy-humanoid-skulk
    name: "Favored Enemy: Humanoid (skulk)"
    short-name: "Humanoid (skulk)"
    tags: [ranger-choice/favored-enemy, unique, identified-by/society]
  - id: ranger-favored-enemy-humanoid-strix
    name: "Favored Enemy: Humanoid (strix)"
    short-name: "Humanoid (strix)"
    tags: [ranger-choice/favored-enemy, unique, identified-by/society]
  - id: ranger-favored-enemy-humanoid-tengu
    name: "Favored Enemy: Humanoid (tengu)"
    short-name: "Humanoid (tengu)"
    tags: [ranger-choice/favored-enemy, unique, identified-by/society]
  - id: ranger-favored-enemy-humanoid-vanara
    name: "Favored Enemy: Humanoid (vanara)"
    short-name: "Humanoid (vanara)"
    tags: [ranger-choice/favored-enemy, unique, identified-by/society]
  - id: ranger-favored-enemy-humanoid-vishkanya
    name: "Favored Enemy: Humanoid (vishkanya)"
    short-name: "Humanoid (vishkanya)"
    tags: [ranger-choice/favored-enemy, unique, identified-by/society]
  - id: ranger-favored-enemy-magical-beast
    name: "Favored Enemy: Magical beast"
    short-name: "Magical beast"
    tags: [ranger-choice/favored-enemy, unique, identified-by/arcana]
  - id: ranger-favored-enemy-monstrous-humanoid
    name: "Favored Enemy: Monstrous humanoid"
    short-name: "Monstrous humanoid"
    tags: [ranger-choice/favored-enemy, unique, identified-by/nature]
  - id: ranger-favored-enemy-ooze
    name: "Favored Enemy: Ooze"
    short-name: "Ooze"
    tags: [ranger-choice/favored-enemy, unique, identified-by/dungeoneering]
  - id: ranger-favored-enemy-outsider-air
    name: "Favored Enemy: Outsider (air)"
    short-name: "Outsider (air)"
    tags: [ranger-choice/favored-enemy, unique, identified-by/theology]
  - id: ranger-favored-enemy-outsider-chaotic
    name: "Favored Enemy: Outsider (chaotic)"
    short-name: "Outsider (chaotic)"
    tags: [ranger-choice/favored-enemy, unique, identified-by/theology]
  - id: ranger-favored-enemy-outsider-earth
    name: "Favored Enemy: Outsider (earth)"
    short-name: "Outsider (earth)"
    tags: [ranger-choice/favored-enemy, unique, identified-by/theology]
  - id: ranger-favored-enemy-outsider-evil
    name: "Favored Enemy: Outsider (evil)"
    short-name: "Outsider (evil)"
    tags: [ranger-choice/favored-enemy, unique, identified-by/theology]
  - id: ranger-favored-enemy-outsider-fire
    name: "Favored Enemy: Outsider (fire)"
    short-name: "Outsider (fire)"
    tags: [ranger-choice/favored-enemy, unique, identified-by/theology]
  - id: ranger-favored-enemy-outsider-good
    name: "Favored Enemy: Outsider (good)"
    short-name: "Outsider (good)"
    tags: [ranger-choice/favored-enemy, unique, identified-by/theology]
  - id: ranger-favored-enemy-outsider-lawful
    name: "Favored Enemy: Outsider (lawful)"
    short-name: "Outsider (lawful)"
    tags: [ranger-choice/favored-enemy, unique, identified-by/theology]
  - id: ranger-favored-enemy-outsider-native
    name: "Favored Enemy: Outsider (native)"
    short-name: "Outsider (native)"
    tags: [ranger-choice/favored-enemy, unique, identified-by/theology]
  - id: ranger-favored-enemy-outsider-water
    name: "Favored Enemy: Outsider (water)"
    short-name: "Outsider (water)"
    tags: [ranger-choice/favored-enemy, unique, identified-by/theology]
  - id: ranger-favored-enemy-plant
    name: "Favored Enemy: Plant"
    short-name: "Plant"
    tags: [ranger-choice/favored-enemy, unique, identified-by/nature]
  - id: ranger-favored-enemy-undead
    name: "Favored Enemy: Undead"
    short-name: "Undead"
    tags: [ranger-choice/favored-enemy, unique, identified-by/theology]
  - id: ranger-favored-enemy-vermin
    name: "Favored Enemy: Vermin"
    short-name: "Vermin"
    tags: [ranger-choice/favored-enemy, unique, identified-by/nature]
  - id: ranger-favored-terrain-cold
    name: "Favored Terrain: Cold"
    short-name: "Cold"
    tags: [ranger-choice/favored-terrain, unique]
  - id: ranger-favored-terrain-desert
    name: "Favored Terrain: Desert"
    short-name: "Desert"
    tags: [ranger-choice/favored-terrain, unique]
  - id: ranger-favored-terrain-forest
    name: "Favored Terrain: Forest"
    short-name: "Forest"
    tags: [ranger-choice/favored-terrain, unique]
  - id: ranger-favored-terrain-jungle
    name: "Favored Terrain: Jungle"
    short-name: "Jungle"
    tags: [ranger-choice/favored-terrain, unique]
  - id: ranger-favored-terrain-mountain
    name: "Favored Terrain: Mountain"
    short-name: "Mountain"
    tags: [ranger-choice/favored-terrain, unique]
  - id: ranger-favored-terrain-plains
    name: "Favored Terrain: Plains"
    short-name: "Plains"
    tags: [ranger-choice/favored-terrain, unique]
  - id: ranger-favored-terrain-plane-abaddon
    name: "Favored Terrain: Planes (Abaddon)"
    short-name: "Planes (Abaddon)"
    tags: [ranger-choice/favored-terrain, unique]
  - id: ranger-favored-terrain-plane-astral-plane
    name: "Favored Terrain: Planes (Astral Plane)"
    short-name: "Planes (Astral Plane)"
    tags: [ranger-choice/favored-terrain, unique]
  - id: ranger-favored-terrain-plane-elysium
    name: "Favored Terrain: Planes (Elysium)"
    short-name: "Planes (Elysium)"
    tags: [ranger-choice/favored-terrain, unique]
  - id: ranger-favored-terrain-plane-ethereal-plane
    name: "Favored Terrain: Planes (Ethereal Plane)"
    short-name: "Planes (Ethereal Plane)"
    tags: [ranger-choice/favored-terrain, unique]
  - id: ranger-favored-terrain-plane-heaven
    name: "Favored Terrain: Planes (Heaven)"
    short-name: "Planes (Heaven)"
    tags: [ranger-choice/favored-terrain, unique]
  - id: ranger-favored-terrain-plane-hell
    name: "Favored Terrain: Planes (Hell)"
    short-name: "Planes (Hell)"
    tags: [ranger-choice/favored-terrain, unique]
  - id: ranger-favored-terrain-plane-limbo
    name: "Favored Terrain: Planes (Limbo)"
    short-name: "Planes (Limbo)"
    tags: [ranger-choice/favored-terrain, unique]
  - id: ranger-favored-terrain-plane-negative-energy-plane
    name: "Favored Terrain: Planes (Negative Energy Plane)"
    short-name: "Planes (Negative Energy Plane)"
    tags: [ranger-choice/favored-terrain, unique]
  - id: ranger-favored-terrain-plane-nirvana
    name: "Favored Terrain: Planes (Nirvana)"
    short-name: "Planes (Nirvana)"
    tags: [ranger-choice/favored-terrain, unique]
  - id: ranger-favored-terrain-plane-plane-of-air
    name: "Favored Terrain: Planes (Plane of Air)"
    short-name: "Planes (Plane of Air)"
    tags: [ranger-choice/favored-terrain, unique]
  - id: ranger-favored-terrain-plane-plane-of-earth
    name: "Favored Terrain: Planes (Plane of Earth)"
    short-name: "Planes (Plane of Earth)"
    tags: [ranger-choice/favored-terrain, unique]
  - id: ranger-favored-terrain-plane-plane-of-fire
    name: "Favored Terrain: Planes (Plane of Fire)"
    short-name: "Planes (Plane of Fire)"
    tags: [ranger-choice/favored-terrain, unique]
  - id: ranger-favored-terrain-plane-plane-of-shadows
    name: "Favored Terrain: Planes (Plane of Shadows)"
    short-name: "Planes (Plane of Shadows)"
    tags: [ranger-choice/favored-terrain, unique]
  - id: ranger-favored-terrain-plane-plane-of-water
    name: "Favored Terrain: Planes (Plane of Water)"
    short-name: "Planes (Plane of Water)"
    tags: [ranger-choice/favored-terrain, unique]
  - id: ranger-favored-terrain-plane-positive-energy-plane
    name: "Favored Terrain: Planes (Positive Energy Plane)"
    short-name: "Planes (Positive Energy Plane)"
    tags: [ranger-choice/favored-terrain, unique]
  - id: ranger-favored-terrain-plane-purgatory
    name: "Favored Terrain: Planes (Purgatory)"
    short-name: "Planes (Purgatory)"
    tags: [ranger-choice/favored-terrain, unique]
  - id: ranger-favored-terrain-plane-the-abyss
    name: "Favored Terrain: Planes (The Abyss)"
    short-name: "Planes (The Abyss)"
    tags: [ranger-choice/favored-terrain, unique]
  - id: ranger-favored-terrain-plane-utopia
    name: "Favored Terrain: Planes (Utopia)"
    short-name: "Planes (Utopia)"
    tags: [ranger-choice/favored-terrain, unique]
  - id: ranger-favored-terrain-swamp
    name: "Favored Terrain: Swamp"
    short-name: "Swamp"
    tags: [ranger-choice/favored-terrain, unique]
  - id: ranger-favored-terrain-underground
    name: "Favored Terrain: Underground"
    short-name: "Underground"
    tags: [ranger-choice/favored-terrain, unique]
  - id: ranger-favored-terrain-urban
    name: "Favored Terrain: Urban"
    short-name: "Urban"
    tags: [ranger-choice/favored-terrain, unique]
  - id: ranger-favored-terrain-water
    name: "Favored Terrain: Water"
    short-name: "Water"
    tags: [ranger-choice/favored-terrain, unique]
  - id: query-favored-terrain # the favored terrains a ranger has chosen
    name: "Favored Terrain"
    tags: [query]
    steps:
      - count-cards-by-tags: ranger-choice/favored-terrain
  - id: query-favored-enemy # the favored enemies a ranger has chosen
    name: "Favored Enemy"
    tags: [query]
    steps:
      - count-cards-by-tags: ranger-choice/favored-enemy
  - id: ranger-favored-enemy-bonus
    name: "Favored Enemy +2"
    pick-tags: ranger-choice/favored-enemy
    tags: [ranger-choice/favored-enemy-bonus]
  - id: ranger-favored-terrain-bonus
    name: "Favored Terrain +2"
    pick-tags: ranger-choice/favored-terrain
    tags: [ranger-choice/favored-terrain-bonus]
  - id: ranger-spells-1
    name: "Ranger Spells (1st)"
    tags: [action]
    decks:
      - id: ranger-prepared-1
        name: "Prepared (1st)"
        capacity:
          - tag: spell-level/ranger-1
            value: query-spells-per-day
            query-params:
              class: spellcasting/ranger
              ability-for: spellcasting-ability-for/ranger
              spells-per-day: Ranger Spells per Day (1st)
              highest-spell-level: Ranger Highest Spell Level
              spell-level: 1
    do:
      - id: cast
        cast: ranger-prepared-1
        spell-levels:
          - level: 1
            tag: spell-level/ranger-1
        caster-level: query-ranger-caster-level
        query-params:
          class: spellcasting/ranger
          ability-for: spellcasting-ability-for/ranger
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
  - id: ranger-spells-2
    name: "Ranger Spells (2nd)"
    tags: [action]
    decks:
      - id: ranger-prepared-2
        name: "Prepared (2nd)"
        capacity:
          - tag: [spell-level/ranger-1, spell-level/ranger-2]
            value: query-spells-per-day
            query-params:
              class: spellcasting/ranger
              ability-for: spellcasting-ability-for/ranger
              spells-per-day: Ranger Spells per Day (2nd)
              highest-spell-level: Ranger Highest Spell Level
              spell-level: 2
    do:
      - id: cast
        cast: ranger-prepared-2
        spell-levels:
          - level: 1
            tag: spell-level/ranger-1
          - level: 2
            tag: spell-level/ranger-2
        caster-level: query-ranger-caster-level
        query-params:
          class: spellcasting/ranger
          ability-for: spellcasting-ability-for/ranger
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
  - id: ranger-spells-3
    name: "Ranger Spells (3rd)"
    tags: [action]
    decks:
      - id: ranger-prepared-3
        name: "Prepared (3rd)"
        capacity:
          - tag: [spell-level/ranger-1, spell-level/ranger-2, spell-level/ranger-3]
            value: query-spells-per-day
            query-params:
              class: spellcasting/ranger
              ability-for: spellcasting-ability-for/ranger
              spells-per-day: Ranger Spells per Day (3rd)
              highest-spell-level: Ranger Highest Spell Level
              spell-level: 3
    do:
      - id: cast
        cast: ranger-prepared-3
        spell-levels:
          - level: 1
            tag: spell-level/ranger-1
          - level: 2
            tag: spell-level/ranger-2
          - level: 3
            tag: spell-level/ranger-3
        caster-level: query-ranger-caster-level
        query-params:
          class: spellcasting/ranger
          ability-for: spellcasting-ability-for/ranger
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
  - id: ranger-spells-4
    name: "Ranger Spells (4th)"
    tags: [action]
    decks:
      - id: ranger-prepared-4
        name: "Prepared (4th)"
        capacity:
          - tag: [spell-level/ranger-1, spell-level/ranger-2, spell-level/ranger-3, spell-level/ranger-4]
            value: query-spells-per-day
            query-params:
              class: spellcasting/ranger
              ability-for: spellcasting-ability-for/ranger
              spells-per-day: Ranger Spells per Day (4th)
              highest-spell-level: Ranger Highest Spell Level
              spell-level: 4
    do:
      - id: cast
        cast: ranger-prepared-4
        spell-levels:
          - level: 1
            tag: spell-level/ranger-1
          - level: 2
            tag: spell-level/ranger-2
          - level: 3
            tag: spell-level/ranger-3
          - level: 4
            tag: spell-level/ranger-4
        caster-level: query-ranger-caster-level
        query-params:
          class: spellcasting/ranger
          ability-for: spellcasting-ability-for/ranger
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: prepared
        of-cast: cast
---

# Ranger

_Class_

![[rangoric-art/pictures/class-default.png|300]]

- **Hit Die** d10
- **[[rangoric-srd/rules/Base Attack Bonus|Attack Bonus]]** Full
- **[[rangoric-srd/rules/Saving Throws|Good Saves]]** Fortitude, Reflex
- **Skill Points** 6 + Int
- **Alignment** Any

## Class Skills

The ranger’s class skills (and the key ability for each skill) are [[rangoric-srd/skills/Arcana|Arcana]] (Int), [[rangoric-srd/skills/Athletics|Athletics]] (Str), [[rangoric-srd/skills/Dungeoneering|Dungeoneering]] (Int), [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] (Wis), [[rangoric-srd/skills/Intimidation|Intimidation]] (Cha), [[rangoric-srd/skills/Investigation|Investigation]] (Int), [[rangoric-srd/skills/Medicine|Medicine]] (Int), [[rangoric-srd/skills/Mysticism|Mysticism]] (Int), [[rangoric-srd/skills/Nature|Nature]] (Int), [[rangoric-srd/skills/Perception|Perception]] (Wis), [[rangoric-srd/skills/Society|Society]] (Int), [[rangoric-srd/skills/Stealth|Stealth]] (Dex), and [[rangoric-srd/skills/Tactics|Tactics]] (Int).

**Table: The Ranger** ^table-the-ranger

| Level | Special                                | Spells per Day: 1st | Spells per Day: 2nd | Spells per Day: 3rd | Spells per Day: 4th |
| ----- | -------------------------------------- | ------------------- | ------------------- | ------------------- | ------------------- |
| 1st   | 1st favored enemy, Track, wild empathy | —                   | —                   | —                   | —                   |
| 2nd   | Combat style feat                      | —                   | —                   | —                   | —                   |
| 3rd   | Endurance, 1st favored terrain         | —                   | —                   | —                   | —                   |
| 4th   | Hunter's bond                          | 0                   | —                   | —                   | —                   |
| 5th   | 2nd favored enemy                      | 1                   | —                   | —                   | —                   |
| 6th   | Combat style feat                      | 1                   | —                   | —                   | —                   |
| 7th   | Woodland stride                        | 1                   | 0                   | —                   | —                   |
| 8th   | Swift tracker, 2nd favored terrain     | 1                   | 1                   | —                   | —                   |
| 9th   | Evasion                                | 2                   | 1                   | —                   | —                   |
| 10th  | 3rd favored enemy, combat style feat   | 2                   | 1                   | 0                   | —                   |
| 11th  | Quarry                                 | 2                   | 1                   | 1                   | —                   |
| 12th  | Camouflage                             | 2                   | 2                   | 1                   | —                   |
| 13th  | 3rd favored terrain                    | 3                   | 2                   | 1                   | 0                   |
| 14th  | Combat style feat                      | 3                   | 2                   | 1                   | 1                   |
| 15th  | 4th favored enemy                      | 3                   | 2                   | 2                   | 1                   |
| 16th  | Improved evasion                       | 3                   | 3                   | 2                   | 1                   |
| 17th  | Hide in plain sight                    | 4                   | 3                   | 2                   | 1                   |
| 18th  | 4th favored terrain, combat style feat | 4                   | 3                   | 2                   | 2                   |
| 19th  | Improved quarry                        | 4                   | 3                   | 3                   | 2                   |
| 20th  | 5th favored enemy, master hunter       | 4                   | 4                   | 3                   | 3                   |

## Class Features

All of the following are class features of the ranger.

**Weapon and Armor Proficiency**: A ranger is proficient with all simple and martial weapons, and with light armor, medium armor, and shields (except tower shields).

**Favored Enemy (Ex)**: At 1st level, a ranger may select a type of creature from among those given on Table: Ranger Favored Enemies. The ranger gains a +2 bonus on [[rangoric-srd/skills/Deception|Deception]], [[rangoric-srd/skills/Perception|Perception]], [[rangoric-srd/skills/Sense Motive|Sense Motive]], and [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] checks when using these skills against creatures of this type. Likewise, he gets a +2 bonus on weapon attack and damage rolls against such creatures. He also gains the bonus on [[rangoric-srd/skills/Knowledge|Knowledge skill]] checks against creatures of this type, and can make Knowledge checks untrained when attempting to identify them. ^ranger-favored-enemy

At 5th level and every five levels thereafter (10th, 15th, and 20th level), the ranger may select an additional favored enemy from those given on the table. In addition, at each such interval, the bonus against any one favored enemy (including the one just selected, if so desired) increases by 2.

If the ranger chooses humanoids or outsiders as a favored enemy, he must also choose an associated subtype, as indicated on the table. (There are other subtypes of humanoid to choose from; those on the table are merely the most common.) If a specific creature falls into more than one category of favored enemy, the ranger’s bonuses do not stack; he simply uses whichever bonus is higher.

**Table: Ranger Favored Enemies** ^table-ranger-favored-enemies

| Type (Subtype)     | Type (Subtype)       | Type (Subtype)       | Type (Subtype)    |
| ------------------ | -------------------- | -------------------- | ----------------- |
| Aberration         | Humanoid (dwarf)     | Humanoid (reptilian) | Outsider (fire)   |
| Animal             | Humanoid (elf)       | Magical beast        | Outsider (good)   |
| Construct          | Humanoid (goblinoid) | Monstrous humanoid   | Outsider (lawful) |
| Dragon             | Humanoid (gnoll)     | Ooze                 | Outsider (native) |
| Elemental          | Humanoid (gnome)     | Outsider (air)       | Outsider (water)  |
| Fey                | Humanoid (halfling)  | Outsider (chaotic)   | Plant             |
| Giant              | Humanoid (human)     | Outsider (earth)     | Undead            |
| Humanoid (aquatic) | Humanoid (orc)       | Outsider (evil)      | Vermin            |

**Track**: A ranger gains [[rangoric-srd/feats/Track|Track]] as a bonus feat. He also adds half his ranger level (minimum 1) to [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] checks made to follow tracks. ^ranger-track

**Wild Empathy (Ex)**: A ranger can improve the attitude of an animal, as the druid’s [[rangoric-srd/classes/Druid#^druid-wild-empathy|wild empathy]] ability, adding his ranger level and his Charisma modifier to the check. ^ranger-wild-empathy

**Combat Style Feat (Ex)**: At 2nd level, a ranger must select a combat style to pursue: [[rangoric-srd/class-options/combat-styles/Archery Combat Style|archery]], [[rangoric-srd/class-options/combat-styles/Two-Weapon Combat Style|two-weapon]], [[rangoric-srd/class-options/combat-styles/Crossbow Combat Style|crossbow]], [[rangoric-srd/class-options/combat-styles/Mounted Combat Style|mounted combat]], [[rangoric-srd/class-options/combat-styles/Natural Weapon Combat Style|natural weapon]], [[rangoric-srd/class-options/combat-styles/Two-Handed Weapon Combat Style|two-handed weapon]], [[rangoric-srd/class-options/combat-styles/Weapon and Shield Combat Style|weapon and shield]], [[rangoric-srd/class-options/combat-styles/Thrown Weapon Combat Style|thrown weapon]], [[rangoric-srd/class-options/combat-styles/Deceptive Combat Style|deceptive]], [[rangoric-srd/class-options/combat-styles/Menacing Combat Style|menacing]], or [[rangoric-srd/class-options/combat-styles/Underhanded Combat Style|underhanded]] (see [[rangoric-srd/class-options/combat-styles/Combat Styles|Combat Styles]]). The ranger’s expertise manifests in the form of bonus feats at 2nd, 6th, 10th, 14th, and 18th level. He can choose feats from his selected combat style, even if he does not have the normal prerequisites. Each style adds more feats to its list at 6th and 10th level. ^ranger-combat-style

The benefits of the ranger’s chosen style feats apply only when he wears light, medium, or no armor. He loses all benefits of his combat style feats when wearing heavy armor. Once a ranger selects a combat style, it cannot be changed.

**Endurance**: A ranger gains [[rangoric-srd/feats/Endurance|Endurance]] as a bonus feat at 3rd level. ^ranger-endurance

**Favored Terrain (Ex)**: At 3rd level, a ranger may select a type of terrain from Table: Ranger Favored Terrains. The ranger gains a +2 bonus on initiative checks and [[rangoric-srd/skills/Society|Society]] (geography), [[rangoric-srd/skills/Perception|Perception]], [[rangoric-srd/skills/Stealth|Stealth]], and [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] checks when he is in this terrain. A ranger traveling through his favored terrain normally leaves no trail and cannot be tracked (though he may leave a trail if he so chooses). ^ranger-favored-terrain

At 8th level and every five levels thereafter, the ranger may select an additional favored terrain. In addition, at each such interval, the skill bonus and initiative bonus in any one favored terrain (including the one just selected, if so desired), increases by +2.

If a specific terrain falls into more than one category of favored terrain, the ranger’s bonuses do not stack; he simply uses whichever bonus is higher.

**Table: Ranger Favored Terrains** ^table-ranger-favored-terrains

| Favored Terrain                              |
| -------------------------------------------- |
| Cold (ice, glaciers, snow, and tundra)       |
| Desert (sand and wastelands)                 |
| Forest (coniferous and deciduous)            |
| Jungle                                       |
| Mountain (including hills)                   |
| Plains                                       |
| Planes (pick one, other than Material Plane) |
| Swamp                                        |
| Underground (caves and dungeons)             |
| Urban (buildings, streets, and sewers)       |
| Water (above and below the surface)          |

**Hunter’s Bond (Ex)**: At 4th level, a ranger forms a bond with his hunting companions. This bond can take one of two forms. Once the form is chosen, it cannot be changed. The first is a bond to his companions. This bond allows him to spend a move action to grant half his favored enemy bonus against a single target of the appropriate type to all allies within 30 feet who can see or hear him. This bonus lasts for a number of rounds equal to the ranger’s Wisdom modifier (minimum 1). This bonus does not stack with any favored enemy bonuses possessed by his allies; they use whichever bonus is higher. ^ranger-hunters-bond

The second option is to form a close bond with an animal companion, selected from the following list: badger, camel, dire rat, dog, riding dog, eagle, hawk, horse (light or heavy), owl, pony, snake (Small or Medium viper), or wolf. If the campaign takes place wholly or partly in an aquatic environment, the following creatures may be added to the ranger’s list of options: crocodile, porpoise, Medium shark, and squid. This animal is a loyal companion that accompanies the ranger on his adventures as appropriate for its kind. A ranger’s animal companion shares his favored enemy and favored terrain bonuses. ^ranger-animal-companion

This ability functions like the [[rangoric-srd/classes/Druid|druid]] ability of the same name, except that the ranger’s effective druid level is equal to his ranger level – 3. A ranger may select from the [[rangoric-srd/class-options/animal-companions/Animal Companions#Alternative Animal Companions|alternative lists of animal companions]] just as a druid can, though again his effective druid level is his ranger level – 3. Like a druid, a ranger cannot select an alternative animal if the choice would reduce his effective druid level below 1st.

**Spells**: Beginning at 4th level, a ranger gains the ability to cast a small number of divine spells, which are drawn from the [[rangoric-srd/spells/Ranger Spell List|ranger spell list]]. A ranger must choose and prepare his spells in advance (see below).

To prepare or cast a spell, a ranger must have a Wisdom score equal to at least 10 + the spell level. The attack bonus of a ranger’s spell is the spell level + the ranger’s Wisdom modifier.

Like other spellcasters, a ranger can cast only a certain number of spells of each spell level per day. His base daily spell allotment is given on Table: The Ranger. In addition, he receives bonus spells per day if he has a high Wisdom score. When Table: The Ranger indicates that the ranger gets 0 spells per day of a given spell level, he gains only the bonus spells he would be entitled to based on his Wisdom score for that spell level. The ranger does not have access to any domain spells or granted powers, as a cleric does.

A ranger prepares and casts spells the way a cleric does, though he cannot lose a prepared spell to cast a cure spell in its place. A ranger may prepare and cast any spell on the ranger spell list, provided that he can cast spells of that level, but he must choose which spells to prepare during his daily meditation.

While his ranger [[rangoric-srd/spells/Magic Overview#^spellcasting-level|spellcasting level]] is 3 or lower, a ranger has no caster level. At 4 or higher, his caster level is equal to his ranger spellcasting level – 3.

**Woodland Stride (Ex)**: Starting at 7th level, a ranger may move through any sort of undergrowth (such as natural thorns, briars, overgrown areas, and similar terrain) at his normal speed and without taking damage or suffering any other impairment. However, thorns, briars, and overgrown areas that are enchanted or magically manipulated to impede motion still affect him. ^ranger-woodland-stride

**Swift Tracker (Ex)**: Beginning at 8th level, a ranger can move at his normal speed while following tracks without taking the normal –5 penalty. He takes only a –10 penalty (instead of the normal –20) when moving at up to twice normal speed while tracking. ^ranger-swift-tracker

**Evasion (Ex)**: At 9th level, a ranger can avoid even magical and unusual attacks with great agility. If an attack against his Reflex Defense that normally deals half damage on a miss misses him, he instead takes no damage. Evasion can be used only if the ranger is wearing light armor, medium armor, or no armor. A [[rangoric-srd/rules/conditions/Helpless (Condition)|helpless]] ranger does not gain the benefit of evasion. ^ranger-evasion

**Quarry (Ex)**: At 11th level, a ranger can, as a standard action, denote one target within his line of sight as his quarry. Whenever he is following the tracks of his quarry, a ranger can take 10 on his Fieldcraft checks while moving at normal speed, without penalty. In addition, he receives a +2 insight bonus on attack rolls made against his quarry, and all critical threats are automatically confirmed. A ranger can have no more than one quarry at a time and the creature’s type must correspond to one of his favored enemy types. He can dismiss this effect at any time as a free action, but he cannot select a new quarry for 24 hours. If the ranger sees proof that his quarry is dead, he can select a new quarry after waiting 1 hour. ^ranger-quarry

**Camouflage (Ex)**: A ranger of 12th level or higher can use the Stealth skill in any sort of natural terrain, and in any of his favored terrains, even if the terrain doesn’t grant cover or concealment. ^ranger-camouflage

**Improved Evasion (Ex)**: At 16th level, a ranger’s evasion improves. This ability works like evasion, except that while the ranger still takes no damage when an attack misses his Reflex Defense, he henceforth takes only half damage when it hits. A helpless ranger does not gain the benefit of improved evasion. ^ranger-improved-evasion

**Hide in Plain Sight (Ex)**: While in any sort of natural terrain, or in any of his favored terrains, a ranger of 17th level or higher can use the Stealth skill even while being observed. ^ranger-hide-in-plain-sight

**Improved Quarry (Ex)**: At 19th level, the ranger’s ability to hunt his quarry improves. He can now select a quarry as a free action, and can now take 20 while using Fieldcraft to track his quarry, while moving at normal speed without penalty. His insight bonus to attack his quarry increases to +4. If his quarry is killed or dismissed, he can select a new one after 10 minutes have passed. ^ranger-improved-quarry

**Master Hunter (Ex)**: A ranger of 20th level becomes a master hunter. He can always move at full speed while using Fieldcraft to follow tracks without penalty. He can, as a standard action, make a single attack against a favored enemy at his full attack bonus. If the attack hits, the target takes damage normally, and the ranger then attacks its Fortitude, his attack bonus 1/2 the ranger’s level + the ranger’s Wisdom modifier; on a hit it dies. A ranger can choose instead to deal an amount of nonlethal damage equal to the creature’s current hit points. A miss against its Fortitude negates this damage. A ranger can use this ability once per day against each favored enemy type he possesses, but not against the same creature more than once in a 24-hour period. ^ranger-master-hunter

**Archetypes**: A ranger can take one or more [[rangoric-srd/class-options/archetypes/Archetypes|archetypes]], which replace some of the class features above with others. The ranger’s archetypes, with what each replaces: ^ranger-archetypes

![[rangoric-srd/class-options/archetypes/Archetypes Index.base#Ranger]]

**Class Bonuses**: Members of some ancestries gain a [[rangoric-srd/ancestries/PC Ancestries#^class-bonuses|class bonus]] for each level they have in this class. The ranger’s class bonuses, by ancestry: ^ranger-class-bonuses

![[rangoric-srd/ancestries/class-bonuses/Class Bonuses.base#Ranger]]

**Ranger Traps**: Some rangers set improvised traps, learned with the [[rangoric-srd/class-options/archetypes/ranger/Trapper (Archetype)|trapper]] archetype or a [[rangoric-srd/feats/Learn Ranger Trap|feat]]; the traps and how they’re set are in [[rangoric-srd/class-options/ranger-traps/Ranger Traps|Ranger Traps]]. ^ranger-traps
