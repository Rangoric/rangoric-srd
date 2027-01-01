---
srd-type: "feat"
section: "Feats"
prerequisites: "Disarm Partner, base attack bonus +5."
status: draft
pi-review: 2026-11-09
tags: [fighter-bonus, teamwork]
kind: "Fighter bonus, teamwork feat"
summary: "When an ally with this feat fails a disarm combat maneuver check made on his turn against a foe that’s within your melee reach, you can make an attack of opportunity against that foe."
cssclasses: [srd-card, srd-feat]
cards:
  - id: improved-disarm-partner
    name: "Improved Disarm Partner"
    tags: [feat, fighter-bonus, magus-bonus, teamwork, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: disarm-partner
        count: 1
        as-of: levels
      - query: query-base-attack-bonus
        minimum: 5
        as-of: levels
---

# Improved Disarm Partner

_Fighter bonus, teamwork feat_

- **Prerequisites** [[rangoric-srd/feats/Disarm Partner|Disarm Partner]], base attack bonus +5

You are ever the opportunist.

**Benefit**: When an ally with this feat fails a disarm combat maneuver check made on his turn against a foe that’s within your melee reach, you can make an [[rangoric-srd/combat/Combat Initiative and Attacks of Opportunity#Attacks of Opportunity|attack of opportunity]] against that foe. If that attack of opportunity hits the foe, you can also attempt a [[rangoric-srd/combat/Combat Maneuvers#Disarm|disarm]] combat maneuver check against that opponent as part of that attack of opportunity.
