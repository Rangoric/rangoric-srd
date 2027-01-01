---
srd-type: "class-option"
section: "Class Options"
option-type: "arcane-school"
class: ["Wizard"]
school-type: "core"
tags: [option-type/arcane-school]
status: draft
pi-review: 2026-11-07
cards:
  - id: enchantment-school
    name: "Enchantment School"
    tags: [option-type/arcane-school]
    on: Wizard School Slots
    type: base
    magnitude: 1
    decks:
      - id: enchantment-school-powers
        name: "School Powers"
        cards: [enchantment-enchanting-smile, enchantment-dazing-touch]
      - id: enchantment-school-opposition
        name: "Opposition Schools"
        capacity:
          - tag: opposition-school
            value: 2
          - tag: opposition-school/element
            value: 0
      - id: enchantment-school-power-8
        name: "School Power"
        capacity:
          - tag: arcane-school-power/aura-of-despair
            value: query-wizard-school-power-8
  - id: enchantment-enchanting-smile
    name: "Enchanting Smile"
    tags: [arcane-school-power]
    effects:
      - on: Deception
        type: enhancement
        magnitude: 2
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 1
      - on: Deception
        type: enhancement
        magnitude: 3
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 5
      - on: Deception
        type: enhancement
        magnitude: 4
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 10
      - on: Deception
        type: enhancement
        magnitude: 5
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 15
      - on: Deception
        type: enhancement
        magnitude: 6
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 20
      - on: Persuasion
        type: enhancement
        magnitude: 2
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 1
      - on: Persuasion
        type: enhancement
        magnitude: 3
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 5
      - on: Persuasion
        type: enhancement
        magnitude: 4
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 10
      - on: Persuasion
        type: enhancement
        magnitude: 5
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 15
      - on: Persuasion
        type: enhancement
        magnitude: 6
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 20
      - on: Intimidation
        type: enhancement
        magnitude: 2
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 1
      - on: Intimidation
        type: enhancement
        magnitude: 3
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 5
      - on: Intimidation
        type: enhancement
        magnitude: 4
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 10
      - on: Intimidation
        type: enhancement
        magnitude: 5
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 15
      - on: Intimidation
        type: enhancement
        magnitude: 6
        conditional-when-query: query-arcane-school-level
        conditional-minimum: 20
  - id: enchantment-dazing-touch
    name: "Dazing Touch"
    tags: [arcane-school-power, action, provokes]
    action-type: standard
    scalars:
      - id: uses-spent
        max: query-arcane-school-power-uses
    decks:
      - id: enchantment-dazing-touch-attack
        name: "Touch"
        cards: [enchantment-dazing-touch-touch]
    do:
      - id: hit
        attack: enchantment-dazing-touch-attack
    apply:
      - damage: hit # deals 0; records the attacked event, hit or miss
      - add-card: enchantment-dazing-touch-dazed # a living creature it hits with no more Hit Dice than the wizard level is dazed for 1 round
        deck: penalties
        on-hit: hit
        prerequisites:
          - query: query-living
            minimum: 1
          - query: query-hit-dice
            maximum-query: query-arcane-school-level
      - remove-card: feinted # a feint is used up by the next melee attack at the target, hit or miss (combat/Combat Special Attacks, Feint)
        prerequisites:
          - query: query-weapon-melee-not-maneuver
            about: hit
            minimum: 1
    recoil:
      - spend: uses-spent
  - id: enchantment-dazing-touch-touch # a melee touch attack; it deals no damage
    name: "Dazing Touch"
    tags: [melee]
    attack-query: query-melee-touch-attack
    defense: query-ac-touch
  - id: enchantment-dazing-touch-dazed
    name: "Dazing Touch (Dazed)"
    base: dazed
    scalars:
      - id: duration-remaining
        start: 1
    each-round:
      - count-down: duration-remaining
  - id: enchantment-aura-of-despair
    name: "Aura of Despair"
    tags: [arcane-school-power, arcane-school-power/aura-of-despair]
    scalars:
      - id: rounds-spent
        max: query-arcane-school-level
---

# Enchantment School

_An [[rangoric-srd/classes/Wizard#^wizard-arcane-school|arcane school]]._

The enchanter uses magic to control and manipulate the minds of his victims.

**Enchanting Smile (Su)**: You gain a +2 enhancement bonus on [[rangoric-srd/skills/Deception|Deception]], [[rangoric-srd/skills/Persuasion|Persuasion]], and [[rangoric-srd/skills/Intimidation|Intimidation]] checks. This bonus increases by +1 for every five wizard levels you possess, up to a maximum of +6 at 20th level. At 20th level, whenever a spell of the enchantment school misses you, that spell is reflected back at its caster, as per _[[rangoric-srd/spells/Spell Turning|spell turning]]_.

**Dazing Touch (Sp)**: You can cause a living creature to become [[rangoric-srd/rules/Special Abilities and Conditions#^dazed|dazed]] for 1 round as a melee touch attack. Creatures with more Hit Dice than your wizard level are unaffected. You can use this ability a number of times per day equal to 3 + your Intelligence modifier.

**Aura of Despair (Su)**: At 8th level, you can emit a 30-foot aura of despair for a number of rounds per day equal to your wizard level. Enemies within this aura take a –2 penalty on ability checks, attack rolls, damage rolls, defenses, and skill checks. These rounds do not need to be consecutive. This is a mind-affecting effect.
