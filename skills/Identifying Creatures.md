---
srd-type: "overview"
section: "Skills"
status: draft
pi-review: 2026-10-30
cards:
  - id: query-skill-arcana-identify-creatures
    name: "Arcana to identify creatures"
    tags: [query]
    steps:
      - add-value: [Arcana, Knowledge, Identify Creatures]
        best-of: [competence, insight, sacred, skill-focus, trait]
        sum-of: [ranks, ancestry, circumstance, untyped, penalty]
      - add-query: query-skill-arcana-ability
      - add-query: query-skill-arcana-class-bonus
      - add-query: query-wisdom-to-identify-creatures
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: query-skill-computers-identify-creatures
    name: "Computers to identify creatures"
    tags: [query]
    steps:
      - add-value: [Computers, Identify Creatures]
        best-of: [competence, insight, sacred, skill-focus, trait]
        sum-of: [ranks, ancestry, circumstance, untyped, penalty]
      - add-query: query-skill-computers-ability
      - add-query: query-skill-computers-class-bonus
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: query-skill-dungeoneering-identify-creatures
    name: "Dungeoneering to identify creatures"
    tags: [query]
    steps:
      - add-value: [Dungeoneering, Knowledge, Identify Creatures]
        best-of: [competence, insight, sacred, skill-focus, trait]
        sum-of: [ranks, ancestry, circumstance, untyped, penalty]
      - add-query: query-skill-dungeoneering-ability
      - add-query: query-skill-dungeoneering-class-bonus
      - add-query: query-wisdom-to-identify-creatures
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: query-skill-nature-identify-creatures
    name: "Nature to identify creatures"
    tags: [query]
    steps:
      - add-value: [Nature, Knowledge, Identify Creatures]
        best-of: [competence, insight, sacred, skill-focus, trait]
        sum-of: [ranks, ancestry, circumstance, untyped, penalty]
      - add-query: query-skill-nature-ability
      - add-query: query-skill-nature-class-bonus
      - add-query: query-wisdom-to-identify-creatures
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: query-skill-psionics-identify-creatures
    name: "Psionics to identify creatures"
    tags: [query]
    steps:
      - add-value: [Psionics, Knowledge, Identify Creatures]
        best-of: [competence, insight, sacred, skill-focus, trait]
        sum-of: [ranks, ancestry, circumstance, untyped, penalty]
      - add-query: query-skill-psionics-ability
      - add-query: query-skill-psionics-class-bonus
      - add-query: query-wisdom-to-identify-creatures
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: query-skill-society-identify-creatures
    name: "Society to identify creatures"
    tags: [query]
    steps:
      - add-value: [Society, Knowledge, Identify Creatures]
        best-of: [competence, insight, sacred, skill-focus, trait]
        sum-of: [ranks, ancestry, circumstance, untyped, penalty]
      - add-query: query-skill-society-ability
      - add-query: query-skill-society-class-bonus
      - add-query: query-wisdom-to-identify-creatures
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: query-skill-theology-identify-creatures
    name: "Theology to identify creatures"
    tags: [query]
    steps:
      - add-value: [Theology, Knowledge, Identify Creatures]
        best-of: [competence, insight, sacred, skill-focus, trait]
        sum-of: [ranks, ancestry, circumstance, untyped, penalty]
      - add-query: query-skill-theology-ability
      - add-query: query-skill-theology-class-bonus
      - add-query: query-wisdom-to-identify-creatures
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: query-skill-background-identify-creatures
    name: "Background to identify creatures"
    tags: [query]
    params: [skill]
    steps:
      - add-value: $skill
        best-of: [competence, flavor-class-skill, insight, skill-focus, trait]
        sum-of: [ranks, ancestry, circumstance, untyped, penalty]
      - add-value: [Background, Identify Creatures]
        best-of: [competence, insight, sacred, skill-focus, trait]
        sum-of: [ancestry, circumstance, untyped, penalty]
      - add-query: query-skill-background-ability
      - add-query: query-skill-background-class-bonus
        query-params:
          skill: $skill
      - add-query: query-wisdom-to-identify-creatures
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
---

# Identifying Creatures

You can use a Knowledge skill (or, for technological constructs, Computers) to identify monsters and their special powers or vulnerabilities. In general, the DC of such a check equals 10 + the monster’s HD. A successful check allows you to remember a bit of useful information about that monster. For every 5 points by which your check result exceeds the DC, you recall another piece of useful information.

| Skill                                                | Creatures                                                 |
| ---------------------------------------------------- | --------------------------------------------------------- |
| [[rangoric-srd/skills/Arcana\|Arcana]]               | Constructs (magical), dragons, magical beasts             |
| [[rangoric-srd/skills/Computers\|Computers]]         | Constructs (technological), such as robots                |
| [[rangoric-srd/skills/Dungeoneering\|Dungeoneering]] | Aberrations, oozes                                        |
| [[rangoric-srd/skills/Nature\|Nature]]               | Animals, fey, giants, monstrous humanoids, plants, vermin |
| [[rangoric-srd/skills/Psionics (Skill)\|Psionics]]   | Psionic creatures                                         |
| [[rangoric-srd/skills/Society\|Society]]             | Humanoids                                                 |
| [[rangoric-srd/skills/Theology\|Theology]]           | Undead, outsiders, elementals                             |

A [[rangoric-srd/skills/Background#Knowing a Subject|lore subject]] about one kind of creature can identify creatures of that kind. For example, [[rangoric-srd/skills/Background|Background (fey)]] identifies fey, alongside Nature.
