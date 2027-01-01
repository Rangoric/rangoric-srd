---
srd-type: "feat"
section: "Feats"
prerequisites: "Blighted Critical, caster level 12th."
status: draft
pi-review: 2026-11-10
tags: [critical]
kind: "Critical feat"
summary: "Whenever you confirm a critical hit with a touch spell, ranged touch spell, or spell-like ability against an opponent, the victim gains a random major spellblight."
cssclasses: [srd-card, srd-feat]
cards:
  - id: greater-blighted-critical
    name: "Greater Blighted Critical"
    tags: [feat, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: blighted-critical
        count: 1
        as-of: levels
      - query: query-caster-level
        minimum: 12
        as-of: levels
---

# Greater Blighted Critical

_Critical feat_

- **Prerequisites** [[rangoric-srd/feats/Blighted Critical|Blighted Critical]], caster level 12th

Your critical hit from a spell or spell-like ability afflicts the target with a major spellblight.

**Benefit**: Whenever you confirm a [[rangoric-srd/combat/Combat Actions#^critical-hits|critical hit]] with a touch spell, ranged touch spell, or spell-like ability against an opponent, the victim gains a random major [[rangoric-srd/rules/spellblights/Spellblights#^table-major-spellblights|spellblight]].
