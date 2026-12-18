---
srd-type: "class-option"
section: "Class Options"
option-type: "social-talent"
class: ["Vigilante"]
tags: [option-type/social-talent]
status: draft
pi-review: 2026-11-10
cards:
  - id: social-talent-feign-innocence
    name: "Feign Innocence"
    tags: [option-type/social-talent, social-talent-level/5, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: social-talent-renown
        count: 1
        as-of: levels
---

# Feign Innocence

_A [[rangoric-srd/classes/Vigilante#^vigilante-social-talent|social talent]] (Ex)._

The vigilante’s [[rangoric-srd/classes/Vigilante#^vigilante-dual-identity|social identity]] seems so innocent that it is hard to believe he was involved in wrongdoing. Within his area of renown, this provides a nonmagical effect identical to the _[[rangoric-srd/spells/Innocence|innocence]]_ spell.

A vigilante must be at least 5th level and have the [[rangoric-srd/class-options/social-talents/Renown (Social Talent)|renown]] social talent to take this talent.
