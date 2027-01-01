---
srd-type: "feat"
section: "Feats"
status: draft
pi-review: scanned 2026-10-15
kind: "Feat"
summary: "Add +1 to the attack bonus of all spells from the school of magic you select."
cssclasses: [srd-card, srd-feat]
cards:
  - id: spell-focus
    name: "Spell Focus"
    tags: [feat, sorcerer-bonus/arcane, sorcerer-bonus/ectoplasm, sorcerer-bonus/protean, sorcerer-bonus/psychic, sorcerer-bonus/undead]
    decks:
      - id: spell-focus-school
        name: "School"
        capacity:
          - tag: school-choice/spell-focus
            value: 1
  - id: spell-focus-abjuration
    name: "Spell Focus (Abjuration)"
    short-name: "Abjuration"
    tags: [school-choice/spell-focus, unique]
    on: Spell Attack
    type: spell-focus
    magnitude: 1
    for-tags: school/abjuration
  - id: spell-focus-conjuration
    name: "Spell Focus (Conjuration)"
    short-name: "Conjuration"
    tags: [school-choice/spell-focus, unique]
    on: Spell Attack
    type: spell-focus
    magnitude: 1
    for-tags: school/conjuration
  - id: spell-focus-divination
    name: "Spell Focus (Divination)"
    short-name: "Divination"
    tags: [school-choice/spell-focus, unique]
    on: Spell Attack
    type: spell-focus
    magnitude: 1
    for-tags: school/divination
  - id: spell-focus-enchantment
    name: "Spell Focus (Enchantment)"
    short-name: "Enchantment"
    tags: [school-choice/spell-focus, unique]
    on: Spell Attack
    type: spell-focus
    magnitude: 1
    for-tags: school/enchantment
  - id: spell-focus-evocation
    name: "Spell Focus (Evocation)"
    short-name: "Evocation"
    tags: [school-choice/spell-focus, unique]
    on: Spell Attack
    type: spell-focus
    magnitude: 1
    for-tags: school/evocation
  - id: spell-focus-illusion
    name: "Spell Focus (Illusion)"
    short-name: "Illusion"
    tags: [school-choice/spell-focus, unique]
    on: Spell Attack
    type: spell-focus
    magnitude: 1
    for-tags: school/illusion
  - id: spell-focus-necromancy
    name: "Spell Focus (Necromancy)"
    short-name: "Necromancy"
    tags: [school-choice/spell-focus, unique]
    on: Spell Attack
    type: spell-focus
    magnitude: 1
    for-tags: school/necromancy
  - id: spell-focus-transmutation
    name: "Spell Focus (Transmutation)"
    short-name: "Transmutation"
    tags: [school-choice/spell-focus, unique]
    on: Spell Attack
    type: spell-focus
    magnitude: 1
    for-tags: school/transmutation
---

# Spell Focus

_Feat_

Choose a school of magic.

**Benefit**: Add +1 to the attack bonus of all spells from the school of magic you select.

**Special**: You can gain this feat multiple times. Its effects do not stack. Each time you take the feat, it applies to a new school of magic.
