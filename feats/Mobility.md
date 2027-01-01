---
srd-type: "feat"
section: "Feats"
prerequisites: "Dex 13, Dodge."
status: draft
pi-review: scanned 2026-10-15
tags: [fighter-bonus]
kind: "Fighter bonus feat"
summary: "You get a +4 dodge bonus to Armor Class against attacks of opportunity caused when you move out of or within a threatened area. A condition that makes you lose your Dexterity bonus to Armor Class (if any) also makes you lose dodge bonuses."
cssclasses: [srd-card, srd-feat]
cards:
  - id: mobility
    name: "Mobility"
    tags: [bloodrager-bonus/celestial, bloodrager-bonus/fey, bloodrager-bonus/undead, feat, fighter-bonus, magus-bonus, monk-bonus, monk-bonus-level/6, sorcerer-bonus/aquatic, sorcerer-bonus/celestial, sorcerer-bonus/fey, unique]
    prerequisites:
      - query: query-dexterity
        minimum: 13
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: dodge
        count: 1
        as-of: levels
    on: AC
    type: dodge
    magnitude: 4
    for-tags: provoked-by-movement
    for-query: query-weapon-mobility-counts
  - id: query-weapon-mobility-counts # 1 unless the attacker has Counter Reflexes; about no attacker 0
    name: "Mobility against This Foe"
    tags: [query]
    steps:
      - add: 1
      - subtract-opponent-query: query-card-by-id
        query-params:
          id: counter-reflexes
      - at-least: 0
---

# Mobility

_Fighter bonus feat_

- **Prerequisites** Dex 13, Dodge

**Benefit**: You get a +4 dodge bonus to Armor Class against attacks of opportunity caused when you move out of or within a threatened area. A condition that makes you lose your Dexterity bonus to Armor Class (if any) also makes you lose dodge bonuses.

Dodge bonuses stack with each other, unlike most types of bonuses.
