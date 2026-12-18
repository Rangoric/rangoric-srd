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
  - id: discovery-greater-plague-bomb
    name: "Greater Plague Bomb"
    tags: [option-type/discovery, discovery-level/16, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: discovery-plague-bomb
        minimum: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: discovery-smoke-bomb
        minimum: 1
        as-of: levels
---

# Greater Plague Bomb

_An [[rangoric-srd/classes/Alchemist#^alchemist-discovery|alchemist discovery]]._

The effects of the smoke created by an alchemist’s bomb duplicates the effects of _[[rangoric-srd/spells/Contagion, Greater|greater contagion]]_ instead of _[[rangoric-srd/spells/Fog Cloud|fog cloud]]_, filling an area equal to twice the bomb’s splash radius for 1 round per level. An alchemist must be at least 16th level and must possess the [[rangoric-srd/class-options/discoveries/Plague Bomb (Discovery)|plague bomb]] and [[rangoric-srd/class-options/discoveries/Smoke Bomb (Discovery)|smoke bomb]] discoveries before selecting this discovery.
