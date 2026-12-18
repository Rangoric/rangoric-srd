---
srd-type: "class-option"
section: "Class Options"
option-type: "focus-power"
class: ["Occultist"]
implement-school: "Evocation"
level: 9
ability-type: "Sp"
tags: [option-type/focus-power, ability-type/sp]
status: draft
pi-review: 2026-11-17
cards:
  - id: focus-power-wall-of-power
    name: "Wall of Power (Focus Power)"
    tags: [option-type/focus-power, focus-power-level/9, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: evocation-implements
        count: 1
        as-of: levels
---

# Wall of Power

_A focus power of [[rangoric-srd/class-options/implement-schools/Evocation Implements|evocation implements]], for the [[rangoric-srd/classes/Occultist|occultist]] (Sp)._

By expending 1 point of mental focus as a standard action, you can create a wall of pure energy with a length of up to 5 feet per occultist level you possess. This wall is 10 feet high and 1 foot thick. It doesn’t block passage, line of sight, or line of effect, but does deal damage to anyone passing through it. The wall deals 2d6 points of energy damage + 1 point of energy damage per occultist level you possess. You must select acid, cold, electricity, or fire when you create the wall to determine the type of damage it deals. The wall must be straight, and can’t pass through a creature’s space when created. The wall lasts for 1 round per occultist level you possess. You must be at least 9th level to select this focus power.
