---
srd-type: "feat"
section: "Feats"
prerequisites: "Dex 13, Dodge, Weapon Focus with selected thrown weapon."
status: draft
pi-review: 2026-11-06
tags: [fighter-bonus]
kind: "Fighter bonus feat"
summary: "Choose a type of thrown weapon. You don’t provoke attacks of opportunity for making ranged attacks with it."
cssclasses: [srd-card, srd-feat]
cards:
  - id: close-quarters-thrower
    name: "Close-Quarters Thrower"
    tags: [feat, fighter-bonus, magus-bonus, unique]
    pick-tags: [weapon, thrown]
    prerequisites:
      - query: query-dexterity
        minimum: 13
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: dodge
        minimum: 1
        as-of: levels
      - query: query-weapon-focus
        about: pick
        minimum: 1
        as-of: levels
    effects:
      - on: Ranged Without Provoking
        type: base
        magnitude: 1
        for: pick
---

# Close-Quarters Thrower

_Fighter bonus feat_

- **Prerequisites** Dex 13, [[rangoric-srd/feats/Dodge|Dodge]], [[rangoric-srd/feats/Weapon Focus|Weapon Focus]] with the selected thrown weapon

You are agile enough to avoid melee attacks while throwing weapons or bombs.

**Benefit**: Choose a type of thrown weapon. You don’t provoke [[rangoric-srd/combat/Combat Initiative and Attacks of Opportunity|attacks of opportunity]] for making ranged attacks with it.

**Normal**: Making a ranged attack provokes attacks of opportunity.
