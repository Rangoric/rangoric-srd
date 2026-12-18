---
srd-type: "class-option"
section: "Class Options"
option-type: "focus-power"
class: ["Occultist"]
implement-school: "Transmutation"
level: 5
ability-type: "Sp"
tags: [option-type/focus-power, ability-type/sp]
status: draft
pi-review: 2026-11-17
cards:
  - id: focus-power-quickness
    name: "Quickness (Focus Power)"
    tags: [option-type/focus-power, focus-power-level/5, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: transmutation-implements
        count: 1
        as-of: levels
---

# Quickness

_A focus power of [[rangoric-srd/class-options/implement-schools/Transmutation Implements|transmutation implements]], for the [[rangoric-srd/classes/Occultist|occultist]] (Sp)._

As a standard action, you can expend 1 point of mental focus to grant supernatural quickness and reflexes to yourself or a willing living creature you touch. This functions as _[[rangoric-srd/spells/Haste|haste]]_, but the bonus to AC and Reflex Defense increases to +2. This effect lasts for 1 round per occultist level you possess. You must be at least 5th level to select this focus power.
