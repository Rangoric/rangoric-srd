---
srd-type: "class-option"
section: "Class Options"
option-type: "vigilante-talent"
class: ["Vigilante"]
tags: [option-type/vigilante-talent]
status: draft
pi-review: 2026-11-10
cards:
  - id: vigilante-talent-nothing-can-stop-me
    name: "Nothing Can Stop Me"
    tags: [option-type/vigilante-talent, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: vigilante-avenger
        count: 1
---

# Nothing Can Stop Me

_A [[rangoric-srd/classes/Vigilante#^vigilante-vigilante-talent|vigilante talent]] (Ex)._

Once per round, while the vigilante is moving, he can make one attack as a free action against an unattended object in the way of his path, such as a door or table. If his attack deals enough damage to destroy the object, he can continue to move. If he doesn’t destroy the object, his move ends. This attack is made as part of his move action and doesn’t count against his attacks this round. If his attack inadvertently targets a creature (such as a mimic), it automatically misses and his move ends (although he can still attack the creature as normal at the end of his movement).

Only an avenger vigilante can select this talent.
