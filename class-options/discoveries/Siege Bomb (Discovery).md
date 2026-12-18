---
srd-type: "class-option"
section: "Class Options"
option-type: "discovery"
class: ["Alchemist"]
bomb: true
level: 12
tags: [option-type/discovery]
status: draft
pi-review: 2026-11-10
cards:
  - id: discovery-siege-bomb
    name: "Siege Bomb"
    tags: [option-type/discovery, discovery-level/12, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: discovery-explosive-bomb
        minimum: 1
        as-of: levels
---

# Siege Bomb

_An [[rangoric-srd/classes/Alchemist#^alchemist-discovery|alchemist discovery]]\*._

As a standard action, the alchemist infuses a single piece of ammunition on a loaded [[rangoric-srd/rules/Siege Engines|siege weapon]] with the power of his bomb. As long as the siege engine with this ammunition is fired before the start of the alchemist’s next turn, the ammunition does damage normally, and also deals the damage of the alchemist’s bomb. The splash radius of the bomb effect is 20 feet rather than 5 feet. Creatures that take the bomb’s damage (either direct damage or splash damage), take 1d6 points of fire damage (or another energy type, if the alchemist is capable of modifying his bombs in that way) each round until the fire is extinguished. As a full action, the target can make the fire attack its Reflex again, and a miss extinguishes the flames. Rolling on the ground gives the target a +2 bonus to its Reflex Defense against this attack. Dousing the target with at least 2 gallons of water automatically extinguishes the flames. An alchemist must be at least 12th level and must possess the [[rangoric-srd/class-options/discoveries/Explosive Bomb (Discovery)|explosive bomb]] discovery before selecting this discovery.
