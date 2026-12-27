---
srd-type: "skill"
section: "Skills"
key-ability: "Wis"
status: draft
pi-review: 2026-11-15
tags: [core]
cards:
  - id: meditation-rank
    name: "Meditation Rank"
    tags: [skill-rank, no-skill-unlocks]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: meditation-rank
        minimum: 1
    on: Meditation
    type: ranks
    magnitude: 1
  - id: query-skill-meditation-trained
    name: "Meditation Trained"
    tags: [query]
    steps:
      - add-value: Meditation
        sum-of: [ranks]
      - at-most: 1
  - id: query-skill-meditation-class-bonus
    name: "Meditation Class Skill Bonus"
    tags: [query]
    steps:
      - add-query: query-skill-meditation-trained
      - multiply-value: Meditation
        best-of: [class-skill]
      - multiply: 3
  - id: query-skill-meditation-ability
    name: "Meditation Ability Modifier"
    tags: [query]
    steps:
      - add-query: query-wisdom-modifier
  - id: query-skill-meditation
    name: "Meditation"
    tags: [query]
    steps:
      - add-value: Meditation
        best-of: [competence, insight, skill-focus, trait]
        sum-of: [ranks, ancestry, circumstance, untyped, penalty]
      - add-query: query-skill-meditation-ability
      - add-query: query-skill-meditation-class-bonus
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: class-skill-meditation
    name: "Class Skill: Meditation"
    short-name: "Meditation"
    tags: [class-skill]
    on: Meditation
    type: class-skill
    magnitude: 1
---

# Meditation

You have trained your mind to gain mastery over your body and the mind’s own deepest capabilities. Anyone can learn it; it was the psionic skill Autohypnosis.

See the [[rangoric-srd/actions/Meditate|Meditate]] action.
