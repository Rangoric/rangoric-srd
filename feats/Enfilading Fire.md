---
srd-type: "feat"
section: "Feats"
prerequisites: "Point Blank Shot, Precise Shot, one other teamwork feat."
status: draft
pi-review: 2026-11-09
tags: [fighter-bonus, teamwork]
kind: "Fighter bonus, teamwork feat"
summary: "You receive a +2 bonus on ranged attacks made against a foe flanked by 1 or more allies with this feat."
cssclasses: [srd-card, srd-feat]
cards:
  - id: enfilading-fire
    name: "Enfilading Fire"
    tags: [feat, fighter-bonus, magus-bonus, teamwork, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: point-blank-shot
        count: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: precise-shot
        count: 1
        as-of: levels
      - query: query-teamwork-feats
        minimum: 1
        as-of: levels
---

# Enfilading Fire

_Fighter bonus, teamwork feat_

- **Prerequisites** [[rangoric-srd/feats/Point Blank Shot|Point Blank Shot]], [[rangoric-srd/feats/Precise Shot|Precise Shot]], one other [[rangoric-srd/feats/Feats Overview#^teamwork-feats|teamwork feat]]

Your ranged attacks take advantage of the flanking maneuvers of allies.

**Benefit**: You receive a +2 bonus on ranged attacks made against a foe [[rangoric-srd/combat/Combat Modifiers#Flanking|flanked]] by 1 or more allies with this feat.
