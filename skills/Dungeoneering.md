---
srd-type: "skill"
section: "Skills"
key-ability: "Int"
status: draft
pi-review: 2026-10-30
tags: [core, knowledge]
cards:
  - id: dungeoneering-rank
    name: "Dungeoneering Rank"
    tags: [skill-rank, knowledge, trait-skill/scholar-of-ruins]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: dungeoneering-rank
        minimum: 1
    on: Dungeoneering
    type: ranks
    magnitude: 1
  - id: query-skill-dungeoneering-trained
    name: "Dungeoneering Trained"
    tags: [query]
    steps:
      - add-value: Dungeoneering
        sum-of: [ranks]
      - at-most: 1
  - id: query-skill-dungeoneering-class-bonus
    name: "Dungeoneering Class Skill Bonus"
    tags: [query]
    steps:
      - add-query: query-skill-dungeoneering-trained
      - multiply-value: Dungeoneering
        best-of: [class-skill]
      - multiply: 3
  - id: query-skill-dungeoneering-ability
    name: "Dungeoneering Ability Modifier"
    tags: [query]
    steps:
      - add-query: query-intelligence-modifier
  - id: query-skill-dungeoneering
    name: "Dungeoneering"
    tags: [query]
    steps:
      - add-value: [Dungeoneering, Knowledge]
        best-of: [competence, insight, skill-focus, trait]
        sum-of: [ranks, ancestry, circumstance, untyped, penalty]
      - add-query: query-skill-dungeoneering-ability
      - add-query: query-skill-dungeoneering-class-bonus
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: query-skill-dungeoneering-untrained-use
    name: "Dungeoneering Untrained Use"
    tags: [query]
    steps:
      - add-query: query-skill-dungeoneering-trained
      - add-value: [Dungeoneering Untrained Use, Knowledge Untrained Use]
        best-of: [base]
      - at-most: 1
  - id: query-skill-dungeoneering-usable-untrained # 1 when a feature lets the character use it untrained, ranks or not
    name: "Dungeoneering Usable Untrained"
    tags: [query]
    steps:
      - add-value: Dungeoneering Untrained Use
        best-of: [base]
      - at-most: 1
  - id: class-skill-dungeoneering
    name: "Class Skill: Dungeoneering"
    short-name: "Dungeoneering"
    tags: [class-skill, class-skill/knowledge]
    on: Dungeoneering
    type: class-skill
    magnitude: 1
---

# Dungeoneering

Dungeoneering covers buildings, aqueducts, bridges, fortifications, dungeons, caverns, spelunking, aberrations and oozes. It is a [[rangoric-srd/skills/Knowledge|Knowledge skill]], so its checks work as described there.

**Identifying Creatures**: Dungeoneering identifies aberrations and oozes; see [[rangoric-srd/skills/Identifying Creatures|Identifying Creatures]].

How mechanisms, [[rangoric-srd/rules/Siege Engines|siege engines]] and clockwork work is [[rangoric-srd/skills/Engineering|Engineering]], not Dungeoneering.

**Unlocks**: Dungeoneering uses the Knowledge skills’ unlocks (in [[rangoric-srd/skills/Knowledge#Unlocks|Knowledge]]).
