---
srd-type: "magic-item"
section: "Magic Items"
item-type: "Wondrous Item"
slot: "none"
aliases:
  - "Pearl of Power"
aura: "Strong transmutation"
caster-level: 17
prerequisites: "Craft Wondrous Item, creator must be able to cast spells of the spell level to be recalled"
price: "1,000 gp"
status: draft
pi-review: scanned 2026-10-15
tags: [rangoric, rangoric/magic-item]
cards:
  - id: pearl-of-power-1
    name: "Pearl of Power (1st level)"
    tags: [item, magic-item, slotless]
    on: Pearl of Power Uses
    type: base
    magnitude: 1
    scalars:
      - id: uses-spent
        max: query-pearl-of-power-uses
  - id: query-pearl-of-power-uses
    name: "Pearl of Power Uses"
    tags: [query]
    steps:
      - add-value: Pearl of Power Uses
        sum-of: [base]
---

# Pearl of Power, 1st-Level Spell

This seemingly normal pearl of average size and luster is a potent aid to all spellcasters who prepare spells (clerics, druids, rangers, paladins, and wizards). Once per day on command, a pearl of power enables the possessor to recall any one spell that she had prepared and then cast. The spell is then prepared again, just as if it had not been cast. The spell must be of a particular level, depending on the pearl. Different pearls exist for recalling one spell per day of each level from 1st through 9th and for the recall of two spells per day (each of a different level, 6th or lower).

Strong transmutation; CL 17th; Craft Wondrous Item, creator must be able to cast spells of the spell level to be recalled; Price 1,000 gp.
