---
srd-type: "feat"
section: "Feats"
prerequisites: "Int 13, Combat Expertise."
status: draft
pi-review: 2026-11-02
tags: [fighter-bonus]
kind: "Fighter bonus feat"
summary: "You don’t provoke an attack of opportunity when you attempt a steal. You gain a +2 bonus on checks to steal an item from a foe, and a +2 bonus to your CMD when an opponent tries to steal an item from you."
cssclasses: [srd-card, srd-feat]
cards:
  - id: improved-steal
    name: "Improved Steal"
    tags: [combat-style/underhanded, feat, fighter-bonus, magus-bonus, unique]
    prerequisites:
      - query: query-intelligence
        minimum: 13
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: combat-expertise
        count: 1
        as-of: levels
---

# Improved Steal

_Fighter bonus feat_

- **Prerequisites** Int 13, [[rangoric-srd/feats/Combat Expertise|Combat Expertise]]

You have a knack for snatching items from your opponents.

**Benefit**: You don’t provoke an attack of opportunity when you attempt a [[rangoric-srd/combat/Combat Maneuvers#Steal|steal]]. You gain a +2 bonus on checks to steal an item from a foe, and a +2 bonus to your [[rangoric-srd/combat/Combat Maneuvers#Combat Maneuver Defense|CMD]] when an opponent tries to steal an item from you.

**Normal**: You provoke an attack of opportunity when you attempt a steal combat maneuver.
