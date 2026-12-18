---
srd-type: "class-option"
section: "Class Options"
option-type: "focus-power"
class: ["Occultist"]
implement-school: "Conjuration"
level: 1
ability-type: "Sp"
tags: [option-type/focus-power, ability-type/sp]
status: draft
pi-review: 2026-11-17
cards:
  - id: focus-power-mind-steed
    name: "Mind Steed (Focus Power)"
    tags: [option-type/focus-power, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: conjuration-implements
        count: 1
        as-of: levels
---

# Mind Steed

_A focus power of [[rangoric-srd/class-options/implement-schools/Conjuration Implements|conjuration implements]], for the [[rangoric-srd/classes/Occultist|occultist]] (Sp)._

As a standard action, you can expend 1 point of mental focus to conjure a spectral horse. This horse can be either Medium or Large, but it otherwise functions as _[[rangoric-srd/spells/Mount|mount]]_. The horse lasts for 10 minutes per occultist level you possess. If you are at least 5th level, the mount’s base land speed increases by 20 feet. If you are at least 9th level and you expend 1 additional point of mental focus, the mount can fly at a speed of 60 feet with good maneuverability, but doing so reduces the mount’s duration to 1 minute per occultist level you possess.
