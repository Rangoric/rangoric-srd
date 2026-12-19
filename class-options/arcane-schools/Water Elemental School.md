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
  - id: water-elemental-school
    name: "Water Elemental School"
    tags: [option-type/arcane-school]
    on: Wizard School Slots
    type: base
    magnitude: 1
    decks:
      - id: water-elemental-school-powers
        name: "School Powers"
        cards: [water-water-supremacy, water-cold-blast]
      - id: water-elemental-school-opposition
        name: "Opposition School"
        cards: [opposition-school-fire]
      - id: water-elemental-school-power-8
        name: "School Power"
        capacity:
          - tag: arcane-school-power/wave
            value: query-wizard-school-power-8
  - id: water-water-supremacy
    name: "Water Supremacy"
    tags: [arcane-school-power]
    effects:
      - on: Athletics to swim
        type: enhancement
        magnitude: 2
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 1
      - on: Athletics to swim
        type: enhancement
        magnitude: 3
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 5
      - on: Athletics to swim
        type: enhancement
        magnitude: 4
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 10
      - on: Athletics to swim
        type: enhancement
        magnitude: 5
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 15
      - on: Athletics to swim
        type: enhancement
        magnitude: 6
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 20
      - on: Athletics to swim Natural 20
        type: base
        magnitude: 1
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 20
  - id: water-cold-blast
    name: "Cold Blast"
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
        damage-types: cold
      - id: reflex
        attack-defense: query-reflex
        attack-query: query-arcane-school-power-attack
    apply:
      - damage: dice
        half-on-miss: reflex
      - add-card: water-cold-blast-staggered
        deck: penalties
        on-hit: reflex
    recoil:
      - spend: uses-spent
  - id: water-cold-blast-staggered # 1 round
    name: "Cold Blast (Staggered)"
    base: staggered
    scalars:
      - id: duration-remaining
        start: 1
    each-round:
      - count-down: duration-remaining
  - id: water-wave
    name: "Wave"
    tags: [arcane-school-power, arcane-school-power/wave]
    scalars:
      - id: rounds-spent
        max: query-arcane-school-half-level
---

# Water Elemental School

