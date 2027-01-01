---
srd-type: "feat"
section: "Feats"
prerequisites: "Caster level 7th, Craft Wondrous Item."
status: draft
pi-review: 2026-11-10
tags: [item-creation]
kind: "Item creation feat"
summary: "You can create any magical charms, bracelets and necklaces whose prerequisites you meet."
cssclasses: [srd-card, srd-feat]
cards:
  - id: craft-charms-and-bracelets
    name: "Craft Charms and Bracelets"
    tags: [feat, item-creation, magus-bonus, unique, wizard-bonus]
    prerequisites:
      - query: query-caster-level
        minimum: 7
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: craft-wondrous-item
        count: 1
        as-of: levels
---

# Craft Charms and Bracelets

_Item creation feat_

- **Prerequisites** Caster level 7th, [[rangoric-srd/feats/Craft Wondrous Item|Craft Wondrous Item]]

You can create magical charms and the bracelets and necklaces that hold them.

**Benefit**: You can create any magical [[rangoric-srd/magic-items/charms/Charms|charms]], [[rangoric-srd/magic-items/charms/Charm Bracelet|bracelets]] and necklaces whose prerequisites you meet. To enchant a charm, bracelet or necklace, the spellcaster must spend 1/25 of the item’s price in XP and use up raw materials costing half of this price (see [[rangoric-srd/magic-items/Creating Magic Items|Creating Magic Items]]).

**Special**: Bracelets and necklaces crafted using this feat confer the magical bonuses and abilities present in any charms attached to them, up to a limit of five charms per bracelet or necklace.
