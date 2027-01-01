---
srd-type: "feat"
section: "Feats"
prerequisites: "Monster lore class feature."
status: draft
pi-review: 2026-11-10
kind: "Feat"
summary: "You gain a sacred bonus on all skill checks to identify the abilities and weaknesses of creatures equal to 1/2 your level in classes that grant you the monster lore class feature."
cssclasses: [srd-card, srd-feat]
cards:
  - id: improved-monster-lore
    name: "Improved Monster Lore"
    tags: [feat, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: inquisitor-monster-lore
        count: 1
        as-of: levels
    effects:
      - on: Identify Creatures
        type: sacred
        magnitude: 1
        conditional-when-query: query-inquisitor-level
        conditional-minimum: 2
      - on: Identify Creatures
        type: sacred
        magnitude: 2
        conditional-when-query: query-inquisitor-level
        conditional-minimum: 4
      - on: Identify Creatures
        type: sacred
        magnitude: 3
        conditional-when-query: query-inquisitor-level
        conditional-minimum: 6
      - on: Identify Creatures
        type: sacred
        magnitude: 4
        conditional-when-query: query-inquisitor-level
        conditional-minimum: 8
      - on: Identify Creatures
        type: sacred
        magnitude: 5
        conditional-when-query: query-inquisitor-level
        conditional-minimum: 10
      - on: Identify Creatures
        type: sacred
        magnitude: 6
        conditional-when-query: query-inquisitor-level
        conditional-minimum: 12
      - on: Identify Creatures
        type: sacred
        magnitude: 7
        conditional-when-query: query-inquisitor-level
        conditional-minimum: 14
      - on: Identify Creatures
        type: sacred
        magnitude: 8
        conditional-when-query: query-inquisitor-level
        conditional-minimum: 16
      - on: Identify Creatures
        type: sacred
        magnitude: 9
        conditional-when-query: query-inquisitor-level
        conditional-minimum: 18
      - on: Identify Creatures
        type: sacred
        magnitude: 10
        conditional-when-query: query-inquisitor-level
        conditional-minimum: 20
---

# Improved Monster Lore

_Feat_

- **Prerequisites** [[rangoric-srd/classes/Inquisitor (Class)#^inquisitor-monster-lore|monster lore]] class feature

You are obsessed with the abilities and weaknesses of monsters.

**Benefit**: You gain a sacred bonus on all skill checks to [[rangoric-srd/skills/Identifying Creatures|identify the abilities and weaknesses of creatures]] equal to 1/2 your level in classes that grant you the monster lore class feature.
