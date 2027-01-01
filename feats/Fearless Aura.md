---
srd-type: "feat"
section: "Feats"
prerequisites: "Aura of courage class feature, caster level 8th."
status: draft
pi-review: 2026-11-08
kind: "Feat"
summary: "Your aura of courage expands to a 20-foot-radius emanation. Allies within the aura are immune to fear effects."
cssclasses: [srd-card, srd-feat]
cards:
  - id: fearless-aura
    name: "Fearless Aura"
    tags: [feat, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: paladin-aura-of-courage
        count: 1
        as-of: levels
      - query: query-caster-level
        minimum: 8
        as-of: levels
---

# Fearless Aura

_Feat_

- **Prerequisites** [[rangoric-srd/classes/Paladin#^paladin-aura-of-courage|Aura of courage]] class feature, caster level 8th

Your aura of courage becomes more potent, as your steadfast resolve is also manifested by your allies.

**Benefit**: Your aura of courage expands to a 20-foot-radius emanation. Allies within the aura are immune to [[rangoric-srd/rules/Special Abilities and Conditions#Fear|fear]] effects.

**Normal**: The aura of courage reaches only as far as the [[rangoric-srd/classes/Paladin#^paladin-aura-of-courage|class feature]] says, and gives allies a bonus against fear effects rather than immunity.
