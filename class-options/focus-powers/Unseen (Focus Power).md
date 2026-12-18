---
srd-type: "class-option"
section: "Class Options"
option-type: "focus-power"
class: ["Occultist"]
implement-school: "Illusion"
level: 3
ability-type: "Sp"
tags: [option-type/focus-power, ability-type/sp]
status: draft
pi-review: 2026-11-17
cards:
  - id: focus-power-unseen
    name: "Unseen (Focus Power)"
    tags: [option-type/focus-power, focus-power-level/3, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: illusion-implements
        count: 1
        as-of: levels
---

# Unseen

_A focus power of [[rangoric-srd/class-options/implement-schools/Illusion Implements|illusion implements]], for the [[rangoric-srd/classes/Occultist|occultist]] (Sp)._

As a standard action, you can expend 1 point of mental focus to become invisible, as _[[rangoric-srd/spells/Invisibility|invisibility]]_. This effect lasts for 1 minute per occultist level you possess. You can expend 2 points of mental focus instead of 1 to use this power on a willing adjacent creature instead of yourself. You can still see creatures you make invisible with this power. If the invisible creature makes an attack or otherwise takes an action that would cause the invisibility to end, you can immediately expend 1 additional point of mental focus to allow the creature to remain invisible if the creature is within 30 feet of you. You must be at least 3rd level to select this focus power.
