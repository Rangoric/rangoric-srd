---
srd-type: "feat"
section: "Feats"
prerequisites: "Base attack bonus +4."
status: draft
pi-review: 2026-11-09
tags: [fighter-bonus, teamwork]
kind: "Fighter bonus, teamwork feat"
summary: "Whenever you and an ally who also has this feat are flanking the same creature, your flanking bonus on attack rolls increases to +4."
cssclasses: [srd-card, srd-feat]
cards:
  - id: outflank
    name: "Outflank"
    tags: [feat, fighter-bonus, magus-bonus, teamwork, unique]
    prerequisites:
      - query: query-base-attack-bonus
        minimum: 4
        as-of: levels
---

# Outflank

_Fighter bonus, teamwork feat_

- **Prerequisites** Base attack bonus +4

You look for every edge when flanking an enemy.

**Benefit**: Whenever you and an ally who also has this feat are [[rangoric-srd/combat/Combat Modifiers#Flanking|flanking]] the same creature, your flanking bonus on attack rolls increases to +4. In addition, whenever you score a [[rangoric-srd/combat/Combat Actions#^critical-hits|critical hit]] against the flanked creature, it provokes an [[rangoric-srd/combat/Combat Initiative and Attacks of Opportunity#Attacks of Opportunity|attack of opportunity]] from your ally.
