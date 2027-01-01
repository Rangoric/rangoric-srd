---
srd-type: "feat"
section: "Feats"
prerequisites: "Proficient with weapon, base attack bonus +8."
status: draft
pi-review: scanned 2026-10-15
tags: [fighter-bonus]
kind: "Fighter bonus feat"
summary: "When using the weapon you selected, your threat range is doubled."
cssclasses: [srd-card, srd-feat]
cards:
  - id: improved-critical
    name: "Improved Critical"
    tags: [combat-style-level/menacing-10, combat-style-level/menacing-6, combat-style/menacing, feat, fighter-bonus, magus-bonus, unique]
    pick-tags: [weapon]
    prerequisites:
      - query: query-weapon-proficient
        about: pick
        minimum: 1
        as-of: levels
      - query: query-base-attack-bonus
        minimum: 8
        as-of: levels
    on: Threat
    type: doubling
    magnitude: 1
    for: pick
---

# Improved Critical

_Fighter bonus feat_

- **Prerequisites** Proficient with weapon, base attack bonus +8

Choose one type of weapon.

**Benefit**: When using the weapon you selected, your threat range is doubled.

**Special**: You can gain Improved Critical multiple times. The effects do not stack. Each time you take the feat, it applies to a new type of weapon.

This effect doesn’t stack with any other effect that expands the threat range of a weapon.
