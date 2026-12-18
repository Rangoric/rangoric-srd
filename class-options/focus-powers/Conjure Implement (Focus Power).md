---
srd-type: "class-option"
section: "Class Options"
option-type: "focus-power"
class: ["Occultist"]
implement-school: "Conjuration"
level: 1
ability-type: "Sp"
tags: [option-type/focus-power, ability-type/sp]
status: draft
pi-review: 2026-11-17
cards:
  - id: focus-power-conjure-implement
    name: "Conjure Implement (Focus Power)"
    tags: [option-type/focus-power, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: conjuration-implements
        count: 1
        as-of: levels
---

# Conjure Implement

_A focus power of [[rangoric-srd/class-options/implement-schools/Conjuration Implements|conjuration implements]], for the [[rangoric-srd/classes/Occultist|occultist]] (Sp)._

You can expend 1 point of mental focus to conjure any item that qualifies as an implement that you know how to use. This implement can be used as the item in question, functioning as a masterwork version of that item, and can also be used to cast your psychic spells, even though you did not select it at the beginning of the day. If you have more than one implement for the same school, decide which set of spells the conjured implement will grant when you first conjure it. The implement can’t be used to store mental focus or create any effects that require mental focus. The implement lasts for 10 minutes per occultist level you possess.
