---
srd-type: "feat"
section: "Feats"
status: draft
pi-review: scanned 2026-10-15
tags: [fighter-bonus]
kind: "Fighter bonus feat"
summary: "You can use a shield and take only the standard penalties."
cssclasses: [srd-card, srd-feat]
cards:
  - id: shield-proficiency
    name: "Shields"
    tags: [proficiency]
    effects:
      - on: Shield Proficiency
        type: base
        magnitude: 1
      - on: Proficient # throwing a lastthrow shield (equipment/armor/Lastthrow Shield)
        type: base
        magnitude: 1
        for: lastthrow-shield-throw
  - id: shield-proficiency-feat
    name: "Shield Proficiency"
    tags: [feat, fighter-bonus, magus-bonus, unique]
    prerequisites:
      - query: query-card-for-good-by-id
        query-params:
          id: shield-proficiency
        maximum: 0
        as-of: levels
        choosing-only: true
    decks:
      - id: proficiency
        cards: [shield-proficiency]
---

# Shield Proficiency

_Fighter bonus feat_

**Benefit**: You can use a shield and take only the standard penalties.

**Normal**: See _Nonproficient with Armor Worn_ in [[rangoric-srd/equipment/Equipment Armor#Armor Qualities|Equipment Armor]] for using a shield with which you are not proficient.

**Special**: A class whose proficiencies include shields, and not only bucklers or light shields, gives this feat as a bonus feat, so its characters need not select it; each class says which shields it is proficient with.
