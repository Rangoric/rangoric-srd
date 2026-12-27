---
srd-type: "skill"
section: "Skills"
key-ability: "Int"
status: draft
pi-review: 2026-10-31
tags: [core, knowledge]
cards:
  - id: tactics-rank
    name: "Tactics Rank"
    tags: [skill-rank, knowledge]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: tactics-rank
        minimum: 1
    on: Tactics
    type: ranks
    magnitude: 1
  - id: query-skill-tactics-trained
    name: "Tactics Trained"
    tags: [query]
    steps:
      - add-value: Tactics
        sum-of: [ranks]
      - at-most: 1
  - id: query-skill-tactics-class-bonus
    name: "Tactics Class Skill Bonus"
    tags: [query]
    steps:
      - add-query: query-skill-tactics-trained
      - multiply-value: Tactics
        best-of: [class-skill]
      - multiply: 3
  - id: query-skill-tactics-ability
    name: "Tactics Ability Modifier"
    tags: [query]
    steps:
      - add-query: query-intelligence-modifier
  - id: query-skill-tactics
    name: "Tactics"
    tags: [query]
    steps:
      - add-value: [Tactics, Knowledge]
        best-of: [competence, insight, skill-focus, trait]
        sum-of: [ranks, ancestry, circumstance, untyped, penalty]
      - add-query: query-skill-tactics-ability
      - add-query: query-skill-tactics-class-bonus
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: query-skill-tactics-untrained-use
    name: "Tactics Untrained Use"
    tags: [query]
    steps:
      - add-query: query-skill-tactics-trained
      - add-value: [Tactics Untrained Use, Knowledge Untrained Use]
        best-of: [base]
      - at-most: 1
  - id: query-skill-tactics-usable-untrained # 1 when a feature lets the character use it untrained, ranks or not
    name: "Tactics Usable Untrained"
    tags: [query]
    steps:
      - add-value: Tactics Untrained Use
        best-of: [base]
      - at-most: 1
  - id: class-skill-tactics
    name: "Class Skill: Tactics"
    short-name: "Tactics"
    tags: [class-skill, class-skill/knowledge]
    on: Tactics
    type: class-skill
    magnitude: 1
---

# Tactics

Tactics covers how forces fight: formations and maneuvers, ambushes, sieges and defenses, the ranks and organization of armies and other fighting forces, how commanders think, and famous battles and what they teach. It came from Modern's Knowledge (tactics) (2026-10-31). It is a [[rangoric-srd/skills/Knowledge|Knowledge skill]], so its checks work as described there.

Building and working [[rangoric-srd/rules/Siege Engines|siege engines]] is [[rangoric-srd/skills/Engineering|Engineering]]; Tactics is knowing where to put them.

**Unlocks**: Tactics uses the Knowledge skills’ unlocks (in [[rangoric-srd/skills/Knowledge#Unlocks|Knowledge]]).
