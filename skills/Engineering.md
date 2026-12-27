---
srd-type: "skill"
section: "Skills"
key-ability: "Int"
status: draft
pi-review: 2026-10-22
tags: [core]
cards:
  - id: engineering-rank
    name: "Engineering Rank"
    tags: [skill-rank, trait-skill/criminal, trait-skill/guardian-of-the-forge, trait-skill/mathematical-prodigy, trait-skill/vagabond-child]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: engineering-rank
        minimum: 1
    on: Engineering
    type: ranks
    magnitude: 1
  - id: query-skill-engineering-trained
    name: "Engineering Trained"
    tags: [query]
    steps:
      - add-value: Engineering
        sum-of: [ranks]
      - at-most: 1
  - id: query-skill-engineering-class-bonus
    name: "Engineering Class Skill Bonus"
    tags: [query]
    steps:
      - add-query: query-skill-engineering-trained
      - multiply-value: Engineering
        best-of: [class-skill]
      - multiply: 3
  - id: query-skill-engineering-ability
    name: "Engineering Ability Modifier"
    tags: [query]
    steps:
      - add-query: query-intelligence-modifier
  - id: query-skill-engineering
    name: "Engineering"
    tags: [query]
    steps:
      - add-value: Engineering
        best-of: [competence, insight, skill-focus, trait]
        sum-of: [ranks, ancestry, circumstance, untyped, penalty]
      - add-query: query-skill-engineering-ability
      - add-query: query-skill-engineering-class-bonus
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: query-skill-engineering-disarm-traps
    name: "Engineering to disarm traps"
    tags: [query]
    steps:
      - add-value: [Engineering, Engineering to disarm traps]
        best-of: [competence, insight, skill-focus, trait, trapfinding]
        sum-of: [ranks, ancestry, circumstance, untyped, penalty]
      - add-query: query-skill-engineering-ability
      - add-query: query-skill-engineering-class-bonus
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: class-skill-engineering
    name: "Class Skill: Engineering"
    short-name: "Engineering"
    tags: [class-skill]
    on: Engineering
    type: class-skill
    magnitude: 1
---

# Engineering

Engineering covers how mechanical things work: traps, locks and their workings, clockwork, [[rangoric-srd/rules/Siege Engines|siege engines]], and how to jam, rig or take them apart. It took in Disable Device and the engineering half of Knowledge (architecture and engineering). Picking a lock is [[rangoric-srd/skills/Sleight of Hand|Sleight of Hand]]; building a trap or siege engine is [[rangoric-srd/skills/Background#Making Things|Background]]; buildings and other structures are Dungeoneering.

## Mechanisms

See the [[rangoric-srd/actions/Answer a Mechanism Question|Answer a Mechanism Question]] action.

## Disabling Devices

See the [[rangoric-srd/actions/Disable a Device|Disable a Device]] action.

## Unlocks

You gain these only through [[rangoric-srd/feats/Signature Skill|Signature Skill]] or a class feature such as the [[rangoric-srd/classes/Rogue#^rogue-edge|rogue’s edge]]; see [[rangoric-srd/skills/Skills Overview#^skill-unlocks|Skill Unlocks]].

**5 Ranks**: Reduce the time required to disarm a trap or open a lock by taking a –5 penalty on your Engineering check for each step by which you reduce the time required: 2d4 rounds, 1d4 rounds, 1 round, a standard action, a move action, a swift action.

**10 Ranks**: You can disarm magical traps at a –10 penalty even if you lack the trapfinding ability. If you possess the trapfinding ability, when attempting to disable magic traps, you never trigger them, even if you perform the trigger action (such as looking at a _symbol_). If you fail the check, you can still trigger the trap, and you can't use this ability to bypass it.

**15 Ranks**: When attacked by a trap, you can attempt an Engineering check as an immediate action (adding your trap sense bonus, if any) opposed by the trap's attack roll. If you succeed, you take half damage (or no damage if you exceed it by at least 10).

**20 Ranks**: You halve the penalties for performing a quick disarm as described in the 5 Ranks entry. If you possess the trapfinding ability and accept a –20 penalty while using the ability unlocked at 15 ranks, all nearby allies gain the benefit, and you disable the trap as an immediate action before it can trigger if you exceed the DC by at least 10.
