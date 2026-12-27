---
srd-type: "skill"
section: "Skills"
key-ability: "Int"
status: draft
pi-review: 2026-10-30
tags: [core, knowledge]
cards:
  - id: psionics-rank
    name: "Psionics Rank"
    tags: [skill-rank, knowledge]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: psionics-rank
        minimum: 1
    on: Psionics
    type: ranks
    magnitude: 1
  - id: query-skill-psionics-trained
    name: "Psionics Trained"
    tags: [query]
    steps:
      - add-value: Psionics
        sum-of: [ranks]
      - at-most: 1
  - id: query-skill-psionics-class-bonus
    name: "Psionics Class Skill Bonus"
    tags: [query]
    steps:
      - add-query: query-skill-psionics-trained
      - multiply-value: Psionics
        best-of: [class-skill]
      - multiply: 3
  - id: query-skill-psionics-ability
    name: "Psionics Ability Modifier"
    tags: [query]
    steps:
      - add-query: query-intelligence-modifier
  - id: query-skill-psionics
    name: "Psionics"
    tags: [query]
    steps:
      - add-value: [Psionics, Knowledge]
        best-of: [competence, insight, skill-focus, trait]
        sum-of: [ranks, ancestry, circumstance, untyped, penalty]
      - add-query: query-skill-psionics-ability
      - add-query: query-skill-psionics-class-bonus
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: query-skill-psionics-untrained-use
    name: "Psionics Untrained Use"
    tags: [query]
    steps:
      - add-query: query-skill-psionics-trained
      - add-value: [Psionics Untrained Use, Knowledge Untrained Use]
        best-of: [base]
      - at-most: 1
  - id: query-skill-psionics-usable-untrained # 1 when a feature lets the character use it untrained, ranks or not
    name: "Psionics Usable Untrained"
    tags: [query]
    steps:
      - add-value: Psionics Untrained Use
        best-of: [base]
      - at-most: 1
  - id: class-skill-psionics
    name: "Class Skill: Psionics"
    short-name: "Psionics"
    tags: [class-skill, class-skill/knowledge]
    on: Psionics
    type: class-skill
    magnitude: 1
---

# Psionics

Psionics covers ancient mysteries, psionic traditions, psychic symbols, cryptic phrases, astral constructs, and psionic ancestries. It is a [[rangoric-srd/skills/Knowledge|Knowledge skill]], so its checks work as described there.

**Identifying Creatures**: Psionics identifies psionic monsters and their special powers or vulnerabilities; see [[rangoric-srd/skills/Identifying Creatures|Identifying Creatures]].

**Identifying Magic**: Identifying a psionic power or effect is a [[rangoric-srd/skills/Mysticism|Mysticism]] check (see [[rangoric-srd/actions/Identify a Power|Psionic Powers]]); Psionics is what you know about psionics and its traditions.

**Unlocks**: Psionics uses the Knowledge skills’ unlocks (in [[rangoric-srd/skills/Knowledge#Unlocks|Knowledge]]).
