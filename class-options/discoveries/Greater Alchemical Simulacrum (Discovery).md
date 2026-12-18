---
srd-type: "class-option"
section: "Class Options"
option-type: "discovery"
class: ["Alchemist"]
bomb: false
level: 14
tags: [option-type/discovery]
status: draft
pi-review: 2026-11-10
cards:
  - id: discovery-greater-alchemical-simulacrum
    name: "Greater Alchemical Simulacrum"
    tags: [option-type/discovery, discovery-level/14, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: discovery-alchemical-simulacrum
        minimum: 1
        as-of: levels
---

# Greater Alchemical Simulacrum

_An [[rangoric-srd/classes/Alchemist#^alchemist-discovery|alchemist discovery]] (Su)._

The alchemist gains the ability to create a simulacrum. This works like the _[[rangoric-srd/spells/Simulacrum|simulacrum]]_ spell, except it costs 100 gp in alchemical materials per Hit Die of the simulacrum, requires 24 hours to grow, and decays into inert flesh rather than ice or snow if killed. An alchemist must be at least 14th level and must have the [[rangoric-srd/class-options/discoveries/Alchemical Simulacrum (Discovery)|alchemical simulacrum]] discovery before selecting this discovery. The created simulacrum is a creature, not a supernatural effect.
