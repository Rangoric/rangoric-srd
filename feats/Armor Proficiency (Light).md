---
srd-type: "feat"
section: "Feats"
status: draft
pi-review: 2026-11-15
tags: [fighter-bonus]
kind: "Fighter bonus feat"
summary: "When you wear a type of armor with which you are proficient, the armor check penalty for that armor applies only to Acrobatics, Athletics, Escape Artist, Sleight of Hand, and Stealth checks."
cssclasses: [srd-card, srd-feat]
cards:
  - id: armor-proficiency-light
    name: "Light Armor"
    tags: [proficiency]
    on: Armor Proficiency
    type: base
    magnitude: 1
  - id: armor-proficiency-light-feat
    name: "Armor Proficiency (Light)"
    tags: [feat, fighter-bonus, magus-bonus, sorcerer-bonus/rakshasa, unique]
    prerequisites:
      - query: query-card-for-good-by-id
        query-params:
          id: armor-proficiency-light
        maximum: 0
        as-of: levels
        choosing-only: true
    decks:
      - id: proficiency
        cards: [armor-proficiency-light]
---

# Armor Proficiency (Light)

_Fighter bonus feat_

**Benefit**: When you wear a type of armor with which you are proficient, the armor check penalty for that armor applies only to [[rangoric-srd/skills/Acrobatics|Acrobatics]], [[rangoric-srd/skills/Athletics|Athletics]], [[rangoric-srd/skills/Escape Artist|Escape Artist]], [[rangoric-srd/skills/Sleight of Hand|Sleight of Hand]], and [[rangoric-srd/skills/Stealth|Stealth]] checks.

**Normal**: See _Nonproficient with Armor Worn_ in [[rangoric-srd/equipment/Equipment Armor#Armor Qualities|Equipment Armor]] for wearing armor with which you are not proficient.

**Special**: A class whose armor proficiencies include light armor gives this feat as a bonus feat, so its characters need not select it; each class says which armor it is proficient with.
