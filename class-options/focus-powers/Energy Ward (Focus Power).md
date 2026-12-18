---
srd-type: "class-option"
section: "Class Options"
option-type: "focus-power"
class: ["Occultist"]
implement-school: "Evocation"
level: 7
ability-type: "Sp"
tags: [option-type/focus-power, ability-type/sp]
status: draft
pi-review: 2026-11-17
cards:
  - id: focus-power-energy-ward
    name: "Energy Ward (Focus Power)"
    tags: [option-type/focus-power, focus-power-level/7, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: evocation-implements
        count: 1
        as-of: levels
---

# Energy Ward

_A focus power of [[rangoric-srd/class-options/implement-schools/Evocation Implements|evocation implements]], for the [[rangoric-srd/classes/Occultist|occultist]] (Sp)._

As a standard action, you can expend 1 point of mental focus to surround yourself in a swirling ward of energy. When you activate this power, you must select acid, cold, electricity, or fire. You gain resistance 10 against that energy type, and whenever a creature hits you with a melee weapon or natural weapon, that creature takes 1d6 points of energy damage of the chosen type. Attacks made with melee weapons with reach don’t cause the attacker to take this damage. At 13th and 19th levels, the resistance granted by this ward increases by 5, to a maximum of resistance 20 at 19th level. The energy ward lasts for 1 round per occultist level. You must be at least 7th level to select this focus power.
