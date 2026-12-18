---
srd-type: "class-option"
section: "Class Options"
option-type: "social-talent"
class: ["Vigilante"]
tags: [option-type/social-talent]
status: draft
pi-review: 2026-11-10
cards:
  - id: social-talent-beast-speech
    name: "Beast Speech"
    tags: [option-type/social-talent, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: social-talent-songbird
        count: 1
        as-of: levels
---

# Beast Speech

_A [[rangoric-srd/classes/Vigilante#^vigilante-social-talent|social talent]] (Su)._

The vigilante can cast _[[rangoric-srd/spells/Speak with Animals|speak with animals]]_ once per day as a spell-like ability, with a caster level equal to his character level.

The vigilante must have the [[rangoric-srd/class-options/social-talents/Songbird (Social Talent)|songbird]] talent to select this talent.
