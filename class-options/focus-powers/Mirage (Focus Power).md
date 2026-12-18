---
srd-type: "class-option"
section: "Class Options"
option-type: "focus-power"
class: ["Occultist"]
implement-school: "Illusion"
level: 5
ability-type: "Sp"
tags: [option-type/focus-power, ability-type/sp]
status: draft
pi-review: 2026-11-17
cards:
  - id: focus-power-mirage
    name: "Mirage (Focus Power)"
    tags: [option-type/focus-power, focus-power-level/5, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: illusion-implements
        count: 1
        as-of: levels
---

# Mirage

_A focus power of [[rangoric-srd/class-options/implement-schools/Illusion Implements|illusion implements]], for the [[rangoric-srd/classes/Occultist|occultist]] (Sp)._

As a standard action, you can expend 1 point of mental focus to cloak an area in illusion, allowing you to change the area’s appearance. You can affect up to one 5-foot-cube area for every occultist level you possess, changing the appearance in a way that seems natural to the surroundings, subject to GM discretion. You could, for example, hide a door or passageway, make a table appear to be covered in food, or even create the illusion of a pit. You can’t make creatures or objects invisible with this power, but you can change the appearance of an object or create an illusion for creatures to hide behind. This functions as _[[rangoric-srd/spells/Major Image|major image]]_, and the mirage attacks the Will of creatures that physically interact with it in any way, a miss letting them see through it. You must be at least 5th level to select this focus power.
