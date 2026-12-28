---
srd-type: "class-option"
section: "Class Options"
option-type: "hex"
hex-type: "hex"
class: ["Witch"]
ancestry: "[[rangoric-srd/ancestries/Goblin|goblins]]"
tags: [option-type/hex]
status: draft
pi-review: 2026-11-16
cards:
  - id: mud-witch-hex
    name: "Mud Witch (Hex)"
    tags: [option-type/hex, witch-hex, unique]
    prerequisites:
      - query: query-ancestry-goblin
        count: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: swamp-hag-hex
        count: 1
        as-of: levels
---

# Mud Witch

_A [[rangoric-srd/classes/Witch#^witch-hex|hex]] (Su), available to [[rangoric-srd/ancestries/Goblin|goblin]] witches._

A witch with this hex can assume the form of viscous brown mud. The witch's type changes to [[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^ooze|ooze]] and she is able to squeeze through even the smallest cracks, but she can't make attacks or cast spells with verbal, somatic, material, or focus components while in this form, and she loses her supernatural abilities. If the witch has a touch spell ready to use, that spell is discharged harmlessly when she uses this hex. While the witch is in mud form, her speed becomes 10 feet and she gains a [[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^movement-modes|swim speed]] of 20 feet. The witch gains [[rangoric-srd/monsters/abilities/Damage Reduction|DR]] 10/slashing and cold [[rangoric-srd/monsters/abilities/Resistance|resistance]] 10. At 10th level, while the witch is in mud form, her speed increases to 20 feet and her swim speed increases to 40 feet. She can use this ability for a number of minutes per day equal to her level. The duration doesn't need to be consecutive, but it must be spent in 1-minute increments. This hex affects only the witch. The witch must have the [[rangoric-srd/class-options/hexes/Swamp Hag (Hex)|swamp hag]] hex to select this hex.
