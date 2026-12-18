---
srd-type: "class-option"
section: "Class Options"
option-type: "focus-power"
class: ["Occultist"]
implement-school: "Illusion"
level: 1
ability-type: "Sp"
tags: [option-type/focus-power, ability-type/sp]
status: draft
pi-review: 2026-11-17
cards:
  - id: focus-power-cloak-image
    name: "Cloak Image (Focus Power)"
    tags: [option-type/focus-power, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: illusion-implements
        count: 1
        as-of: levels
---

# Cloak Image

_A focus power of [[rangoric-srd/class-options/implement-schools/Illusion Implements|illusion implements]], for the [[rangoric-srd/classes/Occultist|occultist]] (Sp)._

As a standard action, you can expend 1 point of mental focus to hide your appearance behind an illusion, as _[[rangoric-srd/spells/Disguise Self|disguise self]]_. The effect lasts for 1 minute per occultist level you possess. At 5th level, you can instead expend 2 points of mental focus to appear as a creature of a different type, but you must remain the same size. At 7th level, you can expend 1 additional point of mental focus to target a willing creature other than yourself with this ability.
