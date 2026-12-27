---
srd-type: "skill"
section: "Skills"
key-ability: "Cha"
status: draft
pi-review: 2026-10-22
tags: [core]
cards:
  - id: emulation-rank
    name: "Emulation Rank"
    tags: [skill-rank]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: emulation-rank
        minimum: 1
    on: Emulation
    type: ranks
    magnitude: 1
  - id: query-skill-emulation-trained
    name: "Emulation Trained"
    tags: [query]
    steps:
      - add-value: Emulation
        sum-of: [ranks]
      - at-most: 1
  - id: query-skill-emulation-class-bonus
    name: "Emulation Class Skill Bonus"
    tags: [query]
    steps:
      - add-query: query-skill-emulation-trained
      - multiply-value: Emulation
        best-of: [class-skill]
      - multiply: 3
  - id: query-skill-emulation-ability
    name: "Emulation Ability Modifier"
    tags: [query]
    steps:
      - add-query: query-charisma-modifier
  - id: query-skill-emulation
    name: "Emulation"
    tags: [query]
    steps:
      - add-value: Emulation
        best-of: [competence, insight, skill-focus, trait]
        sum-of: [ranks, ancestry, circumstance, untyped, penalty]
      - add-query: query-skill-emulation-ability
      - add-query: query-skill-emulation-class-bonus
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: class-skill-emulation
    name: "Class Skill: Emulation"
    short-name: "Emulation"
    tags: [class-skill]
    on: Emulation
    type: class-skill
    magnitude: 1
---

# Emulation

Emulation is passing as the kind of user an item is made for: using scrolls, wands, power stones and dorjes you couldn't otherwise use, and fooling items keyed to an ancestry, alignment or class. It joins Use Magic Device and Use Psionic Device; magic and psionic items work the same way.

## Magic Items

See the [[rangoric-srd/actions/Emulate Magic|Emulate Magic]] action.

## Psionic Items

See the [[rangoric-srd/actions/Emulate Psionics|Emulate Psionics]] action.

## Unlocks

You gain these only through [[rangoric-srd/feats/Signature Skill|Signature Skill]] or a class feature such as the [[rangoric-srd/classes/Rogue#^rogue-edge|rogue’s edge]]; see [[rangoric-srd/skills/Skills Overview#^skill-unlocks|Skill Unlocks]].

**5 Ranks**: You can use the aid another action to assist another creature's Emulation check by attempting a check against the item's Emulation DC.

**10 Ranks**: If you roll a natural 1 when activating an item, you take a –10 penalty on Emulation checks with that item for 24 hours instead of being unable to activate it. This penalty stacks with itself.

**15 Ranks**: You can use this skill to emulate two ancestries or two alignments simultaneously.

**20 Ranks**: If you roll a natural 1 when activating an item, you can reroll the check at a –10 penalty to activate the item. You must take the result of the second check, even if it is worse, and you can't reroll it again.
