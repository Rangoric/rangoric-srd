---
srd-type: "ancestry"
section: "Ancestries"
status: draft
pi-review: 2026-11-10
kind: "Fey"
ability-scores: "+2 Dex, +2 Cha, –2 Wis, –2 Str"
size: "By its traits"
speed: "By its size"
image: "[[rangoric-art/pictures/ancestry-faerie.png]]"
cssclasses: [srd-card, srd-ancestry]
cards:
  - id: faerie
    name: "Faerie"
    tags: [ancestry]
    size: medium
    creature-type: fey
    effects:
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-aquan
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-auran
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-terran
    decks:
      - id: ancestry-traits
        name: "Ancestry Traits"
        capacity:
          - tag: ancestry-slot/faerie-base-speed
            value: 1
          - tag: ancestry-slot/faerie-dexterity
            value: 1
          - tag: ancestry-slot/faerie-charisma
            value: 1
          - tag: ancestry-slot/faerie-wisdom
            value: 1
          - tag: ancestry-slot/faerie-strength
            value: 1
          - tag: ancestry-slot/low-light-vision
            value: 1
          - tag: ancestry-slot/faerie-fey-blood
            value: 1
          - tag: ancestry-slot/faerie-weapon-familiarity
            value: 1
          - tag: ancestry-slot/faerie-ageless
            value: 1
          - tag: ancestry-slot/faerie-faerie-traits
            value: 1
          - tag: ancestry-slot/faerie-languages
            value: 1
        cards: [faerie-base-speed, faerie-dexterity, faerie-charisma, faerie-wisdom, faerie-strength, low-light-vision, faerie-fey-blood, faerie-weapon-familiarity, faerie-ageless, faerie-faerie-traits, faerie-languages]
      - id: faerie-traits # the traits the faerie is built from; their ECL is its level adjustment
        name: "Faerie Traits"
        capacity:
          - tag: faerie-trait
            value: unlimited
  - id: faerie-base-speed
    name: "Base Speed 30 ft. (20 ft. Small or Tiny)"
    tags: [ancestry-slot/faerie-base-speed]
    effects:
      - on: Speed
        type: base
        magnitude: 20
      - on: Speed # 30ft for Medium and Large faeries
        type: base
        magnitude: 30
        conditional-when-query: query-size-medium-or-larger
  - id: faerie-dexterity
    name: "Faerie Dexterity +2"
    tags: [ancestry-slot/faerie-dexterity]
    on: Dexterity
    type: ancestry
    magnitude: 2
  - id: faerie-charisma
    name: "Faerie Charisma +2"
    tags: [ancestry-slot/faerie-charisma]
    on: Charisma
    type: ancestry
    magnitude: 2
  - id: faerie-wisdom
    name: "Faerie Wisdom -2"
    tags: [ancestry-slot/faerie-wisdom]
    on: Wisdom
    type: ancestry
    magnitude: -2
  - id: faerie-strength
    name: "Faerie Strength -2"
    tags: [ancestry-slot/faerie-strength]
    on: Strength
    type: ancestry
    magnitude: -2
  - id: faerie-fey-blood
    name: "Fey Blood"
    tags: [ancestry-slot/faerie-fey-blood]
  - id: faerie-weapon-familiarity
    name: "Weapon Familiarity"
    tags: [ancestry-slot/faerie-weapon-familiarity]
    effects:
      - on: Proficient
        type: base
        magnitude: 1
        for: short-sword
      - on: Proficient
        type: base
        magnitude: 1
        for: shortbow
  - id: faerie-ageless
    name: "Ageless"
    tags: [ancestry-slot/faerie-ageless]
  - id: faerie-faerie-traits
    name: "Faerie Traits"
    tags: [ancestry-slot/faerie-faerie-traits]
    decks:
      - id: later-faerie-traits # picked from 3rd level; their ECL is paid from the room, not the level adjustment
        name: "Later Faerie Traits"
        capacity:
          - tag: faerie-trait
            value: query-faerie-later-trait-room-every-3
  - id: faerie-languages
    name: "Languages"
    tags: [ancestry-slot/faerie-languages]
    decks:
      - id: languages
        name: "Languages"
        cards: [language-common, language-fae, language-sylvan]
  - id: faerie-antennae
    name: "Antennae"
    tags: [faerie-trait, unique]
    uses: 1 # ECL +0.25
    on: Perception to notice a corporeal creature
    type: ancestry
    magnitude: 4
  - id: faerie-body-snake-like
    name: "Body, Snake-Like"
    tags: [faerie-trait, faerie-part/legs, unique]
    uses: 3 # ECL +0.75
    prerequisites:
      - query: query-faerie-part # one pair of legs, or a snake-like body, built or later
        query-params:
          part: faerie-part/legs
        maximum: 0
    effects:
      - on: Speed
        type: base
        magnitude: 30
      - on: AC
        type: natural-armor
        magnitude: 3
  - id: faerie-body-unusual
    name: "Body, Unusual"
    tags: [faerie-trait, unique]
    uses: 1 # ECL +0.25
    settable-values: [uses] # +0.25 to +1 ECL, at the GM's discretion
  - id: faerie-claws
    name: "Claws"
    tags: [faerie-trait, faerie-part/claws, unique]
    uses: 2 # ECL +0.5
    prerequisites:
      - query: query-faerie-part # one set of claws, built or later
        query-params:
          part: faerie-part/claws
        maximum: 0
    effects:
      - on: Base Damage # claws a feature grows on these hands keep these dice when they are better
        die-count: 1
        die-sides: 6
        for-tags: grown-claw-attack
    decks:
      - id: natural-weapons
        name: "Natural Weapons"
        cards: [faerie-claw, faerie-claw-second]
  - id: faerie-claw
    base: claw
    name: "Claw"
    counts-as: claw
    die-sides: 6
  - id: faerie-claw-second
    base: claw-second
    name: "Claw (second)"
    die-sides: 6
    applies-when-query: query-faerie-second-claw
  - id: faerie-claws-retractable
    name: "Claws, Retractable"
    tags: [faerie-trait, faerie-part/claws, unique]
    uses: 2 # ECL +0.5
    prerequisites:
      - query: query-faerie-part # one set of claws, built or later
        query-params:
          part: faerie-part/claws
        maximum: 0
    decks:
      - id: natural-weapons
        name: "Natural Weapons"
        cards: [claw, faerie-claw-retractable-second]
  - id: faerie-claw-retractable-second
    base: claw-second
    name: "Claw (second)"
    applies-when-query: query-faerie-second-claw
  - id: query-faerie-second-claw
    name: "Second Faerie Claw"
    tags: [query]
    steps:
      - add-query: query-multiattack
      - multiply-query: query-claws-not-grown
  - id: faerie-ears-long
    name: "Ears, Long"
    tags: [faerie-trait, unique]
    uses: 1 # ECL +0.25
    on: Perception to hear
    type: ancestry
    magnitude: 4
  - id: faerie-eyes-big
    name: "Eyes, Big"
    tags: [faerie-trait, faerie-part/eyes, unique]
    uses: 1 # ECL +0.25
    prerequisites:
      - query: query-faerie-part # one kind of eyes, built or later
        query-params:
          part: faerie-part/eyes
        maximum: 0
    on: Perception to see
    type: ancestry
    magnitude: 1
  - id: faerie-eyes-dark
    name: "Eyes, Dark"
    tags: [faerie-trait, faerie-part/eyes, unique]
    uses: 1 # ECL +0.25
    prerequisites:
      - query: query-faerie-part # one kind of eyes, built or later
        query-params:
          part: faerie-part/eyes
        maximum: 0
    decks:
      - id: faerie-eyes-dark-vision
        name: "Darkvision"
        cards: [darkvision]
  - id: faerie-eyes-distance
    name: "Eyes, Distance"
    tags: [faerie-trait, faerie-part/eyes, unique]
    uses: 1 # ECL +0.25
    prerequisites:
      - query: query-faerie-part # one kind of eyes, built or later
        query-params:
          part: faerie-part/eyes
        maximum: 0
  - id: faerie-fangs
    name: "Fangs"
    tags: [faerie-trait, faerie-part/fangs, unique]
    uses: 1 # ECL +0.25
    prerequisites:
      - query: query-faerie-part # one set of fangs, built or later
        query-params:
          part: faerie-part/fangs
        maximum: 0
    decks:
      - id: natural-weapons
        name: "Natural Weapons"
        cards: [faerie-bite]
  - id: faerie-bite
    base: bite
    name: "Bite"
    counts-as: bite
    die-sides: 4
  - id: faerie-fangs-drugged
    name: "Fangs, Drugged"
    tags: [faerie-trait, faerie-part/fangs, unique]
    uses: 2 # ECL +0.5
    prerequisites:
      - query: query-faerie-part # one set of fangs, built or later
        query-params:
          part: faerie-part/fangs
        maximum: 0
    decks:
      - id: natural-weapons
        name: "Natural Weapons"
        cards: [faerie-bite]
  - id: faerie-fangs-poisoned
    name: "Fangs, Poisoned"
    tags: [faerie-trait, faerie-part/fangs, unique]
    uses: 3 # ECL +0.75
    prerequisites:
      - query: query-faerie-part # one set of fangs, built or later
        query-params:
          part: faerie-part/fangs
        maximum: 0
    decks:
      - id: natural-weapons
        name: "Natural Weapons"
        cards: [faerie-bite-poisoned]
  - id: faerie-bite-poisoned # `faerie-bite` with actions of its own, which hand the poison on
    base: natural-weapon-with-own-actions
    name: "Bite"
    tags: [natural-weapon/bite]
    counts-as: bite
    die-count: 1
    die-sides: 4
    damage-types: [bludgeoning, piercing, slashing]
    effects:
      - on: Proficient
        type: base
        magnitude: 1
        for-tags: natural-weapon/bite
    applies-when-query: query-own-bite-kept
    decks:
      - id: actions
        name: "Actions"
        cards: [faerie-bite-poisoned-attack, faerie-bite-poisoned-attack-of-opportunity, action-natural-stand-still, faerie-bite-poisoned-charge, faerie-bite-poisoned-restricted-charge]
  - id: faerie-bite-poisoned-attack
    base: action-natural-attack
    do:
      - id: hit
        attack: holder
        threat-query: query-weapon-threat
        multiplier-query: query-weapon-multiplier
        confirm-query: query-weapon-automatic-confirmation
        hands-query: query-weapon-hands
        nonlethal-query: query-weapon-nonlethal
      - id: poison # an injury poison: only once the bite has dealt damage, which adds nothing to it
        attack-defense: query-fortitude
        damage-of: hit
        adds-damage: false
        attack-query: query-faerie-fangs-poison-attack
    apply:
      - damage: hit
      - add-card: faerie-fangs-poison-dose # one more dose, in the poison he has already; without it, nothing
        of: faerie-fangs-poison
        deck: doses
        on-hit: poison
        prerequisites:
          - query: query-immune-to-poison
            maximum: 0
          - query: query-card-by-id # immune to her own poison
            query-params:
              id: faerie-fangs-poisoned
            maximum: 0
      - add-card: faerie-fangs-poison # unique: nothing to one who has it
        deck: penalties
        on-hit: poison
        prerequisites:
          - query: query-immune-to-poison
            maximum: 0
          - query: query-card-by-id
            query-params:
              id: faerie-fangs-poisoned
            maximum: 0
      - remove-card: feinted # a feint is used up by the next melee attack at the target, hit or miss (combat/Combat Special Attacks, Feint)
        prerequisites:
          - query: query-weapon-melee-not-maneuver
            about: hit
            minimum: 1
  - id: faerie-bite-poisoned-attack-of-opportunity
    base: action-natural-attack-of-opportunity
    do:
      - id: hit
        attack: holder
        threat-query: query-weapon-threat
        multiplier-query: query-weapon-multiplier
        confirm-query: query-weapon-automatic-confirmation
        hands-query: query-weapon-hands
        nonlethal-query: query-weapon-nonlethal
      - id: poison # an injury poison: only once the bite has dealt damage, which adds nothing to it
        attack-defense: query-fortitude
        damage-of: hit
        adds-damage: false
        attack-query: query-faerie-fangs-poison-attack
    apply:
      - damage: hit
      - add-card: pilam-in-shield # never a bite's: the Recoil it shares with every attack of opportunity names it, so the Apply must
        deck: penalties
        on-hit: hit
        when: critical
        prerequisites:
          - query: query-weapon-lodges-in-shield-on-critical
            about: hit
            minimum: 1
          - query: query-shield
            minimum: 1
      - add-card: faerie-fangs-poison-dose # one more dose, in the poison he has already; without it, nothing
        of: faerie-fangs-poison
        deck: doses
        on-hit: poison
        prerequisites:
          - query: query-immune-to-poison
            maximum: 0
          - query: query-card-by-id # immune to her own poison
            query-params:
              id: faerie-fangs-poisoned
            maximum: 0
      - add-card: faerie-fangs-poison # unique: nothing to one who has it
        deck: penalties
        on-hit: poison
        prerequisites:
          - query: query-immune-to-poison
            maximum: 0
          - query: query-card-by-id
            query-params:
              id: faerie-fangs-poisoned
            maximum: 0
      - remove-card: feinted # a feint is used up by the next melee attack at the target, hit or miss (combat/Combat Special Attacks, Feint)
        prerequisites:
          - query: query-weapon-melee-not-maneuver
            about: hit
            minimum: 1
  - id: faerie-bite-poisoned-charge
    base: action-natural-charge
    do:
      - id: hit
        attack: holder
        threat-query: query-weapon-threat
        multiplier-query: query-weapon-multiplier
        confirm-query: query-weapon-automatic-confirmation
        hands-query: query-weapon-hands
        nonlethal-query: query-weapon-nonlethal
      - id: poison # an injury poison: only once the bite has dealt damage, which adds nothing to it
        attack-defense: query-fortitude
        damage-of: hit
        adds-damage: false
        attack-query: query-faerie-fangs-poison-attack
    apply:
      - damage: hit
      - add-card: faerie-fangs-poison-dose # one more dose, in the poison he has already; without it, nothing
        of: faerie-fangs-poison
        deck: doses
        on-hit: poison
        prerequisites:
          - query: query-immune-to-poison
            maximum: 0
          - query: query-card-by-id # immune to her own poison
            query-params:
              id: faerie-fangs-poisoned
            maximum: 0
      - add-card: faerie-fangs-poison # unique: nothing to one who has it
        deck: penalties
        on-hit: poison
        prerequisites:
          - query: query-immune-to-poison
            maximum: 0
          - query: query-card-by-id
            query-params:
              id: faerie-fangs-poisoned
            maximum: 0
      - remove-card: feinted # a feint is used up by the next melee attack at the target, hit or miss (combat/Combat Special Attacks, Feint)
        prerequisites:
          - query: query-weapon-melee-not-maneuver
            about: hit
            minimum: 1
  - id: faerie-bite-poisoned-restricted-charge
    base: faerie-bite-poisoned-charge
    name: "Charge (Restricted, Natural Attack)"
    action-type: standard
    moves: query-sprinting-speed
  - id: faerie-fangs-poison # on the one it poisoned: frequency 1/minute for 2 minutes, 1d4 Str and 1d3 Wis damage, cure 1 miss; the game takes its attack for him at the start of his turn
    name: "Faerie Fang Poison"
    tags: [action, taken-at-turn-start, penalty, affliction-type/poison, unique]
    target: self
    scalars:
      - id: attacks-left
        start: 2
    actor-prerequisites:
      - query: query-card-by-id # not until the minute is over
        query-params:
          id: faerie-fangs-poison-wait
        maximum: 0
    do:
      - id: attack
        attack-defense: query-fortitude
        attack-query: query-faerie-fangs-poison-attack
      - id: strength
        roll: 1
        die-sides: 4
      - id: wisdom
        roll: 1
        die-sides: 3
    apply: # the attack doesn't ask again whether he is immune to poison, only the damage does: immunity that lasts a while (a bloodrage's) keeps it off him and doesn't cure him
      - add-card: ability-damage-strength
        deck: penalties
        on-hit: attack
        scalars:
          points: strength
        prerequisites:
          - query: query-immune-to-poison
            maximum: 0
      - add-card: ability-damage-wisdom
        deck: penalties
        on-hit: attack
        scalars:
          points: wisdom
        prerequisites:
          - query: query-immune-to-poison
            maximum: 0
    recoil:
      - remove-card: faerie-fangs-poison # cured, every dose with it
        on-miss: attack
      - add-card: faerie-fangs-poison-wait # before the count, which may take the poison and all in it away
        of: faerie-fangs-poison
        deck: wait
        on-hit: attack
      - count-down: attacks-left
        on-hit: attack
        prerequisites:
          - query: query-card-by-id
            query-params:
              id: faerie-fangs-poison-longer
            maximum: 0
      - remove-card: faerie-fangs-poison-longer # the attacks later doses add are used up before the first dose's
        on-hit: attack
    decks:
      - id: wait
        name: "Until It Attacks"
        capacity: 1
        cards: [faerie-fangs-poison-wait]
      - id: doses
        name: "More Doses"
        capacity: unlimited
  - id: faerie-fangs-poison-wait # 1 minute
    name: "Faerie Fang Poison (waiting)"
    scalars:
      - id: duration-remaining
        start: 10
    each-round:
      - count-down: duration-remaining
  - id: faerie-fangs-poison-dose # each one after the first: +2 on its attacks, and half as long again
    name: "Faerie Fang Poison (dose)"
    decks:
      - id: longer
        name: "Longer"
        cards: [faerie-fangs-poison-longer]
  - id: faerie-fangs-poison-longer # half of 2 minutes is one more attack
    name: "Faerie Fang Poison (one more attack)"
  - id: query-faerie-fangs-poison-attack # +4, and +2 for each dose after the first on the character asked: on the bite the faerie, who can't be poisoned by it
    name: "Faerie Fang Poison Attack"
    tags: [query]
    steps:
      - count-cards-by-template: faerie-fangs-poison-dose
      - multiply: 2
      - add: 4
  - id: faerie-horns-blunt
    name: "Horns, Blunt"
    tags: [faerie-trait, faerie-part/horns, unique]
    uses: 2 # ECL +0.5
    prerequisites:
      - query: query-faerie-part # one pair of horns, built or later
        query-params:
          part: faerie-part/horns
        maximum: 0
    effects:
      - on: Base Damage # an aspect's gore in this one's place keeps these dice when they are better
        die-count: 1
        die-sides: 6
        for-tags: [shifter-alternate, natural-weapon/gore]
    decks:
      - id: natural-weapons
        name: "Natural Weapons"
        cards: [faerie-gore-blunt]
  - id: faerie-gore-blunt
    base: gore
    name: "Gore"
    counts-as: gore
    damage-types: [bludgeoning]
  - id: faerie-horns-sharp
    name: "Horns, Sharp"
    tags: [faerie-trait, faerie-part/horns, unique]
    uses: 2 # ECL +0.5
    prerequisites:
      - query: query-faerie-part # one pair of horns, built or later
        query-params:
          part: faerie-part/horns
        maximum: 0
    effects:
      - on: Base Damage # an aspect's gore in this one's place keeps these dice when they are better
        die-count: 1
        die-sides: 6
        for-tags: [shifter-alternate, natural-weapon/gore]
    decks:
      - id: natural-weapons
        name: "Natural Weapons"
        cards: [gore]
  - id: faerie-legs-goat
    name: "Legs, Goat"
    tags: [faerie-trait, faerie-part/legs, unique]
    uses: 3 # ECL +0.75
    prerequisites:
      - query: query-size-steps # size Small and bigger
        minimum: -1
      - query: query-faerie-part # one pair of legs, or a snake-like body, built or later
        query-params:
          part: faerie-part/legs
        maximum: 0
    decks:
      - id: faerie-legs-goat-feats
        name: "Feats"
        granted: true
        cards: [run, dodge]
    effects:
      - on: Speed
        type: base
        magnitude: 40
      - on: Stealth to move silently
        type: ancestry
        magnitude: 4
  - id: faerie-legs-grasshopper
    name: "Legs, Grasshopper"
    tags: [faerie-trait, faerie-part/legs, unique]
    uses: 1 # ECL +0.25
    prerequisites:
      - query: query-size-tiny-or-smaller # size Tiny and smaller
        minimum: 1
      - query: query-faerie-part # one pair of legs, or a snake-like body, built or later
        query-params:
          part: faerie-part/legs
        maximum: 0
    effects:
      - on: Always Running Start
        type: base
        magnitude: 1
      - on: Initiative
        type: ancestry
        magnitude: 1
  - id: faerie-nose-long
    name: "Nose, Long"
    tags: [faerie-trait, unique]
    uses: 1 # ECL +0.25
    on: Perception to smell
    type: ancestry
    magnitude: 4
  - id: faerie-size-large
    name: "Size, Large"
    tags: [faerie-trait, faerie-size, unique]
    uses: 2 # ECL +0.5
    size: large # AC and attack -1 come from the size modifier
    prerequisites:
      - query: query-size-steps # taken only while Medium: one size trait, never on a Small sprite or bogie
        minimum: 0
      - query: query-size-steps
        maximum: 0
    effects:
      - on: Strength
        type: ancestry
        magnitude: 1
      - on: Constitution
        type: ancestry
        magnitude: 1
      - on: Dexterity
        type: ancestry
        magnitude: -1
  - id: faerie-size-small
    name: "Size, Small"
    tags: [faerie-trait, faerie-size, unique]
    uses: 1 # ECL +0.25
    size: small # AC and attack +1 come from the size modifier
    prerequisites:
      - query: query-size-steps # taken only while Medium: one size trait, never on a Small sprite or bogie
        minimum: 0
      - query: query-size-steps
        maximum: 0
    effects:
      - on: Dexterity
        type: ancestry
        magnitude: 2
      - on: Strength
        type: ancestry
        magnitude: -2
  - id: faerie-size-tiny
    name: "Size, Tiny"
    tags: [faerie-trait, faerie-size, unique]
    uses: 3 # ECL +0.75
    size: tiny # AC and attack +2 come from the size modifier
    prerequisites:
      - query: query-size-steps # taken only while Medium: one size trait, never on a Small sprite or bogie
        minimum: 0
      - query: query-size-steps
        maximum: 0
      - query: query-card-by-id # goat legs need size Small and bigger
        query-params:
          id: faerie-legs-goat
        maximum: 0
    effects:
      - on: Dexterity
        type: ancestry
        magnitude: 4
      - on: Strength
        type: ancestry
        magnitude: -4
  - id: faerie-skin-furred
    name: "Skin, Furred"
    tags: [faerie-trait, faerie-part/skin, unique]
    uses: 2 # ECL +0.5
    prerequisites:
      - query: query-faerie-part # one skin, built or later
        query-params:
          part: faerie-part/skin
        maximum: 0
    effects:
      - on: AC
        type: natural-armor
        magnitude: 2
      - on: cold
        type: resistance
        magnitude: 5
  - id: faerie-skin-leafy
    name: "Skin, Leafy"
    tags: [faerie-trait, faerie-part/skin, unique]
    uses: 1 # ECL +0.25
    prerequisites:
      - query: query-faerie-part # one skin, built or later
        query-params:
          part: faerie-part/skin
        maximum: 0
    on: AC
    type: natural-armor
    magnitude: 2
  - id: faerie-tail
    name: "Tail"
    tags: [faerie-trait, faerie-part/tail, unique]
    uses: 1 # ECL +0.25
    prerequisites:
      - query: query-faerie-part # one tail, built or later
        query-params:
          part: faerie-part/tail
        maximum: 0
    on: Acrobatics to balance
    type: ancestry
    magnitude: 2
  - id: faerie-tail-prehensile
    name: "Tail, Prehensile"
    tags: [faerie-trait, faerie-part/tail, unique]
    uses: 3 # ECL +0.75
    prerequisites:
      - query: query-faerie-part # one tail, built or later
        query-params:
          part: faerie-part/tail
        maximum: 0
    on: Acrobatics to balance
    type: ancestry
    magnitude: 2
  - id: faerie-wings-butterfly
    name: "Wings, Butterfly"
    tags: [faerie-trait, faerie-part/wings, unique]
    uses: 2 # ECL +0.5
    prerequisites:
      - query: query-faerie-part # one pair of wings, built or later
        query-params:
          part: faerie-part/wings
        maximum: 0
    effects:
      - on: Fly Maneuverability # average
        type: base
        magnitude: 0
      - on: Acrobatics
        type: class-skill
        magnitude: 1
  - id: faerie-wings-gossamer
    name: "Wings, Gossamer"
    tags: [faerie-trait, faerie-part/wings, unique]
    uses: 3 # ECL +0.75
    prerequisites:
      - query: query-faerie-part # one pair of wings, built or later
        query-params:
          part: faerie-part/wings
        maximum: 0
    effects:
      - on: Fly Maneuverability # good
        type: base
        magnitude: 4
      - on: Acrobatics
        type: class-skill
        magnitude: 1
  - id: faerie-wings-bat
    name: "Wings, Bat"
    tags: [faerie-trait, faerie-part/wings, unique]
    uses: 3 # ECL +0.75
    prerequisites:
      - query: query-faerie-part # one pair of wings, built or later
        query-params:
          part: faerie-part/wings
        maximum: 0
    effects:
      - on: Fly Maneuverability # perfect
        type: base
        magnitude: 8
      - on: Acrobatics
        type: class-skill
        magnitude: 1
      - on: Charisma
        type: ancestry
        magnitude: -2
  - id: faerie-wings-bird
    name: "Wings, Bird"
    tags: [faerie-trait, faerie-part/wings, unique]
    uses: 3 # ECL +0.75
    prerequisites:
      - query: query-faerie-part # one pair of wings, built or later
        query-params:
          part: faerie-part/wings
        maximum: 0
    effects:
      - on: Fly Maneuverability # perfect
        type: base
        magnitude: 8
      - on: Acrobatics
        type: class-skill
        magnitude: 1
  - id: faerie-wings-furred-flaps
    name: "Wings, Furred Flaps"
    tags: [faerie-trait, faerie-part/wings, unique]
    uses: 2 # ECL +0.5
    prerequisites:
      - query: query-faerie-part # one pair of wings, built or later
        query-params:
          part: faerie-part/wings
        maximum: 0
  - id: query-faerie-part # the faerie traits of one body part (`faerie-part/<part>`)
    name: "Faerie Traits of One Body Part"
    tags: [query]
    params: [part]
    steps:
      - count-cards-by-tags: $part
  - id: query-size-medium-or-larger # 1 while Medium or larger: a faerie's base speed 30 ft.
    name: "Medium or Larger"
    tags: [query]
    steps:
      - add-query: query-size-steps
      - add: 1
      - at-least: 0
      - at-most: 1
  - id: query-faerie-later-traits-from-3rd # 1 from 3rd level
    name: "Faerie Traits from 3rd Level"
    tags: [query]
    steps:
      - add-query: query-character-level
      - subtract: 2
      - at-least: 0
      - at-most: 1
  - id: query-faerie-later-trait-steps-every-3 # 2 at 3rd level, 1 more every three levels after
    name: "Faerie Trait Steps (Every Three Levels)"
    tags: [query]
    steps:
      - add-query: query-character-level
      - add: 3
      - divide: 3
  - id: query-faerie-later-trait-steps-every-4 # 2 at 3rd level, 1 more every four levels after
    name: "Faerie Trait Steps (Every Four Levels)"
    tags: [query]
    steps:
      - add-query: query-character-level
      - add: 5
      - divide: 4
  - id: query-faerie-later-trait-room-every-3 # in quarter ECL: 1 ECL at 3rd level, +1/2 every three levels after
    name: "Later Faerie Traits (Every Three Levels)"
    tags: [query]
    steps:
      - add-query: query-faerie-later-trait-steps-every-3
      - multiply: 2
      - multiply-query: query-faerie-later-traits-from-3rd
  - id: query-faerie-later-trait-room-every-4 # in quarter ECL: 1 ECL at 3rd level, +1/2 every four levels after
    name: "Later Faerie Traits (Every Four Levels)"
    tags: [query]
    steps:
      - add-query: query-faerie-later-trait-steps-every-4
      - multiply: 2
      - multiply-query: query-faerie-later-traits-from-3rd
  - id: query-faerie-later-trait-holders # the four Faerie Traits ancestry traits holding later picks
    name: "Later Faerie Trait Decks"
    tags: [query]
    find:
      - cards-by-template: faerie-faerie-traits
      - cards-by-template: sprite-faerie-traits
      - cards-by-template: feeorin-faerie-traits
      - cards-by-template: bogie-faerie-traits
  - id: query-faerie-later-trait-ecl # quarter ECL of the traits picked later
    name: "Later Faerie Traits ECL"
    tags: [query]
    within: query-faerie-later-trait-holders
    steps:
      - count-uses-by-tags: faerie-trait
  - id: query-faerie-level-adjustment # the ECL of the traits a faerie is built from, added up and rounded up
    name: "Faerie Level Adjustment"
    tags: [query]
    steps:
      - count-uses-by-tags: faerie-trait
      - subtract-query: query-faerie-later-trait-ecl
      - add: 3
      - divide: 4
