---
srd-type: "class"
section: "Classes"
alignment: "Any"
hit-die: "d10"
bab: full
fort: good
ref: poor
will: poor
skill-points: "4 + Int modifier"
status: draft
pi-review: 2026-11-09
kind: "Class"
image: "[[rangoric-art/pictures/class-bloodrager.png]]"
cssclasses: [srd-card, srd-class]
decks:
  - id: bloodrager-spellcasting-level
    name: "Spellcasting"
    capacity:
      - tag: spellcasting/bloodrager
        value: 1
  - id: bloodrager-features
    name: "Class Features"
    cards: [hit-die-d10, bab-full, fortitude-good, reflex-poor, will-poor, skill-points-4, bloodrager-level-point]
  - id: bloodrager-bloodline
    name: "Bloodline"
    capacity:
      - tag: bloodrager-choice/bloodline
        value: 1
  - id: bloodrager-bloodline-power-4
    name: "Bloodline Power"
    capacity:
      - tag: bloodrager-bloodline-power/4
        value: 1
  - id: bloodrager-bloodline-power-8
    name: "Bloodline Power"
    capacity:
      - tag: bloodrager-bloodline-power/8
        value: 1
  - id: bloodrager-bloodline-power-12
    name: "Bloodline Power"
    capacity:
      - tag: bloodrager-bloodline-power/12
        value: 1
  - id: bloodrager-bloodline-power-16
    name: "Bloodline Power"
    capacity:
      - tag: bloodrager-bloodline-power/16
        value: 1
  - id: bloodrager-bloodline-power-20
    name: "Bloodline Power"
    capacity:
      - tag: bloodrager-bloodline-power/20
        value: 1
  - id: bloodrager-spell-levels
    name: "Spell Levels"
    cards: [bloodrager-spells-1, bloodrager-spells-2, bloodrager-spells-3, bloodrager-spells-4]
