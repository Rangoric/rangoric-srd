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
  - id: focus-power-color-beam
    name: "Color Beam (Focus Power)"
    tags: [option-type/focus-power, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: illusion-implements
        count: 1
        as-of: levels
---

# Color Beam

_A focus power of [[rangoric-srd/class-options/implement-schools/Illusion Implements|illusion implements]], for the [[rangoric-srd/classes/Occultist|occultist]] (Sp)._

As a standard action, you can expend 1 point of mental focus to unleash a beam of cascading colors at any one target within 30 feet. Doing so requires a ranged touch attack. If the beam hits, the target is [[rangoric-srd/rules/Special Abilities and Conditions#^blinded|blinded]] for 1 round if it has a number of Hit Dice equal to or lower than your occultist level. A foe with a number of Hit Dice greater than your occultist level is instead [[rangoric-srd/rules/Special Abilities and Conditions#^dazzled|dazzled]] for 1 round. It attacks the foe’s Will, and a miss negates the effect. Whether it hits or misses, the target is then immune to this effect for 1 day. This is a mind-affecting illusion effect.
