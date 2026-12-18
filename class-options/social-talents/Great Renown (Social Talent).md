---
srd-type: "class-option"
section: "Class Options"
option-type: "social-talent"
class: ["Vigilante"]
tags: [option-type/social-talent]
status: draft
pi-review: 2026-11-10
cards:
  - id: social-talent-great-renown
    name: "Great Renown"
    tags: [option-type/social-talent, social-talent-level/7, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: social-talent-renown
        count: 1
        as-of: levels
---

# Great Renown

_A [[rangoric-srd/classes/Vigilante#^vigilante-social-talent|social talent]] (Ex)._

The vigilante is known on a broader scale. He can gain renown in a single community of up to 5,000 individuals (a large town) or up to two communities of no more than 2,000 individuals each (two small towns). The bonus while he is in his [[rangoric-srd/classes/Vigilante#^vigilante-dual-identity|social identity]] remains unchanged, but the circumstance bonus on Intimidation checks from his [[rangoric-srd/class-options/social-talents/Renown (Social Talent)|renown]] social talent while he is in his vigilante identity increases to +6.

A vigilante must be at least 7th level and have the renown social talent to select this talent.
