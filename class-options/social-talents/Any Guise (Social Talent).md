---
srd-type: "class-option"
section: "Class Options"
option-type: "social-talent"
class: ["Vigilante"]
tags: [option-type/social-talent]
status: draft
pi-review: 2026-11-10
cards:
  - id: social-talent-any-guise
    name: "Any Guise"
    tags: [option-type/social-talent, social-talent-level/17, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: social-talent-everyman
        count: 1
        as-of: levels
---

# Any Guise

_A [[rangoric-srd/classes/Vigilante#^vigilante-social-talent|social talent]] (Su)._

A vigilante can use his [[rangoric-srd/class-options/social-talents/Everyman (Social Talent)|everyman]] social talent to disguise himself as any specific person, even a king or high priest. Furthermore, if the actual individual wouldn’t normally be able to be found via magic (such as by being dead or protected from divinations designed to locate the individual), such divinations always find the vigilante instead.

A vigilante must be at least 17th level and have the everyman social talent to select this talent.
