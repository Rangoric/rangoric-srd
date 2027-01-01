---
srd-type: "feat"
section: "Feats"
prerequisites: "Ability to cast 1st-level spells, favored enemy class feature."
status: draft
pi-review: 2026-11-08
kind: "Feat"
summary: "Your favored enemies take a –1 penalty on defenses against spells you cast. Furthermore, you gain your favored enemy bonus on Mysticism checks to identify spells cast by favored enemies."
cssclasses: [srd-card, srd-feat]
cards:
  - id: foebane-magic
    name: "Foebane Magic"
    tags: [feat, unique]
    prerequisites:
      - query: query-casts-spell-level
        query-params:
          casting: spellcasting
          spell-level: 1
        minimum: 1
        as-of: levels
      - query: query-favored-enemy
        minimum: 1
        as-of: levels
---

# Foebane Magic

_Feat_

- **Prerequisites** Ability to cast 1st-level spells, [[rangoric-srd/classes/Ranger#^ranger-favored-enemy|favored enemy]] class feature

The spells you cast are particularly effective against your favored enemies.

**Benefit**: Your favored enemies take a –1 penalty on defenses against spells you cast. Furthermore, you gain your favored enemy bonus on [[rangoric-srd/skills/Mysticism|Mysticism]] checks to identify spells cast by favored enemies.
