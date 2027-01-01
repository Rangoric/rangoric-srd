---
srd-type: "feat"
section: "Feats"
prerequisites: "Str 13, Int 13, Combat Expertise, Power Attack."
status: draft
pi-review: 2026-11-09
tags: [fighter-bonus, teamwork]
kind: "Fighter bonus, teamwork feat"
summary: "When you use the aid another action to grant an ally who also has this feat a +2 bonus on a bull rush or trip combat maneuver check, the ally can attempt that maneuver even against foes two or more size categories larger than herself."
cssclasses: [srd-card, srd-feat]
cards:
  - id: harder-they-fall
    name: "Harder They Fall"
    tags: [feat, fighter-bonus, magus-bonus, teamwork, unique]
    prerequisites:
      - query: query-strength
        minimum: 13
        as-of: levels
      - query: query-intelligence
        minimum: 13
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: combat-expertise
        count: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: power-attack
        count: 1
        as-of: levels
---

# Harder They Fall

_Fighter bonus, teamwork feat_

- **Prerequisites** Str 13, Int 13, [[rangoric-srd/feats/Combat Expertise|Combat Expertise]], [[rangoric-srd/feats/Power Attack|Power Attack]]

You can work with an ally to move or knock over a foe thats too large for either of you to overcome alone.

**Benefit**: When you use the [[rangoric-srd/combat/Combat Special Attacks#Aid Another|aid another]] action to grant an ally who also has this feat a +2 bonus on a [[rangoric-srd/combat/Combat Maneuvers#Bull Rush|bull rush]] or [[rangoric-srd/combat/Combat Maneuvers#Trip|trip]] combat maneuver check, the ally can attempt that maneuver even against foes two or more size categories larger than herself.
