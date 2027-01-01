---
srd-type: "feat"
section: "Feats"
prerequisites: "Fighter level 6th."
status: draft
pi-review: 2026-11-02
tags: [fighter-bonus]
kind: "Fighter bonus feat"
summary: "The DC to cast spells on the defensive increases by 4 for all enemies within your threatened area."
cssclasses: [srd-card, srd-feat]
cards:
  - id: disruptive
    name: "Disruptive"
    tags: [bloodrager-bonus/arcane, feat, fighter-bonus, magus-bonus, unique]
    prerequisites:
      - query: query-feat-fighter-level
        minimum: 6
        as-of: levels
    on: Defensive Casting DC
    type: base
    magnitude: 4
---

# Disruptive

_Fighter bonus feat_

- **Prerequisites** Fighter level 6th

Your training makes it difficult for enemy spellcasters to safely cast spells near you.

**Benefit**: The DC to cast spells [[rangoric-srd/rules/Concentration (Check)|on the defensive]] increases by 4 for all enemies within your threatened area. This applies only if you know where the enemy is and can make an attack of opportunity against it; if you can make only one attack of opportunity per round and have already used it, it doesn’t apply.
