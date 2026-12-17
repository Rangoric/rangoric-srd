---
srd-type: "class-option"
section: "Class Options"
option-type: "hex"
hex-type: "hex"
class: ["Shaman"]
spirit: ["Wind"]
tags: [option-type/hex]
status: draft
pi-review: 2026-11-08
cards:
  - id: wind-sight-hex
    name: "Wind Sight (Hex)"
    tags: [option-type/hex, shaman-hex, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: wind-spirit
        count: 1
---

# Wind Sight

_A [[rangoric-srd/classes/Shaman#^shaman-hex|shaman hex]] (Su) of the [[rangoric-srd/class-options/spirits/Wind Spirit|wind spirit]]._

The shaman ignores the penalties on Perception checks caused by wind and the first 100 feet of distance. At 7th level she can, as a standard action, hear or see into any area—as _[[rangoric-srd/spells/Clairaudience-Clairvoyance|clairaudience/clairvoyance]]_, using that spell's range—provided that there's an unobstructed path for air to travel between the shaman and the target area. This doesn't require line of effect, meaning the path can turn corners and go through spaces as narrow as 1 inch in diameter. The shaman can use this ability a number of rounds per day equal to her shaman level, but these rounds do not need to be consecutive.
