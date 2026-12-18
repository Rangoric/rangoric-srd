---
srd-type: "class-option"
section: "Class Options"
option-type: "hex"
hex-type: "major hex"
class: ["Witch"]
tags: [option-type/hex]
status: draft
pi-review: 2026-11-07
cards:
  - id: cook-people-hex
    name: "Cook People (Hex)"
    tags: [option-type/hex, witch-hex, witch-hex/major, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: cauldron-hex
        count: 1
        as-of: levels
---

# Cook People

_A [[rangoric-srd/classes/Witch#^witch-major-hex|major hex]] (Su)._

The witch can create fabulous spells by cooking an intelligent humanoid creature in her cauldron, either alive or dead. Using this hex creates one meal or serving of food of the witch's choice, typically a delicious stew or a dough suitable for cookies, pastries, or other desserts. Cooking the victim takes 1 hour. Eating the food provides one of the following benefits for 1 hour: _[[rangoric-srd/spells/Age Resistance|age resistance]]_, _[[rangoric-srd/spells/Bear’s Endurance|bear's endurance]]_, _[[rangoric-srd/spells/Bull’s Strength|bull's strength]]_, _[[rangoric-srd/spells/Cat’s Grace|cat's grace]]_, _[[rangoric-srd/spells/Eagle’s Splendor|eagle's splendor]]_, _[[rangoric-srd/spells/Fox’s Cunning|fox's cunning]]_, _[[rangoric-srd/spells/Neutralize Poison|neutralize poison]]_ (instantaneous), _[[rangoric-srd/spells/Owl’s Wisdom|owl's wisdom]]_, or _[[rangoric-srd/spells/Remove Disease|remove disease]]_ (instantaneous). Alternatively, the witch can shape the dough into a Small, humanlike creature, animating it as a [[rangoric-srd/monsters/Homunculus|homunculus]] for 1 hour. The witch must have the [[rangoric-srd/class-options/hexes/Cauldron (Hex)|cauldron hex]] to select this hex. Using this hex or knowingly eating its food is an evil act.
