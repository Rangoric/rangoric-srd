---
srd-type: "class-option"
section: "Class Options"
option-type: "focus-power"
class: ["Occultist"]
implement-school: "Necromancy"
level: 3
ability-type: "Sp"
tags: [option-type/focus-power, ability-type/sp]
status: draft
pi-review: 2026-11-17
cards:
  - id: focus-power-flesh-rot
    name: "Flesh Rot (Focus Power)"
    tags: [option-type/focus-power, focus-power-level/3, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: necromancy-implements
        count: 1
        as-of: levels
---

# Flesh Rot

_A focus power of [[rangoric-srd/class-options/implement-schools/Necromancy Implements|necromancy implements]], for the [[rangoric-srd/classes/Occultist|occultist]] (Sp)._

As a standard action, you can make a melee touch attack and expend 1 point of mental focus to cause the flesh of a living creature to rot and wither. If the attack hits, the target takes 1d8 points of damage + 1 point per occultist level you possess. For every 4 occultist levels you possess beyond 3rd, the target takes an additional 1d8 points of damage (to a maximum of 5d8 at 19th level). If you miss with the melee touch attack, this power is wasted with no effect. You must be at least 3rd level to select this focus power.
