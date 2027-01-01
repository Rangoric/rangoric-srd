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
  - id: counterspell-focused-school
    name: "Counterspell (Focused School)"
    tags: [option-type/arcane-school]
    on: Wizard School Slots
    type: base
    magnitude: 1
    decks:
      - id: counterspell-focused-school-powers
        name: "School Powers"
        cards: [abjuration-resistance, counterspell-disruption]
      - id: counterspell-focused-school-opposition
        name: "Opposition Schools"
        capacity:
          - tag: opposition-school
            value: 2
          - tag: opposition-school/element
            value: 0
      - id: counterspell-focused-school-power-6
        name: "School Power"
        capacity:
          - tag: arcane-school-power/counterspell-mastery
            value: query-wizard-school-power-6
  - id: counterspell-disruption
    name: "Disruption"
    tags: [arcane-school-power, action]
    action-type: standard
    scalars:
      - id: uses-spent
        max: query-arcane-school-power-uses
    decks:
      - id: counterspell-disruption-attack
        name: "Touch"
        cards: [counterspell-disruption-touch]
    do:
      - id: hit
        attack: counterspell-disruption-attack
    apply:
      - damage: hit # deals 0; records the attacked event, hit or miss
      - add-card: counterspell-disruption-field # a creature it hits holds the field for 1/2 the wizard level in rounds (minimum 1)
        deck: penalties
        on-hit: hit
        scalars:
          duration-remaining: query-arcane-school-half-level-minimum-1
      - remove-card: feinted # a feint is used up by the next melee attack at the target, hit or miss (combat/Combat Special Attacks, Feint)
        prerequisites:
          - query: query-weapon-melee-not-maneuver
            about: hit
            minimum: 1
    recoil:
      - spend: uses-spent
  - id: counterspell-disruption-touch # a melee touch attack; it deals no damage
    name: "Disruption"
    tags: [melee]
    attack-query: query-melee-touch-attack
    defense: query-ac-touch
  - id: counterspell-disruption-field # whoever is in one makes an extra Concentration check to cast (query-concentration-dc-forced, which reads query-disruption-field)
    name: "Disruption (Field)"
    tags: [penalty]
    scalars:
      - id: duration-remaining
    each-round:
      - count-down: duration-remaining
  - id: query-disruption-field # 1 while the character is inside a Disruption field, however many
    name: "Disruption Field"
    tags: [query]
    steps:
      - count-cards-by-template: counterspell-disruption-field
      - at-most: 1
  - id: counterspell-counterspell-mastery
    name: "Counterspell Mastery"
    tags: [arcane-school-power, arcane-school-power/counterspell-mastery]
    scalars:
      - id: uses-spent
        max: query-counterspell-counterspell-mastery-uses
    decks:
      - id: counterspell-counterspell-mastery-feat
        name: "Bonus Feat"
        granted: true
        cards: [improved-counterspell]
  - id: query-counterspell-counterspell-mastery-uses
    name: "Counterspell Mastery Uses"
    tags: [query]
    steps:
      - add-query: query-arcane-school-level
      - subtract: 2
      - divide: 4
      - at-least: 0
---

# Counterspell (Focused School)

_A [[rangoric-srd/classes/Wizard#^wizard-focused-schools|focused school]] of abjuration._

**Associated school**: [[rangoric-srd/class-options/arcane-schools/Abjuration School|abjuration]].

**Replacement powers**: This subschool replaces the _energy absorption_ power and the _protective ward_ power of the abjuration school.

**Disruption (Su)**: At 1st level, you gain the ability to disrupt spellcasting with a touch. As a melee _touch attack_, you can place a disruptive field around the target. While the field is in place, the target must make a _concentration_ check to cast any spell or to use a _spell-like ability_ in addition to any other required _concentration_ checks. The DC of this check is equal to 15 + twice the spell’s level. If the check is failed, the target’s spell is wasted. This field lasts for a number of rounds equal to 1/2 your wizard level (minimum 1). You can use this ability a number of times per day equal to 3 + your _Intelligence_ modifier.

**Counterspell Mastery (Su)**: At 6th level, you gain [[rangoric-srd/feats/Improved Counterspell|Improved Counterspell]] as a bonus feat. You may attempt to _counterspell_ an opponent’s spell once per day as an _immediate action_ (instead of a _readied_ action). You must use a spell at least one level higher than the spell being countered to use this ability. You can use this ability once per day at 6th level, plus one additional time per day for every 4 levels beyond 6th.
