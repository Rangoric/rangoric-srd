---
srd-type: "feat"
section: "Feats"
prerequisites: "Blighted Critical, caster level 9th."
status: draft
pi-review: 2026-11-10
kind: "Feat"
summary: "Whenever you apply a spellblight by way of the Blighted Critical or Greater Blighted Critical feat, you can choose the spellblight you apply rather than determining it randomly."
cssclasses: [srd-card, srd-feat]
cards:
  - id: blighted-critical-mastery
    name: "Blighted Critical Mastery"
    tags: [feat, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: blighted-critical
        count: 1
        as-of: levels
      - query: query-caster-level
        minimum: 9
        as-of: levels
---

# Blighted Critical Mastery

_Feat_

- **Prerequisites** [[rangoric-srd/feats/Blighted Critical|Blighted Critical]], caster level 9th

You control the type of spellblight your critical hits give your opponent.

**Benefit**: Whenever you apply a [[rangoric-srd/rules/spellblights/Spellblights|spellblight]] by way of the [[rangoric-srd/feats/Blighted Critical|Blighted Critical]] or [[rangoric-srd/feats/Greater Blighted Critical|Greater Blighted Critical]] feat, you can choose the spellblight you apply rather than determining it randomly.
