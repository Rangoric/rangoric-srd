---
srd-type: "class-option"
section: "Class Options"
option-type: "blessing"
class: ["Warpriest"]
tags: [option-type/blessing]
status: draft
pi-review: 2026-11-10
cards:
  - id: earthquake-blessing
    name: "Earthquake Blessing"
    tags: [option-type/blessing, unique]
    decks:
      - id: earthquake-blessing-minor
        name: "Minor Power"
        cards: [earthquake-blessing-stones-base]
      - id: earthquake-blessing-major
        name: "Major Power"
        capacity:
          - tag: blessing-power/earthquake
            value: query-warpriest-major-blessing
  - id: earthquake-blessing-stones-base
    name: "Stone’s Base"
    tags: [blessing-power]
  - id: earthquake-blessing-earth-hammer
    name: "Earth Hammer"
    tags: [blessing-power, blessing-power/earthquake]
---

# Earthquake Blessing

_A [[rangoric-srd/classes/Warpriest#^warpriest-blessings|warpriest blessing]]. The fury of the quaking earth infuses your faith._

**Deities**: Evil deities that offer the [[rangoric-srd/class-options/blessings/Earth (Blessing)|Earth blessing]] or nonevil deities with disasters in their portfolios.

**Stone’s Base (minor)**: You can touch an ally to bless it with the stalwart resilience of stone. For 1 minute, the creature gains a +4 bonus to its [[rangoric-srd/combat/Combat Maneuvers|CMD]] against maneuvers that would move the ally or knock it prone.

**Earth Hammer (major)**: At 10th level, you can touch a weapon to bless it with the force of a mighty earthquake for 1 minute. When the weapon hits a creature, it attacks the target’s Reflex, and on a hit the target falls prone; hit or miss, the creature is immune to this ability for 24 hours.
