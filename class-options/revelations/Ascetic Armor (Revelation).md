---
srd-type: "class-option"
section: "Class Options"
option-type: "revelation"
class: ["Oracle"]
mystery: ["Ascetic"]
tags: [option-type/revelation]
status: draft
pi-review: 2026-11-10
cards:
  - id: revelation-ascetic-armor
    name: "Ascetic Armor (Revelation)"
    tags: [option-type/revelation, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: ascetic-mystery
        count: 1
---

# Ascetic Armor

_A [[rangoric-srd/classes/Oracle#^oracle-revelation|revelation]] (Su) of the [[rangoric-srd/class-options/mysteries/Ascetic Mystery|ascetic]] mystery._

You can use meditative techniques that temporarily cause attacks to bounce off your skin, as long as you aren’t wearing armor or carrying a medium or heavy load. These techniques grant you a +4 armor bonus to AC.

At 7th level, and every 4 levels thereafter, this bonus increases by 2.

At 13th level, the techniques also grant DR 5/unarmed strikes or natural attacks. You can gain the benefits of ascetic armor for 1 hour per day per oracle level. The hours do not need to be consecutive, but you must spend them in 1-hour increments.
