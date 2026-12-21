---
srd-type: "class-option"
section: "Class Options"
option-type: "vigilante-talent"
class: ["Vigilante"]
tags: [option-type/vigilante-talent]
status: draft
pi-review: 2026-11-10
cards:
  - id: vigilante-talent-stalker-sense
    name: "Stalker Sense"
    tags: [option-type/vigilante-talent, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: vigilante-stalker
        count: 1
    effects:
      - on: Uncanny Dodge
        type: base
        magnitude: 1
        conditional-when-query: query-vigilante-level
        conditional-minimum: 6
---

# Stalker Sense

_A [[rangoric-srd/classes/Vigilante#^vigilante-vigilante-talent|vigilante talent]] (Ex)._

The vigilante has a sense for danger. He always acts on the surprise round.

At 6th level, he gains [[rangoric-srd/classes/Rogue#^rogue-uncanny-dodge|uncanny dodge]], and at 12th level, he gains [[rangoric-srd/classes/Rogue#^rogue-improved-uncanny-dodge|improved uncanny dodge]].

Only a stalker can select this talent.
