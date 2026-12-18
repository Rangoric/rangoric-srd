---
srd-type: "class-option"
section: "Class Options"
option-type: "focus-power"
class: ["Occultist"]
implement-school: "Transmutation"
level: 1
ability-type: "Su"
tags: [option-type/focus-power, ability-type/su]
status: draft
pi-review: 2026-11-17
cards:
  - id: focus-power-philosophers-touch
    name: "Philosopher's Touch (Focus Power)"
    tags: [option-type/focus-power, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: transmutation-implements
        count: 1
        as-of: levels
---

# Philosopher’s Touch

_A focus power of [[rangoric-srd/class-options/implement-schools/Transmutation Implements|transmutation implements]], for the [[rangoric-srd/classes/Occultist|occultist]] (Su)._

As a standard action, you can expend 1 point of mental focus and touch a weapon, causing it to gain the properties of a special material. You can cause the weapon to be treated as [[rangoric-srd/equipment/Special Materials#Special Weapons Materials|cold iron or silver]] for the purposes of overcoming [[rangoric-srd/rules/Special Abilities and Conditions#Damage Reduction|damage reduction]] for 1 minute per occultist level you possess. At 4th level and every 4 levels thereafter, you can touch an additional weapon as part of using this ability to grant that weapon the same benefit (still expending only 1 point of mental focus). At 11th level, you can cause any weapon affected by this ability to act as if it were adamantine instead (but only for the purposes of overcoming damage reduction, not for overcoming hardness).
