---
srd-type: "class-option"
section: "Class Options"
option-type: "focus-power"
class: ["Occultist"]
implement-school: "Conjuration"
level: 5
ability-type: "Sp"
tags: [option-type/focus-power, ability-type/sp]
status: draft
pi-review: 2026-11-17
cards:
  - id: focus-power-purge-corruption
    name: "Purge Corruption (Focus Power)"
    tags: [option-type/focus-power, focus-power-level/5, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: conjuration-implements
        count: 1
        as-of: levels
---

# Purge Corruption

_A focus power of [[rangoric-srd/class-options/implement-schools/Conjuration Implements|conjuration implements]], for the [[rangoric-srd/classes/Occultist|occultist]] (Sp)._

As a standard action, you can expend 1 point of mental focus to draw out the corruption from a creature. You must touch the target with your implement to use this power. This ability functions as either _[[rangoric-srd/spells/Neutralize Poison|neutralize poison]]_ or _[[rangoric-srd/spells/Remove Disease|remove disease]]_, using your occultist level as the caster level. Each use of this ability can cure only one poison or one disease. You must be at least 5th level to select this focus power.
