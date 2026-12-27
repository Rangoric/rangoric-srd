---
srd-type: "skill"
section: "Skills"
key-ability: "Int"
status: draft
pi-review: 2026-11-28
tags: [core]
cards:
  - id: alchemy-rank
    name: "Alchemy Rank"
    tags: [skill-rank]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: alchemy-rank
        minimum: 1
    on: Alchemy
    type: ranks
    magnitude: 1
  - id: query-skill-alchemy-trained
    name: "Alchemy Trained"
    tags: [query]
    steps:
      - add-value: Alchemy
        sum-of: [ranks]
      - at-most: 1
  - id: query-skill-alchemy-class-bonus
    name: "Alchemy Class Skill Bonus"
    tags: [query]
    steps:
      - add-query: query-skill-alchemy-trained
      - multiply-value: Alchemy
        best-of: [class-skill]
      - multiply: 3
  - id: query-skill-alchemy-ability
    name: "Alchemy Ability Modifier"
    tags: [query]
    steps:
      - add-query: query-intelligence-modifier
  - id: query-skill-alchemy
    name: "Alchemy"
    tags: [query]
    steps:
      - add-value: Alchemy
        best-of: [competence, insight, skill-focus, trait]
        sum-of: [ranks, ancestry, circumstance, untyped, penalty]
      - add-query: query-skill-alchemy-ability
      - add-query: query-skill-alchemy-class-bonus
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: query-skill-alchemy-make-alchemical-items
    name: "Alchemy to make alchemical items"
    tags: [query]
    steps:
      - add-value: [Alchemy, Alchemy to make alchemical items]
        best-of: [competence, insight, skill-focus, trait]
        sum-of: [ranks, ancestry, circumstance, untyped, penalty]
      - add-query: query-skill-alchemy-ability
      - add-query: query-skill-alchemy-class-bonus
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: class-skill-alchemy
    name: "Class Skill: Alchemy"
    short-name: "Alchemy"
    tags: [class-skill]
    on: Alchemy
    type: class-skill
    magnitude: 1
---

# Alchemy

Alchemy is the art of changing substances without magic: acids, fire, smoke, poisons, chymicals, dusts and unguents, and telling what a substance is. It is the skill of the [[rangoric-srd/rules/alchemy-and-herbalism/Alchemy (Rules)|alchemy rules]]. Remedies are [[rangoric-srd/skills/Medicine|Medicine]]'s.

## Making Alchemical Items

See the [[rangoric-srd/actions/Make an Alchemical Item|Make an Alchemical Item]] action.

## Identifying Substances

See the [[rangoric-srd/actions/Identify a Substance|Identify a Substance]] action.

## Augmented Alchemy

See the [[rangoric-srd/actions/Augment Alchemy|Augment Alchemy]] action.

## For Every Use

**Action**: Does not apply. Alchemy checks to make things are made each crafting session ([[rangoric-srd/rules/Crafting#Sessions|Crafting]]).

**Try Again**: Yes; see [[rangoric-srd/rules/Crafting#Failing|Crafting]] for what a failed check costs.

**Special**: Gnomes are better at Alchemy checks; see the [[rangoric-srd/ancestries/Gnome|gnome]].

Alchemy is also how [[rangoric-srd/actions/Disguise or Detect a Gem's Value|a gem’s value is disguised or detected]].

## Unlocks

You gain these only through [[rangoric-srd/feats/Signature Skill|Signature Skill]] or a class feature such as the [[rangoric-srd/classes/Rogue#^rogue-edge|rogue’s edge]]; see [[rangoric-srd/skills/Skills Overview#^skill-unlocks|Skill Unlocks]].

**5 Ranks**: A successful check makes 50% more progress.

**10 Ranks**: You do not ruin any of your raw materials unless you fail a check by 10 or more.

**15 Ranks**: A successful check makes 100% more progress, instead of 50%.

**20 Ranks**: You can make potions, and wondrous items that are alchemical (dusts, elixirs, unguents), using the normal rules for making things.
