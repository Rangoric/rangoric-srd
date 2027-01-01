---
srd-type: "feat"
section: "Feats"
prerequisites: "Divine spellcaster, caster level 10th."
status: draft
pi-review: 2026-11-06
kind: "Feat"
summary: "As an immediate action, when an enemy within 30 feet hits an ally with an attack, you can give up a prepared divine spell (or, if you cast spontaneously, an unused spell slot) of 1st level or higher to make the enemy reroll the attack roll, with a penalty equal to the spell’s level."
cssclasses: [srd-card, srd-feat]
cards:
  - id: divine-interference
    name: "Divine Interference"
    tags: [feat, unique]
    prerequisites:
      - query: query-caster-level-for
        query-params:
          casting: spell-type/divine
        minimum: 10
        as-of: levels
---

# Divine Interference

_Feat_

- **Prerequisites** Divine spellcaster, caster level 10th

You can convert a spell to interfere with an enemy's attack.

**Benefit**: As an immediate action, when an enemy within 30 feet hits an ally with an attack, you can give up a prepared divine spell (or, if you cast spontaneously, an unused spell slot) of 1st level or higher to make the enemy reroll the attack roll, with a penalty equal to the spell’s level. Whether or not the second roll hits, you can’t use this on the same creature again for 1 day.
