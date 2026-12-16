---
srd-type: "class-option"
section: "Class Options"
option-type: "vigilante-talent"
class: ["Vigilante"]
tags: [option-type/vigilante-talent]
status: draft
pi-review: 2026-11-10
cards:
  - id: vigilante-talent-perfect-fall
    name: "Perfect Fall"
    tags: [option-type/vigilante-talent, unique]
    effects:
      - on: No Falling Damage # near a wall or another surface: no damage
        type: base
        magnitude: 1
        conditional-when-query: query-fall-near-wall
      - on: Falling Halvings # otherwise only half damage
        type: untyped
        magnitude: 1
      - on: Lands On Feet # lands on his feet
        type: base
        magnitude: 1
---

# Perfect Fall

_A [[rangoric-srd/classes/Vigilante#^vigilante-vigilante-talent|vigilante talent]] (Ex)._

As long as there is a wall or another surface within arm’s reach, the vigilante never takes falling damage. Even if no surface is available, he takes only half damage from falling and lands on his feet.
