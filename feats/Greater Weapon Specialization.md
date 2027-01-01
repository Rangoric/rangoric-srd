---
srd-type: "feat"
section: "Feats"
prerequisites: "Proficiency with selected weapon, Greater Weapon Focus with selected weapon, Weapon Focus with selected weapon, Weapon Specialization with selected weapon, fighter level 12th."
status: draft
pi-review: scanned 2026-10-15
tags: [fighter-bonus]
kind: "Fighter bonus feat"
summary: "You gain a +2 bonus on all damage rolls you make using the selected weapon. This bonus stacks with other bonuses on damage rolls, including the one from Weapon Specialization (see below)."
cssclasses: [srd-card, srd-feat]
cards:
  - id: greater-weapon-specialization
    name: "Greater Weapon Specialization"
    tags: [feat, fighter-bonus, magus-bonus, unique]
    pick-tags: [weapon]
    pick-also: [grapple]
    prerequisites:
      - query: query-weapon-proficient
        about: pick
        minimum: 1
        as-of: levels
      - query: query-greater-weapon-focus
        about: pick
        minimum: 1
        as-of: levels
      - query: query-weapon-focus
        about: pick
        minimum: 1
        as-of: levels
      - query: query-weapon-specialization
        about: pick
        minimum: 1
        as-of: levels
      - query: query-feat-fighter-level
        minimum: 12
        as-of: levels
    on: Damage
    type: greater-weapon-specialization
    magnitude: 2
    for: pick
---

# Greater Weapon Specialization

_Fighter bonus feat_

- **Prerequisites** Proficiency with selected weapon, Greater Weapon Focus with selected weapon, Weapon Focus with selected weapon, Weapon Specialization with selected weapon, fighter level 12th

Choose one type of weapon for which you have already selected Weapon Specialization. You can also choose unarmed strike or grapple as your weapon for purposes of this feat.

**Benefit**: You gain a +2 bonus on all damage rolls you make using the selected weapon. This bonus stacks with other bonuses on damage rolls, including the one from Weapon Specialization (see below).

**Special**: You can gain Greater Weapon Specialization multiple times. Its effects do not stack. Each time you take the feat, it applies to a new type of weapon.
