---
srd-type: "feat"
section: "Feats"
prerequisites: "Cha 11, Psychic Sensitivity or the ability to cast psychic spells, Medicine 3 ranks."
status: draft
pi-review: 2026-11-17
kind: "Feat"
summary: "As an additional use of the faith healing occult skill unlock, you can attempt to manipulate a creature’s psychic form to heal damage to its physical form."
cssclasses: [srd-card, srd-feat]
cards:
  - id: psychic-healing
    name: "Psychic Healing"
    tags: [feat, unique]
    prerequisites:
      - query: query-charisma
        minimum: 11
        as-of: levels
      - query: query-psychic-sensitivity-or-psychic-spells
        minimum: 1
        as-of: levels
      - query: query-skill-ranks
        query-params:
          skill: Medicine
        minimum: 3
        as-of: levels
---

# Psychic Healing

_Feat_

- **Prerequisites** Cha 11, [[rangoric-srd/feats/Psychic Sensitivity|Psychic Sensitivity]] or the ability to cast [[rangoric-srd/spells/Magic Overview#Psychic Magic|psychic spells]], [[rangoric-srd/skills/Medicine|Medicine]] 3 ranks

The spirit finds ways to heal the body, guided by your faith.

**Benefit**: As an additional use of the [[rangoric-srd/skills/Medicine#Faith Healing|faith healing]] occult skill unlock, you can attempt to manipulate a creature’s psychic form to heal damage to its physical form. This works as [[rangoric-srd/actions/Treat Deadly Wounds|treat deadly wounds]], but also grants the creature a number of temporary hit points equal to the amount of damage healed. These temporary hit points last for 1 hour. Psychic healing doesn’t require a [[rangoric-srd/equipment/gear/Healer's Kit|healer’s kit]]. A creature can benefit from psychic healing only once per day, and can’t benefit from both this ability and treat deadly wounds in the same day.
