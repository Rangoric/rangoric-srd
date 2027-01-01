---
srd-type: "feat"
section: "Feats"
prerequisites: "Shield Proficiency."
status: draft
pi-review: scanned 2026-10-15
tags: [fighter-bonus]
kind: "Fighter bonus feat"
summary: "When you perform a shield bash, you may still apply the shield’s shield bonus to your AC."
cssclasses: [srd-card, srd-feat]
cards:
  - id: improved-shield-bash
    name: "Improved Shield Bash"
    tags: [combat-style/two-weapon, combat-style/weapon-and-shield, feat, fighter-bonus, magus-bonus, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: shield-proficiency
        count: 1
        as-of: levels
  - id: query-weapon-shield-bash # 1 for a bash with a shield, whatever feats the basher has
    name: "Shield Bash"
    tags: [query]
    steps:
      - count-subject-tags: shield
      - subtract-query: query-weapon-shield-hand-weapon # a weapon fitted to a buckler is no bash
      - subtract-query: query-weapon-shield-thrown # a thrown shield is no bash: the throw takes it off the arm
      - at-least: 0
  - id: query-weapon-shield-bash-loses-ac # 1 for a bash with a shield: its AC is gone until the next action
    name: "Shield Bash Loses AC"
    tags: [query]
    steps:
      - add-query: query-weapon-shield-bash
      - subtract-query: query-card-by-id
        query-params:
          id: improved-shield-bash
      - at-least: 0
---

# Improved Shield Bash

_Fighter bonus feat_

- **Prerequisites** Shield Proficiency

**Benefit**: When you perform a shield bash, you may still apply the shield’s shield bonus to your AC.

**Normal**: Without this feat, a character who performs a shield bash loses the shield’s shield bonus to AC until his or her next turn.
