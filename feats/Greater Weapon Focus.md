---
srd-type: "feat"
section: "Feats"
prerequisites: "Proficiency with selected weapon, Weapon Focus with selected weapon, fighter level 8th."
status: draft
pi-review: scanned 2026-10-15
tags: [fighter-bonus]
kind: "Fighter bonus feat"
summary: "You gain a +1 bonus on all attack rolls you make using the selected weapon. This bonus stacks with other bonuses on attack rolls, including the one from Weapon Focus (see below)."
cssclasses: [srd-card, srd-feat]
cards:
  - id: greater-weapon-focus
    name: "Greater Weapon Focus"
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
        minimum: 8
        as-of: levels
    effects:
      - on: Attack
        type: greater-weapon-focus
        magnitude: 1
        for: pick
      - on: Greater Weapon Focus
        type: base
        magnitude: 1
        for: pick
  - id: query-greater-weapon-focus
    name: "Greater Weapon Focus"
    tags: [query]
    steps:
      - add-value: Greater Weapon Focus
        best-of: [base]
---

# Greater Weapon Focus

_Fighter bonus feat_

- **Prerequisites** Proficiency with selected weapon, Weapon Focus with selected weapon, fighter level 8th

Choose one type of weapon for which you have already selected Weapon Focus. You can also choose unarmed strike or grapple as your weapon for purposes of this feat.

**Benefit**: You gain a +1 bonus on all attack rolls you make using the selected weapon. This bonus stacks with other bonuses on attack rolls, including the one from Weapon Focus (see below).

**Special**: You can gain Greater Weapon Focus multiple times. Its effects do not stack. Each time you take the feat, it applies to a new type of weapon.

A fighter must have Greater Weapon Focus with a given weapon to gain the Greater Weapon Specialization feat for that weapon.
