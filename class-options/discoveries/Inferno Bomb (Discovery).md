---
srd-type: "class-option"
section: "Class Options"
option-type: "discovery"
class: ["Alchemist"]
bomb: true
level: 16
tags: [option-type/discovery]
status: draft
pi-review: 2026-11-10
cards:
  - id: discovery-inferno-bomb
    name: "Inferno Bomb"
    tags: [option-type/discovery, discovery-level/16, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: discovery-smoke-bomb
        minimum: 1
        as-of: levels
---

# Inferno Bomb

_An [[rangoric-srd/classes/Alchemist#^alchemist-discovery|alchemist discovery]]\*._

The effects of the smoke created by an alchemist’s bomb duplicate the effects of _[[rangoric-srd/spells/Incendiary Cloud|incendiary cloud]]_ instead of _[[rangoric-srd/spells/Fog Cloud|fog cloud]]_, filling an area equal to twice the bomb’s splash radius for 1 round per level. An alchemist must be at least 16th level and must possess the [[rangoric-srd/class-options/discoveries/Smoke Bomb (Discovery)|smoke bomb]] discovery before selecting this discovery.