cards:
  - id: bloodrager-spellcasting
    name: "Bloodrager Spellcasting"
    tags: [spellcasting, spellcasting/bloodrager, spellcasting-ability/charisma, spell-type/arcane, unique, abstract]
    effects:
      - on: Bloodrager Caster Level
        type: levels
        magnitude: 1
      - override: query-bloodrager-caster-level
      - override: query-bloodrager-caster-level-for
      - override: query-bloodrager-casts-spell-level
      - override: query-bloodrager-on-spell-list
  - id: query-bloodrager-caster-level
    name: "Bloodrager Caster Level"
    tags: [query]
    overrides: query-caster-level
    steps:
      - add-value: [Bloodrager Caster Level, Caster Level]
        best-of: [alchemical, competence, enhancement, inherent, insight, luck, morale, profane, sacred, trait]
        sum-of: [levels, ancestry, circumstance, untyped, penalty]
      - add-query: query-negative-level-penalty
      - at-least: 0
  - id: query-bloodrager-caster-level-for
    name: "Bloodrager Caster Level For"
    tags: [query]
    overrides: query-caster-level-for
    params: [casting]
    steps:
      - count-cards-by-tags: [spellcasting/bloodrager, $casting]
      - at-most: 1
      - multiply-query: query-bloodrager-caster-level
  - id: query-bloodrager-casts-spell-level
    name: "Bloodrager Casts Spell Level"
    tags: [query]
    overrides: query-casts-spell-level
    params: [casting, spell-level]
    steps:
      - count-cards-by-tags: [spellcasting/bloodrager, $casting]
      - at-most: 1
      - multiply-query: query-spell-level-reached
        query-params:
          highest-spell-level: Bloodrager Highest Spell Level
          lowest-spell-level: 1
          spell-level: $spell-level
      - multiply-query: query-spell-level-score-met
        query-params:
          class: spellcasting/bloodrager
          ability-for: spellcasting-ability-for/bloodrager
          spell-level: $spell-level
  - id: query-bloodrager-on-spell-list
    name: "Bloodrager On Spell List"
    tags: [query]
    overrides: query-on-spell-list
    params: [casting]
    steps:
      - count-subject-tags: spell-level/bloodrager-1
      - count-subject-tags: spell-level/bloodrager-2
      - count-subject-tags: spell-level/bloodrager-3
      - count-subject-tags: spell-level/bloodrager-4
      - at-most: 1
      - multiply-query: query-casts-as
        query-params:
          class: spellcasting/bloodrager
          casting: $casting
  - id: bloodrager-spellcasting-1 # rows 1 to 3 give no spells and no caster level, so they aren't built on the Spellcasting card
    name: "Bloodrager Spellcasting 1"
    tags: [spellcasting, spellcasting/bloodrager, unique]
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/bloodrager
        minimum: 1
  - id: bloodrager-spellcasting-2
    name: "Bloodrager Spellcasting 2"
    tags: [spellcasting, spellcasting/bloodrager, unique]
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/bloodrager
        minimum: 1
  - id: bloodrager-spellcasting-3
    name: "Bloodrager Spellcasting 3"
    tags: [spellcasting, spellcasting/bloodrager, unique]
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/bloodrager
        minimum: 2
  - id: bloodrager-spellcasting-4
    base: bloodrager-spellcasting
    name: "Bloodrager Spellcasting 4"
    decks: [bloodrager-spell-levels]
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/bloodrager
        minimum: 3
    effects:
      - on: Bloodrager Highest Spell Level
        type: base
        magnitude: 1
      - on: Bloodrager Spells per Day (1st)
        type: base
        magnitude: 1
      - on: Bloodrager Spells Known (1st)
        type: base
        magnitude: 2
  - id: bloodrager-spellcasting-5
    base: bloodrager-spellcasting
    name: "Bloodrager Spellcasting 5"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/bloodrager
        minimum: 4
    effects:
      - on: Bloodrager Spells Known (1st)
        type: base
        magnitude: 3
  - id: bloodrager-spellcasting-6
    base: bloodrager-spellcasting
    name: "Bloodrager Spellcasting 6"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/bloodrager
        minimum: 5
    effects:
      - on: Bloodrager Spells Known (1st)
        type: base
        magnitude: 4
  - id: bloodrager-spellcasting-7
    base: bloodrager-spellcasting
    name: "Bloodrager Spellcasting 7"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/bloodrager
        minimum: 6
    effects:
      - on: Bloodrager Highest Spell Level
        type: base
        magnitude: 2
      - on: Bloodrager Spells per Day (2nd)
        type: base
        magnitude: 1
      - on: Bloodrager Spells Known (2nd)
        type: base
        magnitude: 2
  - id: bloodrager-spellcasting-8
    base: bloodrager-spellcasting
    name: "Bloodrager Spellcasting 8"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/bloodrager
        minimum: 7
    effects:
      - on: Bloodrager Spells Known (2nd)
        type: base
        magnitude: 3
  - id: bloodrager-spellcasting-9
    base: bloodrager-spellcasting
    name: "Bloodrager Spellcasting 9"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/bloodrager
        minimum: 8
    effects:
      - on: Bloodrager Spells per Day (1st)
        type: base
        magnitude: 2
      - on: Bloodrager Spells Known (1st)
        type: base
        magnitude: 5
      - on: Bloodrager Spells Known (2nd)
        type: base
        magnitude: 4
  - id: bloodrager-spellcasting-10
    base: bloodrager-spellcasting
    name: "Bloodrager Spellcasting 10"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/bloodrager
        minimum: 9
    effects:
      - on: Bloodrager Highest Spell Level
        type: base
        magnitude: 3
      - on: Bloodrager Spells per Day (3rd)
        type: base
        magnitude: 1
      - on: Bloodrager Spells Known (3rd)
        type: base
        magnitude: 2
  - id: bloodrager-spellcasting-11
    base: bloodrager-spellcasting
    name: "Bloodrager Spellcasting 11"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/bloodrager
        minimum: 10
    effects:
      - on: Bloodrager Spells Known (3rd)
        type: base
        magnitude: 3
  - id: bloodrager-spellcasting-12
    base: bloodrager-spellcasting
    name: "Bloodrager Spellcasting 12"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/bloodrager
        minimum: 11
    effects:
      - on: Bloodrager Spells per Day (2nd)
        type: base
        magnitude: 2
      - on: Bloodrager Spells Known (1st)
        type: base
        magnitude: 6
      - on: Bloodrager Spells Known (2nd)
        type: base
        magnitude: 5
      - on: Bloodrager Spells Known (3rd)
        type: base
        magnitude: 4
  - id: bloodrager-spellcasting-13
    base: bloodrager-spellcasting
    name: "Bloodrager Spellcasting 13"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/bloodrager
        minimum: 12
    effects:
      - on: Bloodrager Highest Spell Level
        type: base
        magnitude: 4
      - on: Bloodrager Spells per Day (1st)
        type: base
        magnitude: 3
      - on: Bloodrager Spells per Day (4th)
        type: base
        magnitude: 1
      - on: Bloodrager Spells Known (4th)
        type: base
        magnitude: 2
  - id: bloodrager-spellcasting-14
    base: bloodrager-spellcasting
    name: "Bloodrager Spellcasting 14"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/bloodrager
        minimum: 13
    effects:
      - on: Bloodrager Spells Known (4th)
        type: base
        magnitude: 3
  - id: bloodrager-spellcasting-15
    base: bloodrager-spellcasting
    name: "Bloodrager Spellcasting 15"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/bloodrager
        minimum: 14
    effects:
      - on: Bloodrager Spells per Day (3rd)
        type: base
        magnitude: 2
      - on: Bloodrager Spells Known (2nd)
        type: base
        magnitude: 6
      - on: Bloodrager Spells Known (3rd)
        type: base
        magnitude: 5
      - on: Bloodrager Spells Known (4th)
        type: base
        magnitude: 4
  - id: bloodrager-spellcasting-16
    base: bloodrager-spellcasting
    name: "Bloodrager Spellcasting 16"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/bloodrager
        minimum: 15
    effects:
      - on: Bloodrager Spells per Day (2nd)
        type: base
        magnitude: 3
  - id: bloodrager-spellcasting-17
    base: bloodrager-spellcasting
    name: "Bloodrager Spellcasting 17"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/bloodrager
        minimum: 16
    effects:
      - on: Bloodrager Spells per Day (1st)
        type: base
        magnitude: 4
  - id: bloodrager-spellcasting-18
    base: bloodrager-spellcasting
    name: "Bloodrager Spellcasting 18"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/bloodrager
        minimum: 17
    effects:
      - on: Bloodrager Spells per Day (4th)
        type: base
        magnitude: 2
      - on: Bloodrager Spells Known (3rd)
        type: base
        magnitude: 6
      - on: Bloodrager Spells Known (4th)
        type: base
        magnitude: 5
  - id: bloodrager-spellcasting-19
    base: bloodrager-spellcasting
    name: "Bloodrager Spellcasting 19"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/bloodrager
        minimum: 18
    effects:
      - on: Bloodrager Spells per Day (3rd)
        type: base
        magnitude: 3
  - id: bloodrager-spellcasting-20
    base: bloodrager-spellcasting
    name: "Bloodrager Spellcasting 20"
    prerequisites:
      - query: query-spellcasting-level
        query-params:
          class: spellcasting/bloodrager
        minimum: 19
    effects:
      - on: Bloodrager Spells per Day (2nd)
        type: base
        magnitude: 4
  - id: bloodrager-level-0
    name: "Bloodrager"
    tags: [class-level, class-level/bloodrager, level-slot, abstract, unique]
    decks: [bloodrager-features, bloodrager-spellcasting-level]
  - id: bloodrager-level-1
    base: bloodrager-level-0
    name: "Bloodrager 1"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/bloodrager
        maximum: 0
        as-of: levels
    decks:
      - id: bloodrager-features
        cards: [fortitude-good-bonus, bloodrager-bloodrage, bloodrager-fast-movement]
      - id: bloodrager-class-skills
        name: "Class Skills"
        cards: [class-skill-acrobatics, class-skill-arcana, class-skill-athletics, class-skill-fieldcraft, class-skill-intimidation, class-skill-investigation, class-skill-mysticism, class-skill-perception]
      - id: proficiencies
        name: "Proficiencies"
        cards: [simple-weapon-proficiency, martial-weapon-proficiency, armor-proficiency-light, armor-proficiency-medium, shield-proficiency]
      - bloodrager-bloodline
  - id: bloodrager-level-2
    base: bloodrager-level-0
    name: "Bloodrager 2"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/bloodrager
        minimum: 1
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/bloodrager
        maximum: 1
        as-of: levels
    decks:
      - id: bloodrager-features
        cards: [bloodrager-uncanny-dodge]
  - id: bloodrager-level-3
    base: bloodrager-level-0
    name: "Bloodrager 3"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/bloodrager
        minimum: 2
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/bloodrager
        maximum: 2
        as-of: levels
    decks:
      - id: bloodrager-features
        cards: [bloodrager-blood-sanctuary]
  - id: bloodrager-level-4
    base: bloodrager-level-0
    name: "Bloodrager 4"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/bloodrager
        minimum: 3
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/bloodrager
        maximum: 3
        as-of: levels
    decks:
      - bloodrager-bloodline-power-4
      - id: bloodrager-features
        cards: [bloodrager-blood-casting]
      - id: bloodrager-eschew-materials-feat
        name: "Eschew Materials"
        granted: true
        cards: [eschew-materials]
  - id: bloodrager-level-5
    base: bloodrager-level-0
    name: "Bloodrager 5"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/bloodrager
        minimum: 4
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/bloodrager
        maximum: 4
        as-of: levels
    decks:
      - id: bloodrager-features
        cards: [bloodrager-improved-uncanny-dodge]
  - id: bloodrager-level-6
    base: bloodrager-level-0
    name: "Bloodrager 6"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/bloodrager
        minimum: 5
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/bloodrager
        maximum: 5
        as-of: levels
  - id: bloodrager-level-7
    base: bloodrager-level-0
    name: "Bloodrager 7"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/bloodrager
        minimum: 6
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/bloodrager
        maximum: 6
        as-of: levels
    decks:
      - id: bloodrager-features
        cards: [bloodrager-damage-reduction-1]
  - id: bloodrager-level-8
    base: bloodrager-level-0
    name: "Bloodrager 8"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/bloodrager
        minimum: 7
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/bloodrager
        maximum: 7
        as-of: levels
    decks:
      - bloodrager-bloodline-power-8
  - id: bloodrager-level-9
    base: bloodrager-level-0
    name: "Bloodrager 9"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/bloodrager
        minimum: 8
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/bloodrager
        maximum: 8
        as-of: levels
  - id: bloodrager-level-10
    base: bloodrager-level-0
    name: "Bloodrager 10"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/bloodrager
        minimum: 9
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/bloodrager
        maximum: 9
        as-of: levels
    decks:
      - id: bloodrager-features
        cards: [bloodrager-damage-reduction-2]
  - id: bloodrager-level-11
    base: bloodrager-level-0
    name: "Bloodrager 11"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/bloodrager
        minimum: 10
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/bloodrager
        maximum: 10
        as-of: levels
    decks:
      - id: bloodrager-features
        cards: [bloodrager-greater-bloodrage]
  - id: bloodrager-level-12
    base: bloodrager-level-0
    name: "Bloodrager 12"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/bloodrager
        minimum: 11
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/bloodrager
        maximum: 11
        as-of: levels
    decks:
      - bloodrager-bloodline-power-12
  - id: bloodrager-level-13
    base: bloodrager-level-0
    name: "Bloodrager 13"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/bloodrager
        minimum: 12
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/bloodrager
        maximum: 12
        as-of: levels
    decks:
      - id: bloodrager-features
        cards: [bloodrager-damage-reduction-3]
  - id: bloodrager-level-14
    base: bloodrager-level-0
    name: "Bloodrager 14"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/bloodrager
        minimum: 13
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/bloodrager
        maximum: 13
        as-of: levels
    decks:
      - id: bloodrager-features
        cards: [bloodrager-indomitable-will]
  - id: bloodrager-level-15
    base: bloodrager-level-0
    name: "Bloodrager 15"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/bloodrager
        minimum: 14
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/bloodrager
        maximum: 14
        as-of: levels
  - id: bloodrager-level-16
    base: bloodrager-level-0
    name: "Bloodrager 16"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/bloodrager
        minimum: 15
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/bloodrager
        maximum: 15
        as-of: levels
    decks:
      - bloodrager-bloodline-power-16
      - id: bloodrager-features
        cards: [bloodrager-damage-reduction-4]
  - id: bloodrager-level-17
    base: bloodrager-level-0
    name: "Bloodrager 17"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/bloodrager
        minimum: 16
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/bloodrager
        maximum: 16
        as-of: levels
    decks:
      - id: bloodrager-features
        cards: [bloodrager-tireless-bloodrage]
  - id: bloodrager-level-18
    base: bloodrager-level-0
    name: "Bloodrager 18"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/bloodrager
        minimum: 17
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/bloodrager
        maximum: 17
        as-of: levels
  - id: bloodrager-level-19
    base: bloodrager-level-0
    name: "Bloodrager 19"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/bloodrager
        minimum: 18
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/bloodrager
        maximum: 18
        as-of: levels
    decks:
      - id: bloodrager-features
        cards: [bloodrager-damage-reduction-5]
  - id: bloodrager-level-20
    base: bloodrager-level-0
    name: "Bloodrager 20"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/bloodrager
        minimum: 19
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/bloodrager
        maximum: 19
        as-of: levels
    decks:
      - bloodrager-bloodline-power-20
      - id: bloodrager-features
        cards: [bloodrager-mighty-bloodrage]
  - id: bloodrager-level-point
    name: "Bloodrager Level +1"
    on: Bloodrager Level
    type: levels
    magnitude: 1
  - id: query-bloodrager-level
    name: "Bloodrager Level"
    tags: [query]
    steps:
      - add-value: Bloodrager Level
        sum-of: [levels]
  - id: bloodrager-bloodrage
    name: "Bloodrage"
    tags: [action, rage]
    action-type: free
    scalars:
      - id: rounds-spent
        max: query-bloodrage-rounds
    recoil:
      - add-card: bloodrager-bloodraging
        deck: buffs
      - spend: rounds-spent
  - id: query-bloodrage-rounds
    name: "Bloodrage Rounds per Day"
    tags: [query]
    steps:
      - add-query: query-bloodrager-level
      - multiply: 2
      - add: 2
      - add-query: query-rage-constitution-modifier
      - add-value: Rage Rounds
        sum-of: [untyped]
  - id: bloodrager-bloodraging
    base: rage-state-base
    name: "Bloodraging"
    each-round:
      - spend: rounds-spent
        of: bloodrager-bloodrage
      - count-up: rounds
    ends-with: bloodrager-end-bloodrage
    decks:
      - id: actions
        name: "Actions"
        cards: [bloodrager-end-bloodrage]
  - id: bloodrager-end-bloodrage
    name: "End Bloodrage"
    tags: [action]
    action-type: free
    recoil:
      - add-card: barbarian-rage-fatigue
        deck: penalties
        scalars:
          duration-remaining: query-rage-fatigue-rounds
        prerequisites:
          - query: query-card-by-id
            query-params:
              id: bloodrager-tireless-bloodrage
            maximum: 0
      - remove-card: bloodrager-bloodraging
  - id: bloodrager-fast-movement
    name: "Fast Movement"
    on: Speed Without Heavy Armor
    type: untyped
    magnitude: 10
  - id: bloodrager-uncanny-dodge
    name: "Uncanny Dodge"
    on: Uncanny Dodge
    type: base
    magnitude: 1
  - id: bloodrager-improved-uncanny-dodge
    name: "Improved Uncanny Dodge"
    on: Cannot Be Flanked
    type: base
    magnitude: 1
  - id: bloodrager-blood-sanctuary
    name: "Blood Sanctuary"
  - id: bloodrager-blood-casting
    name: "Blood Casting"
  - id: bloodrager-damage-reduction-1
    name: "Damage Reduction 1/—"
  - id: bloodrager-damage-reduction-2
    name: "Damage Reduction 2/—"
  - id: bloodrager-damage-reduction-3
    name: "Damage Reduction 3/—"
  - id: bloodrager-damage-reduction-4
    name: "Damage Reduction 4/—"
  - id: bloodrager-damage-reduction-5
    name: "Damage Reduction 5/—"
  - id: bloodrager-greater-bloodrage
    name: "Greater Bloodrage"
    effects:
      - on: Strength
        type: morale
        magnitude: 6
        conditional-when-card: bloodrager-bloodraging
      - on: Constitution
        type: morale
        magnitude: 6
        conditional-when-card: bloodrager-bloodraging
      - on: Will
        type: morale
        magnitude: 3
        conditional-when-card: bloodrager-bloodraging
  - id: bloodrager-indomitable-will
    name: "Indomitable Will"
  - id: bloodrager-tireless-bloodrage
    name: "Tireless Bloodrage"
  - id: bloodrager-mighty-bloodrage
    name: "Mighty Bloodrage"
    effects:
      - on: Strength
        type: morale
        magnitude: 8
        conditional-when-card: bloodrager-bloodraging
      - on: Constitution
        type: morale
        magnitude: 8
        conditional-when-card: bloodrager-bloodraging
      - on: Will
        type: morale
        magnitude: 4
        conditional-when-card: bloodrager-bloodraging
  - id: query-bloodrager-bloodline-feats
    name: "Bloodline Feats"
    tags: [query]
    steps:
      - add-query: query-bloodrager-level
      - subtract: 3
      - divide: 3
      - at-least: 0
  - id: query-bloodrager-bloodline-level # the level his bloodline powers read
    name: "Bloodrager Bloodline Level"
    tags: [query]
    steps:
      - add-query: query-bloodrager-level
  - id: query-bloodrager-bloodraging-level # his bloodline level while he bloodrages, else 0
    name: "Bloodline Level while Bloodraging"
    tags: [query]
    steps:
      - count-cards-by-template: bloodrager-bloodraging
      - at-most: 1
      - multiply-query: query-bloodrager-bloodline-level
  - id: query-bloodrager-bloodline-attack # 1/2 bloodrager level + Constitution modifier
    name: "Bloodline Power Attack"
    tags: [query]
    steps:
      - add-query: query-bloodrager-bloodline-level
      - divide: 2
      - add-query: query-constitution-modifier
  - id: bloodrager-claw # the claws of the abyssal and draconic bloodlines, out only while he bloodrages
    base: claw
    name: "Claw"
    tags: [bloodrager-claw, grown-claw-attack]
    counts-as: claw
    die-sides: 6
    applies-when-query: query-bloodrager-claws-out
  - id: bloodrager-claw-second
    base: claw-second
    name: "Claw (second)"
    tags: [bloodrager-claw, grown-claw-attack]
    die-sides: 6
    applies-when-query: query-bloodrager-claws-out
  - id: query-bloodrager-claws-out
    name: "Bloodrager Claws Out"
    tags: [query]
    steps:
      - count-cards-by-template: bloodrager-abyssal-bloodline-claws
      - count-cards-by-template: bloodrager-draconic-bloodline-claws
      - multiply-query: query-bloodrager-bloodraging-level
      - at-most: 1
      - subtract-query: query-claws-chosen
      - at-least: 0
  - id: bloodrager-spells-1
    name: "Bloodrager Spells (1st)"
    tags: [action]
    decks:
      - id: bloodrager-known-1
        name: "Known (1st)"
        capacity:
          - tag: spell-level/bloodrager-1
            value: query-spells-known
            query-params:
              spells-known: Bloodrager Spells Known (1st)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/bloodrager
          ability-for: spellcasting-ability-for/bloodrager
          spells-per-day: Bloodrager Spells per Day (1st)
          highest-spell-level: Bloodrager Highest Spell Level
          spell-level: 1
    do:
      - id: cast
        cast: bloodrager-known-1
        spell-levels:
          - level: 1
            tag: spell-level/bloodrager-1
        caster-level: query-bloodrager-caster-level
        query-params:
          class: spellcasting/bloodrager
          ability-for: spellcasting-ability-for/bloodrager
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: spent
  - id: bloodrager-spells-2
    name: "Bloodrager Spells (2nd)"
    tags: [action]
    decks:
      - id: bloodrager-known-2
        name: "Known (2nd)"
        capacity:
          - tag: spell-level/bloodrager-2
            value: query-spells-known
            query-params:
              spells-known: Bloodrager Spells Known (2nd)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/bloodrager
          ability-for: spellcasting-ability-for/bloodrager
          spells-per-day: Bloodrager Spells per Day (2nd)
          highest-spell-level: Bloodrager Highest Spell Level
          spell-level: 2
    do:
      - id: cast
        cast: [bloodrager-known-1, bloodrager-known-2]
        spell-levels:
          - level: 1
            tag: spell-level/bloodrager-1
          - level: 2
            tag: spell-level/bloodrager-2
        caster-level: query-bloodrager-caster-level
        query-params:
          class: spellcasting/bloodrager
          ability-for: spellcasting-ability-for/bloodrager
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: spent
  - id: bloodrager-spells-3
    name: "Bloodrager Spells (3rd)"
    tags: [action]
    decks:
      - id: bloodrager-known-3
        name: "Known (3rd)"
        capacity:
          - tag: spell-level/bloodrager-3
            value: query-spells-known
            query-params:
              spells-known: Bloodrager Spells Known (3rd)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/bloodrager
          ability-for: spellcasting-ability-for/bloodrager
          spells-per-day: Bloodrager Spells per Day (3rd)
          highest-spell-level: Bloodrager Highest Spell Level
          spell-level: 3
    do:
      - id: cast
        cast: [bloodrager-known-1, bloodrager-known-2, bloodrager-known-3]
        spell-levels:
          - level: 1
            tag: spell-level/bloodrager-1
          - level: 2
            tag: spell-level/bloodrager-2
          - level: 3
            tag: spell-level/bloodrager-3
        caster-level: query-bloodrager-caster-level
        query-params:
          class: spellcasting/bloodrager
          ability-for: spellcasting-ability-for/bloodrager
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: spent
  - id: bloodrager-spells-4
    name: "Bloodrager Spells (4th)"
    tags: [action]
    decks:
      - id: bloodrager-known-4
        name: "Known (4th)"
        capacity:
          - tag: spell-level/bloodrager-4
            value: query-spells-known
            query-params:
              spells-known: Bloodrager Spells Known (4th)
    scalars:
      - id: spent
        max: query-spells-per-day
        query-params:
          class: spellcasting/bloodrager
          ability-for: spellcasting-ability-for/bloodrager
          spells-per-day: Bloodrager Spells per Day (4th)
          highest-spell-level: Bloodrager Highest Spell Level
          spell-level: 4
    do:
      - id: cast
        cast: [bloodrager-known-1, bloodrager-known-2, bloodrager-known-3, bloodrager-known-4]
        spell-levels:
          - level: 1
            tag: spell-level/bloodrager-1
          - level: 2
            tag: spell-level/bloodrager-2
          - level: 3
            tag: spell-level/bloodrager-3
          - level: 4
            tag: spell-level/bloodrager-4
        caster-level: query-bloodrager-caster-level
        query-params:
          class: spellcasting/bloodrager
          ability-for: spellcasting-ability-for/bloodrager
        prerequisites:
          - query: query-spell-level-castable
            minimum: 0
          - query: query-caster-level-to-spare-every-3
            minimum: 0
    recoil:
      - spend: spent
