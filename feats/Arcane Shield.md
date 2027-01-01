---
srd-type: "feat"
section: "Feats"
prerequisites: "Arcane spellcaster, caster level 10th."
status: draft
pi-review: 2026-11-06
kind: "Feat"
summary: "As an immediate action, you can give up a prepared spell or unused spell slot of 1st level or higher to gain a deflection bonus to AC equal to its level for 1 round. You can’t give up 0-level spells this way."
cssclasses: [srd-card, srd-feat]
cards:
  - id: arcane-shield
    name: "Arcane Shield"
    tags: [feat, unique]
    prerequisites:
      - query: query-caster-level-for
        query-params:
          casting: spell-type/arcane
        minimum: 10
        as-of: levels
---

# Arcane Shield

_Feat_

- **Prerequisites** Arcane spellcaster, caster level 10th

You can convert any spell into a defense.

**Benefit**: As an immediate action, you can give up a prepared spell or unused spell slot of 1st level or higher to gain a deflection bonus to AC equal to its level for 1 round. You can’t give up 0-level spells this way.
