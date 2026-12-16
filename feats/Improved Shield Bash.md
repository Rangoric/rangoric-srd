---
srd-type: "feat"
section: "Feats"
prerequisites: "Shield Proficiency."
status: draft
pi-review: scanned 2026-10-15
tags: [fighter-bonus]
cards:
  - id: improved-shield-bash
    name: "Improved Shield Bash"
    tags: [combat-style/two-weapon, combat-style/weapon-and-shield, feat, fighter-bonus, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: shield-proficiency
        count: 1
---

# Improved Shield Bash

**Prerequisite**: Shield Proficiency.

**Benefit**: When you perform a shield bash, you may still apply the shield’s shield bonus to your AC.

**Normal**: Without this feat, a character who performs a shield bash loses the shield’s shield bonus to AC until his or her next turn.
