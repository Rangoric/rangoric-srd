---
srd-type: "class-option"
section: "Class Options"
option-type: "social-talent"
class: ["Vigilante"]
tags: [option-type/social-talent]
status: draft
pi-review: 2026-11-10
cards:
  - id: social-talent-triumphant-return
    name: "Triumphant Return"
    tags: [option-type/social-talent, social-talent-level/3, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: social-talent-renown
        count: 1
        as-of: levels
---

# Triumphant Return

_A [[rangoric-srd/classes/Vigilante#^vigilante-social-talent|social talent]] (Ex)._

The vigilante’s tales are never truly forgotten. This makes it easier to establish his renown in a place he has established it before. In any settlement where the vigilante previously gained renown, it takes only 3 days, rather than 1 week, to gain renown again.

A vigilante must be at least 3rd level and have the [[rangoric-srd/class-options/social-talents/Renown (Social Talent)|renown]] social talent to select this talent.
