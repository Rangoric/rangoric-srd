---
srd-type: "skill"
section: "Skills"
key-ability: "Int"
status: draft
pi-review: 2026-10-30
tags: [core, knowledge]
cards:
  - id: theology-rank
    name: "Theology Rank"
    tags: [skill-rank, knowledge, trait-skill/child-of-the-temple, trait-skill/fiend-blood, trait-skill/scholar-of-the-planes]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: theology-rank
        minimum: 1
    on: Theology
    type: ranks
    magnitude: 1
  - id: query-skill-theology-trained
    name: "Theology Trained"
    tags: [query]
    steps:
      - add-value: Theology
        sum-of: [ranks]
      - at-most: 1
  - id: query-skill-theology-class-bonus
    name: "Theology Class Skill Bonus"
    tags: [query]
    steps:
      - add-query: query-skill-theology-trained
      - multiply-value: Theology
        best-of: [class-skill]
      - multiply: 3
  - id: query-skill-theology-ability
    name: "Theology Ability Modifier"
    tags: [query]
    steps:
      - add-query: query-intelligence-modifier
  - id: query-skill-theology
    name: "Theology"
    tags: [query]
    steps:
      - add-value: [Theology, Knowledge]
        best-of: [competence, insight, skill-focus, trait]
        sum-of: [ranks, ancestry, circumstance, untyped, penalty]
      - add-query: query-skill-theology-ability
      - add-query: query-skill-theology-class-bonus
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: query-skill-theology-untrained-use
    name: "Theology Untrained Use"
    tags: [query]
    steps:
      - add-query: query-skill-theology-trained
      - add-value: [Theology Untrained Use, Knowledge Untrained Use]
        best-of: [base]
      - at-most: 1
  - id: query-skill-theology-usable-untrained # 1 when a feature lets the character use it untrained, ranks or not
    name: "Theology Usable Untrained"
    tags: [query]
    steps:
      - add-value: Theology Untrained Use
        best-of: [base]
      - at-most: 1
  - id: class-skill-theology
    name: "Class Skill: Theology"
    short-name: "Theology"
    tags: [class-skill, class-skill/knowledge]
    on: Theology
    type: class-skill
    magnitude: 1
---

# Theology

Theology covers gods and goddesses, mythic history, ecclesiastic tradition, holy symbols, divine magic, the Inner and Outer Planes, the Astral and Ethereal Planes, undead, outsiders, elementals, and magic related to the planes. It is a [[rangoric-srd/skills/Knowledge|Knowledge skill]], so its checks work as described there.

**Identifying Creatures**: Theology identifies undead, outsiders and elementals; see [[rangoric-srd/skills/Identifying Creatures|Identifying Creatures]].

**Identifying Magic**: Identifying a divine spell or effect is a [[rangoric-srd/skills/Mysticism|Mysticism]] check; Theology is what you know about the gods, their magic and their traditions.

**Unlocks**: Theology uses the Knowledge skills’ unlocks (in [[rangoric-srd/skills/Knowledge#Unlocks|Knowledge]]).
