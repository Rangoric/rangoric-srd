---
srd-type: "feat"
section: "Feats"
prerequisites: "Ability to cast 2nd-level bloodrager spells, bloodrage class feature."
status: draft
pi-review: 2026-11-09
kind: "Feat"
summary: "While you are bloodraging, if a damaging arcane spell misses you that either targets you or includes you in its area, and you take no damage from that spell, you can absorb a portion of its arcane energy to replenish your bloodrage."
cssclasses: [srd-card, srd-feat]
cards:
  - id: raging-absorption
    name: "Raging Absorption"
    tags: [feat, unique]
    prerequisites:
      - query: query-casts-spell-level
        query-params:
          casting: spellcasting/bloodrager
          spell-level: 2
        minimum: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: bloodrager-bloodrage
        count: 1
        as-of: levels
---

# Raging Absorption

_Feat_

- **Prerequisites** Ability to cast 2nd-level [[rangoric-srd/classes/Bloodrager#^bloodrager-spells|bloodrager spells]], [[rangoric-srd/classes/Bloodrager#^bloodrager-bloodrage|bloodrage]] class feature

You can absorb hostile spell energy to refuel your continued bloodrage.

**Benefit**: While you are [[rangoric-srd/classes/Bloodrager#^bloodrager-bloodrage|bloodraging]], if a damaging arcane spell misses you that either targets you or includes you in its area, and you take no damage from that spell, you can absorb a portion of its arcane energy to replenish your bloodrage. You regain 1 round of bloodrage for every 2 levels of the spell that missed you. You cannot use this feat to regain more rounds of bloodrage each day than your daily maximum number of rounds, nor can you ever exceed your maximum number of rounds.
