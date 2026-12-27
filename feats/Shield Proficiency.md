---
srd-type: "feat"
section: "Feats"
status: draft
pi-review: scanned 2026-10-15
cards:
  - id: shield-proficiency
    name: "Shields"
    tags: [proficiency]
    effects:
      - on: Shield Proficiency
        type: base
        magnitude: 1
      - on: Proficient # throwing a lastthrow shield (equipment/armor/Lastthrow Shield)
        type: base
        magnitude: 1
        for: lastthrow-shield-throw
  - id: shield-proficiency-feat
    name: "Shield Proficiency"
    tags: [feat, unique]
    prerequisites:
      - query: query-card-for-good-by-id
        query-params:
          id: shield-proficiency
        maximum: 0
        as-of: levels
        choosing-only: true
    decks:
      - id: proficiency
        cards: [shield-proficiency]
---

# Shield Proficiency

**Benefit**: You can use a shield and take only the standard penalties.

**Normal**: When you are using a shield with which you are not proficient, you take the shield’s armor check penalty on attack rolls and on all skill checks that involve moving, including riding checks.

**Special**: Barbarians, bards, clerics, druids, fighters, paladins, and rangers automatically have Shield Proficiency as a bonus feat. They need not select it.
