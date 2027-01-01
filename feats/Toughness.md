---
srd-type: "feat"
section: "Feats"
status: draft
pi-review: scanned 2026-10-15
kind: "Feat"
summary: "You gain +1 hit point per level, with a minimum of +3."
cssclasses: [srd-card, srd-feat]
cards:
  - id: toughness # its hit points are query-toughness-hit-points, which counts Hit Dice
    name: "Toughness"
    tags: [bloodrager-bonus/abyssal, bloodrager-bonus/draconic, bloodrager-bonus/undead, feat, sorcerer-bonus/aquatic, sorcerer-bonus/boreal, sorcerer-bonus/draconic, sorcerer-bonus/ghoul, sorcerer-bonus/protean, sorcerer-bonus/starsoul, sorcerer-bonus/undead, sorcerer-bonus/verdant, unique]
  - id: query-toughness-hit-points # 1 for each Hit Die, at least 3, while the feat is held
    name: "Hit Points from Toughness"
    tags: [query]
    steps:
      - add-query: query-hit-dice
      - at-least: 3
      - multiply-query: query-card-by-id
        query-params:
          id: toughness
---

# Toughness

_Feat_

**Benefit**: You gain +1 hit point per level, with a minimum of +3.
