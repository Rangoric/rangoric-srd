---
srd-type: "feat"
section: "Feats"
prerequisites: "Caster level 5th."
status: draft
pi-review: 2026-11-10
tags: [critical]
kind: "Critical feat"
summary: "Whenever you confirm a critical hit with a touch spell, ranged touch spell, or spell-like ability against an opponent, the victim gains a random minor spellblight."
cssclasses: [srd-card, srd-feat]
cards:
  - id: blighted-critical
    name: "Blighted Critical"
    tags: [feat, unique]
    prerequisites:
      - query: query-caster-level
        minimum: 5
        as-of: levels
---

# Blighted Critical

_Critical feat_

- **Prerequisites** Caster level 5th

With a critical hit from a spell or spell-like ability, you give the target a minor spellblight.

**Benefit**: Whenever you confirm a [[rangoric-srd/combat/Combat Actions#^critical-hits|critical hit]] with a touch spell, ranged touch spell, or spell-like ability against an opponent, the victim gains a random minor [[rangoric-srd/rules/spellblights/Spellblights#^table-minor-spellblights|spellblight]].
