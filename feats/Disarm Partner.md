---
srd-type: "feat"
section: "Feats"
prerequisites: "Base attack bonus +1."
status: draft
pi-review: 2026-11-09
tags: [fighter-bonus, teamwork]
kind: "Fighter bonus, teamwork feat"
summary: "When an ally with this feat fails a disarm combat maneuver check made on his turn against an opponent within your melee reach, as an immediate action you can attempt a disarm combat maneuver check against that foe."
cssclasses: [srd-card, srd-feat]
cards:
  - id: disarm-partner
    name: "Disarm Partner"
    tags: [feat, fighter-bonus, magus-bonus, teamwork, unique]
    prerequisites:
      - query: query-base-attack-bonus
        minimum: 1
        as-of: levels
---

# Disarm Partner

_Fighter bonus, teamwork feat_

- **Prerequisites** Base attack bonus +1

When your ally fails to disarm an opponent within your reach, you can try to disarm that same foe.

**Benefit**: When an ally with this feat fails a [[rangoric-srd/combat/Combat Maneuvers#Disarm|disarm]] combat maneuver check made on his turn against an opponent within your melee reach, as an immediate action you can attempt a disarm combat maneuver check against that foe.
