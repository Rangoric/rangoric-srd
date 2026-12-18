---
srd-type: "class-option"
section: "Class Options"
option-type: "magus-arcana"
class: ["Magus"]
tags: [option-type/magus-arcana]
status: draft
pi-review: 2026-11-10
cards:
  - id: magus-arcana-pool-strike-clinging
    name: "Pool Strike, Clinging"
    tags: [option-type/magus-arcana, magus-arcana-level/9, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: magus-arcana-pool-strike
        minimum: 1
        as-of: levels
---

# Pool Strike, Clinging

_A [[rangoric-srd/classes/Magus#^magus-magus-arcana|magus arcana]] (Su)._

The magus can expend 1 additional point from his arcane pool when making a pool strike. A single target of his pool strike takes energy damage as normal from the pool strike and also takes half this amount of damage at the beginning of its turn on the following round. The magus must be at least 9th level and must have the [[rangoric-srd/class-options/magus-arcana/Pool Strike (Magus Arcana)|pool strike]] magus arcana before selecting this magus arcana.
