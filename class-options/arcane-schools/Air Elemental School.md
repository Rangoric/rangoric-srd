---
srd-type: "class-option"
section: "Class Options"
option-type: "arcane-school"
class: ["Wizard"]
school-type: "elemental"
tags: [option-type/arcane-school]
status: draft
pi-review: 2026-11-07
cards:
  - id: air-elemental-school
    name: "Air Elemental School"
    tags: [option-type/arcane-school]
    on: Wizard School Slots
    type: base
    magnitude: 1
    decks:
      - id: air-elemental-school-powers
        name: "School Powers"
        cards: [air-air-supremacy, air-lightning-flash]
      - id: air-elemental-school-opposition
        name: "Opposition School"
        cards: [opposition-school-earth]
      - id: air-elemental-school-power-8
        name: "School Power"
        capacity:
          - tag: arcane-school-power/cyclone
            value: query-wizard-school-power-8
  - id: air-air-supremacy
    name: "Air Supremacy"
    tags: [arcane-school-power]
    effects:
      - on: Acrobatics to fly
        type: enhancement
        magnitude: 2
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 1
      - on: Acrobatics to fly
        type: enhancement
        magnitude: 3
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 5
      - on: Acrobatics to fly
        type: enhancement
        magnitude: 4
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 10
      - on: Acrobatics to fly
        type: enhancement
        magnitude: 5
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 15
      - on: Acrobatics to fly
        type: enhancement
        magnitude: 6
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 20
      - on: Acrobatics to fly Natural 20
        type: base
        magnitude: 1
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 20
  - id: air-lightning-flash
    name: "Lightning Flash"
    tags: [arcane-school-power, action]
    action-type: standard
    target: area
    scalars:
      - id: uses-spent
        max: query-arcane-school-power-uses
    do:
      - id: dice
        roll: 1
        die-sides: 6
        add-query: query-arcane-school-half-level
        damage-types: electricity
      - id: reflex
        attack-defense: query-reflex
        attack-query: query-arcane-school-power-attack
      - id: rounds # the rounds each creature it hits is dazzled, rolled once
        roll: 1
        die-sides: 4
    apply:
      - damage: dice
        half-on-miss: reflex
      - add-card: air-lightning-flash-dazzled # dazzled for 1d4 rounds: a miss negates it
        deck: penalties
        on-hit: reflex
        scalars:
          duration-remaining: rounds
    recoil:
      - spend: uses-spent
  - id: air-lightning-flash-dazzled
    name: "Lightning Flash (Dazzled)"
    base: dazzled
    scalars:
      - id: duration-remaining
    each-round:
      - count-down: duration-remaining
  - id: air-cyclone
    name: "Cyclone"
    tags: [arcane-school-power, arcane-school-power/cyclone]
    scalars:
      - id: rounds-spent
        max: query-arcane-school-level
---

# Air Elemental School