---

# Bloodrager

_Class_

![[rangoric-art/pictures/class-bloodrager.png|300]]

- **Hit Die** d10
- **[[rangoric-srd/rules/Base Attack Bonus|Attack Bonus]]** Full
- **[[rangoric-srd/rules/Saving Throws|Good Saves]]** Fortitude
- **Skill Points** 4 + Int
- **Alignment** Any

While many ferocious combatants can tap into a deep reservoir of buried rage, bloodragers have an intrinsic power that seethes within. Like sorcerers, bloodragers' veins surge with arcane power. While sorcerers use this power for spellcasting, bloodragers enter an altered state in which their bloodline becomes manifest, where the echoes of their strange ancestry lash out with devastating power. In these states, bloodragers can cast some arcane spells instinctively. The bloodrager’s magic is as fast, violent, and seemingly unstoppable as their physical prowess.

**Role**: Masters of the battlefield, bloodragers unleash fearful carnage on their enemies using their bloodlines and combat prowess. The bloodrager’s place is on the front lines, right in his enemies' faces, supplying tremendous martial force bolstered by a trace of arcane magic.

**Parent Classes**: [[rangoric-srd/classes/Barbarian|Barbarian]] and [[rangoric-srd/classes/Sorcerer|Sorcerer]].

## Class Skills

