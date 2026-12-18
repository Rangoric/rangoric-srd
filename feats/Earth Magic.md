---
srd-type: "feat"
section: "Feats"
prerequisites: "Ability to cast 1st-level spells, favored terrain class feature."
status: draft
pi-review: 2026-11-08
cards:
  - id: earth-magic
    name: "Earth Magic"
    tags: [feat, unique]
    prerequisites:
      - query: query-casts-spell-level
        query-params:
          casting: spellcasting
          spell-level: 1
        minimum: 1
        as-of: levels
      - query: query-favored-terrain
        minimum: 1
        as-of: levels
---

# Earth Magic

You can draw raw magical energy from the ground to empower your spells.

**Prerequisites**: Ability to cast 1st-level spells, [[rangoric-srd/classes/Ranger#^ranger-favored-terrain|favored terrain]] class feature.

**Benefit**: While you’re in your favored terrain, your effective caster level increases by 1 for the purpose of improving spell effects dependent on caster level. This increase in effective caster level doesn’t grant you access to more spells.
