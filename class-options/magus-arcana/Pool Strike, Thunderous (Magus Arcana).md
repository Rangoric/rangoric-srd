---
srd-type: "class-option"
section: "Class Options"
option-type: "magus-arcana"
class: ["Magus"]
tags: [option-type/magus-arcana]
status: draft
pi-review: 2026-11-10
cards:
  - id: magus-arcana-pool-strike-thunderous
    name: "Pool Strike, Thunderous"
    tags: [option-type/magus-arcana, magus-arcana-level/6, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: magus-arcana-pool-strike
        minimum: 1
        as-of: levels
---

# Pool Strike, Thunderous

_A [[rangoric-srd/classes/Magus#^magus-magus-arcana|magus arcana]] (Su)._

The magus can expend 1 additional point from his arcane pool when making a pool strike. His pool strike deals sonic damage and deafens a single target for 1 round (DC 10 + 1/2 magus level + Intelligence modifier). The magus must be at least 6th level and must have the [[rangoric-srd/class-options/magus-arcana/Pool Strike (Magus Arcana)|pool strike]] magus arcana before selecting this magus arcana.
