---
srd-type: "feat"
section: "Feats"
prerequisites: "Base attack bonus +1, half-orc or orc."
status: draft
pi-review: 2026-11-10
tags: [teamwork, ancestry-feat]
kind: "Ancestry, teamwork feat"
summary: "When charging during the same round as an ally with this feat, you gain a +2 bonus on attack and damage rolls in addition to the normal bonus for charging."
cssclasses: [srd-card, srd-feat]
cards:
  - id: horde-charge
    name: "Horde Charge"
    tags: [ancestry-feat, feat, teamwork, unique]
    prerequisites:
      - query: query-base-attack-bonus
        minimum: 1
        as-of: levels
      - query: query-horde-charge-ancestry
        minimum: 1
        as-of: levels
  - id: query-horde-charge-ancestry # 1 as a half-orc or an orc
    name: "Half-Orc or Orc"
    tags: [query]
    steps:
      - add-query: query-ancestry-half-orc
      - add-query: query-ancestry-orc
      - at-most: 1
---

# Horde Charge

_Ancestry, teamwork feat_

- **Prerequisites** Base attack bonus +1, [[rangoric-srd/ancestries/Half-Orc|half-orc]] or orc

When you charge with an ally, you are more deadly.

**Benefit**: When [[rangoric-srd/combat/Combat Special Attacks#Charge|charging]] during the same round as an ally with this feat, you gain a +2 bonus on attack and damage rolls in addition to the normal bonus for charging. If you can make multiple attacks on a charge, this bonus only applies to the first attack.