The bloodrager’s class skills (and the key ability for each skill) are [[rangoric-srd/skills/Acrobatics|Acrobatics]] (Dex), [[rangoric-srd/skills/Arcana|Arcana]] (Int), [[rangoric-srd/skills/Athletics|Athletics]] (Str), [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] (Wis), [[rangoric-srd/skills/Intimidation|Intimidation]] (Cha), [[rangoric-srd/skills/Investigation|Investigation]] (Int), [[rangoric-srd/skills/Mysticism|Mysticism]] (Int), and [[rangoric-srd/skills/Perception|Perception]] (Wis).

**Table: The Bloodrager** ^table-the-bloodrager

| Level | Special                                                | Spells per Day: 1st | Spells per Day: 2nd | Spells per Day: 3rd | Spells per Day: 4th |
| ----- | ------------------------------------------------------ | ------------------- | ------------------- | ------------------- | ------------------- |
| 1st   | Bloodline, bloodline power, bloodrage, fast movement   | —                   | —                   | —                   | —                   |
| 2nd   | Uncanny dodge                                          | —                   | —                   | —                   | —                   |
| 3rd   | Blood sanctuary                                        | —                   | —                   | —                   | —                   |
| 4th   | Blood casting, bloodline power, eschew materials       | 1                   | —                   | —                   | —                   |
| 5th   | Improved uncanny dodge                                 | 1                   | —                   | —                   | —                   |
| 6th   | Bloodline feat                                         | 1                   | —                   | —                   | —                   |
| 7th   | Bloodline spell, damage reduction 1/—                  | 1                   | 1                   | —                   | —                   |
| 8th   | Bloodline power                                        | 1                   | 1                   | —                   | —                   |
| 9th   | Bloodline feat                                         | 2                   | 1                   | —                   | —                   |
| 10th  | Bloodline spell, damage reduction 2/—                  | 2                   | 1                   | 1                   | —                   |
| 11th  | Greater bloodrage                                      | 2                   | 1                   | 1                   | —                   |
| 12th  | Bloodline feat, bloodline power                        | 2                   | 2                   | 1                   | —                   |
| 13th  | Bloodline spell, damage reduction 3/—                  | 3                   | 2                   | 1                   | 1                   |
| 14th  | Indomitable will                                       | 3                   | 2                   | 1                   | 1                   |
| 15th  | Bloodline feat                                         | 3                   | 2                   | 2                   | 1                   |
| 16th  | Bloodline spell, bloodline power, damage reduction 4/— | 3                   | 3                   | 2                   | 1                   |
| 17th  | Tireless bloodrage                                     | 4                   | 3                   | 2                   | 1                   |
| 18th  | Bloodline feat                                         | 4                   | 3                   | 2                   | 2                   |
| 19th  | Damage reduction 5/—                                   | 4                   | 3                   | 3                   | 2                   |
| 20th  | Bloodline power, mighty bloodrage                      | 4                   | 4                   | 3                   | 2                   |

