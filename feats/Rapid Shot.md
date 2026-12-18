---
srd-type: "feat"
section: "Feats"
prerequisites: "Dex 13, Point Blank Shot."
status: draft
pi-review: scanned 2026-10-15
tags: [fighter-bonus]
cards:
  - id: rapid-shot
    name: "Rapid Shot"
    tags: [combat-style/archery, feat, fighter-bonus, magus-bonus, unique] # the extra attack waits on the full attack (workshop #1664)
    prerequisites:
      - query: query-dexterity
        minimum: 13
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: point-blank-shot
        count: 1
        as-of: levels
---

# Rapid Shot

**Prerequisites**: Dex 13, Point Blank Shot.

**Benefit**: You can get one extra attack per round with a ranged weapon. The attack is at your highest base attack bonus, but each attack you make in that round (the extra one and the normal ones) takes a –2 penalty. You must use the full attack action to use this feat.

A 2nd-level ranger who has chosen the archery combat style is treated as having Rapid Shot, even if he does not have the prerequisites for it, but only when he is wearing light or no armor.
