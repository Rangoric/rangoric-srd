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
  - id: wood-elemental-school
    name: "Wood Elemental School"
    tags: [option-type/arcane-school]
    on: Wizard School Slots
    type: base
    magnitude: 1
    decks:
      - id: wood-elemental-school-powers
        name: "School Powers"
        cards: [wood-wood-magic, wood-flexible-enhancement, wood-splintered-spear]
      - id: wood-elemental-school-opposition
        name: "Opposition School"
        cards: [opposition-school-metal]
      - id: wood-elemental-school-power-8
        name: "School Power"
        capacity:
          - tag: arcane-school-power/cooperative-defense
            value: query-wizard-school-power-8
  - id: wood-wood-magic
    name: "Wood Magic"
    tags: [arcane-school-power]
  - id: wood-flexible-enhancement
    name: "Flexible Enhancement"
    tags: [arcane-school-power]
    decks:
      - id: wood-flexible-enhancement-ability
        name: "Ability"
        capacity:
          - tag: arcane-school-choice/flexible-enhancement
            value: query-arcane-school-ability-choices
  - id: wood-flexible-enhancement-dexterity
    name: "Flexible Enhancement (Dexterity)"
    short-name: "Dexterity"
    tags: [arcane-school-choice/flexible-enhancement, unique]
    effects:
      - on: Dexterity
        type: enhancement
        magnitude: 1
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 1
      - on: Dexterity
        type: enhancement
        magnitude: 2
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 5
      - on: Dexterity
        type: enhancement
        magnitude: 3
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 10
      - on: Dexterity
        type: enhancement
        magnitude: 4
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 15
      - on: Dexterity
        type: enhancement
        magnitude: 5
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 20
  - id: wood-flexible-enhancement-constitution
    name: "Flexible Enhancement (Constitution)"
    short-name: "Constitution"
    tags: [arcane-school-choice/flexible-enhancement, unique]
    effects:
      - on: Constitution
        type: enhancement
        magnitude: 1
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 1
      - on: Constitution
        type: enhancement
        magnitude: 2
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 5
      - on: Constitution
        type: enhancement
        magnitude: 3
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 10
      - on: Constitution
        type: enhancement
        magnitude: 4
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 15
      - on: Constitution
        type: enhancement
        magnitude: 5
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 20
  - id: wood-flexible-enhancement-wisdom
    name: "Flexible Enhancement (Wisdom)"
    short-name: "Wisdom"
    tags: [arcane-school-choice/flexible-enhancement, unique]
    effects:
      - on: Wisdom
        type: enhancement
        magnitude: 1
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 1
      - on: Wisdom
        type: enhancement
        magnitude: 2
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 5
      - on: Wisdom
        type: enhancement
        magnitude: 3
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 10
      - on: Wisdom
        type: enhancement
        magnitude: 4
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 15
      - on: Wisdom
        type: enhancement
        magnitude: 5
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 20
  - id: wood-splintered-spear
    name: "Splintered Spear"
    tags: [arcane-school-power, action, first-attack]
    action-type: standard
    scalars:
      - id: uses-spent
        max: query-arcane-school-power-uses
    decks:
      - id: wood-splintered-spear-weapon
        name: "Spear"
        cards: [wood-splintered-spear-shortspear]
    do:
      - id: hit
        attack: wood-splintered-spear-weapon
        threat-query: query-weapon-threat
        multiplier-query: query-weapon-multiplier
        confirm-query: query-weapon-automatic-confirmation
    apply:
      - damage: hit
      - remove-card: feinted # a feint is used up by the next melee attack at the target, hit or miss (combat/Combat Special Attacks, Feint)
        prerequisites:
          - query: query-weapon-melee-not-maneuver
            about: hit
            minimum: 1
    recoil:
      - spend: uses-spent
  - id: wood-splintered-spear-shortspear
    name: "Wooden Shortspear"
    tags: [simple, ranged, thrown, weapon-group/spears, weapon-group/thrown] # not `weapon`: no weapon feat picks it
    counts-as: shortspear
    die-count: 1
    die-sides: 3
    range: 20
    range-max: 100
    damage-types: [piercing]
    attack-query: query-wood-splintered-spear-attack
    damage-query: query-wood-splintered-spear-damage
    effects: # the dice of a shortspear of the wizard's size: 1d3 Tiny, then 1d4 Small, 1d6 Medium, 1d8 Large, 2d6 Huge
      - on: Base Damage
        die-count: 1
        die-sides: 4
        for: self
        conditional-when-query: query-size-steps
        conditional-minimum: -1
      - on: Base Damage
        die-count: 1
        die-sides: 6
        for: self
        conditional-when-query: query-size-steps
        conditional-minimum: 0
      - on: Base Damage
        die-count: 1
        die-sides: 8
        for: self
        conditional-when-query: query-size-steps
        conditional-minimum: 1
      - on: Base Damage
        die-count: 2
        die-sides: 6
        for: self
        conditional-when-query: query-size-steps
        conditional-minimum: 2
      - on: Attack
        type: enhancement
        magnitude: 1
        for: self
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 6
      - on: Attack
        type: enhancement
        magnitude: 2
        for: self
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 12
      - on: Attack
        type: enhancement
        magnitude: 3
        for: self
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 18
      - on: Damage
        type: enhancement
        magnitude: 1
        for: self
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 6
      - on: Damage
        type: enhancement
        magnitude: 2
        for: self
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 12
      - on: Damage
        type: enhancement
        magnitude: 3
        for: self
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 18
  - id: query-wood-splintered-spear-attack
    name: "Splintered Spear Attack"
    tags: [query]
    steps:
      - add-query: query-ranged
      - subtract-query: query-dexterity-modifier
      - add-query: query-intelligence-modifier
      - add-query: query-weapon-nonproficient
      - add-value: Attack
        best-of: [enhancement, luck, morale, weapon-focus, greater-weapon-focus, ancestry]
        sum-of: [untyped, penalty]
      - add-query: query-weapon-training
      - add-query: query-weapon-attack-against-opponent
  - id: query-wood-splintered-spear-damage
    name: "Splintered Spear Damage"
    tags: [query]
    steps:
      - add-query: query-intelligence-modifier
      - add-value: Damage
        best-of: [enhancement, weapon-specialization, greater-weapon-specialization, sickened, ancestry]
        sum-of: [untyped, penalty]
      - add-query: query-weapon-training
      - add-query: query-weapon-damage-against-opponent
      - add-query: query-deadly-aim-damage # feats/Deadly Aim
  - id: wood-cooperative-defense
    name: "Cooperative Defense"
    tags: [arcane-school-power, arcane-school-power/cooperative-defense]
    scalars:
      - id: uses-spent
        max: query-wood-cooperative-defense-uses
  - id: query-wood-cooperative-defense-uses
    name: "Cooperative Defense Uses"
    tags: [query]
    steps:
      - add-query: query-arcane-school-level
      - subtract: 4
      - divide: 4
      - at-least: 0
