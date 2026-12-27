---
srd-type: "feat"
section: "Feats"
status: draft
pi-review: 2026-11-15
tags: [fighter-bonus]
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

**Benefit**: When you wear a type of armor with which you are proficient, the armor check penalty for that armor applies only to [[rangoric-srd/skills/Acrobatics|Acrobatics]], [[rangoric-srd/skills/Athletics|Athletics]], [[rangoric-srd/skills/Escape Artist|Escape Artist]], [[rangoric-srd/skills/Sleight of Hand|Sleight of Hand]], and [[rangoric-srd/skills/Stealth|Stealth]] checks.

**Normal**: A character who is wearing armor with which she is not proficient applies its armor check penalty to attack rolls and to all skill checks that involve moving, including riding checks.

**Special**: A class whose armor proficiencies include light armor gives this feat as a bonus feat, so its characters need not select it; each class says which armor it is proficient with.
