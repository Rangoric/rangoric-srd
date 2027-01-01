---
srd-type: "feat"
section: "Feats"
prerequisites: "Armor Proficiency (light)."
status: draft
pi-review: 2026-11-15
tags: [fighter-bonus]
kind: "Fighter bonus feat"
summary: "See Armor Proficiency (light)."
cssclasses: [srd-card, srd-feat]
cards:
  - id: armor-proficiency-medium
    name: "Medium Armor"
    tags: [proficiency]
    on: Armor Proficiency
    type: base
    magnitude: 2
  - id: armor-proficiency-medium-feat
    name: "Armor Proficiency (Medium)"
    tags: [feat, fighter-bonus, magus-bonus, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: armor-proficiency-light
        count: 1
        as-of: levels
      - query: query-card-for-good-by-id
        query-params:
          id: armor-proficiency-medium
        maximum: 0
        as-of: levels
        choosing-only: true
    decks:
      - id: proficiency
        cards: [armor-proficiency-medium]
---

# Armor Proficiency (Medium)

_Fighter bonus feat_

- **Prerequisites** [[rangoric-srd/feats/Armor Proficiency (Light)|Armor Proficiency (light)]]

**Benefit**: See [[rangoric-srd/feats/Armor Proficiency (Light)|Armor Proficiency (light)]].

**Normal**: See _Nonproficient with Armor Worn_ in [[rangoric-srd/equipment/Equipment Armor#Armor Qualities|Equipment Armor]] for wearing armor with which you are not proficient.

**Special**: A class whose armor proficiencies include medium armor gives this feat as a bonus feat, so its characters need not select it; each class says which armor it is proficient with.
