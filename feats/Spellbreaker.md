---
srd-type: "feat"
section: "Feats"
prerequisites: "Disruptive, fighter level 10th."
status: draft
pi-review: 2026-11-02
tags: [fighter-bonus]
kind: "Fighter bonus feat"
summary: "Enemies in your threatened area who fail their checks to cast spells on the defensive provoke attacks of opportunity from you."
cssclasses: [srd-card, srd-feat]
cards:
  - id: spellbreaker
    name: "Spellbreaker"
    tags: [bloodrager-bonus/arcane, feat, fighter-bonus, magus-bonus, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: disruptive
        count: 1
        as-of: levels
      - query: query-feat-fighter-level
        minimum: 10
        as-of: levels
    on: Failed Defensive Casting Provokes
    type: base
    magnitude: 1
---

# Spellbreaker

_Fighter bonus feat_

- **Prerequisites** [[rangoric-srd/feats/Disruptive|Disruptive]], fighter level 10th

You can strike at enemy spellcasters who fail to cast defensively when you threaten them.

**Benefit**: Enemies in your threatened area who fail their checks to cast spells on the defensive provoke attacks of opportunity from you.

**Normal**: Enemies who fail to cast spells on the defensive don’t provoke attacks of opportunity.
