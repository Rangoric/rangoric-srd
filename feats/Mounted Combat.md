---
srd-type: "feat"
section: "Feats"
prerequisites: "Animal Handling 1 rank."
status: draft
pi-review: scanned 2026-10-15
tags: [fighter-bonus]
kind: "Fighter bonus feat"
summary: "Once per round when your mount is hit in combat, you may attempt an Animal Handling check (as a reaction) to negate the hit."
cssclasses: [srd-card, srd-feat]
cards:
  - id: mounted-combat
    name: "Mounted Combat"
    tags: [bloodrager-bonus/celestial, combat-style/mounted, feat, fighter-bonus, magus-bonus, sorcerer-bonus/accursed, sorcerer-bonus/celestial, unique]
    prerequisites:
      - query: query-skill-ranks
        query-params:
          skill: Animal Handling
        minimum: 1
        as-of: levels
---

# Mounted Combat

_Fighter bonus feat_

- **Prerequisites** Animal Handling 1 rank

**Benefit**: Once per round when your mount is hit in combat, you may attempt an Animal Handling check (as a reaction) to negate the hit. The hit is negated if your Animal Handling check result is greater than the opponent’s attack roll. (Essentially, the Animal Handling check result becomes the mount’s Armor Class if it’s higher than the mount’s regular AC.)