_An [[rangoric-srd/classes/Wizard#^wizard-elemental-schools|elemental school]]._

The air elementalist uses the forces of the wind, sky, clouds, and lightning to confuse and destroy his foes, all while flying through the air with ease.

**Opposed element**: [[rangoric-srd/class-options/arcane-schools/Earth Elemental School|earth]] (the opposition school; see [[rangoric-srd/classes/Wizard#^wizard-elemental-schools|elemental schools]]).

**Air Supremacy (Su)**: You gain a +2 enhancement bonus on [[rangoric-srd/skills/Acrobatics|Acrobatics]] checks to fly. This bonus increases by +1 for every five wizard levels you possess. In addition, you can cast [[rangoric-srd/spells/Feather Fall|feather fall]] on yourself at will. At 5th level, you can cast [[rangoric-srd/spells/Levitate|levitate]] on yourself at will. At 10th level, you can cast [[rangoric-srd/spells/Fly|fly]] on yourself at will. At 20th level, whenever you make a [[rangoric-srd/skills/Acrobatics|Acrobatics]] check to fly, assume the roll resulted in a natural 20.

**Lightning Flash (Su)**: As a standard action, you can unleash a flash of electricity. This flash deals 1d6 points of electricity damage + 1 point for every two wizard levels you possess to all creatures within 5 feet of you and dazzles them for 1d4 rounds. It attacks their Reflex, and a miss negates the dazzled effect and halves the damage. Its attack bonus is equal to 1/2 your wizard level + your Intelligence modifier. You can use this ability a number of times per day equal to 3 + your Intelligence modifier.

**Cyclone (Su)**: At 8th level, you can create a vortex of turbulent wind around yourself as a standard action. This vortex has a radius of up to 10 feet and a maximum height of 10 feet per wizard level you possess. Any ranged attack passing through this vortex automatically misses. Any flying creature moving through the vortex must make a [[rangoric-srd/skills/Acrobatics|Acrobatics]] check to fly or immediately fall from the sky, taking falling damage (the creature cannot make a [[rangoric-srd/skills/Acrobatics|Acrobatics]] check to fly to reduce or negate this damage). Creatures on the ground cannot pass through the vortex without first making a Strength check. The DC of this check is equal to 10 + your caster level. The vortex is faintly visible and can be spotted with a DC 15 Perception skill check. You can use this ability for a number of rounds per day equal to your wizard level. These rounds do not need to be consecutive.

**Air Elementalist Wizard Spells**: 0—_[[rangoric-srd/spells/Message|message]]_; 1—_[[rangoric-srd/spells/Air Bubble|air bubble]]_, _[[rangoric-srd/spells/Alter Winds|alter winds]]_, _[[rangoric-srd/spells/Feather Fall|feather fall]]_, _[[rangoric-srd/spells/Gentle Breeze|gentle breeze]]_, _[[rangoric-srd/spells/Shocking Grasp|shocking grasp]]_, _[[rangoric-srd/spells/Windy Escape|windy escape]]_; 2—_[[rangoric-srd/spells/Aggressive Thundercloud|aggressive thundercloud]]_, _[[rangoric-srd/spells/Elemental Speech|elemental speech]]_, _[[rangoric-srd/spells/Elemental Touch|elemental touch]]_, _[[rangoric-srd/spells/Glide|glide]]_, _[[rangoric-srd/spells/Gust of Wind|gust of wind]]_, _[[rangoric-srd/spells/Gusting Sphere|gusting sphere]]_, _[[rangoric-srd/spells/Levitate|levitate]]_, _[[rangoric-srd/spells/Resist Energy|resist energy]]_, _[[rangoric-srd/spells/Summon Monster II|summon monster ii]]_, _[[rangoric-srd/spells/Whispering Wind|whispering wind]]_; 3—_[[rangoric-srd/spells/Air Geyser|air geyser]]_, _[[rangoric-srd/spells/Cloak of Winds|cloak of winds]]_, _[[rangoric-srd/spells/Draconic Reservoir|draconic reservoir]]_, _[[rangoric-srd/spells/Elemental Aura|elemental aura]]_, _[[rangoric-srd/spells/Fly|fly]]_, _[[rangoric-srd/spells/Gaseous Form|gaseous form]]_, _[[rangoric-srd/spells/Hostile Levitation|hostile levitation]]_, _[[rangoric-srd/spells/Lightning Bolt|lightning bolt]]_, _[[rangoric-srd/spells/Protection from Energy|protection from energy]]_, _[[rangoric-srd/spells/Resist Energy, Communal|resist energy, communal]]_, _[[rangoric-srd/spells/Wind Wall|wind wall]]_; 4—_[[rangoric-srd/spells/Absorbing Inhalation|absorbing inhalation]]_, _[[rangoric-srd/spells/Aggressive Thundercloud, Greater|aggressive thundercloud, greater]]_, _[[rangoric-srd/spells/Ball Lightning|ball lightning]]_, _[[rangoric-srd/spells/Cloud Shape|cloud shape]]_, _[[rangoric-srd/spells/Detonate|detonate]]_, _[[rangoric-srd/spells/Dragon’s Breath|dragon's breath]]_, _[[rangoric-srd/spells/Elemental Body I|elemental body i]]_, _[[rangoric-srd/spells/Miasmatic Form|miasmatic form]]_, _[[rangoric-srd/spells/Protection from Energy, Communal|protection from energy, communal]]_, _[[rangoric-srd/spells/River of Wind|river of wind]]_, _[[rangoric-srd/spells/Shout|shout]]_, _[[rangoric-srd/spells/Summon Monster IV|summon monster iv]]_; 5—_[[rangoric-srd/spells/Elemental Body II|elemental body ii]]_, _[[rangoric-srd/spells/Fickle Winds|fickle winds]]_, _[[rangoric-srd/spells/Lightning Arc|lightning arc]]_, _[[rangoric-srd/spells/Overland Flight|overland flight]]_, _[[rangoric-srd/spells/Planar Adaptation|planar adaptation]]_, _[[rangoric-srd/spells/Planar Binding, Lesser|planar binding, lesser]]_, _[[rangoric-srd/spells/Suffocation|suffocation]]_, _[[rangoric-srd/spells/Summon Monster V|summon monster v]]_, _[[rangoric-srd/spells/Wind Blades|wind blades]]_; 6—_[[rangoric-srd/spells/Chain Lightning|chain lightning]]_, _[[rangoric-srd/spells/Elemental Body III|elemental body iii]]_, _[[rangoric-srd/spells/Path of the Winds|path of the winds]]_, _[[rangoric-srd/spells/Planar Binding|planar binding]]_, _[[rangoric-srd/spells/Sirocco|sirocco]]_, _[[rangoric-srd/spells/Summon Monster VI|summon monster vi]]_; 7—_[[rangoric-srd/spells/Control Weather|control weather]]_, _[[rangoric-srd/spells/Elemental Body IV|elemental body iv]]_, _[[rangoric-srd/spells/Fly, Mass|fly, mass]]_, _[[rangoric-srd/spells/Planar Adaptation, Mass|planar adaptation, mass]]_, _[[rangoric-srd/spells/Scouring Winds|scouring winds]]_, _[[rangoric-srd/spells/Summon Monster VII|summon monster vii]]_; 8—_[[rangoric-srd/spells/Planar Binding, Greater|planar binding, greater]]_, _[[rangoric-srd/spells/Shout, Greater|shout, greater]]_, _[[rangoric-srd/spells/Stormbolts|stormbolts]]_, _[[rangoric-srd/spells/Summon Monster VIII|summon monster viii]]_; 9—_[[rangoric-srd/spells/Gate|gate]]_, _[[rangoric-srd/spells/Ride the Lightning|ride the lightning]]_, _[[rangoric-srd/spells/Suffocation, Mass|suffocation, mass]]_, _[[rangoric-srd/spells/Winds of Vengeance|winds of vengeance]]_.
