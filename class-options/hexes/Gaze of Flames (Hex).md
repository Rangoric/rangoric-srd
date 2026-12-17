---
srd-type: "class-option"
section: "Class Options"
option-type: "hex"
hex-type: "hex"
class: ["Shaman"]
spirit: ["Flame"]
tags: [option-type/hex]
status: draft
pi-review: 2026-11-08
cards:
  - id: gaze-of-flames-hex
    name: "Gaze of Flames (Hex)"
    tags: [option-type/hex, shaman-hex, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: flame-spirit
        count: 1
---

# Gaze of Flames

_A [[rangoric-srd/classes/Shaman#^shaman-hex|shaman hex]] (Su) of the [[rangoric-srd/class-options/spirits/Flame Spirit|flame spirit]]._

The shaman sees through fire, fog, and smoke without penalty as long as there is enough light to otherwise allow her to see normally. At 7th level, the shaman can gaze through any source of flame within 10 feet per shaman level, as _[[rangoric-srd/spells/Clairaudience-Clairvoyance|clairvoyance]]_. The shaman can use this ability a number of rounds per day equal to her shaman level, but these rounds do not need to be consecutive.