**Table: Bloodrager Spells Known** ^table-bloodrager-spells-known

| Level | 1st | 2nd | 3rd | 4th |
| ----- | --- | --- | --- | --- |
| 1st   | —   | —   | —   | —   |
| 2nd   | —   | —   | —   | —   |
| 3rd   | —   | —   | —   | —   |
| 4th   | 2   | —   | —   | —   |
| 5th   | 3   | —   | —   | —   |
| 6th   | 4   | —   | —   | —   |
| 7th   | 4   | 2   | —   | —   |
| 8th   | 4   | 3   | —   | —   |
| 9th   | 5   | 4   | —   | —   |
| 10th  | 5   | 4   | 2   | —   |
| 11th  | 5   | 4   | 3   | —   |
| 12th  | 6   | 5   | 4   | —   |
| 13th  | 6   | 5   | 4   | 2   |
| 14th  | 6   | 5   | 4   | 3   |
| 15th  | 6   | 6   | 5   | 4   |
| 16th  | 6   | 6   | 5   | 4   |
| 17th  | 6   | 6   | 5   | 4   |
| 18th  | 6   | 6   | 6   | 5   |
| 19th  | 6   | 6   | 6   | 5   |
| 20th  | 6   | 6   | 6   | 5   |

## Class Features

All of the following are class features of the bloodrager.

