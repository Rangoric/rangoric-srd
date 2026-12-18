---
srd-type: "class-option"
section: "Class Options"
option-type: "magus-arcana"
class: ["Magus"]
tags: [option-type/magus-arcana]
status: draft
pi-review: 2026-11-10
cards:
  - id: magus-arcana-arcane-deed
    name: "Arcane Deed"
    tags: [option-type/magus-arcana]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: magus-arcana-flamboyant-arcana
        minimum: 1
        as-of: levels
    decks:
      - id: arcane-deed-pick
        name: "Deed"
        capacity:
          - tag: swashbuckler-deed
            value: 1
          - tag: swashbuckler-deed/3
            value: query-magus-arcane-deed-3
          - tag: swashbuckler-deed/7
            value: query-magus-arcane-deed-7
          - tag: swashbuckler-deed/11
            value: query-magus-arcane-deed-11
          - tag: swashbuckler-deed/15
            value: query-magus-arcane-deed-15
          - tag: swashbuckler-deed/19
            value: query-magus-arcane-deed-19
---

# Arcane Deed

_A [[rangoric-srd/classes/Magus#^magus-magus-arcana|magus arcana]] (Ex)._

When a magus takes this arcana, he can pick any one [[rangoric-srd/class-options/deeds/Deeds|deed]] from the [[rangoric-srd/classes/Swashbuckler#^swashbuckler-deeds|swashbuckler]] class feature as long as that deed can be used by a swashbuckler of his magus level. The magus can use that deed by using points from his arcane pool as the [[rangoric-srd/classes/Swashbuckler#^swashbuckler-panache|panache points]] required for that deed. A magus can take this arcana multiple times, each time gaining a new deed. The magus must have the [[rangoric-srd/class-options/magus-arcana/Flamboyant Arcana (Magus Arcana)|flamboyant arcana]] to select this arcana.
