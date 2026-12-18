---
srd-type: "class-option"
section: "Class Options"
option-type: "discovery"
class: ["Alchemist"]
bomb: false
level: 12
tags: [option-type/discovery]
status: draft
pi-review: 2026-11-10
cards:
  - id: discovery-greater-cognatogen
    name: "Greater Cognatogen"
    tags: [option-type/discovery, discovery-level/12, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: discovery-cognatogen
        minimum: 1
        as-of: levels
---

# Greater Cognatogen

_An [[rangoric-srd/classes/Alchemist#^alchemist-discovery|alchemist discovery]] (Su)._

The alchemist’s mutagen now grants a +4 natural armor bonus, a +6 alchemical bonus to one mental ability score (Intelligence, Wisdom, or Charisma), and a +4 alchemical bonus to a second mental ability score. The alchemist takes a –2 penalty on both associated physical ability scores as long as the mutagen persists, and takes 2 points of ability damage to both associated physical ability scores when the cognatogen ends. An alchemist must be at least 12th level and must have the [[rangoric-srd/class-options/discoveries/Cognatogen (Discovery)|cognatogen]] discovery or class ability before selecting this discovery.