**Weapon and Armor Proficiency**: Bloodragers are proficient with all simple and martial weapons, light armor, medium armor, and shields (except tower shields). A bloodrager can cast bloodrager spells while wearing light armor or medium armor without incurring the normal arcane spell failure chance. This does not affect the arcane spell failure chance for arcane spells received from other classes. Like other arcane spellcasters, a bloodrager wearing heavy armor or wielding a shield incurs a chance of [[rangoric-srd/equipment/Equipment Armor#^arcane-spell-failure|arcane spell failure]] if the spell in question has somatic components. ^bloodrager-proficiency

**Bloodline**: Each bloodrager has a source of magic somewhere in his heritage that empowers his bloodrages, bonus feats, and bonus spells. Sometimes this source reflects a distant blood relationship to a powerful being, or is due to an extreme event involving such a creature somewhere in his family’s past. Regardless of the source, this influence manifests in a number of ways. A bloodrager must pick one bloodline upon taking his first level of bloodrager. Once made, this choice cannot be changed. ^bloodrager-bloodline

When choosing a bloodline, the bloodrager’s alignment doesn’t restrict his choices. A good bloodrager could come from an abyssal bloodline, a celestial bloodline could beget an evil bloodrager generations later, a bloodrager from an infernal bloodline could be chaotic, and so on. Though his bloodline empowers him, it doesn’t dictate or limit his thoughts and behavior.

The bloodrager gains bloodline powers at 1st level, 4th level, and every 4 levels thereafter. The bloodline powers a bloodrager gains are described in his chosen bloodline (see [[rangoric-srd/class-options/bloodrager-bloodlines/Bloodrager Bloodlines|Bloodrager Bloodlines]]). Unless a power says otherwise, he has its effects only while in a bloodrage; once the bloodrage ends, all powers from his bloodline immediately cease, and any physical changes he underwent revert, restoring him to normal. For all spell-like bloodline powers, treat the character’s bloodrager level as the caster level.

At 6th level and every 3 levels thereafter, a bloodrager receives one bonus feat chosen from a list specific to each bloodline. The bloodrager must meet the prerequisites for these bonus feats.

At 7th, 10th, 13th, and 16th levels, a bloodrager learns an additional spell derived from his bloodline. These spells are in addition to the number of spells given on [[rangoric-srd/classes/Bloodrager#^table-bloodrager-spells-known|Table: Bloodrager Spells Known]]. These spells cannot be exchanged for different spells at higher levels.

If the bloodrager takes levels in another class that grants a bloodline (such as the [[rangoric-srd/classes/Sorcerer|sorcerer]]), the bloodlines must be the same type, even if that means that the bloodline of one of the classes must change. Subject to GM discretion, the bloodrager can change his former bloodline to make them conform.

The bloodlines are in [[rangoric-srd/class-options/bloodrager-bloodlines/Bloodrager Bloodlines|Bloodrager Bloodlines]]: [[rangoric-srd/class-options/bloodrager-bloodlines/Aberrant Bloodline (Bloodrager)|aberrant]], [[rangoric-srd/class-options/bloodrager-bloodlines/Abyssal Bloodline (Bloodrager)|abyssal]], [[rangoric-srd/class-options/bloodrager-bloodlines/Arcane Bloodline (Bloodrager)|arcane]], [[rangoric-srd/class-options/bloodrager-bloodlines/Celestial Bloodline (Bloodrager)|celestial]], [[rangoric-srd/class-options/bloodrager-bloodlines/Destined Bloodline (Bloodrager)|destined]], [[rangoric-srd/class-options/bloodrager-bloodlines/Draconic Bloodline (Bloodrager)|draconic]], [[rangoric-srd/class-options/bloodrager-bloodlines/Elemental Bloodline (Bloodrager)|elemental]], [[rangoric-srd/class-options/bloodrager-bloodlines/Fey Bloodline (Bloodrager)|fey]], [[rangoric-srd/class-options/bloodrager-bloodlines/Infernal Bloodline (Bloodrager)|infernal]], [[rangoric-srd/class-options/bloodrager-bloodlines/Undead Bloodline (Bloodrager)|undead]].

**Bloodrage (Su)**: The bloodrager’s source of internal power grants him the ability to bloodrage. Bloodrage works as the barbarian’s [[rangoric-srd/classes/Barbarian#^barbarian-rage|rage]], with bloodrager levels counting as barbarian levels: it lasts the same number of rounds per day, gives the same bonuses and penalty, carries the same limits while it lasts, and leaves him [[rangoric-srd/rules/conditions/Fatigued (Condition)|fatigued]] afterward in the same way. It differs from rage in these ways: ^bloodrager-bloodrage

- It is a supernatural ability, not an extraordinary one.
- It wakes his bloodline: his [[rangoric-srd/classes/Bloodrager#^bloodrager-bloodline|bloodline powers]] work only while he bloodrages, unless a power says otherwise.
- From 4th level, [[rangoric-srd/classes/Bloodrager#^bloodrager-blood-casting|blood casting]] lets him cast his bloodrager spells, and use metamagic feats on them, while bloodraging.

Bloodrage counts as the barbarian’s rage class feature for the purpose of feat prerequisites, feat abilities, magic item abilities, and spell effects.

**Fast Movement (Ex)**: A bloodrager’s land speed is faster than is normal for his ancestry by 10 feet. This benefit applies only when he is wearing no armor, light armor, or medium armor, and not carrying a heavy load. Apply this bonus before modifying the bloodrager’s speed due to any armor worn or load carried. This bonus stacks with any other bonuses to the bloodrager’s land speed. ^bloodrager-fast-movement

**Uncanny Dodge (Ex)**: At 2nd level, a bloodrager can react to danger before his senses would normally allow him to do so. He cannot be caught [[rangoric-srd/rules/conditions/Flat-Footed (Condition)|flat-footed]], nor does he lose his Dexterity bonus to AC if the attacker is [[rangoric-srd/rules/conditions/Invisibility (Condition)|invisible]]. He still loses his Dexterity bonus to AC if immobilized. A bloodrager with this ability can still lose his Dexterity bonus to AC if an opponent successfully uses the feint action against him. ^bloodrager-uncanny-dodge

If a bloodrager already possesses uncanny dodge from a different class, he automatically gains [[rangoric-srd/classes/Bloodrager#^bloodrager-improved-uncanny-dodge|improved uncanny dodge]] instead.

**Blood Sanctuary (Su)**: At 3rd level, due to the power of his blood, a bloodrager can stand confidently amid the effects of spells cast by himself or his allies. He gains a +2 bonus on defenses against spells that he or an ally casts. ^bloodrager-blood-sanctuary

**Blood Casting (Su)**: At 4th level, the bloodrager gains the ability to cast spells even while bloodraging. He can also cast these spells defensively and can make [[rangoric-srd/rules/Concentration (Check)|concentration checks]] for these spells while bloodraging. While bloodraging, he can cast and concentrate on only [[rangoric-srd/classes/Bloodrager#^bloodrager-spells|his bloodrager spells]]; spells from other classes cannot be cast during this state. He can also apply metamagic feats to his bloodrager spells while bloodraging, although rage otherwise bars metamagic feats. ^bloodrager-blood-casting

**Eschew Materials**: At 4th level, the bloodrager gains [[rangoric-srd/feats/Eschew Materials|Eschew Materials]] as a bonus feat. ^bloodrager-eschew-materials

**Spells**: Beginning at 4th level, a bloodrager gains the ability to cast a small number of arcane spells drawn from the [[rangoric-srd/spells/Bloodrager Spell List|bloodrager spell list]]. To learn or cast a spell, a bloodrager must have a Charisma score equal to at least 10 + the spell level. He can cast spells he knows without preparing them ahead of time. The attack bonus of a bloodrager’s spell is the spell level + the bloodrager’s Charisma modifier. ^bloodrager-spells

Like other spellcasters, a bloodrager can cast only a certain number of spells of each level per day. His base daily spell allotment is given on [[rangoric-srd/classes/Bloodrager#^table-the-bloodrager|Table: The Bloodrager]]. In addition, he receives bonus spells per day if he has a high Charisma score. The bloodrager does not need to prepare these spells in advance; he can cast any spell he knows at any time, assuming he hasn’t yet used up his allotment of spells per day for the spell’s level.

The bloodrager’s selection of spells is limited. At 4th level, a bloodrager knows two 1st-level spells of his choice. A bloodrager gains more spells as he increases in level, as indicated on [[rangoric-srd/classes/Bloodrager#^table-bloodrager-spells-known|Table: Bloodrager Spells Known]]. Unlike spells per day, the number of spells a bloodrager knows is not affected by his Charisma score, but it is affected by any bonus spells he gains from his [[rangoric-srd/classes/Bloodrager#^bloodrager-bloodline|bloodline]].

While his bloodrager [[rangoric-srd/spells/Magic Overview#^spellcasting-level|spellcasting level]] is 3 or lower, a bloodrager has no caster level. At 4 or higher, his caster level is equal to his bloodrager spellcasting level – 3.

**Improved Uncanny Dodge (Ex)**: At 5th level, a bloodrager can no longer be flanked. This defense denies [[rangoric-srd/classes/Rogue|rogues]] (or other classes with the [[rangoric-srd/classes/Rogue#^rogue-sneak-attack|sneak attack]] ability) the ability to sneak attack the bloodrager by flanking him, unless the attacker has at least four more rogue levels (or levels in the class granting sneak attack) than the target has bloodrager levels. ^bloodrager-improved-uncanny-dodge

If a character already has uncanny dodge from another class, the levels from the classes that grant uncanny dodge stack when determining the minimum rogue level required to flank the character.

**Damage Reduction (Ex)**: At 7th level, a bloodrager gains [[rangoric-srd/rules/Special Abilities and Conditions#Damage Reduction|damage reduction]]. Subtract 1 from the damage the bloodrager takes each time he is dealt damage from a weapon or a natural attack. At 10th level, and every 3 levels thereafter, this damage reduction increases by 1 point. Damage reduction can reduce damage to 0, but not below 0. ^bloodrager-damage-reduction

**Greater Bloodrage (Su)**: At 11th level, a bloodrager’s bloodrage gains the bonuses of the barbarian’s [[rangoric-srd/classes/Barbarian#^barbarian-greater-rage|greater rage]]. In addition, upon entering a bloodrage, the bloodrager can apply the effects of a bloodrager spell he knows of 2nd level or lower to himself. The spell must have a range of touch or personal. If the spell’s duration is greater than 1 round, it instead lasts for the duration of the bloodrage. This use consumes a bloodrager spell slot, as if he had cast the spell; he must have the spell slot available to take advantage of this effect. ^bloodrager-greater-bloodrage

Greater bloodrage counts as the barbarian’s greater rage ability for the purposes of feat prerequisites, feat abilities, magic item abilities, and spell effects.

**Indomitable Will (Ex)**: At 14th level, a bloodrager gains a +4 bonus on Will Defense against enchantment spells while bloodraging. This bonus stacks with all other modifiers, including the morale bonus on Will Defense he also receives during his bloodrage. ^bloodrager-indomitable-will

**Tireless Bloodrage (Su)**: At 17th level, a bloodrager’s bloodrage works as the barbarian’s [[rangoric-srd/classes/Barbarian#^barbarian-tireless-rage|tireless rage]]: he no longer becomes [[rangoric-srd/rules/conditions/Fatigued (Condition)|fatigued]] at the end of his bloodrage. ^bloodrager-tireless-bloodrage

**Mighty Bloodrage (Su)**: At 20th level, a bloodrager’s bloodrage gains the bonuses of the barbarian’s [[rangoric-srd/classes/Barbarian#^barbarian-mighty-rage|mighty rage]]. Furthermore, the spell he can apply to himself at the beginning of a bloodrage due to the [[rangoric-srd/classes/Bloodrager#^bloodrager-greater-bloodrage|greater bloodrage]] class feature is not limited to only spells of 2nd level or lower. ^bloodrager-mighty-bloodrage

**Archetypes**: A bloodrager can take one or more [[rangoric-srd/class-options/archetypes/Archetypes|archetypes]], which replace some of the class features above with others. The bloodrager’s archetypes, with what each replaces: ^bloodrager-archetypes

![[rangoric-srd/class-options/archetypes/Archetypes Index.base#Bloodrager]]

**Class Bonuses**: Members of some ancestries gain a [[rangoric-srd/ancestries/PC Ancestries#^class-bonuses|class bonus]] for each level they have in this class. The bloodrager’s class bonuses, by ancestry: ^bloodrager-class-bonuses

![[rangoric-srd/ancestries/class-bonuses/Class Bonuses.base#Bloodrager]]
