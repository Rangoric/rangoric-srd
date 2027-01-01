---
srd-type: "feat"
section: "Feats"
prerequisites: "Base attack bonus +1 (plus Str 13 for bastard sword or dwarven waraxe)."
status: draft
pi-review: 2026-11-10
tags: [fighter-bonus]
kind: "Fighter bonus feat"
summary: "You make attack rolls with the weapon normally."
cssclasses: [srd-card, srd-feat]
cards:
  - id: exotic-weapon-proficiency
    name: "Exotic Weapon Proficiency"
    tags: [feat, fighter-bonus, magus-bonus, sorcerer-bonus/boreal, ancestry-choice/ancestral-arms, unique]
    pick-tags: [weapon, exotic]
    prerequisites:
      - query: query-base-attack-bonus
        minimum: 1
        as-of: levels
      - query: query-exotic-weapon-strength-short
        about: pick
        maximum: 0
      - query: query-weapon-proficient-for-good # an attack it still adds, such as a bastard sword's one-handed one
        about: pick
        maximum: 0
        as-of: levels
        choosing-only: true
      - query: query-weapon-is-firearm # firearms are one type, taken with the card below
        about: pick
        maximum: 0
        choosing-only: true
    on: Proficient
    type: base
    magnitude: 1
    for: pick
  - id: query-exotic-weapon-strength-short
    name: "Strength Short of an Exotic Weapon's 13"
    tags: [query]
    steps:
      - count-subject-tags: exotic-strength-13
      - multiply: 13
      - subtract-query: query-strength
  - id: exotic-weapon-proficiency-firearms
    name: "Exotic Weapon Proficiency (Firearms)"
    tags: [feat, fighter-bonus, magus-bonus, sorcerer-bonus/boreal, ancestry-choice/ancestral-arms, unique]
    prerequisites:
      - query: query-base-attack-bonus
        minimum: 1
        as-of: levels
      - query: query-card-for-good-by-id
        query-params:
          id: weapon-proficiency-firearms
        maximum: 0
        as-of: levels
        choosing-only: true
    decks:
      - id: proficiency
        cards: [weapon-proficiency-firearms]
---

# Exotic Weapon Proficiency

_Fighter bonus feat_

- **Prerequisites** Base attack bonus +1 (plus Str 13 for bastard sword or dwarven waraxe)

Choose a type of exotic weapon. You understand how to use that type of exotic weapon in combat.

**Benefit**: You make attack rolls with the weapon normally.

**Normal**: A character who uses a weapon with which he or she is not proficient takes a –4 penalty on attack rolls.

**Special**: You can gain Exotic Weapon Proficiency multiple times. Each time you take the feat, it applies to a new type of exotic weapon. All [[rangoric-srd/equipment/Firearms#Firearm Proficiency|firearms]] count as one type for this feat. Proficiency with the bastard sword or the dwarven waraxe has an additional prerequisite of Str 13.
