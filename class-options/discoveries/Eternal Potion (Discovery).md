---
srd-type: "class-option"
section: "Class Options"
option-type: "discovery"
class: ["Alchemist"]
bomb: false
level: 16
tags: [option-type/discovery]
status: draft
pi-review: 2026-11-10
cards:
  - id: discovery-eternal-potion
    name: "Eternal Potion"
    tags: [option-type/discovery, discovery-level/16, investigator-discovery, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: discovery-extend-potion
        minimum: 1
        as-of: levels
---

# Eternal Potion

_An [[rangoric-srd/classes/Alchemist#^alchemist-discovery|alchemist discovery]]._

If an alchemist drinks a potion that he extends, the effects of that potion become permanent until he chooses to make another potion effect permanent. An alchemist must be at least 16th level and must possess the [[rangoric-srd/class-options/discoveries/Extend Potion (Discovery)|extend potion]] discovery before selecting this discovery.
