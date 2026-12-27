---
srd-type: "skill"
section: "Skills"
key-ability: "Int"
status: draft
pi-review: 2026-10-30
tags: [core, knowledge]
cards:
  - id: nature-rank
    name: "Nature Rank"
    tags: [skill-rank, knowledge, trait-skill/child-of-nature, trait-skill/savanna-child]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: nature-rank
        minimum: 1
    on: Nature
    type: ranks
    magnitude: 1
  - id: query-skill-nature-trained
    name: "Nature Trained"
    tags: [query]
    steps:
      - add-value: Nature
        sum-of: [ranks]
      - at-most: 1
  - id: query-skill-nature-class-bonus
    name: "Nature Class Skill Bonus"
    tags: [query]
    steps:
      - add-query: query-skill-nature-trained
      - multiply-value: Nature
        best-of: [class-skill]
      - multiply: 3
  - id: query-skill-nature-ability
    name: "Nature Ability Modifier"
    tags: [query]
    steps:
      - add-query: query-intelligence-modifier
  - id: query-skill-nature
    name: "Nature"
    tags: [query]
    steps:
      - add-value: [Nature, Knowledge]
        best-of: [competence, insight, skill-focus, trait]
        sum-of: [ranks, ancestry, circumstance, untyped, penalty]
      - add-query: query-skill-nature-ability
      - add-query: query-skill-nature-class-bonus
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: query-skill-nature-untrained-use
    name: "Nature Untrained Use"
    tags: [query]
    steps:
      - add-query: query-skill-nature-trained
      - add-value: [Nature Untrained Use, Knowledge Untrained Use]
        best-of: [base]
      - at-most: 1
  - id: query-skill-nature-usable-untrained # 1 when a feature lets the character use it untrained, ranks or not
    name: "Nature Usable Untrained"
    tags: [query]
    steps:
      - add-value: Nature Untrained Use
        best-of: [base]
      - at-most: 1
  - id: class-skill-nature
    name: "Class Skill: Nature"
    short-name: "Nature"
    tags: [class-skill, class-skill/knowledge]
    on: Nature
    type: class-skill
    magnitude: 1
---

# Nature

Nature covers the natural world, living or not:

- **Living things**: animals, fey, giants, monstrous humanoids, plants and vermin.
- **Weather and seasons**: seasons and cycles, weather and climate.
- **The land**: terrain, rocks, soil, minerals, earthquakes and volcanoes.
- **Waters**: rivers, lakes, tides and the sea.
- **The sky**: the sun, moons, stars and their movements, and the calendars that follow them.
- **Nature magic.**

In settings with science, Nature is the science of living things and of the earth and sky: biology, geology, meteorology, oceanography and astronomy. Physics, chemistry and materials are [[rangoric-srd/skills/Engineering|Engineering]].

It is a [[rangoric-srd/skills/Knowledge|Knowledge skill]], so its checks work as described there.

**Identifying Creatures**: Nature identifies animals, fey, giants, monstrous humanoids, plants and vermin; see [[rangoric-srd/skills/Identifying Creatures|Identifying Creatures]].

**Identifying Magic**: Identifying a nature spell or effect is a [[rangoric-srd/skills/Mysticism|Mysticism]] check; Nature is what you know about nature magic and its traditions.

**Unlocks**: Nature uses the Knowledge skills’ unlocks (in [[rangoric-srd/skills/Knowledge#Unlocks|Knowledge]]).
