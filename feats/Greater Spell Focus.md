---
srd-type: "feat"
section: "Feats"
status: draft
pi-review: scanned 2026-10-15
kind: "Feat"
summary: "Add +1 to the attack bonus of all spells from the school of magic you select. This bonus stacks with the bonus from Spell Focus."
cssclasses: [srd-card, srd-feat]
cards:
  - id: greater-spell-focus
    name: "Greater Spell Focus"
    tags: [feat]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: spell-focus
        count: 1
        as-of: levels
    decks:
      - id: greater-spell-focus-school
        name: "School"
        capacity:
          - tag: school-choice/greater-spell-focus
            value: 1
  - id: greater-spell-focus-abjuration
    name: "Greater Spell Focus (Abjuration)"
    short-name: "Abjuration"
    tags: [school-choice/greater-spell-focus, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: spell-focus-abjuration
        count: 1
        as-of: levels
    on: Spell Attack
    type: greater-spell-focus
    magnitude: 1
    for-tags: school/abjuration
  - id: greater-spell-focus-conjuration
    name: "Greater Spell Focus (Conjuration)"
    short-name: "Conjuration"
    tags: [school-choice/greater-spell-focus, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: spell-focus-conjuration
        count: 1
        as-of: levels
    on: Spell Attack
    type: greater-spell-focus
    magnitude: 1
    for-tags: school/conjuration
  - id: greater-spell-focus-divination
    name: "Greater Spell Focus (Divination)"
    short-name: "Divination"
    tags: [school-choice/greater-spell-focus, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: spell-focus-divination
        count: 1
        as-of: levels
    on: Spell Attack
    type: greater-spell-focus
    magnitude: 1
    for-tags: school/divination
  - id: greater-spell-focus-enchantment
    name: "Greater Spell Focus (Enchantment)"
    short-name: "Enchantment"
    tags: [school-choice/greater-spell-focus, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: spell-focus-enchantment
        count: 1
        as-of: levels
    on: Spell Attack
    type: greater-spell-focus
    magnitude: 1
    for-tags: school/enchantment
  - id: greater-spell-focus-evocation
    name: "Greater Spell Focus (Evocation)"
    short-name: "Evocation"
    tags: [school-choice/greater-spell-focus, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: spell-focus-evocation
        count: 1
        as-of: levels
    on: Spell Attack
    type: greater-spell-focus
    magnitude: 1
    for-tags: school/evocation
  - id: greater-spell-focus-illusion
    name: "Greater Spell Focus (Illusion)"
    short-name: "Illusion"
    tags: [school-choice/greater-spell-focus, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: spell-focus-illusion
        count: 1
        as-of: levels
    on: Spell Attack
    type: greater-spell-focus
    magnitude: 1
    for-tags: school/illusion
  - id: greater-spell-focus-necromancy
    name: "Greater Spell Focus (Necromancy)"
    short-name: "Necromancy"
    tags: [school-choice/greater-spell-focus, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: spell-focus-necromancy
        count: 1
        as-of: levels
    on: Spell Attack
    type: greater-spell-focus
    magnitude: 1
    for-tags: school/necromancy
  - id: greater-spell-focus-transmutation
    name: "Greater Spell Focus (Transmutation)"
    short-name: "Transmutation"
    tags: [school-choice/greater-spell-focus, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: spell-focus-transmutation
        count: 1
        as-of: levels
    on: Spell Attack
    type: greater-spell-focus
    magnitude: 1
    for-tags: school/transmutation
---

# Greater Spell Focus

_Feat_

Choose a school of magic to which you already have applied the Spell Focus feat.

**Benefit**: Add +1 to the attack bonus of all spells from the school of magic you select. This bonus stacks with the bonus from Spell Focus.

**Special**: You can gain this feat multiple times. Its effects do not stack. Each time you take the feat, it applies to a new school of magic to which you already have applied the Spell Focus feat.
