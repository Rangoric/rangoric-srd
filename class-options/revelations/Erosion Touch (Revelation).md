---
srd-type: "class-option"
section: "Class Options"
option-type: "revelation"
class: ["Oracle"]
mystery: ["Nature", "Apocalypse"]
tags: [option-type/revelation]
status: draft
pi-review: 2026-11-10
cards:
  - id: revelation-erosion-touch
    name: "Erosion Touch (Revelation)"
    tags: [option-type/revelation, unique]
    prerequisites:
      - query: query-either-card-by-id
        query-params:
          first: nature-mystery
          second: apocalypse-mystery
        minimum: 1
---

# Erosion Touch

_A [[rangoric-srd/classes/Oracle#^oracle-revelation|revelation]] (Su) of the [[rangoric-srd/class-options/mysteries/Nature Mystery|nature]] and [[rangoric-srd/class-options/mysteries/Apocalypse Mystery|apocalypse]] mysteries._

As a melee touch attack, you can deal 1d6 points of damage per level to objects or constructs. If used against an object in another creature's possession, treat this attack as a sunder combat maneuver. You can use this ability once per day, plus one time per day for every three levels you possess.
