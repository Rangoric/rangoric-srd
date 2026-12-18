---
srd-type: "feat"
section: "Feats"
prerequisites: "Ability to cast arcane spells."
status: draft
pi-review: 2026-11-02
tags: [fighter-bonus]
cards:
  - id: arcane-strike
    name: "Arcane Strike"
    tags: [feat, fighter-bonus, magus-bonus, sorcerer-bonus/boreal, sorcerer-bonus/destined, sorcerer-bonus/ghoul, unique]
    prerequisites:
      - query: query-casts-spells
        query-params:
          casting: spell-type/arcane
        minimum: 1
        as-of: levels
---

# Arcane Strike

You draw upon your arcane power to enhance your weapons with magical energy.

**Prerequisites**: Ability to cast arcane spells.

**Benefit**: As a swift action, you can imbue your weapons with a fraction of your power. For 1 round, your weapons deal +1 damage and are treated as magic for the purpose of overcoming damage reduction. For every five caster levels you possess, this bonus increases by +1, to a maximum of +5 at 20th level.
