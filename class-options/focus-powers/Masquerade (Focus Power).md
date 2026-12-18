---
srd-type: "class-option"
section: "Class Options"
option-type: "focus-power"
class: ["Occultist"]
implement-school: "Illusion"
level: 7
ability-type: "Sp"
tags: [option-type/focus-power, ability-type/sp]
status: draft
pi-review: 2026-11-17
cards:
  - id: focus-power-masquerade
    name: "Masquerade (Focus Power)"
    tags: [option-type/focus-power, focus-power-level/7, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: illusion-implements
        count: 1
        as-of: levels
---

# Masquerade

_A focus power of [[rangoric-srd/class-options/implement-schools/Illusion Implements|illusion implements]], for the [[rangoric-srd/classes/Occultist|occultist]] (Sp)._

As a standard action, you can expend 1 point of mental focus to take on the appearance of another creature that you touch. If the creature is not friendly to you, this requires a melee touch attack, but the effect then hits the target automatically. You gain a circumstance bonus on [[rangoric-srd/skills/Imitation|Imitation]] checks equal to your occultist level + 10, but only to look like the creature touched. This bonus doesn’t stack with the bonuses from polymorph spells or spells like _[[rangoric-srd/spells/Disguise Self|disguise self]]_. While using this ability, you can change your disguise as a standard action by touching a different creature and assuming its appearance. You can end this effect at any time. This effect lasts for 10 minutes per occultist level you possess, but you can renew the duration at any time by expending 1 additional point of mental focus. You must be at least 7th level to select this focus power.
