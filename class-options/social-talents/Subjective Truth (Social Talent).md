---
srd-type: "class-option"
section: "Class Options"
option-type: "social-talent"
class: ["Vigilante"]
tags: [option-type/social-talent]
status: draft
pi-review: 2026-11-10
cards:
  - id: social-talent-subjective-truth
    name: "Subjective Truth"
    tags: [option-type/social-talent, social-talent-level/9, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: social-talent-feign-innocence
        count: 1
        as-of: levels
---

# Subjective Truth

_A [[rangoric-srd/classes/Vigilante#^vigilante-social-talent|social talent]] (Ex)._

The vigilante’s disparate identities allow him to defeat magic that detects lies. As long as what he says is true from the point of view of his current identity, it detects as true to effects such as _[[rangoric-srd/spells/Discern Lies|discern lies]]_, and he can say it in effects such as _[[rangoric-srd/spells/Zone of Truth|zone of truth]]_ that force him to speak the truth.

A vigilante must be at least 9th level and have the [[rangoric-srd/class-options/social-talents/Feign Innocence (Social Talent)|feign innocence]] social talent to select this talent.
