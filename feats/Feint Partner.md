---
srd-type: "feat"
section: "Feats"
prerequisites: "Deception 1 rank."
status: draft
pi-review: 2026-11-09
tags: [fighter-bonus, teamwork]
cards:
  - id: feint-partner
    name: "Feint Partner"
    tags: [feat, fighter-bonus, magus-bonus, teamwork, unique]
    prerequisites:
      - query: query-skill-ranks
        query-params:
          skill: Deception
        minimum: 1
        as-of: levels
---

# Feint Partner

A little diversion is all you need to slip through your foe’s defenses.

**Prerequisites**: [[rangoric-srd/skills/Deception|Deception]] 1 rank.

**Benefit**: Whenever an ally who also has this feat successfully [[rangoric-srd/combat/Combat Special Attacks#Feint|feints]] an opponent, that opponent also loses his Dexterity bonus to AC against the next attack you make against him before the end of the feinting ally’s next turn.
