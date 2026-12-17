---
srd-type: "class-option"
section: "Class Options"
option-type: "revelation"
class: ["Oracle"]
mystery: ["Time"]
tags: [option-type/revelation]
status: draft
pi-review: 2026-11-10
cards:
  - id: revelation-time-flicker
    name: "Time Flicker (Revelation)"
    tags: [option-type/revelation, oracle-revelation-level/3, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: time-mystery
        count: 1
---

# Time Flicker

_A [[rangoric-srd/classes/Oracle#^oracle-revelation|revelation]] (Su) of the [[rangoric-srd/class-options/mysteries/Time Mystery|time]] mystery._

As a standard action, you can flicker in and out of time, gaining concealment (as the _[[rangoric-srd/spells/Blur|blur]]_ spell). You can use this ability for 1 minute per oracle level that you possess per day. This duration does not need to be consecutive, but it must be spent in 1-minute increments. At 7th level, each time you activate this ability, you can treat it as the _[[rangoric-srd/spells/Blink|blink]]_ spell, though each round spent this way counts as 1 minute of your normal time flicker duration. You must be at least 3rd level to select this revelation.
