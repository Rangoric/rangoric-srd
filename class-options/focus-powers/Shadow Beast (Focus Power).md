---
srd-type: "class-option"
section: "Class Options"
option-type: "focus-power"
class: ["Occultist"]
implement-school: "Illusion"
level: 9
ability-type: "Sp"
tags: [option-type/focus-power, ability-type/sp]
status: draft
pi-review: 2026-11-17
cards:
  - id: focus-power-shadow-beast
    name: "Shadow Beast (Focus Power)"
    tags: [option-type/focus-power, focus-power-level/9, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: illusion-implements
        count: 1
        as-of: levels
---

# Shadow Beast

_A focus power of [[rangoric-srd/class-options/implement-schools/Illusion Implements|illusion implements]], for the [[rangoric-srd/classes/Occultist|occultist]] (Sp)._

As a standard action, you can call forth one or more beasts made of shadow by expending 1 point of mental focus. This functions as _[[rangoric-srd/spells/Shadow Conjuration|shadow conjuration]]_, but it can be used to duplicate only the effects of _summon monster_ spells. Creatures created with this spell deal 50% of the normal damage to those that disbelieve the illusion, and their nondamaging effects have only a 50% chance of affecting disbelieving targets. This can be used to duplicate any _summon monster_ spell up to _[[rangoric-srd/spells/Summon Monster V|summon monster v]]_. For every 2 additional levels you possess beyond 9th, the maximum spell level you can duplicate with this ability increases by 1 (to a maximum of _[[rangoric-srd/spells/Summon Monster IX|summon monster ix]]_ at 17th level). Regardless of the spell duplicated, the creatures remain for 1 round per occultist level you possess. You must be at least 9th level to select this focus power.
