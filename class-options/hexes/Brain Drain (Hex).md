---
srd-type: "class-option"
section: "Class Options"
option-type: "hex"
hex-type: "hex"
class: ["Shaman"]
spirit: ["Lore"]
tags: [option-type/hex]
status: draft
pi-review: 2026-11-08
cards:
  - id: brain-drain-hex
    name: "Brain Drain (Hex)"
    tags: [option-type/hex, shaman-hex, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: lore-spirit
        count: 1
---

# Brain Drain

_A [[rangoric-srd/classes/Shaman#^shaman-hex|shaman hex]] (Su) of the [[rangoric-srd/class-options/spirits/Lore Spirit|lore spirit]]._

As a standard action, the shaman violently probes the mind of a single intelligent enemy within 30 feet. It attacks the target’s Will, and a miss negates the effect. If it succeeds, it immediately knows the source of the mental prying; otherwise, it's wracked with pain and takes 1d4 points of damage for every 2 levels the shaman possesses. On the round following her successful use of this ability, the shaman can take a full action to sort through the jumble of stolen thoughts and memories to attempt a single [[rangoric-srd/skills/Knowledge|Knowledge]] check using the victim's bonus with that skill. The random stolen thoughts remain in the shaman's mind for a number of rounds equal to her Charisma modifier (minimum 1), and she can treat the knowledge gained as if she used _[[rangoric-srd/spells/Detect Thoughts|detect thoughts]]_. This is a mind-affecting effect. Once she successfully affects a creature, she cannot use this hex on that creature again for 24 hours.
