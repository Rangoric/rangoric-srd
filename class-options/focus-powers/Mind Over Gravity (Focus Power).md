---
srd-type: "class-option"
section: "Class Options"
option-type: "focus-power"
class: ["Occultist"]
implement-school: "Transmutation"
level: 7
ability-type: "Sp"
tags: [option-type/focus-power, ability-type/sp]
status: draft
pi-review: 2026-11-17
cards:
  - id: focus-power-mind-over-gravity
    name: "Mind Over Gravity (Focus Power)"
    tags: [option-type/focus-power, focus-power-level/7, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: transmutation-implements
        count: 1
        as-of: levels
---

# Mind Over Gravity

_A focus power of [[rangoric-srd/class-options/implement-schools/Transmutation Implements|transmutation implements]], for the [[rangoric-srd/classes/Occultist|occultist]] (Sp)._

As a standard action, you can expend 1 point of mental focus to give yourself a fly speed of 60 feet with perfect maneuverability. This effect lasts for 1 minute per occultist level you possess. You must be at least 7th level to select this focus power.
