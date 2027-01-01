---
srd-type: "feat"
section: "Feats"
prerequisites: "Caster level 5th."
status: draft
pi-review: scanned 2026-10-15
tags: [item-creation]
kind: "Item creation feat"
summary: "You can create a wand of any spell that you know. The base price of a wand is its caster level x the spell level x 750 gp."
cssclasses: [srd-card, srd-feat]
cards:
  - id: craft-wand
    name: "Craft Wand"
    tags: [feat, item-creation, magus-bonus, unique, wizard-bonus]
    prerequisites:
      - query: query-caster-level
        minimum: 5
        as-of: levels
---

# Craft Wand

_Item creation feat_

- **Prerequisites** Caster level 5th

**Benefit**: You can create a wand of any spell that you know. The base price of a wand is its caster level x the spell level x 750 gp. To craft a wand, you must spend 1/25 of this base price in XP and use up raw materials costing one-half of this base price. A newly created wand has 50 charges.

Any wand that stores a spell with a costly material component or an XP cost also carries a commensurate cost. In addition to the cost derived from the base price, you must expend fifty copies of the material component or pay fifty times the XP cost.
