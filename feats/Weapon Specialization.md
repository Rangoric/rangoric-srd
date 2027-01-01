---
srd-type: "feat"
section: "Feats"
prerequisites: "Proficiency with selected weapon, Weapon Focus with selected weapon, fighter level 4th."
status: draft
pi-review: scanned 2026-10-15
tags: [fighter-bonus]
kind: "Fighter bonus feat"
summary: "You gain a +2 bonus on all damage rolls you make using the selected weapon."
cssclasses: [srd-card, srd-feat]
cards:
  - id: weapon-specialization
    name: "Weapon Specialization"
    tags: [feat, fighter-bonus, magus-bonus, unique]
    pick-tags: [weapon]
    pick-also: [grapple]
    prerequisites:
      - query: query-weapon-proficient
        about: pick
        minimum: 1
        as-of: levels
      - query: query-weapon-focus
        about: pick
        minimum: 1
        as-of: levels
      - query: query-feat-fighter-level
        minimum: 4
        as-of: levels
    effects:
      - on: Damage
        type: weapon-specialization
        magnitude: 2
        for: pick
      - on: Weapon Specialization
        type: base
        magnitude: 1
        for: pick
  - id: query-weapon-specialization
    name: "Weapon Specialization"
    tags: [query]
    steps:
      - add-value: Weapon Specialization
        best-of: [base]
---

# Weapon Specialization

_Fighter bonus feat_

- **Prerequisites** Proficiency with selected weapon, Weapon Focus with selected weapon, fighter level 4th

Choose one type of weapon for which you have already selected the Weapon Focus feat. You can also choose unarmed strike or grapple as your weapon for purposes of this feat. You deal extra damage when using this weapon.

**Benefit**: You gain a +2 bonus on all damage rolls you make using the selected weapon.

**Special**: You can gain this feat multiple times. Its effects do not stack. Each time you take the feat, it applies to a new type of weapon.
