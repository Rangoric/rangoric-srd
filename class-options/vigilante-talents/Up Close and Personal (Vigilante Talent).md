---
srd-type: "class-option"
section: "Class Options"
option-type: "vigilante-talent"
class: ["Vigilante"]
tags: [option-type/vigilante-talent]
status: draft
pi-review: 2026-11-10
cards:
  - id: vigilante-talent-up-close-and-personal
    name: "Up Close and Personal"
    tags: [option-type/vigilante-talent, vigilante-talent-level/4, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: vigilante-stalker
        count: 1
---

# Up Close and Personal

_A [[rangoric-srd/classes/Vigilante#^vigilante-vigilante-talent|vigilante talent]] (Ex)._

When the vigilante attempts an Acrobatics check to move through an opponent’s space during a move action, he can attempt a single melee attack against that opponent as a swift action. If the Acrobatics check succeeds, this attack applies the vigilante’s [[rangoric-srd/classes/Vigilante#^vigilante-specialization|hidden strike]] damage as if the foe were unaware of the vigilante. Otherwise, the vigilante applies the hidden strike damage he would deal if the target were denied its Dexterity bonus to AC.

Only a stalker vigilante of at least 4th level can select this talent.
