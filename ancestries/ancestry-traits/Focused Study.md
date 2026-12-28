---
srd-type: "ancestry-trait"
section: "Ancestries"
ancestry: "[[rangoric-srd/ancestries/Human|Human]]"
replaces: "bonus feat"
ancestry-points: 4
status: draft
pi-review: 2026-11-08
tags: [ancestry-trait/feat-skill, ancestry-trait/standard]
cards:
  - id: human-focused-study
    name: "Focused Study"
    tags: [ancestry-slot/human-bonus-feat]
    decks:
      - id: human-focused-study-skill-focus
        name: "Skill Focus"
        capacity:
          - tag: skill-focus
            value: query-focused-study-feats
  - id: query-focused-study-feats # 1, then 2 at 8th character level and 3 at 16th
    name: "Focused Study Feats"
    tags: [query]
    steps:
      - add-query: query-character-level
      - divide: 8
      - at-most: 2
      - add: 1
---

# Focused Study

**Ancestry**: [[rangoric-srd/ancestries/Human|Human]]. **Replaces**: bonus feat.

All humans are skillful, but some, rather than being generalists, tend to specialize in a handful of skills. At 1st, 8th, and 16th level, such humans gain [[rangoric-srd/feats/Skill Focus|Skill Focus]] in a skill of their choice as a bonus feat.
