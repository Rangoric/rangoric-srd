---
srd-type: "feat"
section: "Feats"
prerequisites: "Shield Proficiency."
status: draft
pi-review: scanned 2026-10-15
cards:
  - id: tower-shield-proficiency
    name: "Tower Shields"
    tags: [proficiency]
    on: Shield Proficiency
    type: base
    magnitude: 2
  - id: tower-shield-proficiency-feat
    name: "Tower Shield Proficiency"
    tags: [feat, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: shield-proficiency
        count: 1
        as-of: levels
      - query: query-card-for-good-by-id
        query-params:
          id: tower-shield-proficiency
        maximum: 0
        as-of: levels
        choosing-only: true
    decks:
      - id: proficiency
        cards: [tower-shield-proficiency]
---

# Tower Shield Proficiency

**Prerequisite**: Shield Proficiency.

**Benefit**: You can use a tower shield and suffer only the standard penalties.

**Normal**: A character who is using a shield with which he or she is not proficient takes the shield’s armor check penalty on attack rolls and on all skill checks that involve moving, including riding checks.

**Special**: Fighters automatically have Tower Shield Proficiency as a bonus feat. They need not select it.
