---
srd-type: "class-option"
section: "Class Options"
option-type: "focus-power"
class: ["Occultist"]
implement-school: "Conjuration"
level: 3
ability-type: "Sp"
tags: [option-type/focus-power, ability-type/sp]
status: draft
pi-review: 2026-11-17
cards:
  - id: focus-power-psychic-fog
    name: "Psychic Fog (Focus Power)"
    tags: [option-type/focus-power, focus-power-level/3, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: conjuration-implements
        count: 1
        as-of: levels
---

# Psychic Fog

_A focus power of [[rangoric-srd/class-options/implement-schools/Conjuration Implements|conjuration implements]], for the [[rangoric-srd/classes/Occultist|occultist]] (Sp)._

As a standard action, you can expend 1 point of mental focus to create a cloud of fog. This fog lasts for 1 minute per occultist level you possess. It functions as _[[rangoric-srd/spells/Fog Cloud|fog cloud]]_, except it can’t be dispersed by wind. At 7th level, you can expend 1 additional point of mental focus when creating this fog, causing it to become more tangible and function as _[[rangoric-srd/spells/Solid Fog|solid fog]]_, except it doesn’t slow down any creature that has psychic powers or that can cast psychic spells. When you create a _solid fog_ in this way, its duration is reduced to 1 round per occultist level you possess. You must be at least 3rd level to select this focus power.