_An [[rangoric-srd/classes/Wizard#^wizard-elemental-schools|elemental school]]._

The water elementalist draws magic from the ocean depths. His power is fluid as well, crushing foes in mighty waves or wearing them down through timeless erosion.

**Opposed element**: [[rangoric-srd/class-options/arcane-schools/Fire Elemental School|fire]] (the opposition school; see [[rangoric-srd/classes/Wizard#^wizard-elemental-schools|elemental schools]]).

**Water Supremacy (Su)**: You gain a +2 enhancement bonus on [[rangoric-srd/skills/Athletics|Athletics]] checks to swim. This bonus increases by +1 for every five wizard levels you possess. In addition, you can hold your breath for a number of rounds equal to four times your Constitution score before you must start making checks to avoid drowning. At 10th level, you gain a swim speed equal to your base speed. At 20th level, whenever you make a Swim skill check, assume the roll resulted in a natural 20.

**Cold Blast (Su)**: As a standard action, you can unleash a blast of freezing cold. This blast deals 1d6 points of cold damage + 1 point for every two wizard levels you possess to all creatures within 5 feet of you and staggers them for 1 round. It attacks their Reflex, and a miss negates the staggered effect and halves the damage. Its attack bonus is equal to 1/2 your wizard level + your Intelligence modifier. You can use this ability a number of times per day equal to 3 + your Intelligence modifier.

**Wave (Su)**: At 8th level, you can create a wave of water that starts at your location and moves 30 feet per round away from you in a direction of your choosing. Creatures struck by the wave might be knocked down and pushed away. Make a caster level check against the CMD of each creature struck. If you succeed, the creature is knocked prone. If your check exceeds the CMD of the creature by 5 or more, it is carried with the wave during the wave's movement this round. You receive a +5 bonus on this check if the creature shares its space with the wave at the start of your turn (when the wave moves). Creatures carried in this way can move out of the wave on their turn if they succeed on a Strength check (DC = 10 + 1/2 your caster level + your Intelligence modifier), but they cannot breathe while sharing space with the wave. The wave is up to 20 feet high and up to 5 feet long for each wizard level you possess. Nonmagical fires hit by the wave are automatically extinguished. Magical fire effects are unaffected. You can use this ability for a number of rounds per day equal to 1/2 your wizard level.

**Water Elementalist Wizard Spells**: 0—_[[rangoric-srd/spells/Ray of Frost|ray of frost]]_; 1—_[[rangoric-srd/spells/Damp Powder|damp powder]]_, _[[rangoric-srd/spells/Hydraulic Push|hydraulic push]]_, _[[rangoric-srd/spells/Icicle Dagger|icicle dagger]]_, _[[rangoric-srd/spells/Marid’s Mastery|marid's mastery]]_, _[[rangoric-srd/spells/Obscuring Mist|obscuring mist]]_, _[[rangoric-srd/spells/Touch of the Sea|touch of the sea]]_, _[[rangoric-srd/spells/Wave Shield|wave shield]]_; 2—_[[rangoric-srd/spells/Accelerate Poison|accelerate poison]]_, _[[rangoric-srd/spells/Elemental Speech|elemental speech]]_, _[[rangoric-srd/spells/Elemental Touch|elemental touch]]_, _[[rangoric-srd/spells/Fog Cloud|fog cloud]]_, _[[rangoric-srd/spells/Frigid Touch|frigid touch]]_, _[[rangoric-srd/spells/Frost Fall|frost fall]]_, _[[rangoric-srd/spells/Resist Energy|resist energy]]_, _[[rangoric-srd/spells/River Whip|river whip]]_, _[[rangoric-srd/spells/Slipstream|slipstream]]_, _[[rangoric-srd/spells/Summon Monster II|summon monster ii]]_, _[[rangoric-srd/spells/Unshakable Chill|unshakable chill]]_; 3—_[[rangoric-srd/spells/Aqueous Orb|aqueous orb]]_, _[[rangoric-srd/spells/Draconic Reservoir|draconic reservoir]]_, _[[rangoric-srd/spells/Elemental Aura|elemental aura]]_, _[[rangoric-srd/spells/Hydraulic Torrent|hydraulic torrent]]_, _[[rangoric-srd/spells/Protection from Energy|protection from energy]]_, _[[rangoric-srd/spells/Resist Energy, Communal|resist energy, communal]]_, _[[rangoric-srd/spells/Sleet Storm|sleet storm]]_, _[[rangoric-srd/spells/Water Breathing|water breathing]]_; 4—_[[rangoric-srd/spells/Detonate|detonate]]_, _[[rangoric-srd/spells/Dragon’s Breath|dragon's breath]]_, _[[rangoric-srd/spells/Elemental Body I|elemental body i]]_, _[[rangoric-srd/spells/Ice Storm|ice storm]]_, _[[rangoric-srd/spells/Protection from Energy, Communal|protection from energy, communal]]_, _[[rangoric-srd/spells/Ride the Waves|ride the waves]]_, _[[rangoric-srd/spells/Solid Fog|solid fog]]_, _[[rangoric-srd/spells/Summon Monster IV|summon monster iv]]_, _[[rangoric-srd/spells/Wall of Ice|wall of ice]]_; 5—_[[rangoric-srd/spells/Cloudkill|cloudkill]]_, _[[rangoric-srd/spells/Cone of Cold|cone of cold]]_, _[[rangoric-srd/spells/Elemental Body II|elemental body ii]]_, _[[rangoric-srd/spells/Geyser|geyser]]_, _[[rangoric-srd/spells/Icy Prison|icy prison]]_, _[[rangoric-srd/spells/Planar Adaptation|planar adaptation]]_, _[[rangoric-srd/spells/Planar Binding, Lesser|planar binding, lesser]]_, _[[rangoric-srd/spells/Summon Monster V|summon monster v]]_; 6—_[[rangoric-srd/spells/Cold Ice Strike|cold ice strike]]_, _[[rangoric-srd/spells/Elemental Body III|elemental body iii]]_, _[[rangoric-srd/spells/Fluid Form|fluid form]]_, _[[rangoric-srd/spells/Freezing Sphere|freezing sphere]]_, _[[rangoric-srd/spells/Ice Crystal Teleport|ice crystal teleport]]_, _[[rangoric-srd/spells/Planar Binding|planar binding]]_, _[[rangoric-srd/spells/Summon Monster VI|summon monster vi]]_; 7—_[[rangoric-srd/spells/Control Weather|control weather]]_, _[[rangoric-srd/spells/Elemental Body IV|elemental body iv]]_, _[[rangoric-srd/spells/Ice Body|ice body]]_, _[[rangoric-srd/spells/Planar Adaptation, Mass|planar adaptation, mass]]_, _[[rangoric-srd/spells/Summon Monster VII|summon monster vii]]_, _[[rangoric-srd/spells/Vortex|vortex]]_; 8—_[[rangoric-srd/spells/Horrid Wilting|horrid wilting]]_, _[[rangoric-srd/spells/Planar Binding, Greater|planar binding, greater]]_, _[[rangoric-srd/spells/Polar Ray|polar ray]]_, _[[rangoric-srd/spells/Seamantle|seamantle]]_, _[[rangoric-srd/spells/Summon Monster VIII|summon monster viii]]_; 9—_[[rangoric-srd/spells/Gate|gate]]_, _[[rangoric-srd/spells/Icy Prison, Mass|icy prison, mass]]_, _[[rangoric-srd/spells/Tsunami|tsunami]]_, _[[rangoric-srd/spells/World Wave|world wave]]_.
