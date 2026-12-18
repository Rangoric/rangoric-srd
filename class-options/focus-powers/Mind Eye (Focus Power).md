---
srd-type: "class-option"
section: "Class Options"
option-type: "focus-power"
class: ["Occultist"]
implement-school: "Divination"
level: 5
ability-type: "Sp"
tags: [option-type/focus-power, ability-type/sp]
status: draft
pi-review: 2026-11-17
cards:
  - id: focus-power-mind-eye
    name: "Mind Eye (Focus Power)"
    tags: [option-type/focus-power, focus-power-level/5, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: divination-implements
        count: 1
        as-of: levels
---

# Mind Eye

_A focus power of [[rangoric-srd/class-options/implement-schools/Divination Implements|divination implements]], for the [[rangoric-srd/classes/Occultist|occultist]] (Sp)._

As a standard action, you can expend 1 point of mental focus to create a mind eye—a magical sensor through which you can see and hear. The mind eye is invisible and its size is Fine, giving it an AC of 18. Any amount of damage to the eye destroys it, but it can be harmed by only spells or magic weapons. The eye moves with a fly speed of 60 feet with perfect maneuverability and can travel up to 1 mile away from you. You must concentrate as a standard action to direct the eye and receive sensory images through it. The mind eye sees as your eyes see, including any additional senses you possess (such as [[rangoric-srd/rules/Special Abilities and Conditions#Darkvision|darkvision]] or _[[rangoric-srd/spells/See Invisibility|see invisibility]]_). The mind eye lasts for 1 minute per occultist level you possess. You must be at least 5th level to select this focus power.
