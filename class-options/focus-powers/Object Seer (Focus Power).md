---
srd-type: "class-option"
section: "Class Options"
option-type: "focus-power"
class: ["Occultist"]
implement-school: "Divination"
level: 7
ability-type: "Sp"
tags: [option-type/focus-power, ability-type/sp]
status: draft
pi-review: 2026-11-17
cards:
  - id: focus-power-object-seer
    name: "Object Seer (Focus Power)"
    tags: [option-type/focus-power, focus-power-level/7, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: divination-implements
        count: 1
        as-of: levels
---

# Object Seer

_A focus power of [[rangoric-srd/class-options/implement-schools/Divination Implements|divination implements]], for the [[rangoric-srd/classes/Occultist|occultist]] (Sp)._

As a full action, you can expend 1 point of mental focus to gain insight into an object in your possession. You can ask one question, but that question must be tied in some way to the object, such as the nature of its power, the identity of the creature that last possessed it, or even where the object was when a certain event took place. You always receive an answer from the psychic impressions imprinted upon the item, but they are sometimes cryptic or misleading. This ability otherwise functions as _[[rangoric-srd/spells/Commune|commune]]_. You must be at least 7th level to select this focus power.
