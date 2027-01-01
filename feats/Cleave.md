---
srd-type: "feat"
section: "Feats"
prerequisites: "Str 13, Power Attack."
aliases:
  - "Cleaving Finish"
status: draft
pi-review: scanned 2026-10-15
tags: [fighter-bonus]
kind: "Fighter bonus feat"
summary: "If you deal a creature enough damage to make it drop (typically by dropping it to below 0 hit points or killing it), you get an immediate, extra melee attack against another creature within reach."
cssclasses: [srd-card, srd-feat]
cards:
  - id: cleave
    name: "Cleave"
    tags: [bloodrager-bonus/abyssal, bloodrager-bonus/draconic, bloodrager-bonus/elemental, combat-style/two-handed-weapon, feat, fighter-bonus, magus-bonus, sorcerer-bonus/abyssal, unique]
    prerequisites:
      - query: query-strength
        minimum: 13
        as-of: levels
      - query: query-base-attack-bonus
        minimum: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: power-attack
        count: 1
        as-of: levels
---

# Cleave

_Fighter bonus feat_

- **Prerequisites** Str 13, Power Attack

**Benefit**: If you deal a creature enough damage to make it drop (typically by dropping it to below 0 hit points or killing it), you get an immediate, extra melee attack against another creature within reach. You cannot take a 5-foot step before making this extra attack. The extra attack is with the same weapon and at the same bonus as the attack that dropped the previous creature. You can use this ability once per round.
