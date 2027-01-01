---
srd-type: "feat"
section: "Feats"
prerequisites: "Deception 1 rank, Combat Reflexes, Feint Partner, base attack bonus +6."
status: draft
pi-review: 2026-11-09
tags: [fighter-bonus, teamwork]
kind: "Fighter bonus, teamwork feat"
summary: "Whenever an ally who also has this feat successfully feints against an opponent, that opponent provokes an attack of opportunity from you."
cssclasses: [srd-card, srd-feat]
cards:
  - id: improved-feint-partner
    name: "Improved Feint Partner"
    tags: [feat, fighter-bonus, magus-bonus, teamwork, unique]
    prerequisites:
      - query: query-skill-ranks
        query-params:
          skill: Deception
        minimum: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: combat-reflexes
        count: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: feint-partner
        count: 1
        as-of: levels
      - query: query-base-attack-bonus
        minimum: 6
        as-of: levels
---

# Improved Feint Partner

_Fighter bonus, teamwork feat_

- **Prerequisites** [[rangoric-srd/skills/Deception|Deception]] 1 rank, [[rangoric-srd/feats/Combat Reflexes|Combat Reflexes]], [[rangoric-srd/feats/Feint Partner|Feint Partner]], base attack bonus +6

Knowledge of your companions’ tricks and techniques allow you to take even greater advantage of your allies’ feints.

**Benefit**: Whenever an ally who also has this feat successfully [[rangoric-srd/combat/Combat Special Attacks#Feint|feints]] against an opponent, that opponent provokes an [[rangoric-srd/combat/Combat Initiative and Attacks of Opportunity#Attacks of Opportunity|attack of opportunity]] from you.
