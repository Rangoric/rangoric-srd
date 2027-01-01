---
srd-type: "feat"
section: "Feats"
prerequisites: "You have at least two other teamwork feats, base attack bonus +10."
status: draft
pi-review: 2026-11-09
tags: [fighter-bonus, teamwork]
kind: "Fighter bonus, teamwork feat"
summary: "When an ally with this feat charges a creature that is no further away from you than your speed, you can, as an immediate action, charge that creature. You must be able to follow all of the normal charge rules."
cssclasses: [srd-card, srd-feat]
cards:
  - id: coordinated-charge
    name: "Coordinated Charge"
    tags: [feat, fighter-bonus, magus-bonus, teamwork, unique]
    prerequisites:
      - query: query-teamwork-feats
        minimum: 2
        as-of: levels
      - query: query-base-attack-bonus
        minimum: 10
        as-of: levels
---

# Coordinated Charge

_Fighter bonus, teamwork feat_

- **Prerequisites** You have at least two other [[rangoric-srd/feats/Feats Overview#^teamwork-feats|teamwork feats]], base attack bonus +10

You are an expert at leading your allies into the fray.

**Benefit**: When an ally with this feat charges a creature that is no further away from you than your speed, you can, as an immediate action, [[rangoric-srd/combat/Combat Special Attacks#Charge|charge]] that creature. You must be able to follow all of the normal charge rules.
