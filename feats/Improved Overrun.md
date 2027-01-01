---
srd-type: "feat"
section: "Feats"
prerequisites: "Str 13, Power Attack, base attack bonus +1."
status: draft
pi-review: scanned 2026-10-15
tags: [fighter-bonus]
kind: "Fighter bonus feat"
summary: "You don’t provoke an attack of opportunity when you attempt a overrun. You gain a +2 bonus on checks to overrun a foe, and a +2 bonus to your CMD when an opponent tries to overrun you. Targets of your overrun can’t choose to avoid you."
cssclasses: [srd-card, srd-feat]
cards:
  - id: improved-overrun
    name: "Improved Overrun"
    tags: [feat, fighter-bonus, magus-bonus, unique]
    prerequisites:
      - query: query-strength
        minimum: 13
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: power-attack
        count: 1
        as-of: levels
      - query: query-base-attack-bonus
        minimum: 1
        as-of: levels
    effects:
      - on: CMB
        type: untyped
        magnitude: 2
        for-tags: combat-maneuver/overrun
      - on: CMD
        type: untyped
        magnitude: 2
        for-tags: combat-maneuver/overrun
      - on: Maneuver Without Provoking
        type: base
        magnitude: 1
        for-tags: combat-maneuver/overrun
      - on: Overrun Not Avoidable
        type: base
        magnitude: 1
---

# Improved Overrun

_Fighter bonus feat_

- **Prerequisites** Str 13, [[rangoric-srd/feats/Power Attack|Power Attack]], base attack bonus +1

**Benefit**: You don’t provoke an attack of opportunity when you attempt a [[rangoric-srd/combat/Combat Maneuvers#Overrun|overrun]]. You gain a +2 bonus on checks to overrun a foe, and a +2 bonus to your [[rangoric-srd/combat/Combat Maneuvers#Combat Maneuver Defense|CMD]] when an opponent tries to overrun you. Targets of your overrun can’t choose to avoid you.

**Normal**: You provoke an attack of opportunity when you attempt a overrun combat maneuver.
