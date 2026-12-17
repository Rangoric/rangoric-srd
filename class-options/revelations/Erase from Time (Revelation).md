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
  - id: revelation-erase-from-time
    name: "Erase from Time (Revelation)"
    tags: [option-type/revelation, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: time-mystery
        count: 1
---

# Erase from Time

_A [[rangoric-srd/classes/Oracle#^oracle-revelation|revelation]] (Su) of the [[rangoric-srd/class-options/mysteries/Time Mystery|time]] mystery._

As a melee touch attack, you can temporarily remove a creature from time altogether. It attacks the target creature’s Fortitude, and on a hit the creature vanishes completely for a number of rounds equal to 1/2 your oracle level (minimum 1 round). No magic or divinations can detect the creature during this time, as it exists outside of time and space—in effect, the creature ceases to exist for the duration of this ability. At the end of the duration, the creature reappears unharmed in the space it last occupied (or the nearest possible space, if the original space is now occupied). You can use this ability once per day, plus one additional time per day at 11th level.
