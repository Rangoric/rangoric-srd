---
srd-type: "feat"
section: "Feats"
prerequisites: "Int 13, ability to cast 1st-level paladin spells."
status: draft
pi-review: 2026-11-06
kind: "Feat"
summary: "Choose a 1st-, a 2nd-, a 3rd- and a 4th-level spell from the bard or cleric spell list. Add them to your paladin spell list as paladin spells of those levels. Once chosen, they can’t be changed."
cssclasses: [srd-card, srd-feat]
cards:
  - id: unsanctioned-knowledge
    name: "Unsanctioned Knowledge"
    tags: [feat, unique]
    prerequisites:
      - query: query-intelligence
        minimum: 13
        as-of: levels
      - query: query-casts-spell-level
        query-params:
          casting: spellcasting/paladin
          spell-level: 1
        minimum: 1
        as-of: levels
---

# Unsanctioned Knowledge

_Feat_

- **Prerequisites** Int 13, ability to cast 1st-level [[rangoric-srd/classes/Paladin|paladin]] spells

You have searched though forbidden texts and are privy to powerful but proscribed magic.

**Benefit**: Choose a 1st-, a 2nd-, a 3rd- and a 4th-level spell from the bard or cleric spell list. Add them to your paladin spell list as paladin spells of those levels. Once chosen, they can’t be changed.