---

# Faerie

_[[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^fey|Fey]]_

![[rangoric-art/pictures/ancestry-faerie.png|300]]

- **Ability Scores** +2 Dex, +2 Cha, –2 Wis, –2 Str
- **Size** By its traits
- **Speed** By its size

A faerie's size comes from the faerie traits chosen (Medium without a size trait); most faeries are two to five feet tall. Its base speed is 30 ft. for Medium and Large faeries, 20 ft. for Small and Tiny ones, unless a picked trait changes it.

## Ancestry Traits

- **Low-Light Vision**: Faeries have [[rangoric-srd/rules/Special Abilities and Conditions#Low-Light Vision|low-light vision]].
- **Fey Blood**: Faeries have a +1 ancestry bonus on defenses against illusion and enchantment spells and spell-like abilities, which increases by +1 for every four levels they attain (see [[rangoric-srd/ancestries/ancestry-traits/Fey Blood|fey blood]]).
- **Weapon Familiarity**: Given their nature of sneaking about, faeries are adept at using weapons that do not interfere with stealth. Faeries are proficient with the short sword and the shortbow.
- **Ageless**: Faeries do not age like mortals, and cannot die from old age. Upon reaching adulthood by roughly 20 human years, they gain the ability to halt their physical aging at any point. Since the appearances of faeries differ considerably, many halt their aging at a point where they feel most comfortable with their appearance.
- **Faerie Traits**: At 3rd level, a faerie may pick one ECL point’s worth of [[rangoric-srd/ancestries/Faerie#Faerie Traits|faerie traits]] (including spell-like abilities). Every three levels after that, a faerie can select another half ECL point’s worth of traits, or save them to buy more expensive traits later.

**Languages**: [[rangoric-srd/languages/Common|Common]], Fae, Sylvan

**Bonus Languages**: Aquan, Auran, [[rangoric-srd/languages/Terran|Terran]]

Level Adjustment: +X (see [[rangoric-srd/monsters/Monsters as Ancestries#^level-adjustment|level adjustment]]): add up the ECL modifiers of the faerie’s traits and round up to the nearest whole number (see [[rangoric-srd/ancestries/Faerie#Faerie Traits|faerie traits]]).

## Faerie Traits

A faerie is built from the physical characteristics and spell-like abilities below. Its level adjustment is the ECL modifiers of the traits it has, added up and rounded up to the nearest whole number. A faerie that takes no size trait is Medium. Faeries, feeorin, sprites and bogies that pick more faerie traits as they gain levels pick them from these tables; those later traits don’t raise the level adjustment, which already accounts for them. [[rangoric-srd/ancestries/ancestry builder/Building a Faerie|Building a Faerie]] prices them in ancestry points. ^faerie-traits

**Table: Faerie Physical Characteristics**

| Trait               | Game Effect                                                                                                                                                                          | ECL Modifier    |
| ------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | --------------- |
| Antennae            | +4 [[rangoric-srd/skills/Perception\|Perception]] to notice any creature that isn’t incorporeal, even one you can’t see (senses vibrations)                                          | +0.25           |
| Body, snake-like    | Move 30 ft., natural armor +3                                                                                                                                                        | +0.75           |
| Body, Unusual       | Catch-all category for exotic body types (cupid, Peaseblossom, plant-like, etc)                                                                                                      | +0.25 to +1\*\* |
| Claws               | Claw 1d6 (critical 20, x2) (the [[rangoric-srd/feats/Multiattack\|Multiattack]] feat is still required for multiple attacks)                                                         | +0.5            |
| Claws, retractable  | Claw 1d4 (critical 20, x2) (the [[rangoric-srd/feats/Multiattack\|Multiattack]] feat is still required for multiple attacks)                                                         | +0.5            |
| Ears, long          | +4 [[rangoric-srd/skills/Perception\|Perception]] (hearing)                                                                                                                          | +0.25           |
| Eyes, big           | +1 [[rangoric-srd/skills/Perception\|Perception]] (sight), low-light vision 90 ft.                                                                                                   | +0.25           |
| Eyes, dark          | Standard [[rangoric-srd/rules/Special Abilities and Conditions#Darkvision\|darkvision]]\*                                                                                            | +0.25           |
| Eyes, distance      | Doubles the normal range of vision                                                                                                                                                   | +0.25           |
| Fangs               | Bite 1d4 (critical 20, x2)                                                                                                                                                           | +0.25           |
| Fangs, drugged      | Bite 1d4 (critical 20, x2), _[[rangoric-srd/spells/Sleep\|sleep]]_                                                                                                                   | +0.5            |
| Fangs, poisoned     | Bite 1d4 (critical 20, x2), poison (injury; attack +4 vs Fortitude; frequency 1/minute for 2 minutes; initial effect none; secondary effect 1d4 Str and 1d3 Wis damage; cure 1 miss) | +0.75           |
| Horns, blunt        | Gore 1d6 (bludgeoning) (critical 20, x2)                                                                                                                                             | +0.5            |
| Horns, sharp        | Gore 1d6 (critical 20, x2)                                                                                                                                                           | +0.5            |
| Legs, goat          | Speed 40 ft., +4 [[rangoric-srd/skills/Stealth\|Stealth]] (moving silently), [[rangoric-srd/feats/Run\|Run]], [[rangoric-srd/feats/Dodge\|Dodge]] (size Small and bigger)            | +0.75           |
| Legs, grasshopper   | Always counts as having a running start when jumping ([[rangoric-srd/skills/Athletics\|Athletics]]), +1 on initiative checks (size Tiny and smaller)                                 | +0.25           |
| Nose, long          | +4 [[rangoric-srd/skills/Perception\|Perception]] to notice a creature or thing by its smell                                                                                         | +0.25           |
| Size, Large         | -1 AC, -1 attack, +1 Str, +1 Con, -1 Dex                                                                                                                                             | +0.5            |
| Size, Small         | +1 AC, +1 attack, +2 Dex, -2 Str                                                                                                                                                     | +0.25           |
| Size, Tiny          | +2 AC, +2 attack, +4 Dex, -4 Str                                                                                                                                                     | +0.75           |
| Skin, furred        | +2 AC, cold resistance 5 (see [[rangoric-srd/rules/Special Abilities and Conditions#Resistance to Energy\|resistance to energy]])                                                    | +0.5            |
| Skin, leafy         | +2 AC                                                                                                                                                                                | +0.25           |
| Tail                | +2 [[rangoric-srd/skills/Acrobatics\|Acrobatics]] (balance)                                                                                                                          | +0.25           |
| Tail, prehensile    | +2 [[rangoric-srd/skills/Acrobatics\|Acrobatics]] (balance), able to hold objects, additional attack possible                                                                        | +0.75           |
| Wings, butterfly    | Fly 20 ft. (average)                                                                                                                                                                 | +0.5            |
| Wings, gossamer     | Fly 40 ft. (good)                                                                                                                                                                    | +0.75           |
| Wings, bat          | Fly 50 ft. (perfect), −2 Cha                                                                                                                                                         | +0.75           |
| Wings, bird         | Fly 30 ft. (perfect)                                                                                                                                                                 | +0.75           |
| Wings, furred flaps | Glide (average)                                                                                                                                                                      | +0.5            |

\* This is in addition to the faerie’s low-light vision; allow a round to adjust between the two.
\*\* At the GM’s discretion.

**Table: Faerie Spell-Like Abilities**

| Spell-Like Ability                                                                                                                 | Use                | Game Effect                                                                  | ECL Modifier  |
| ---------------------------------------------------------------------------------------------------------------------------------- | ------------------ | ---------------------------------------------------------------------------- | ------------- |
| _[[rangoric-srd/spells/Acid Fog\|acid fog]]_                                                                                       | 1/day              | As spell                                                                     | +1            |
| _[[rangoric-srd/spells/Bad Luck\|bad luck]]_                                                                                       | 3/day (or At will) | As spell                                                                     | +0.25 (or +1) |
| _[[rangoric-srd/spells/Charm Person\|charm person]]_                                                                               | 3/day              | As spell                                                                     | +0.25         |
| _[[rangoric-srd/spells/Cone of Cold\|cone of cold]]_                                                                               | 3/day              | As spell                                                                     | +1            |
| _[[rangoric-srd/spells/Control Water\|control water]]_                                                                             | 3/day              | As spell                                                                     | +1            |
| [[rangoric-srd/rules/Special Abilities and Conditions#Damage Reduction\|Damage reduction]]                                         | Permanent          | DR 5/magic                                                                   | +1            |
| _[[rangoric-srd/spells/Dimension Door\|dimension door]]_                                                                           | 1/day (or 3/day)   | As spell                                                                     | +0.25 (or +1) |
| _[[rangoric-srd/spells/Elemental Swarm\|elemental swarm]]_                                                                         | 1/week             | As spell                                                                     | +1.5          |
| _[[rangoric-srd/spells/Faerie Fire\|faerie fire]]_                                                                                 | 5/day              | As spell                                                                     | +0.25         |
| _[[rangoric-srd/spells/Fear\|fear]]_                                                                                               | 3/day              | As spell                                                                     | +0.75         |
| _[[rangoric-srd/spells/Fly\|fly]]_                                                                                                 | 3/day              | As spell                                                                     | +0.75         |
| _[[rangoric-srd/spells/Fog Cloud\|fog cloud]]_                                                                                     | 3/day              | As spell                                                                     | +0.5          |
| _[[rangoric-srd/spells/Good Luck\|good luck]]_                                                                                     | 3/day (or At will) | As spell                                                                     | +0.25 (or +1) |
| _[[rangoric-srd/spells/Horrid Wilting\|horrid wilting]]_                                                                           | 1/week             | As spell                                                                     | +1.25         |
| _[[rangoric-srd/spells/Ice Storm\|ice storm]]_                                                                                     | 1/day              | As spell                                                                     | +1            |
| _[[rangoric-srd/spells/Invisibility\|invisibility]]_                                                                               | 3/day              | As spell                                                                     | +0.5          |
| _[[rangoric-srd/spells/Invisibility, Greater\|greater invisibility]]_ (improved invisibility)                                      | 3/day              | As spell                                                                     | +1            |
| Natural invisibility                                                                                                               | At will            | As the [[rangoric-srd/monsters/sprites/Pixie\|pixie]]’s greater invisibility | +1.5          |
| _[[rangoric-srd/spells/Irresistible Dance\|irresistible dance]]_                                                                   | 3/day              | As spell                                                                     | +1.5          |
| _[[rangoric-srd/spells/Obscuring Mist\|obscuring mist]]_                                                                           | 5/day              | As spell                                                                     | +0.25         |
| _[[rangoric-srd/spells/Alter Self\|alter self]]_                                                                                   | 3/day (or At will) | As spell                                                                     | +1 (or +2)    |
| _[[rangoric-srd/spells/Shrink Creature\|shrink creature]]_                                                                         | At will            | As spell                                                                     | +0.75         |
| _[[rangoric-srd/spells/Sleep\|sleep]]_                                                                                             | 3/day              | As spell                                                                     | +0.25         |
| _slumber_                                                                                                                          | At will            | As spell                                                                     | +0.75         |
| _[[rangoric-srd/spells/Speak with Animals\|speak with animals]]_ or _[[rangoric-srd/spells/Speak with Plants\|speak with plants]]_ | At will            | As spell                                                                     | +0.5          |
| _[[rangoric-srd/spells/Water Breathing\|water breathing]]_                                                                         | 3/day              | As spell                                                                     | +0.5          |
| _[[rangoric-srd/spells/Water Walk\|water walk]]_                                                                                   | At will            | As spell                                                                     | +0.5          |

Spell-like abilities use a caster level equal to the faerie’s character level.

## Description

Faeries, or “common fey” as mortals often call them, are found on both the mortal planes and in the fey realm. As their colloquial name might suggest, common fey represent the vast majority of fey that mortals regularly encounter. The number of varieties nearly equals their population, since most faeries have some unique combination of abilities setting them apart from others of their kind. Adding to the confusion is the fact that mortal ancestries see many faeries as reflections of their own ancestry. For instance, a faerie may appear taller to a human, where an elven onlooker would perceive longer pointed ears and a slender build, while a dwarf would see a stout frame and a finely braided beard.

Common fey such as dryads or satyrs in the mortal world breed true, retaining the dominant physical and supernatural characteristics of their parents. In the fey realm, this rule does not hold true, and the union of two similar faeries may yield an offspring with dissimilar characteristics. If a faerie and a feeorin shared affections, their offspring could be one of two ancestries—the child would be feeorin if born in the fey realm and faerie if born in mortal realms outside of the fey realm’s magic. A more common union would be that of a faerie and a mortal, with the child born of that coupling being a faerie if born in the fey realm. If born outside the boundaries of the fey realm, the child would be a mortal with the potential to attain the [[rangoric-srd/prestige-classes/Fey-Touched|Fey-touched]] prestige class later in life, due to the faerie blood thinly flowing in his veins.

**Personality:** Faeries are more frivolous and less attentive than their pureblooded cousins. Their emotional range is like that of the feeorin, but mortals would categorize them as childish verging on infantile in their display of happiness or sorrow. When happy, excited, or amused, they are known to joyously frolic about, dancing with each other or the nearest person, animal, or mobile object. They are just as passionate about fey causes, though they lack the attention span of the more sedate feeorin. When angered, they frequently rely on practical jokes or humorous transformations to bring about their vengeance.

**Physical Description:** Faeries range in size from a few inches to nearly ten feet tall, however most are between two to five feet tall. See the faerie traits above.

**Relations:** The lighthearted faeries enjoy the company of all living species at one point or another. This part of their personality, coupled with their childish mannerisms and short attention spans, has earned them a poor reputation among more serious mortals. Feeorin tend to treat them as younger siblings or children to look after.

**Alignment:** As with nearly all typical fey, faeries are chaotic good or chaotic neutral. Chaotic evil faeries tend to not associate with anyone but their own and congregate in shadowy places.

**Faerie Lands:** Common fey find beauty and excitement in everything, and as such, can be found everywhere in every geographic type if one simply knows where and how to look.

**Religion:** Like the feeorin, faeries do not have a specific religion other than that of Nature. They revere and care for all of Mother Nature’s works, wonders, and creatures. Adventuring faeries sometimes worship a nature divinity or a benevolent power associated with one of the more chaotic facets of faeries (i.e. trickery, luck, beasts, etc.). However, any dedication to a single philosophy is frequently given up in favor of another interest or momentary passion (a pretty waterfall, rumors of a 20 pound diamond, etc.).

**Language:** Faeries speak their native tongue of Fae and its parent language Sylvan fluently. Faeries find all ancestries they encounter interesting and worthy of conversation. As a result, they have taken it upon themselves to learn the universal languages of those creatures they might meet—Common for the mortal ancestries, Aquan for the water creatures, the Auran language of airborne creatures, and the coarse and raspy Terran to speak with creatures of the earth.

**Names:** Being more emotional than feeorin, faerie names change often depending on the mood of the faerie, the place they are in, or the people with whom they find themselves. Their names are just as numerous and varied as the faerie form, and tend to change as often as the focus of their limited attention. Some people even believe that faeries can’t remember their names for more than a few days, and instead find another one more attractive to them. Favorite names are usually taken from the things around them that the faeries find pleasing at the moment. Whatever the reason, the names that stay with faeries are usually ones given and used by their daily companions.

**Adventurers:** Faeries adventure for the promise and wonder of something, someone, and someplace new. They are also easily tricked into joining an adventuring group, finding the promise of treasure intriguing (and sparkly) and the danger of combat exhilarating to partake in and sometimes watch.
