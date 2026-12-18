---
srd-type: "class-option"
section: "Class Options"
option-type: "focus-power"
class: ["Occultist"]
implement-school: "Abjuration"
level: 3
ability-type: "Sp"
tags: [option-type/focus-power, ability-type/sp]
status: draft
pi-review: 2026-11-17
cards:
  - id: focus-power-energy-shield
    name: "Energy Shield (Focus Power)"
    tags: [option-type/focus-power, focus-power-level/3, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: abjuration-implements
        count: 1
        as-of: levels
---

# Energy Shield

_A focus power of [[rangoric-srd/class-options/implement-schools/Abjuration Implements|abjuration implements]], for the [[rangoric-srd/classes/Occultist|occultist]] (Sp)._

As a swift action, you can expend 1 point of mental focus to surround yourself with a shield that protects you from energy damage. Whenever you take acid, cold, electricity, or fire damage, the shield absorbs the damage (as _[[rangoric-srd/spells/Protection from Energy|protection from energy]]_). The energy shield can absorb up to 5 points of energy damage per occultist level you possess. This shield lasts for 1 minute or until its power is exhausted. Its effect doesn’t stack with itself, with _protection from energy_, or with _[[rangoric-srd/spells/Resist Energy|resist energy]]_. You can activate the energy shield as an immediate action by expending 2 points of mental focus instead of 1. You must be at least 3rd level to select this focus power.
