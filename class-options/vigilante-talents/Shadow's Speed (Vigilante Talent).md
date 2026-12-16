---
srd-type: "class-option"
section: "Class Options"
option-type: "vigilante-talent"
class: ["Vigilante"]
tags: [option-type/vigilante-talent]
status: draft
pi-review: 2026-11-10
cards:
  - id: vigilante-talent-shadows-speed
    name: "Shadow's Speed"
    tags: [option-type/vigilante-talent, unique]
    effects:
      - on: Speed
        type: untyped
        magnitude: 10
      - on: Speed # "At 10th level, it increases by an additional 10 feet"
        type: untyped
        magnitude: 10
        conditional-when-query: query-vigilante-level
        conditional-minimum: 10
---

# Shadow's Speed

_A [[rangoric-srd/classes/Vigilante#^vigilante-vigilante-talent|vigilante talent]] (Ex)._

The vigilante’s base speed increases by 10 feet.

At 10th level, it increases by an additional 10 feet.
