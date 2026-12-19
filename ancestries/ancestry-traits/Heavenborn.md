---
srd-type: "ancestry-trait"
section: "Ancestries"
ancestry: "[[rangoric-srd/ancestries/Aasimar|Aasimar]]"
replaces: "skilled and spell-like ability"
ancestry-points: 3
status: draft
pi-review: 2026-11-10
tags: [ancestry-trait/magical, ancestry-trait/standard]
cards:
  - id: aasimar-heavenborn
    name: "Heavenborn"
    tags: [ancestry-slot/aasimar-skilled, ancestry-slot/aasimar-spell-like-ability]
    effects:
      - on: Theology
        type: untyped
        magnitude: 2
      - on: Caster Level
        type: untyped
        magnitude: 1
        for-query: query-spell-good-or-light
  - id: query-spell-good-or-light # 1 for a spell with the good or light descriptor, 0 otherwise (Heavenborn: +1 once, not once for each)
    name: "Good or Light Spell"
    tags: [query]
    steps:
      - count-subject-tags: good
      - count-subject-tags: light
      - at-most: 1
---

# Heavenborn

**Ancestry**: [[rangoric-srd/ancestries/Aasimar|Aasimar]]. **Replaces**: skilled and spell-like ability.

Born in the celestial realms, aasimars with this ancestry trait gain a +2 bonus on [[rangoric-srd/skills/Theology|Theology]] checks and they cast spells with the good or light descriptor at +1 caster level.
