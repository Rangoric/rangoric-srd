---
srd-type: "feat"
section: "Feats"
prerequisites: "Base attack bonus +1."
status: draft
pi-review: scanned 2026-10-15
tags: [fighter-bonus]
kind: "Fighter bonus feat"
summary: "With a light weapon, rapier, whip, or spiked chain made for a creature of your size category, you may use your Dexterity modifier instead of your Strength modifier on attack rolls."
cssclasses: [srd-card, srd-feat]
cards:
  - id: weapon-finesse
    name: "Weapon Finesse"
    tags: [feat, fighter-bonus, magus-bonus, sorcerer-bonus/celestial, sorcerer-bonus/djinni, sorcerer-bonus/efreeti, sorcerer-bonus/elemental, sorcerer-bonus/ghoul, sorcerer-bonus/marid, sorcerer-bonus/shadow, sorcerer-bonus/shaitan, unique]
    prerequisites:
      - query: query-base-attack-bonus
        minimum: 1
        as-of: levels
    effects:
      - override: query-weapon-melee-attack-finesse
        for-tags: [light-weapon]
      - override: query-weapon-melee-attack-finesse
        for-tags: [finesse]
  - id: query-weapon-melee-attack-finesse
    name: "Melee Attack (Weapon Finesse)"
    tags: [query]
    overrides: query-weapon-melee-attack
    prerequisites:
      - query: query-weapon-made-for-wielder
        minimum: 1
    steps:
      - add-query: query-melee
      - subtract-query: query-strength-modifier
      - add-query: query-dexterity-modifier
      - add-query: query-weapon-finesse-shield-penalty
      - add-query: query-weapon-nonproficient
      - add-query: query-weapon-size-penalty
      - add-value: Attack
        best-of: [enhancement, luck, morale, weapon-focus, greater-weapon-focus, ancestry]
        sum-of: [untyped, penalty]
      - add-query: query-weapon-training
      - add-query: query-weapon-attack-against-opponent
  - id: query-weapon-finesse-shield-penalty
    name: "Shield Penalty (Weapon Finesse)"
    tags: [query]
    steps:
      - add-query: query-shield-check-penalty
      - subtract-query: query-shield-nonproficiency-penalty
      - multiply-query: query-weapon-finesse-shield-counts
  - id: query-weapon-finesse-usable
    name: "Usable with Weapon Finesse"
    tags: [query]
    steps:
      - count-subject-tags: light-weapon
      - count-subject-tags: finesse
      - at-most: 1
  - id: query-weapon-finesse-gain # what Weapon Finesse adds to an attack over Strength: below 0, she attacks with Strength
    name: "Gain from Weapon Finesse"
    tags: [query]
    steps:
      - add-query: query-dexterity-modifier
      - subtract-query: query-strength-modifier
      - add-query: query-weapon-finesse-shield-penalty
---

# Weapon Finesse

_Fighter bonus feat_

- **Prerequisites** Base attack bonus +1

**Benefit**: With a light weapon, rapier, whip, or spiked chain made for a creature of your size category, you may use your Dexterity modifier instead of your Strength modifier on attack rolls. If you carry a shield, its armor check penalty applies to your attack rolls.

Natural weapons are always considered light weapons.
