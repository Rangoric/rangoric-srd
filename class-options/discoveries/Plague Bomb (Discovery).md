---
srd-type: "class-option"
section: "Class Options"
option-type: "discovery"
class: ["Alchemist"]
bomb: true
level: 8
tags: [option-type/discovery]
status: draft
pi-review: 2026-11-10
cards:
  - id: discovery-plague-bomb
    name: "Plague Bomb"
    tags: [option-type/discovery, discovery-level/8, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: discovery-smoke-bomb
        minimum: 1
        as-of: levels
---

# Plague Bomb

_An [[rangoric-srd/classes/Alchemist#^alchemist-discovery|alchemist discovery]] (Su)\*._

The effects of the smoke created by an alchemist’s bomb duplicates the effects of _[[rangoric-srd/spells/Contagion|contagion]]_ instead of _[[rangoric-srd/spells/Fog Cloud|fog cloud]]_, filling an area equal to twice the bomb’s splash area for 1 round per level. An alchemist must be at least 8th level and must have the [[rangoric-srd/class-options/discoveries/Smoke Bomb (Discovery)|smoke bomb]] discovery before selecting this discovery.
