---
srd-type: "feat"
section: "Feats"
prerequisites: "Caster level 1st."
status: draft
pi-review: scanned 2026-10-15
tags: [item-creation]
kind: "Item creation feat"
summary: "You can create a scroll of any spell that you know. The base price of a scroll is its spell level x its caster level x 25 gp."
cssclasses: [srd-card, srd-feat]
cards:
  - id: scribe-scroll
    name: "Scribe Scroll"
    tags: [feat, item-creation, magus-bonus, sorcerer-bonus/arcane, unique, wizard-bonus]
    prerequisites:
      - query: query-caster-level
        minimum: 1
        as-of: levels
---

# Scribe Scroll

_Item creation feat_

- **Prerequisites** Caster level 1st

**Benefit**: You can create a scroll of any spell that you know. The base price of a scroll is its spell level x its caster level x 25 gp. To scribe a scroll, you must spend 1/25 of this base price in XP and use up raw materials costing one-half of this base price.

Any scroll that stores a spell with a costly material component or an XP cost also carries a commensurate cost. In addition to the costs derived from the base price, you must expend the material component or pay the XP when scribing the scroll.
