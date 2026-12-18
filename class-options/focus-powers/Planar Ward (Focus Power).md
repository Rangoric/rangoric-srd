---
srd-type: "class-option"
section: "Class Options"
option-type: "focus-power"
class: ["Occultist"]
implement-school: "Abjuration"
level: 1
ability-type: "Sp"
tags: [option-type/focus-power, ability-type/sp]
status: draft
pi-review: 2026-11-17
cards:
  - id: focus-power-planar-ward
    name: "Planar Ward (Focus Power)"
    tags: [option-type/focus-power, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: abjuration-implements
        count: 1
        as-of: levels
---

# Planar Ward

_A focus power of [[rangoric-srd/class-options/implement-schools/Abjuration Implements|abjuration implements]], for the [[rangoric-srd/classes/Occultist|occultist]] (Sp)._

As a standard action, you can expend 2 points of mental focus to surround yourself with a planar ward. Creatures not native to the plane that you are currently on take a –4 penalty on attacks against you, and you receive a +4 circumstance bonus on defenses against the spells, spell-like abilities, and supernatural abilities of such creatures. This ward lasts for 1 minute.
