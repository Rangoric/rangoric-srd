---
srd-type: "skill"
section: "Skills"
key-ability: "Int"
status: draft
pi-review: 2026-11-25
tags: [core, magic, psionic]
cards:
  - id: mysticism-rank
    name: "Mysticism Rank"
    tags: [skill-rank]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: mysticism-rank
        minimum: 1
    on: Mysticism
    type: ranks
    magnitude: 1
  - id: query-skill-mysticism-trained
    name: "Mysticism Trained"
    tags: [query]
    steps:
      - add-value: Mysticism
        sum-of: [ranks]
      - at-most: 1
  - id: query-skill-mysticism-class-bonus
    name: "Mysticism Class Skill Bonus"
    tags: [query]
    steps:
      - add-query: query-skill-mysticism-trained
      - multiply-value: Mysticism
        best-of: [class-skill]
      - multiply: 3
  - id: query-skill-mysticism-ability
    name: "Mysticism Ability Modifier"
    tags: [query]
    steps:
      - add-query: query-intelligence-modifier
  - id: query-skill-mysticism
    name: "Mysticism"
    tags: [query]
    steps:
      - add-value: Mysticism
        best-of: [competence, insight, skill-focus, trait]
        sum-of: [ranks, ancestry, circumstance, untyped, penalty]
      - add-query: query-skill-mysticism-ability
      - add-query: query-skill-mysticism-class-bonus
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: class-skill-mysticism
    name: "Class Skill: Mysticism"
    short-name: "Mysticism"
    tags: [class-skill]
    on: Mysticism
    type: class-skill
    magnitude: 1
---

# Mysticism

Mysticism identifies magic of every kind: arcane spells, divine spells from gods and from nature, [[rangoric-srd/spells/Magic Overview#Psychic Magic|psychic spells]] and psionic powers. You use it to recognize a spell or power as it is cast or once it is in place, read glyphs and symbols, decipher written spells, and identify potions, power stones, psionic tattoos and the properties of magic items.

Knowing about a kind of magic (its traditions, its history, the creatures tied to it) is a [[rangoric-srd/skills/Knowledge|Knowledge skill]]: [[rangoric-srd/skills/Arcana|Arcana]], [[rangoric-srd/skills/Theology|Theology]], [[rangoric-srd/skills/Nature|Nature]], [[rangoric-srd/skills/Psionics (Skill)|Psionics]] or [[rangoric-srd/skills/Psychic (Skill)|Psychic]]. Knowing what an effect in front of you is, is Mysticism.

See the [[rangoric-srd/actions/Identify a Spell|Identify a Spell]] action.

See the [[rangoric-srd/actions/Cast an Epic Spell|Cast an Epic Spell]] action.

**Item Creation**: Making a magic item has no check of its own yet. When it gets one, it will be a Mysticism check.

**Special**: A [[rangoric-srd/classes/Wizard#Arcane School|specialist wizard]] is better at Mysticism checks involving her specialty school and worse with her opposition schools; see the wizard. A [[rangoric-srd/psionics/Psion#Psionic Disciplines|psion]] is better at Mysticism checks involving his discipline; see the psion.

See the [[rangoric-srd/actions/Gain Magic Information|Gain Magic Information]] action.

## Psionic Powers

See the [[rangoric-srd/actions/Identify a Power|Identify a Power]] action.

## Advanced Uses

See the [[rangoric-srd/actions/Identify a Magic Item|Identify a Magic Item]] action.

## Unlocks

You gain these only through [[rangoric-srd/feats/Signature Skill|Signature Skill]] or a class feature such as the [[rangoric-srd/classes/Rogue#^rogue-edge|rogue’s edge]]; see [[rangoric-srd/skills/Skills Overview#^skill-unlocks|Skill Unlocks]].

**5 Ranks**: Identifying magic items takes 1 full round, and the time required to learn a spell from a spellbook is halved.

**10 Ranks**: You can identify magic items without using _detect magic,_ though the DC is increased by 10.

**15 Ranks**: Identifying magic items is a standard action, and the time required to learn a new spell from a spellbook is reduced to 1 minute per spell level.

**20 Ranks**: Whenever you attempt a caster level check, attempt a Mysticism check at a –20 penalty at the same DC. If the Mysticism check succeeds, you gain a +2 circumstance bonus on your caster level check.
