---
srd-type: "feat"
section: "Feats"
prerequisites: "Proficiency with selected weapon, base attack bonus +1."
status: draft
pi-review: scanned 2026-10-15
tags: [fighter-bonus]
cards:
  - id: weapon-focus
    name: "Weapon Focus"
    tags: [ancestry-choice/adoptive-parentage-feat, bloodrager-bonus/celestial, bloodrager-bonus/destined, bloodrager-bonus/elemental, combat-style/natural-weapon, feat, fighter-bonus, magus-bonus, sorcerer-bonus/destined, unique]
    pick-tags: [weapon]
    pick-also: [grapple]
    prerequisites:
      - query: query-weapon-proficient
        about: pick
        minimum: 1
        as-of: levels
      - query: query-base-attack-bonus
        minimum: 1
        as-of: levels
    effects:
      - on: Attack
        type: weapon-focus
        magnitude: 1
        for: pick
      - on: Weapon Focus
        type: base
        magnitude: 1
        for: pick
  - id: query-weapon-focus
    name: "Weapon Focus"
    tags: [query]
    steps:
      - add-value: Weapon Focus
        best-of: [base]
---

# Weapon Focus

Choose one type of weapon. You can also choose unarmed strike or grapple (or ray, if you are a spellcaster) as your weapon for purposes of this feat.

**Prerequisites**: Proficiency with selected weapon, base attack bonus +1.

**Benefit**: You gain a +1 bonus on all attack rolls you make using the selected weapon.

**Special**: You can gain this feat multiple times. Its effects do not stack. Each time you take the feat, it applies to a new type of weapon.
