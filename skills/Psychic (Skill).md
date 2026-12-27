---
srd-type: "skill"
section: "Skills"
key-ability: "Int"
status: draft
pi-review: 2026-11-16
tags: [core, knowledge]
cards:
  - id: psychic-rank
    name: "Psychic Rank"
    tags: [skill-rank, knowledge]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: psychic-rank
        minimum: 1
    on: Psychic
    type: ranks
    magnitude: 1
  - id: query-skill-psychic-trained
    name: "Psychic Trained"
    tags: [query]
    steps:
      - add-value: Psychic
        sum-of: [ranks]
      - at-most: 1
  - id: query-skill-psychic-class-bonus
    name: "Psychic Class Skill Bonus"
    tags: [query]
    steps:
      - add-query: query-skill-psychic-trained
      - multiply-value: Psychic
        best-of: [class-skill]
      - multiply: 3
  - id: query-skill-psychic-ability
    name: "Psychic Ability Modifier"
    tags: [query]
    steps:
      - add-query: query-intelligence-modifier
  - id: query-skill-psychic
    name: "Psychic"
    tags: [query]
    steps:
      - add-value: [Psychic, Knowledge]
        best-of: [competence, insight, skill-focus, trait]
        sum-of: [ranks, ancestry, circumstance, untyped, penalty]
      - add-query: query-skill-psychic-ability
      - add-query: query-skill-psychic-class-bonus
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: query-skill-psychic-untrained-use
    name: "Psychic Untrained Use"
    tags: [query]
    steps:
      - add-query: query-skill-psychic-trained
      - add-value: [Psychic Untrained Use, Knowledge Untrained Use]
        best-of: [base]
      - at-most: 1
  - id: query-skill-psychic-usable-untrained # 1 when a feature lets the character use it untrained, ranks or not
    name: "Psychic Usable Untrained"
    tags: [query]
    steps:
      - add-value: Psychic Untrained Use
        best-of: [base]
      - at-most: 1
  - id: class-skill-psychic
    name: "Class Skill: Psychic"
    short-name: "Psychic"
    tags: [class-skill, class-skill/knowledge]
    on: Psychic
    type: class-skill
    magnitude: 1
---

# Psychic

Psychic covers psychic magic and the occult: psychic traditions, thoughts and emotions, auras, the mind and its defenses, spirits and the soul. It is a [[rangoric-srd/skills/Knowledge|Knowledge skill]], so its checks work as described there. It is kept apart from [[rangoric-srd/skills/Psionics (Skill)|Psionics]], the Knowledge skill for psionics.

**Identifying Magic**: Identifying a [[rangoric-srd/spells/Magic Overview#Psychic Magic|psychic spell]] or effect is a [[rangoric-srd/skills/Mysticism|Mysticism]] check; Psychic is what you know about psychic magic and its traditions.

**Unlocks**: Psychic uses the Knowledge skills’ unlocks (in [[rangoric-srd/skills/Knowledge#Unlocks|Knowledge]]).
