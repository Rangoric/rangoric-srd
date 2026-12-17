---
srd-type: "class-option"
section: "Class Options"
option-type: "discovery"
class: ["Alchemist"]
bomb: true
ancestry: "Drow"
tags: [option-type/discovery]
status: draft
pi-review: 2026-11-10
cards:
  - id: discovery-void-bomb
    name: "Void Bomb"
    tags: [option-type/discovery, discovery-level/6, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: drow
        minimum: 1
---

# Void Bomb

_An [[rangoric-srd/classes/Alchemist#^alchemist-discovery|alchemist discovery]] (Su)\*, available to drow alchemists._

By combining the spores from strange fungi with slivers from extradimensional voids, some drow alchemists create bombs that cause bursts of gravity capable of crushing those inside. Void bombs deal 1d4 points of bludgeoning damage, plus 1d4 points of bludgeoning damage for every 2 alchemist levels beyond 1st, instead of 1d6. The bomb also attacks the Reflex of a creature it hits. On a hit, the creature is knocked [[rangoric-srd/rules/Special Abilities and Conditions#^prone|prone]] and can’t get up for 1 round. On a miss, all of its movement speeds are reduced to 5 feet for 1 round. Other creatures within 5 feet of the bomb’s target take no damage, but the bomb attacks their Reflex, and on a hit all their movement speeds are reduced to 5 feet for 1 round. An alchemist must be 6th level before selecting this discovery.
