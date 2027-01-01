---
srd-type: "class-option"
section: "Class Options"
option-type: "arcane-school"
class: ["Wizard"]
school-type: "focused"
tags: [option-type/arcane-school]
status: draft
pi-review: 2026-11-07
cards:
  - id: shadow-focused-school
    name: "Shadow (Focused School)"
    tags: [option-type/arcane-school]
    on: Wizard School Slots
    type: base
    magnitude: 1
    decks:
      - id: shadow-focused-school-powers
        name: "School Powers"
        cards: [illusion-extended-illusions, shadow-binding-darkness]
      - id: shadow-focused-school-opposition
        name: "Opposition Schools"
        capacity:
          - tag: opposition-school
            value: 2
          - tag: opposition-school/element
            value: 0
      - id: shadow-focused-school-power-8
        name: "School Power"
        capacity:
          - tag: arcane-school-power/shadow-step
            value: query-wizard-school-power-8
  - id: shadow-binding-darkness
    name: "Binding Darkness"
    tags: [arcane-school-power, action, purely-mental, provokes]
    action-type: standard
    scalars:
      - id: uses-spent
        max: query-arcane-school-power-uses
    decks:
      - id: shadow-binding-darkness-attack
        name: "Shadows"
        cards: [shadow-binding-darkness-shadows]
    do:
      - id: hit
        attack: shadow-binding-darkness-attack
    apply:
      - damage: hit # deals 0; records the attacked event, hit or miss
      - add-card: shadow-binding-darkness-entangled # the foe it hits is entangled for 1 round, +1 for every five wizard levels
        deck: penalties
        on-hit: hit
        scalars:
          duration-remaining: query-shadow-binding-darkness-rounds
      - remove-card: feinted # a feint is used up by the next melee attack at the target, hit or miss (combat/Combat Special Attacks, Feint)
        prerequisites:
          - query: query-weapon-melee-not-maneuver
            about: hit
            minimum: 1
    recoil:
      - spend: uses-spent
  - id: shadow-binding-darkness-shadows # a ranged touch attack within 30 feet; it deals no damage
    name: "Binding Darkness"
    tags: [ranged]
    range: 30
    range-max: 30
    attack-query: query-ranged-touch-attack
    defense: query-ac-touch
  - id: shadow-binding-darkness-entangled # no escape numbers: none are written (0)
    name: "Binding Darkness (Entangled)"
    base: entangled
    scalars:
      - id: duration-remaining
    each-round:
      - count-down: duration-remaining
  - id: query-shadow-binding-darkness-rounds
    name: "Binding Darkness Rounds"
    tags: [query]
    steps:
      - add-query: query-arcane-school-level
      - divide: 5
      - add: 1
  - id: shadow-shadow-step
    name: "Shadow Step"
    tags: [arcane-school-power, arcane-school-power/shadow-step]
    scalars:
      - id: feet-spent
        max: query-shadow-shadow-step-feet
  - id: query-shadow-shadow-step-feet
    name: "Shadow Step Feet"
    tags: [query]
    steps:
      - add-query: query-arcane-school-level
      - multiply: 30
---

# Shadow (Focused School)

_A [[rangoric-srd/classes/Wizard#^wizard-focused-schools|focused school]] of illusion._

**Associated school**: [[rangoric-srd/class-options/arcane-schools/Illusion School|illusion]].

**Replacement powers**: The following school powers replace the _[[rangoric-srd/spells/Blinding Ray|blinding ray]]_ and _invisibility field_ powers of the illusion school.

**Binding Darkness (Sp)**: As a _standard action_, you cast a weave of shadows at any foe within 30 feet as a ranged _touch attack_. The shadows _[[rangoric-srd/spells/Entangle|entangle]]_ your foe for 1 round plus 1 additional round for every five wizard levels you possess. In conditions of bright light, this duration is halved (minimum 1 round). A creature _entangled_ by your shadows has _concealment_ from those without _[[rangoric-srd/spells/Darkvision|darkvision]]_ or the ability to see in darkness, and other creatures likewise have _concealment_ relative to it. You can use this ability a number of times per day equal to 3 + your _Intelligence_ modifier.

**Shadow Step (Sp)**: At 8th level, you can use this ability to walk through the Plane of Shadows and reappear as a _standard action_. You can travel up to 30 feet per wizard level per day in this fashion, either in a single round or broken up across multiple shadow steps. This movement must be used in 5-foot increments and does not provoke an _attack of opportunity_. Travel through the Plane of Shadows is imprecise; when you arrive, you re-enter 1 square off target, as per the rules for [[rangoric-srd/combat/Combat Special Attacks#Throw Splash Weapon|thrown splash weapons]]. If this would place you in an occupied square, you instead arrive in the nearest safe location. When you arrive, you are cloaked in shadow and gain _concealment_ as the _[[rangoric-srd/spells/Blur|blur]]_ spell for 1 round. You may bring other willing creatures with you, but you must expend an equal amount of distance for each additional creature brought with you. They likewise re-enter off target (roll location for each creature) and are cloaked in shadow for 1 round.
