---
srd-type: "class-option"
section: "Class Options"
option-type: "arcane-school"
class: ["Wizard"]
school-type: "universalist"
tags: [option-type/arcane-school]
status: draft
pi-review: 2026-11-07
cards:
  - id: universalist-school
    name: "Universalist School"
    tags: [option-type/arcane-school]
    decks:
      - id: universalist-school-powers
        name: "School Powers"
        cards: [universalist-hand-of-the-apprentice]
      - id: universalist-school-power-8
        name: "School Power"
        capacity:
          - tag: arcane-school-power/metamagic-mastery
            value: query-wizard-school-power-8
  - id: universalist-hand-of-the-apprentice
    name: "Hand of the Apprentice"
    tags: [arcane-school-power, action, first-attack]
    action-type: standard
    scalars:
      - id: uses-spent
        max: query-arcane-school-power-uses
    on: Attack Barred # a thrown weapon: none while prone (rules/Special Abilities and Conditions)
    type: base
    magnitude: 1
    for: self
    conditional-when-card: prone
    do:
      - id: hit
        attack: equipped
        attack-query: query-universalist-hand-of-the-apprentice-attack
        attack-tags: [ranged, thrown]
        ranged-within: 30
        threat-query: query-weapon-threat
        multiplier-query: query-weapon-multiplier
        confirm-query: query-weapon-automatic-confirmation
        hands-query: query-universalist-hand-of-the-apprentice-hands
        nonlethal-query: query-weapon-nonlethal
    apply:
      - damage: hit
      - remove-card: feinted # a feint is used up by the next melee attack at the target, hit or miss (combat/Combat Special Attacks, Feint)
        prerequisites:
          - query: query-weapon-melee-not-maneuver
            about: hit
            minimum: 1
    recoil:
      - spend: uses-spent
  - id: query-universalist-hand-of-the-apprentice-attack
    name: "Hand of the Apprentice Attack"
    tags: [query]
    steps:
      - add-query: query-weapon-ranged-attack
      - subtract-query: query-dexterity-modifier
      - add-query: query-intelligence-modifier
  - id: query-universalist-hand-of-the-apprentice-hands # the hands a held weapon's melee attack takes; 0 for any other
    name: "Hand of the Apprentice Hands"
    tags: [query]
    steps:
      - count-subject-tags: [held, melee]
      - multiply-query: query-weapon-hands
  - id: universalist-metamagic-mastery
    name: "Metamagic Mastery"
    tags: [arcane-school-power, arcane-school-power/metamagic-mastery]
    scalars:
      - id: uses-spent
        max: query-universalist-metamagic-mastery-uses
  - id: query-universalist-metamagic-mastery-uses
    name: "Metamagic Mastery Uses"
    tags: [query]
    steps:
      - add-query: query-arcane-school-level
      - subtract: 6
      - divide: 2
      - at-least: 0
---

# Universalist School

_The universalist school (for a wizard who doesn’t specialize)._

Wizards who do not specialize (known as universalists) have the most diversity of all arcane spellcasters.

**Hand of the Apprentice (Su)**: You cause your melee weapon to fly from your grasp and strike a foe before instantly returning to you. As a standard action, you can make a single attack using a melee weapon at a range of 30 feet. This attack is treated as a ranged attack with a thrown weapon, except that you add your Intelligence modifier on the attack roll instead of your Dexterity modifier (damage still relies on Strength). This ability cannot be used to perform a combat maneuver. You can use this ability a number of times per day equal to 3 + your Intelligence modifier.

**Metamagic Mastery (Su)**: At 8th level, you can apply any one metamagic feat that you know to a spell you are about to cast. This does not alter the level of the spell or the casting time. You can use this ability once per day at 8th level and one additional time per day for every two wizard levels you possess beyond 8th. Any time you use this ability to apply a metamagic feat that increases the spell level by more than 1, you must use an additional daily usage for each level above 1 that the feat adds to the spell. Even though this ability does not modify the spell's actual level, you cannot use this ability to cast a spell whose modified spell level would be above the level of the highest-level spell that you are capable of casting.
