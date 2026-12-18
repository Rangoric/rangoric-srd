---
srd-type: "class-option"
section: "Class Options"
option-type: "focus-power"
class: ["Occultist"]
implement-school: "Evocation"
level: 1
ability-type: "Su"
tags: [option-type/focus-power, ability-type/su]
status: draft
pi-review: 2026-11-17
cards:
  - id: focus-power-shape-mastery
    name: "Shape Mastery (Focus Power)"
    tags: [option-type/focus-power, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: evocation-implements
        count: 1
        as-of: levels
---

# Shape Mastery

_A focus power of [[rangoric-srd/class-options/implement-schools/Evocation Implements|evocation implements]], for the [[rangoric-srd/classes/Occultist|occultist]] (Su)._

As part of casting an evocation spell with an area of effect, you can expend a number of points of mental focus up to your Intelligence modifier to exclude an equal number of squares from the area.
