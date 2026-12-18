---
srd-type: "class-option"
section: "Class Options"
option-type: "focus-power"
class: ["Occultist"]
implement-school: "Transmutation"
level: 1
ability-type: "Sp"
tags: [option-type/focus-power, ability-type/sp]
status: draft
pi-review: 2026-11-17
cards:
  - id: focus-power-size-alteration
    name: "Size Alteration (Focus Power)"
    tags: [option-type/focus-power, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: transmutation-implements
        count: 1
        as-of: levels
---

# Size Alteration

_A focus power of [[rangoric-srd/class-options/implement-schools/Transmutation Implements|transmutation implements]], for the [[rangoric-srd/classes/Occultist|occultist]] (Sp)._

As a standard action, you can expend 1 point of mental focus and touch a creature to alter its size. You can increase or decrease the creature’s size by one step, as _[[rangoric-srd/spells/Enlarge Person|enlarge person]]_ or _[[rangoric-srd/spells/Reduce Person|reduce person]]_ but not limited by the creature’s type. If the creature is hostile toward you, using this ability requires a successful melee touch attack, and it attacks the creature’s Fortitude, a miss negating the effect. This effect lasts for 1 round per occultist level you possess. You can’t use this ability on a creature that is already subject to an effect that alters its size.
