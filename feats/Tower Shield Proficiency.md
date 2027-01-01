---
srd-type: "feat"
section: "Feats"
prerequisites: "Shield Proficiency."
status: draft
pi-review: scanned 2026-10-15
tags: [fighter-bonus]
kind: "Fighter bonus feat"
summary: "You can use a tower shield and suffer only the standard penalties."
cssclasses: [srd-card, srd-feat]
cards:
  - id: tower-shield-proficiency
    name: "Tower Shields"
    tags: [proficiency]
    on: Shield Proficiency
    type: base
    magnitude: 2
  - id: tower-shield-proficiency-feat
    name: "Tower Shield Proficiency"
    tags: [feat, fighter-bonus, magus-bonus, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: shield-proficiency
        count: 1
        as-of: levels
      - query: query-card-for-good-by-id
        query-params:
          id: tower-shield-proficiency
        maximum: 0
        as-of: levels
        choosing-only: true
    decks:
      - id: proficiency
        cards: [tower-shield-proficiency]
---

# Tower Shield Proficiency

_Fighter bonus feat_

- **Prerequisites** Shield Proficiency

**Benefit**: You can use a tower shield and suffer only the standard penalties.

**Normal**: See _Nonproficient with Armor Worn_ in [[rangoric-srd/equipment/Equipment Armor#Armor Qualities|Equipment Armor]] for using a shield with which you are not proficient.

**Special**: A class whose shield proficiencies include tower shields gives this feat as a bonus feat, so its characters need not select it; each class says which shields it is proficient with.
