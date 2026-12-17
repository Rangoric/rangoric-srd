---
srd-type: "class-option"
section: "Class Options"
option-type: "revelation"
class: ["Oracle"]
mystery: ["Wind"]
tags: [option-type/revelation]
status: draft
pi-review: 2026-11-10
cards:
  - id: revelation-touch-of-electricity
    name: "Touch of Electricity (Revelation)"
    tags: [option-type/revelation, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: wind-mystery
        count: 1
---

# Touch of Electricity

_A [[rangoric-srd/classes/Oracle#^oracle-revelation|revelation]] (Su) of the [[rangoric-srd/class-options/mysteries/Wind Mystery|wind]] mystery._

As a standard action, you can perform a melee touch attack that deals 1d6 points of electricity damage +1 point for every two oracle levels you possess. You can use this ability a number of times per day equal to 3 + your Charisma modifier. At 11th level, any weapon that you wield is treated as a _[[rangoric-srd/magic-items/weapon-abilities/Shock|shock]]_ weapon.
