---
srd-type: "class-option"
section: "Class Options"
option-type: "discovery"
class: ["Alchemist"]
bomb: false
level: 10
tags: [option-type/discovery]
status: draft
pi-review: 2026-11-10
cards:
  - id: discovery-doppelganger-simulacrum
    name: "Doppelganger Simulacrum"
    tags: [option-type/discovery, discovery-level/10, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: discovery-alchemical-simulacrum
        minimum: 1
        as-of: levels
---

# Doppelganger Simulacrum

_An [[rangoric-srd/classes/Alchemist#^alchemist-discovery|alchemist discovery]] (Su)._

The alchemist learns how to create a _[[rangoric-srd/spells/Simulacrum|simulacrum]]_, a soulless duplicate, into which he can project his consciousness. As a full action, he may shift his consciousness from his current body to any one of his available doppelganger simulacra, which must be on the same plane as the alchemist. If killed in a simulacrum, he transfers to his own body automatically; if killed in his own body, he is dead. Unused simulacra (including his abandoned original body) appear to be lifeless corpses, though they do not decay. Creating a duplicate costs 1,000 gp in alchemical materials and requires 1 week to grow. An alchemist must be at least 10th level and must have the [[rangoric-srd/class-options/discoveries/Alchemical Simulacrum (Discovery)|alchemical simulacrum]] discovery before selecting this discovery. The created simulacrum is a creature, not a supernatural effect.
