---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["air"]
talent-type: "utility"
talent-level: 2
burn: "0"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-voice-of-the-wind-greater
    name: "Voice of the Wind, Greater"
    tags: [option-type/wild-talent, wild-talent-type/utility, wild-talent-level/2, unique]
    prerequisites:
      - query: query-kinetic-elements-1
        query-params:
          first: kinetic-element/air
        minimum: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: wild-talent-voice-of-the-wind
        count: 1
        as-of: levels
---

# Voice of the Wind, Greater

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Utility Wild Talents|utility wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Air Element|air]]
- **Type**: utility (Sp)
- **Level**: 2
- **Burn**: 0
- **Prerequisite**: [[rangoric-srd/class-options/wild-talents/Voice of the Wind|voice of the wind]]

Your [[rangoric-srd/class-options/wild-talents/Voice of the Wind|voice of the wind]] ability gains both power and finesse.

You can use voice of the wind to create unusual sounds, as _[[rangoric-srd/spells/Ghost Sound|ghost sound]]_, to throw your voice, as _[[rangoric-srd/spells/Ventriloquism|ventriloquism]]_, and even to alter your voice, as _[[rangoric-srd/spells/Vocal Alteration|vocal alteration]]_. You can send messages at a much greater distance than before and at a faster rate. When using voice of the wind’s _[[rangoric-srd/spells/Whispering Wind|whispering wind]]_ effect, you can choose to have the wind rise high into the sky, where it can gust at 50 miles per hour before descending to deliver the message. While the gust is still small, abnormal wind that fast is noticeable, unlike the normal gentle zephyr from whispering wind. If you choose to use the faster gust, you can deliver a message as far as 50 miles per kineticist level, instead of 1 mile per kineticist level.
