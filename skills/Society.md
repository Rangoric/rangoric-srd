---
srd-type: "skill"
section: "Skills"
key-ability: "Int"
status: draft
pi-review: 2026-10-31
tags: [core, knowledge]
cards:
  - id: society-rank
    name: "Society Rank"
    tags: [skill-rank, knowledge, trait-skill/child-of-the-temple, trait-skill/friend-in-every-town, trait-skill/guardian-of-the-forge, trait-skill/scholar-of-ruins, trait-skill/scholar-of-the-planes, trait-skill/well-informed, trait-skill/world-traveler]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: society-rank
        minimum: 1
    on: Society
    type: ranks
    magnitude: 1
  - id: query-skill-society-trained
    name: "Society Trained"
    tags: [query]
    steps:
      - add-value: Society
        sum-of: [ranks]
      - at-most: 1
  - id: query-skill-society-class-bonus
    name: "Society Class Skill Bonus"
    tags: [query]
    steps:
      - add-query: query-skill-society-trained
      - multiply-value: Society
        best-of: [class-skill]
      - multiply: 3
  - id: query-skill-society-ability
    name: "Society Ability Modifier"
    tags: [query]
    steps:
      - add-query: query-intelligence-modifier
  - id: query-skill-society
    name: "Society"
    tags: [query]
    steps:
      - add-value: [Society, Knowledge]
        best-of: [competence, insight, skill-focus, trait]
        sum-of: [ranks, ancestry, circumstance, untyped, penalty]
      - add-query: query-skill-society-ability
      - add-query: query-skill-society-class-bonus
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: query-skill-society-untrained-use
    name: "Society Untrained Use"
    tags: [query]
    steps:
      - add-query: query-skill-society-trained
      - add-value: [Society Untrained Use, Knowledge Untrained Use]
        best-of: [base]
      - at-most: 1
  - id: query-skill-society-usable-untrained # 1 when a feature lets the character use it untrained, ranks or not
    name: "Society Usable Untrained"
    tags: [query]
    steps:
      - add-value: Society Untrained Use
        best-of: [base]
      - at-most: 1
  - id: class-skill-society
    name: "Class Skill: Society"
    short-name: "Society"
    tags: [class-skill, class-skill/knowledge]
    on: Society
    type: class-skill
    magnitude: 1
---

# Society

Society covers people and how they live, now and in the past. It took over from History (2026-10-31) and covers:

- **Peoples and cultures**: customs, traditions, legends, religion as people practice it, and inhabitants and personalities.
- **Law and government**: laws, legal rights and duties, rulers, political and governmental bodies and how they work.
- **Nobility and lineage**: royalty, noble houses, lineages, heraldry, family trees and mottoes.
- **The past**: wars, colonies, migrations, the founding of cities, archaeology and antiquities.
- **Lands and settlements**: lands and their borders, cities, and what each is known for. Terrain and climate are [[rangoric-srd/skills/Nature|Nature]].
- **Trade and business**: guilds, merchants, business practices and how to get things done through officials.
- **The street**: local gossip, the underworld and its personalities, and in modern settings current events and popular culture.

It is a [[rangoric-srd/skills/Knowledge|Knowledge skill]], so its checks work as described there. Reading unfamiliar writing is [[rangoric-srd/skills/Linguistics|Linguistics]].

**Identifying Creatures**: Society identifies humanoids; see [[rangoric-srd/skills/Identifying Creatures|Identifying Creatures]].

**Unlocks**: Society uses the Knowledge skills’ unlocks (in [[rangoric-srd/skills/Knowledge#Unlocks|Knowledge]]).