---

# Wood Elemental School

_An [[rangoric-srd/classes/Wizard#^wizard-elemental-schools|elemental school]] of the five elements (see [[rangoric-srd/classes/Wizard#^wizard-elemental-schools|elemental schools]])._

Wood represents flexibility, warmth, wind, generosity, cooperation, and idealism. Practitioners of this elemental magic often resemble druids in character and in the use of their magic.

**Wood Magic**: At 1st level, add the following spells to your wizard spell list at the listed spell level: 2nd—_[[rangoric-srd/spells/Entangle|entangle]]_, 3rd—_[[rangoric-srd/spells/Tree Shape|tree shape]]_, 4th—_[[rangoric-srd/spells/Plant Growth|plant growth]]_, 5th—_[[rangoric-srd/spells/Command Plants|command plants]]_, 6th—_[[rangoric-srd/spells/Tree Stride|tree stride]]_, 7th—_[[rangoric-srd/spells/Liveoak|liveoak]]_, 8th—_[[rangoric-srd/spells/Transmute Metal to Wood|transmute metal to wood]]_, 9th—_[[rangoric-srd/spells/Control Plants|control plants]]_.

**Flexible Enhancement (Su)**: A master of the wood element is able to bend like bamboo when stressed and snap back into place. You gain a +1 enhancement bonus to your Dexterity, Constitution, or Wisdom ability score. This bonus increases by +1 for every five wizard levels you possess to a maximum of +5 at 20th level. You can change this bonus to a new ability score when you prepare spells. At 20th level, this bonus applies to two of these ability scores of your choice.

**Splintered Spear (Su)**: As a standard action, you can create a wooden shortspear appropriate to your size, which hurls itself as a ranged attack against one target within 100 feet (range penalties apply), using your Intelligence modifier as an attack bonus instead of your Strength or Dexterity modifier. The spear deals normal damage according to its size, plus your Intelligence modifier, then breaks into countless splinters; the target takes 1 point of bleed damage each round on its turn. At 6th-level and every 6 levels thereafter, the spear gains a +1 enhancement bonus and the bleed damage increases by +1. You can use this ability a number of times per day equal to 3 + your Intelligence modifier.

**Cooperative Defense (Su)**: At 8th level, whenever a spell or effect targets you and one or more allies within 30 feet, you can use this ability to have the effect attack your defense in place of each ally’s own. Each ally must make this choice individually before the attack is rolled. Using this ability is an immediate action. You can use this ability once per day at 8th level, and one additional time per day for every four wizard levels beyond 8th.

**Wood Elementalist Wizard Spells**: 0—_[[rangoric-srd/spells/Light|light]]_; 1st—_[[rangoric-srd/spells/Alter Winds|alter winds]]_, _[[rangoric-srd/spells/Animate Rope|animate rope]]_, _[[rangoric-srd/spells/Charm Person|charm person]]_; 2nd—_[[rangoric-srd/spells/Cat’s Grace|cat's grace]]_, _[[rangoric-srd/spells/Entangle|entangle]]_, _[[rangoric-srd/spells/Protection from Arrows|protection from arrows]]_, _[[rangoric-srd/spells/Web|web]]_, _[[rangoric-srd/spells/Whispering Wind|whispering wind]]_; 3rd—_[[rangoric-srd/spells/Cloak of Winds|cloak of winds]]_, _[[rangoric-srd/spells/Tongues|tongues]]_, _[[rangoric-srd/spells/Tree Shape|tree shape]]_, _[[rangoric-srd/spells/Wind Wall|wind wall]]_; 4th—_[[rangoric-srd/spells/Charm Monster|charm monster]]_, _[[rangoric-srd/spells/Hallucinatory Terrain|hallucinatory terrain]]_, _[[rangoric-srd/spells/Minor Creation|minor creation]]_, _[[rangoric-srd/spells/Plant Growth|plant growth]]_, _[[rangoric-srd/spells/River of Wind|river of wind]]_, _secure shelter, sirocco_; 5th—_[[rangoric-srd/spells/Command Plants|command plants]]_, _[[rangoric-srd/spells/Fabricate|fabricate]]_, _[[rangoric-srd/spells/Fickle Winds|fickle winds]]_, _[[rangoric-srd/spells/Mirage Arcana|mirage arcana]]_, _[[rangoric-srd/spells/Sending|sending]]_, _[[rangoric-srd/spells/Telepathic Bond|telepathic bond]]_; 6th—_battemind link_, _cat's grace (mass)_, _[[rangoric-srd/spells/Tree Stride|tree stride]]_; 7th—_[[rangoric-srd/spells/Control Weather|control weather]]_, _[[rangoric-srd/spells/Liveoak|liveoak]]_, _[[rangoric-srd/spells/Scouring Winds|scouring winds]]_; 8th—_charm monster (mass)_, _[[rangoric-srd/spells/Euphoric Tranquility|euphoric tranquility]]_, _[[rangoric-srd/spells/Transmute Metal to Wood|transmute metal to wood]]_; 9th—_[[rangoric-srd/spells/Control Plants|control plants]]_, _[[rangoric-srd/spells/Refuge|refuge]]_, _[[rangoric-srd/spells/Winds of Vengeance|winds of vengeance]]_.
