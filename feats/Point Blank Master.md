---
srd-type: "feat"
section: "Feats"
prerequisites: "Weapon Specialization with selected ranged weapon."
status: draft
pi-review: 2026-11-06
tags: [fighter-bonus]
kind: "Fighter bonus feat"
summary: "Choose one type of ranged weapon. You don’t provoke attacks of opportunity when you fire it while threatened."
cssclasses: [srd-card, srd-feat]
cards:
  - id: point-blank-master
    name: "Point Blank Master"
    tags: [feat, fighter-bonus, magus-bonus, unique]
    pick-tags: [weapon, ranged]
    prerequisites:
      - query: query-weapon-specialization
        about: pick
        minimum: 1
        as-of: levels
      - query: query-weapon-ranged-type
        about: pick
        minimum: 1
        as-of: levels
    effects:
      - on: Ranged Without Provoking
        type: base
        magnitude: 1
        for: pick
  - id: query-weapon-ranged-type # 1 for an attack of a ranged weapon: a projectile weapon, or a thrown one not made for melee (which is light, one-handed or two-handed). A query about a pick is met by any one of its attacks
    name: "Ranged Weapon"
    tags: [query]
    steps:
      - count-subject-tags: light-weapon
      - count-subject-tags: one-handed
      - count-subject-tags: two-handed
      - multiply: -1
      - count-subject-tags: ranged
      - count-subject-tags: projectile
      - at-least: 0
      - at-most: 1
---

# Point Blank Master

_Fighter bonus feat_

- **Prerequisites** [[rangoric-srd/feats/Weapon Specialization|Weapon Specialization]] with the selected ranged weapon

**Benefit**: Choose one type of ranged weapon. You don’t provoke attacks of opportunity when you fire it while threatened.

**Normal**: Using a ranged weapon while threatened provokes attacks of opportunity.
