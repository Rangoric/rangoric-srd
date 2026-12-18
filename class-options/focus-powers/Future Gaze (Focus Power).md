---
srd-type: "class-option"
section: "Class Options"
option-type: "focus-power"
class: ["Occultist"]
implement-school: "Divination"
level: 1
ability-type: "Sp"
tags: [option-type/focus-power, ability-type/sp]
status: draft
pi-review: 2026-11-17
cards:
  - id: focus-power-future-gaze
    name: "Future Gaze (Focus Power)"
    tags: [option-type/focus-power, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: divination-implements
        count: 1
        as-of: levels
---

# Future Gaze

_A focus power of [[rangoric-srd/class-options/implement-schools/Divination Implements|divination implements]], for the [[rangoric-srd/classes/Occultist|occultist]] (Sp)._

As a standard action, you can gain an insight into the future by expending 1 point of mental focus. This functions as _[[rangoric-srd/spells/Augury|augury]]_, using your occultist level as the caster level.
