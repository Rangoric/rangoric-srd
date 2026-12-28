---
srd-type: "class"
section: "Classes"
alignment: "Any neutral"
hit-die: "d10"
bab: full
fort: good
ref: good
will: poor
skill-points: "4 + Int modifier"
status: draft
pi-review: 2026-11-10
decks:
  - id: shifter-features
    name: "Class Features"
    cards: [hit-die-d10, bab-full, fortitude-good, reflex-good, will-poor, skill-points-4, shifter-level-point]
  - id: shifter-aspects
    name: "Aspect"
    capacity:
      - tag: option-type/aspect
        value: 1
cards:
  - id: shifter-level-0
    name: "Shifter"
    tags: [class-level, class-level/shifter, level-slot, abstract, unique]
    decks: [shifter-features]
  - id: shifter-level-1
    base: shifter-level-0
    name: "Shifter 1"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/shifter
        maximum: 0
        as-of: levels
    decks:
      - id: shifter-features
        cards: [fortitude-good-bonus, reflex-good-bonus, shifter-aspect, shifter-claws, shifter-claw-damage-1d4, shifter-wild-empathy, shifter-bonus-languages]
      - id: shifter-class-skills
        name: "Class Skills"
        cards: [class-skill-acrobatics, class-skill-athletics, class-skill-fieldcraft, class-skill-investigation, class-skill-nature, class-skill-perception, class-skill-stealth]
      - id: proficiencies
        name: "Proficiencies"
        cards: [weapon-proficiency-club, weapon-proficiency-dagger, weapon-proficiency-dart, weapon-proficiency-quarterstaff, weapon-proficiency-scimitar, weapon-proficiency-scythe, weapon-proficiency-sickle, weapon-proficiency-shortspear, weapon-proficiency-sling, weapon-proficiency-spear, weapon-proficiency-claw, armor-proficiency-light, armor-proficiency-medium, shield-proficiency]
      - id: languages
        name: "Languages"
        cards: [language-druidic]
      - shifter-aspects
  - id: shifter-level-2
    base: shifter-level-0
    name: "Shifter 2"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/shifter
        minimum: 1
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/shifter
        maximum: 1
        as-of: levels
    decks:
      - id: shifter-features
        cards: [shifter-defensive-instinct, shifter-track]
      - id: shifter-track-feat
        name: "Track"
        granted: true
        cards: [track]
  - id: shifter-level-3
    base: shifter-level-0
    name: "Shifter 3"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/shifter
        minimum: 2
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/shifter
        maximum: 2
        as-of: levels
    decks:
      - id: shifter-features
        cards: [shifter-woodland-stride, shifter-claws-cold-iron-magic-silver]
  - id: shifter-level-4
    base: shifter-level-0
    name: "Shifter 4"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/shifter
        minimum: 3
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/shifter
        maximum: 3
        as-of: levels
    decks:
      - id: shifter-features
        cards: [shifter-wild-shape, shifter-defensive-instinct-1]
  - id: shifter-level-5
    base: shifter-level-0
    name: "Shifter 5"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/shifter
        minimum: 4
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/shifter
        maximum: 4
        as-of: levels
    decks:
      - shifter-aspects
      - id: shifter-features
        cards: [shifter-trackless-step]
  - id: shifter-level-6
    base: shifter-level-0
    name: "Shifter 6"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/shifter
        minimum: 5
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/shifter
        maximum: 5
        as-of: levels
    decks:
      - id: shifter-features
        cards: [shifter-fury-2]
  - id: shifter-level-7
    base: shifter-level-0
    name: "Shifter 7"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/shifter
        minimum: 6
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/shifter
        maximum: 6
        as-of: levels
    decks:
      - id: shifter-features
        cards: [shifter-claw-damage-1d6]
  - id: shifter-level-8
    base: shifter-level-0
    name: "Shifter 8"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/shifter
        minimum: 7
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/shifter
        maximum: 7
        as-of: levels
    decks:
      - id: shifter-features
        cards: [shifter-defensive-instinct-2]
  - id: shifter-level-9
    base: shifter-level-0
    name: "Shifter 9"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/shifter
        minimum: 8
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/shifter
        maximum: 8
        as-of: levels
    decks:
      - id: shifter-features
        cards: [shifter-chimeric-aspect]
  - id: shifter-level-10
    base: shifter-level-0
    name: "Shifter 10"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/shifter
        minimum: 9
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/shifter
        maximum: 9
        as-of: levels
    decks:
      - shifter-aspects
  - id: shifter-level-11
    base: shifter-level-0
    name: "Shifter 11"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/shifter
        minimum: 10
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/shifter
        maximum: 10
        as-of: levels
    decks:
      - id: shifter-features
        cards: [shifter-claw-damage-1d8, shifter-fury-3]
  - id: shifter-level-12
    base: shifter-level-0
    name: "Shifter 12"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/shifter
        minimum: 11
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/shifter
        maximum: 11
        as-of: levels
    decks:
      - id: shifter-features
        cards: [shifter-defensive-instinct-3]
  - id: shifter-level-13
    base: shifter-level-0
    name: "Shifter 13"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/shifter
        minimum: 12
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/shifter
        maximum: 12
        as-of: levels
    decks:
      - id: shifter-features
        cards: [shifter-claw-damage-1d10]
  - id: shifter-level-14
    base: shifter-level-0
    name: "Shifter 14"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/shifter
        minimum: 13
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/shifter
        maximum: 13
        as-of: levels
    decks:
      - id: shifter-features
        cards: [shifter-greater-chimeric-aspect]
  - id: shifter-level-15
    base: shifter-level-0
    name: "Shifter 15"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/shifter
        minimum: 14
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/shifter
        maximum: 14
        as-of: levels
    decks:
      - shifter-aspects
  - id: shifter-level-16
    base: shifter-level-0
    name: "Shifter 16"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/shifter
        minimum: 15
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/shifter
        maximum: 15
        as-of: levels
    decks:
      - id: shifter-features
        cards: [shifter-defensive-instinct-4, shifter-fury-4]
  - id: shifter-level-17
    base: shifter-level-0
    name: "Shifter 17"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/shifter
        minimum: 16
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/shifter
        maximum: 16
        as-of: levels
    decks:
      - id: shifter-features
        cards: [shifter-claws-critical-x3]
  - id: shifter-level-18
    base: shifter-level-0
    name: "Shifter 18"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/shifter
        minimum: 17
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/shifter
        maximum: 17
        as-of: levels
    decks:
      - id: shifter-features
        cards: [shifter-a-thousand-faces, shifter-timeless-body]
  - id: shifter-level-19
    base: shifter-level-0
    name: "Shifter 19"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/shifter
        minimum: 18
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/shifter
        maximum: 18
        as-of: levels
    decks:
      - id: shifter-features
        cards: [shifter-claws-adamantine]
  - id: shifter-level-20
    base: shifter-level-0
    name: "Shifter 20"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/shifter
        minimum: 19
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/shifter
        maximum: 19
        as-of: levels
    decks:
      - shifter-aspects
      - id: shifter-features
        cards: [shifter-defensive-instinct-5, shifter-final-aspect]
  - id: shifter-level-point
    name: "Shifter Level +1"
    on: Shifter Level
    type: levels
    magnitude: 1
  - id: query-shifter-level
    name: "Shifter Level"
    tags: [query]
    steps:
      - add-value: Shifter Level
        sum-of: [levels]
  - id: shifter-aspect
    name: "Shifter Aspect"
    applies-when-query: query-no-forbidden-armor
  - id: shifter-claws
    name: "Shifter Claws"
    applies-when-query: query-no-forbidden-armor
    decks:
      - id: actions
        name: "Actions"
        cards: [shifter-extend-claws]
  - id: shifter-extend-claws
    name: "Extend Claws"
    tags: [action]
    action-type: swift
    actor-prerequisites:
      - query: query-claws-chosen
        maximum: 0
    recoil:
      - add-card: shifter-claws-extended
        deck: buffs
      - add-card: shifter-claws-extending
        deck: buffs
  - id: shifter-claws-extended
    name: "Shifter Claws (extended)"
    tags: [buff, grown-claws, unique]
    applies-when-query: query-no-forbidden-armor
    decks:
      - id: natural-weapons
        name: "Natural Weapons"
        capacity:
          - tag: natural-weapon/claw
            value: 2
          - tag: shifter-alternate
            value: 2
        cards: [shifter-claw, shifter-claw-second]
      - id: actions
        name: "Actions"
        cards: [shifter-retract-claws]
  - id: shifter-claws-extending # the time to make one or two alternate natural attacks: from extending her claws to her first natural attack, or her turn's end
    name: "Extending Claws"
    tags: [buff, unique]
    scalars:
      - id: duration-remaining
    each-round:
      - count-down: duration-remaining
    ends-at: turn-end
  - id: shifter-retract-claws
    name: "Retract Claws"
    tags: [action]
    recoil:
      - remove-card: shifter-claws-extending
      - remove-card: shifter-claws-extended
  - id: shifter-claw
    base: claw
    name: "Shifter Claw"
    tags: [shifter-claw, grown-claw-attack]
    counts-as: claw
    effects:
      - on: Attack Barred # her pincers have the one empty hand
        type: base
        magnitude: 1
        for: self
        conditional-when-query: query-shifter-hands-full-or-pincers
        conditional-minimum: 2
    applies-when-query: query-shifter-claw-kept
  - id: shifter-claw-second
    base: claw-second
    name: "Shifter Claw (second)"
    tags: [shifter-claw, grown-claw-attack]
    applies-when-query: query-shifter-claw-second-kept
  - id: query-shifter-claw-kept # 0 once both claws are alternate natural attacks
    name: "Shifter Claw Kept"
    tags: [query]
    steps:
      - add: 2
      - subtract-query: query-shifter-alternates
      - at-least: 0
      - at-most: 1
  - id: query-shifter-claw-second-kept # 0 once one claw is an alternate natural attack
    name: "Second Shifter Claw Kept"
    tags: [query]
    steps:
      - add: 1
      - subtract-query: query-shifter-alternates
      - at-least: 0
  - id: query-shifter-hands-full-or-pincers # pincers are made with a hand, so they and the claw she keeps each need an empty one
    name: "Hands Full or Pincers"
    tags: [query]
    steps:
      - add-query: query-claw-hands-full
      - count-cards-by-template: shifter-pincers
  - id: query-shifter-alternates
    name: "Alternate Natural Attacks"
    tags: [query]
    steps:
      - count-cards-by-tags: shifter-alternate
  - id: query-shifter-alternate-out # 1 while she has that alternate and her claws aren't switched off
    name: "Alternate Natural Attack Out"
    tags: [query]
    params: [id]
    steps:
      - add: 1
      - subtract-query: query-shifter-claws-switched-off
      - multiply-query: query-card-by-id
        query-params:
          id: $id
  - id: query-shifter-claws-switched-off
    name: "Shifter Claws in Forbidden Armor"
    tags: [query]
    steps:
      - add: 1
      - subtract-query: query-no-forbidden-armor
      - multiply-query: query-card-by-id
        query-params:
          id: shifter-claws-extended
      - at-least: 0
  - id: query-weapon-shifter-claw # 1 for an attack with the shifter claws' benefits: not a natural attack beside shifter's fury
    name: "Benefits from Shifter Claws"
    tags: [query]
    steps:
      - add-query: query-weapon-of-shifter-claws
      - subtract-query: query-weapon-beside-shifters-fury
      - at-least: 0
  - id: query-weapon-of-shifter-claws # 1 for a shifter claw, an alternate natural attack, or the slap of a tail attachment while an aspect's tail slap is out
    name: "Made with Shifter Claws"
    tags: [query]
    steps:
      - count-subject-tags: shifter-claw
      - add-query: query-weapon-attachment-turned-slap
  - id: query-weapon-attachment-turned-slap # 1 for the slap of a tail attachment while an aspect's tail slap is out: the attachment changes that slap, so it works as her claw does
    name: "Aspect's Tail Slap with an Attachment"
    tags: [query]
    steps:
      - count-subject-tags: [tail, natural-weapon/tail-slap]
      - multiply-query: query-shifter-tail-slaps
      - multiply-query: query-no-forbidden-armor
  - id: query-shifter-tail-slaps # an aspect's tail slap, also while a tail attachment stands in for it
    name: "Aspect's Tail Slaps"
    tags: [query]
    include-carried: true
    find:
      - cards-by-template: shifter-tail-slap
  - id: query-weapon-shifter-claw-gains-x3 # 1 for an attack her claws' x3 critical raises: one already x3 (a spiked tail attachment) stays x3
    name: "Raised to x3 by Shifter Claws"
    tags: [query]
    steps:
      - add-subject: multiplier
      - at-least: 2
      - multiply: -1
      - add: 3
      - at-least: 0
      - multiply-query: query-weapon-shifter-claw
  - id: query-weapon-beside-shifters-fury
    name: "Natural Attack beside Shifter's Fury"
    tags: [query]
    steps:
      - add-query: query-card-by-id
        query-params:
          id: shifters-fury-active
      - multiply-query: query-weapon-natural-attack-on-turn
  - id: shifter-claw-damage-1d4
    name: "Claw Damage 1d4"
    applies-when-query: query-no-forbidden-armor
  - id: shifter-wild-empathy
    name: "Wild Empathy"
    effects:
      - override: query-wild-empathy-by-animal-handling
      - override: query-wild-empathy-animal-companion-by-animal-handling
  - id: query-wild-empathy-level-shifter
    name: "Wild Empathy Level (Shifter)"
    tags: [query]
    steps:
      - count-cards-by-template: shifter-wild-empathy
      - multiply-query: query-shifter-level
  - id: shifter-bonus-languages
    name: "Bonus Languages"
    effects:
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-sylvan
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-aklo
  - id: query-defensive-instinct-unhindered # 1 with no armor, no shield and no medium or heavy load, else 0: the Wisdom part's
    name: "Defensive Instinct Unhindered"
    tags: [query]
    steps:
      - count-cards-by-tags: armor
      - count-cards-by-tags: shield
      - add-query: query-medium-or-heavy-load
      - at-most: 1
      - multiply: -1
      - add: 1
  - id: query-defensive-instinct-conscious # 1 while alive and not helpless (paralyzed too, not only unconscious), else 0: every part's (immobilized: #916)
    name: "Defensive Instinct Conscious"
    tags: [query]
    steps:
      - add-query: query-is-helpless
      - add-query: query-is-dead
      - at-most: 1
      - multiply: -1
      - add: 1
  - id: query-defensive-instinct-bonus
    name: "Defensive Instinct Bonus"
    tags: [query]
    steps:
      - add-query: query-wisdom-bonus
      - multiply-value: Defensive Instinct Wisdom
        best-of: [base]
      - multiply-query: query-defensive-instinct-unhindered
      - add-value: Defensive Instinct Bonus
        sum-of: [untyped]
      - multiply-query: query-defensive-instinct-conscious
  - id: query-defensive-instinct # what defensive instinct adds beyond the monk's AC bonus: the two don't stack
    name: "Defensive Instinct"
    tags: [query]
    steps:
      - add-query: query-defensive-instinct-bonus
      - subtract-query: query-monk-ac-bonus
      - at-least: 0
  - id: query-defensive-instinct-metal # 1 with metal armor or a metal shield worn, else 0
    name: "Defensive Instinct Metal"
    tags: [query]
    steps:
      - count-cards-by-tags: [armor, material/metal]
      - count-cards-by-tags: [shield, material/metal]
      - at-most: 1
  - id: query-defensive-instinct-nonmetal # 1 in armor or with a shield, none of it metal, and no medium or heavy load
    name: "Defensive Instinct Nonmetal"
    tags: [query]
    steps:
      - count-cards-by-tags: armor
      - count-cards-by-tags: shield
      - at-most: 1
      - subtract-query: query-defensive-instinct-metal
      - subtract-query: query-medium-or-heavy-load
      - at-least: 0
  - id: query-defensive-instinct-half-wisdom
    name: "Defensive Instinct Half Wisdom"
    tags: [query]
    steps:
      - add-query: query-wisdom-bonus
      - divide: 2
      - multiply-value: Defensive Instinct Wisdom
        best-of: [base]
      - multiply-query: query-defensive-instinct-nonmetal
      - multiply-query: query-defensive-instinct-conscious
  - id: query-defensive-instinct-nonmetal-ac # what half Wisdom adds to AC beyond query-defensive-instinct: no stacking with the monk
    name: "Defensive Instinct Nonmetal AC"
    tags: [query]
    steps:
      - add-query: query-defensive-instinct-bonus
      - add-query: query-defensive-instinct-half-wisdom
      - subtract-query: query-monk-ac-bonus
      - at-least: 0
      - subtract-query: query-defensive-instinct
  - id: shifter-defensive-instinct
    name: "Defensive Instinct (Wisdom)"
    on: Defensive Instinct Wisdom
    type: base
    magnitude: 1
  - id: shifter-track
    name: "Track (Shifter)"
    effects:
      - on: Fieldcraft to follow tracks
        type: untyped
        magnitude: 1
        conditional-when-query: query-shifter-level
        conditional-minimum: 1
      - on: Fieldcraft to follow tracks
        type: untyped
        magnitude: 1
        conditional-when-query: query-shifter-level
        conditional-minimum: 4
      - on: Fieldcraft to follow tracks
        type: untyped
        magnitude: 1
        conditional-when-query: query-shifter-level
        conditional-minimum: 6
      - on: Fieldcraft to follow tracks
        type: untyped
        magnitude: 1
        conditional-when-query: query-shifter-level
        conditional-minimum: 8
      - on: Fieldcraft to follow tracks
        type: untyped
        magnitude: 1
        conditional-when-query: query-shifter-level
        conditional-minimum: 10
      - on: Fieldcraft to follow tracks
        type: untyped
        magnitude: 1
        conditional-when-query: query-shifter-level
        conditional-minimum: 12
      - on: Fieldcraft to follow tracks
        type: untyped
        magnitude: 1
        conditional-when-query: query-shifter-level
        conditional-minimum: 14
      - on: Fieldcraft to follow tracks
        type: untyped
        magnitude: 1
        conditional-when-query: query-shifter-level
        conditional-minimum: 16
      - on: Fieldcraft to follow tracks
        type: untyped
        magnitude: 1
        conditional-when-query: query-shifter-level
        conditional-minimum: 18
      - on: Fieldcraft to follow tracks
        type: untyped
        magnitude: 1
        conditional-when-query: query-shifter-level
        conditional-minimum: 20
  - id: shifter-woodland-stride
    name: "Woodland Stride"
  - id: shifter-claws-cold-iron-magic-silver
    name: "Shifter Claws (Cold Iron, Magic, Silver)"
    applies-when-query: query-no-forbidden-armor
  - id: shifter-wild-shape
    name: "Wild Shape"
    applies-when-query: query-no-forbidden-armor
  - id: shifter-defensive-instinct-1
    name: "Defensive Instinct +1"
    on: Defensive Instinct Bonus
    type: untyped
    magnitude: 1
  - id: shifter-trackless-step
    name: "Trackless Step"
  - id: shifter-fury-2
    name: "Shifter's Fury (2 Attacks)"
    decks:
      - id: actions
        name: "Actions"
        cards: [attack-form-shifters-fury, action-shifters-fury-second]
  - id: attack-form-shifters-fury
    name: "Shifter's Fury"
    tags: [attack-form]
    action-type: full
    action-tags: [starts-full-attack, natural-attack]
    effects:
      - on: Attack Barred # not beside weapons
        type: base
        magnitude: 1
        for: self
        for-query: query-weapon-natural-beside-weapons
    actor-prerequisites:
      - query: query-card-by-id
        query-params:
          id: shifters-fury-active
        maximum: 0
    recoil:
      - add-card: shifters-fury-active
        deck: buffs
  - id: shifters-fury-active # her other natural attacks this round are secondary
    name: "Shifter's Fury (active)"
    tags: [buff, unique]
    effects:
      - on: Beside Weapons
        type: base
        magnitude: 1
    scalars:
      - id: duration-remaining
        start: 1
    each-round:
      - count-down: duration-remaining
  - id: action-shifters-fury-steps
    base: action-attack-steps
    tags: [abstract, full-attack, iterative-attack, same-weapon-attack]
    action-type: full
    actor-prerequisites:
      - query: query-card-by-id
        query-params:
          id: shifters-fury-active
        minimum: 1
    do:
      - id: hit
        attack: natural-weapons
        threat-query: query-weapon-threat
        multiplier-query: query-weapon-multiplier
        confirm-query: query-weapon-automatic-confirmation
        hands-query: query-weapon-hands
        nonlethal-query: query-weapon-nonlethal
  - id: action-shifters-fury-second
    base: action-shifters-fury-steps
    name: "Shifter's Fury: Second Attack"
    effects:
      - on: Attack
        type: penalty
        magnitude: -5
        for: self
  - id: shifter-claw-damage-1d6
    name: "Claw Damage 1d6"
    applies-when-query: query-no-forbidden-armor
    effects:
      - on: Base Damage
        die-count: 1
        die-sides: 6
        for-query: query-weapon-shifter-claw
  - id: shifter-defensive-instinct-2
    name: "Defensive Instinct +2"
    on: Defensive Instinct Bonus
    type: untyped
    magnitude: 1
  - id: shifter-chimeric-aspect
    name: "Chimeric Aspect"
    applies-when-query: query-no-forbidden-armor
  - id: shifter-claw-damage-1d8
    name: "Claw Damage 1d8"
    applies-when-query: query-no-forbidden-armor
    effects:
      - on: Base Damage
        die-count: 1
        die-sides: 8
        for-query: query-weapon-shifter-claw
  - id: shifter-fury-3
    name: "Shifter's Fury (3 Attacks)"
    decks:
      - id: actions
        name: "Actions"
        cards: [action-shifters-fury-third]
  - id: action-shifters-fury-third
    base: action-shifters-fury-steps
    name: "Shifter's Fury: Third Attack"
    effects:
      - on: Attack
        type: penalty
        magnitude: -10
        for: self
  - id: shifter-defensive-instinct-3
    name: "Defensive Instinct +3"
    on: Defensive Instinct Bonus
    type: untyped
    magnitude: 1
  - id: shifter-claw-damage-1d10
    name: "Claw Damage 1d10"
    applies-when-query: query-no-forbidden-armor
    effects:
      - on: Base Damage
        die-count: 1
        die-sides: 10
        for-query: query-weapon-shifter-claw
  - id: shifter-greater-chimeric-aspect
    name: "Greater Chimeric Aspect"
    applies-when-query: query-no-forbidden-armor
  - id: shifter-defensive-instinct-4
    name: "Defensive Instinct +4"
    on: Defensive Instinct Bonus
    type: untyped
    magnitude: 1
  - id: shifter-fury-4
    name: "Shifter's Fury (4 Attacks)"
    decks:
      - id: actions
        name: "Actions"
        cards: [action-shifters-fury-fourth]
  - id: action-shifters-fury-fourth
    base: action-shifters-fury-steps
    name: "Shifter's Fury: Fourth Attack"
    effects:
      - on: Attack
        type: penalty
        magnitude: -15
        for: self
  - id: shifter-claws-critical-x3
    name: "Shifter Claws (x3 Critical)"
    applies-when-query: query-no-forbidden-armor
    effects:
      - on: Multiplier
        type: untyped
        magnitude: 1
        for-query: query-weapon-shifter-claw-gains-x3
  - id: shifter-a-thousand-faces
    name: "A Thousand Faces"
    applies-when-query: query-no-forbidden-armor
  - id: shifter-timeless-body
    name: "Timeless Body"
  - id: shifter-claws-adamantine
    name: "Shifter Claws (Adamantine, —)"
    applies-when-query: query-no-forbidden-armor
  - id: shifter-defensive-instinct-5
    name: "Defensive Instinct +5"
    on: Defensive Instinct Bonus
    type: untyped
    magnitude: 1
  - id: shifter-final-aspect
    name: "Final Aspect"
    applies-when-query: query-no-forbidden-armor
