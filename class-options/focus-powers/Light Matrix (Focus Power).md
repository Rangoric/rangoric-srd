---
srd-type: "class-option"
section: "Class Options"
option-type: "focus-power"
class: ["Occultist"]
implement-school: "Evocation"
level: 1
ability-type: "Sp"
tags: [option-type/focus-power, ability-type/sp]
status: draft
pi-review: 2026-11-17
cards:
  - id: focus-power-light-matrix
    name: "Light Matrix (Focus Power)"
    tags: [option-type/focus-power, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: evocation-implements
        count: 1
        as-of: levels
---

# Light Matrix

_A focus power of [[rangoric-srd/class-options/implement-schools/Evocation Implements|evocation implements]], for the [[rangoric-srd/classes/Occultist|occultist]] (Sp)._

As a standard action, you can expend 1 point of mental focus to create a glowing orb of swirling lights that obeys your commands. This orb illuminates the area like the _[[rangoric-srd/spells/Light|light]]_ spell. The orb can be commanded to hover over your shoulder, moving with you. As a move action, you can direct it to move up to 30 feet away from you. If the light matrix is ever more than 30 feet away from you, it returns to hover over your shoulder. If you are at least 5th level, you can direct the light matrix to make a melee touch attack against one foe within 30 feet. If the attack hits, the flash also attacks the target’s Fortitude, and on a hit the target is [[rangoric-srd/rules/Special Abilities and Conditions#^blinded|blinded]] for 1d4 rounds by a flash of light. If the attack hits, whether the flash hits or misses, the light matrix immediately ends. The light matrix otherwise has a duration of 1 hour per occultist level you possess. You can’t have more than one light matrix in existence at one time. If you use this power again, any previous light matrices immediately end.
