---
srd-type: "feat"
section: "Feats"
prerequisites: "Base attack bonus +1, hobgoblin."
status: draft
pi-review: 2026-11-12
tags: [ancestry-feat]
cards:
  - id: hobgoblin-discipline
    name: "Hobgoblin Discipline"
    tags: [ancestry-feat, feat, unique]
    prerequisites:
      - query: query-base-attack-bonus
        minimum: 1
        as-of: levels
      - query: query-ancestry-hobgoblin
        count: 1
        as-of: levels
---

# Hobgoblin Discipline

The presence of other hobgoblins bolsters your resolve.

**Prerequisites**: Base attack bonus +1, [[rangoric-srd/ancestries/Hobgoblin|hobgoblin]].

**Benefit**: While you are within 30 feet of at least two other hobgoblins, you gain a +1 morale bonus on defenses.