---

## Character Classes

### Shifter

Whether riding on the wind as a falcon or hiding in some fetid bog waiting to strike, the shifter is a true master of the wild. Both a devoted defender of druidic circles and a fierce predator, the shifter can take on the forms of nature and even fuse them together with devastating effect and unbridled savagery. By way of the druidic discipline of [[rangoric-srd/classes/Shifter#^shifter-wild-shape|wild shape]], they become living aspects of the wild. At first, they are able to assume only a minor aspect, but with time and practice they can fully transform into ever more powerful forms.

The shifter class offers players a way to experience a shapeshifting character that is more martially inclined than a spellcasting [[rangoric-srd/classes/Druid|druid]]. With each new level, the shifter’s powers grow in new and surprising ways, creating a character that thrives in battle, exploration, and stealth.

Shifters are protectors of druidic circles and avengers of nature, yet a shifter’s magic is different from that of her druidic kin. Rather than invoking spells from the natural world or forging alliances with animals, shifters focus their supernatural powers inward to gain control over their own forms. Their ability to change their forms is as varied as the wonders of the wilds themselves but always remains at least partially rooted in the natural world. There are many paths to becoming a shifter; most are trained in that role by druidic circles and have their powers unlocked via rituals of initiation. Yet some stumble upon the gift naturally, as if their blood bore the secrets of shifter transformation.

For those leaning toward the causes of law and good, the path of the shifter is one of contemplation and understanding. They become one with nature through mental and physical mimicry and gain an ever deeper spiritual understanding of the ebb and flow of the natural world. Those leaning toward the chaotic and evil teachings of druidic philosophy find such enlightenment through more violent means. These are typically quicker transformations, both brutal and painful, imparting the dark lessons of nature through its most catastrophic forms. Shifters who lean toward true neutrality are the most diverse when it comes to their command of metamorphic secrets.

**Role**: The shifter is so attuned to nature and the wild beasts of the world that she can call upon those powers to mystically fortify her being. Fluid in form and function, she can shape herself to overcome hardships and support those she befriends or serves.

**Alignment**: Any neutral.

**Hit Die**: d10.

**[[rangoric-srd/rules/Base Attack Bonus|Base Attack Bonus]]**: Full (1 per level).

**[[rangoric-srd/rules/Saving Throws|Saving Throws]]**: Good Fortitude and Reflex, poor Will.

###### Class Skills

The shifter’s class skills (and the key ability for each skill) are [[rangoric-srd/skills/Acrobatics|Acrobatics]] (Dex), [[rangoric-srd/skills/Athletics|Athletics]] (Str), [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] (Wis), [[rangoric-srd/skills/Investigation|Investigation]] (Int), [[rangoric-srd/skills/Nature|Nature]] (Int), [[rangoric-srd/skills/Perception|Perception]] (Wis), and [[rangoric-srd/skills/Stealth|Stealth]] (Dex).

**Skill Points at Each Level**: 4 + Int modifier.

**Table: The Shifter** ^table-the-shifter

| Level | Special                                     |
| ----- | ------------------------------------------- |
| 1st   | Shifter aspect, shifter claws, wild empathy |
| 2nd   | Defensive instinct, track                   |
| 3rd   | Woodland stride                             |
| 4th   | Wild shape                                  |
| 5th   | Second aspect, trackless step               |
| 6th   | Shifter’s fury                              |
| 7th   | —                                           |
| 8th   | —                                           |
| 9th   | Chimeric aspect                             |
| 10th  | Third aspect                                |
| 11th  | —                                           |
| 12th  | —                                           |
| 13th  | —                                           |
| 14th  | Greater chimeric aspect                     |
| 15th  | Fourth aspect                               |
| 16th  | —                                           |
| 17th  | —                                           |
| 18th  | A thousand faces, timeless body             |
| 19th  | —                                           |
| 20th  | Final aspect                                |

###### Class Features

All of the following are class features of the shifter.

**Weapon and Armor Proficiency**: A shifter is proficient with the club, dagger, dart, quarterstaff, scimitar, scythe, sickle, shortspear, sling, and spear. She is proficient with light and medium armor but can’t wear metal armor; wooden armor altered by the _[[rangoric-srd/spells/Ironwood|ironwood]]_ spell counts as wood. She is proficient with shields (except tower shields) but can use only wooden ones. A shifter who wears prohibited armor or uses a prohibited shield can’t use her shifter aspect, shifter claws, wild shape, or other supernatural or spell-like abilities while she does so and for 24 hours afterward. ^shifter-proficiency

**Shifter Aspect (Su)**: At 1st level, a shifter gains her first aspect—a category of animal to which her body and soul have become supernaturally attuned. She can shift into her aspect’s minor form (see the aspects below) for a number of minutes per day equal to 3 + her shifter level. The duration need not be consecutive but must be spent in 1-minute increments. Shifting into a minor form is a swift action, while ending the effect is a free action that can be taken only on the shifter’s turn. Until a shifter reaches 9th level and gains the [[rangoric-srd/classes/Shifter#^shifter-chimeric-aspect|chimeric aspect]] class feature, she can assume only one minor form at a time. Shifting to a new aspect (or aspects, in the case of chimeric aspects or greater chimeric aspects) ends all minor forms currently manifested. The minor forms of aspects are not [[rangoric-srd/spells/Schools of Magic#^polymorph|polymorph effects]], and the shifter does not lose the benefits of a minor form while affected by polymorph effects. ^shifter-aspect

As the shifter gains levels, she gains more aspects; she gains her second aspect at 5th level, a third aspect at 10th level, and a fourth at 15th level.

The aspects a shifter can choose are below; each has its own note in [[rangoric-srd/class-options/aspects/Aspects|Aspects]].

![[rangoric-srd/class-options/aspects/Bat Aspect]]

![[rangoric-srd/class-options/aspects/Bear Aspect]]

![[rangoric-srd/class-options/aspects/Boar Aspect]]

![[rangoric-srd/class-options/aspects/Bull Aspect]]

![[rangoric-srd/class-options/aspects/Crocodile Aspect]]

![[rangoric-srd/class-options/aspects/Deinonychus Aspect]]

![[rangoric-srd/class-options/aspects/Dolphin Aspect]]

![[rangoric-srd/class-options/aspects/Dragonfly Aspect]]

![[rangoric-srd/class-options/aspects/Electric Eel Aspect]]

![[rangoric-srd/class-options/aspects/Elephant Aspect]]

![[rangoric-srd/class-options/aspects/Falcon Aspect]]

![[rangoric-srd/class-options/aspects/Frog Aspect]]

![[rangoric-srd/class-options/aspects/Giant Wasp Aspect]]

![[rangoric-srd/class-options/aspects/Horse Aspect]]

![[rangoric-srd/class-options/aspects/Lion Aspect]]

![[rangoric-srd/class-options/aspects/Lizard Aspect]]

![[rangoric-srd/class-options/aspects/Mantis Aspect]]

![[rangoric-srd/class-options/aspects/Monkey Aspect]]

![[rangoric-srd/class-options/aspects/Mouse Aspect]]

![[rangoric-srd/class-options/aspects/Octopus Aspect]]

![[rangoric-srd/class-options/aspects/Owl Aspect]]

![[rangoric-srd/class-options/aspects/Peafowl Aspect]]

![[rangoric-srd/class-options/aspects/Scorpion Aspect]]

![[rangoric-srd/class-options/aspects/Snake Aspect]]

![[rangoric-srd/class-options/aspects/Snapping Turtle Aspect]]

![[rangoric-srd/class-options/aspects/Spider Aspect]]

![[rangoric-srd/class-options/aspects/Stag Aspect]]

![[rangoric-srd/class-options/aspects/Tiger Aspect]]

![[rangoric-srd/class-options/aspects/Wolf Aspect]]

![[rangoric-srd/class-options/aspects/Wolverine Aspect]]

**Shifter Claws (Su)**: At will, a shifter in her natural form can extend her claws as a swift action to use as a weapon. This magical transformation is fueled as much by the shifter’s faith in the natural world as it is by inborn talent. The claws on each hand can be used as a primary natural attack, dealing 1d4 points of piercing and slashing damage (1d3 if she is Small). If she uses one of her claw attacks in concert with a weapon held in the other hand, the claw acts as a secondary natural attack instead. She can make one or two of these claws [[rangoric-srd/class-options/aspects/Aspects#^aspects-alternate-natural-attacks|alternate natural attacks]] from her aspects. ^shifter-claws

As the shifter gains levels, the power of her claws increases. At 3rd level, her claws ignore [[rangoric-srd/rules/Special Abilities and Conditions#Damage Reduction|DR]]/cold iron, DR/magic, and DR/silver. At 7th level, her claw damage increases to 1d6 (1d4 if Small). At 11th level, her claw damage increases to 1d8 (1d6 if Small). At 13th level, her claw damage increases to 1d10 (1d8 if Small). At 17th level, the damage die does not increase, but the critical multiplier becomes ×3. Lastly, at 19th level, the claws ignore DR/adamantine and DR/—.

While a shifter uses [[rangoric-srd/classes/Shifter#^shifter-wild-shape|wild shape]] to assume her aspect’s major form, her natural attacks gain the same benefits granted by her shifter claws ability. If the form she takes has claw attacks, she can use either the base damage of her shifter claws or the damage of the form’s claws, whichever is greater. If the form does not have claw attacks, she can choose up to two natural attacks that would deal less damage than her shifter claw damage and have those attacks instead deal the same damage as her shifter claws.

**Wild Empathy (Ex)**: A shifter can improve the attitude of an animal, as the druid’s [[rangoric-srd/classes/Druid#^druid-wild-empathy|wild empathy]] ability, adding her shifter level and her Charisma modifier to the check. ^shifter-wild-empathy

**Bonus Languages**: A shifter’s bonus language options include Sylvan, the language of woodland creatures, and Aklo, the tongue spoken by certain sinister fey or otherworldly denizens of reaches of the wild rarely explored by humanity. These choices are in addition to the bonus languages available to the character because of her ancestry. ^shifter-bonus-languages

A shifter speaks Druidic, a secret language known only to druids, shifters, and leshys, which she learns upon becoming a 1st-level shifter. Druidic is a free language for a shifter; that is, she knows it in addition to her regular allotment of languages, and it doesn’t take up a language slot. Shifters are forbidden to teach this language to non-druids or non-shifters.

**Defensive Instinct (Ex)**: At 2nd level, when unarmored, not using a shield, unencumbered, and conscious, the shifter adds her Wisdom bonus (if any) to her AC and [[rangoric-srd/combat/Combat Maneuvers#Combat Maneuver Defense|CMD]]. If she is wearing nonmetal armor or using a nonmetal shield, she instead adds half her Wisdom bonus to her AC (minimum 0). In addition, the shifter gains a +1 bonus to her AC and CMD at 4th level. This bonus increases by 1 for every 4 shifter levels thereafter (up to a maximum of +5 at 20th level). ^shifter-defensive-instinct

These bonuses to AC apply even against touch attacks and when the shifter is [[rangoric-srd/rules/Special Abilities and Conditions#^flat-footed|flat-footed]]. She loses these bonuses when she is immobilized or [[rangoric-srd/rules/Special Abilities and Conditions#^helpless|helpless]]. These bonuses do not stack with the [[rangoric-srd/classes/Monk#^monk-ac-bonus|monk AC bonus]] class feature.

**Track (Ex)**: At 2nd level, a shifter gains [[rangoric-srd/feats/Track|Track]] as a bonus feat, and adds half her shifter level (minimum 1) to [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] checks made to follow tracks. ^shifter-track

**Woodland Stride (Ex)**: At 3rd level, a shifter gains the druid’s [[rangoric-srd/classes/Druid#^druid-woodland-stride|woodland stride]]. ^shifter-woodland-stride

**Wild Shape (Su)**: At 4th level, a shifter gains the ability to turn herself into the major form of one of her aspects and back again. This ability functions as _[[rangoric-srd/spells/Beast Shape II|beast shape II]]_, except as noted here. The shifter can turn into the major form of only one of her aspects at a time. Using wild shape to change to a major form or back is a standard action that doesn’t provoke attacks of opportunity. Often a particular aspect’s major form grants abilities beyond the normal effect of beast shape II. Each major form details the abilities the shifter gains with that major form and at what level; she gains these instead of the form abilities from beast shape II, but she still gains beast shape II abilities that are size dependent. ^shifter-wild-shape

A shifter loses her ability to speak while in animal form because she is limited to the sounds that a normal, untrained animal of that form can make, but she can communicate with other animals of the same general grouping as her form. She can also communicate in nonverbal ways with allies.

A shifter can use wild shape for a number of hours each day equal to her shifter level + her Wisdom modifier. It need not be consecutive but must be spent in 1 hour increments. For abilities that function based on “uses of wild shape,” each hour of wild shape counts as a use.

A shifter can take feats and other abilities that require wild shape; for the purpose of qualifying for prerequisites, her effective druid level (as for the druid’s [[rangoric-srd/classes/Druid#^druid-wild-shape|wild shape]]) is equal to her shifter level.

**Trackless Step (Ex)**: At 5th level, a shifter gains the druid’s [[rangoric-srd/classes/Druid#^druid-trackless-step|trackless step]]. ^shifter-trackless-step

**Shifter’s Fury (Ex)**: At 6th level, a shifter gains the ability to make several ferocious attacks with the same natural weapon. Instead of attacking with all her natural weapons, the shifter can choose a single natural weapon and make a full attack with that natural weapon, gaining a second iterative attack at a –5 as if it was a manufactured weapon. When she does so, all her other natural attacks count as secondary attacks and don’t benefit from [[rangoric-srd/classes/Shifter#^shifter-claws|shifter claws]]. At 11th level, she gains a third iterative attack at a –10 and at 16th level, she gains a fourth iterative attack at –15. ^shifter-fury

**Chimeric Aspect (Su)**: At 9th level, when a shifter uses her [[rangoric-srd/classes/Shifter#^shifter-aspect|shifter aspect]] ability to take on a minor form, she can choose two aspects and assume the minor form of each aspect. ^shifter-chimeric-aspect

**Greater Chimeric Aspect (Su)**: At 14th level, when a shifter uses her [[rangoric-srd/classes/Shifter#^shifter-aspect|shifter aspect]] ability to take on a minor form, she can choose up to three aspects and assume the minor form of each aspect. ^shifter-greater-chimeric-aspect

**A Thousand Faces (Su)**: At 18th level, a shifter gains the druid’s [[rangoric-srd/classes/Druid#^druid-a-thousand-faces|a thousand faces]]. ^shifter-a-thousand-faces

**Timeless Body (Ex)**: At 18th level, a shifter gains the druid’s [[rangoric-srd/classes/Druid#^druid-timeless-body|timeless body]]. ^shifter-timeless-body

**Final Aspect (Su)**: At 20th level, a shifter gains access to a fifth aspect, and when she uses [[rangoric-srd/classes/Shifter#^shifter-aspect|shifter aspect]], she can assume the minor forms of all her aspects and the shifter can use her major and minor forms at will. ^shifter-final-aspect
