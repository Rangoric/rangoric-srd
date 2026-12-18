---
srd-type: "class-option"
section: "Class Options"
option-type: "social-talent"
class: ["Vigilante"]
tags: [option-type/social-talent]
status: draft
pi-review: 2026-11-10
cards:
  - id: social-talent-instant-recognition
    name: "Instant Recognition"
    tags: [option-type/social-talent, social-talent-level/13, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: social-talent-incredible-renown
        count: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: social-talent-triumphant-return
        count: 1
        as-of: levels
---

# Instant Recognition

_A [[rangoric-srd/classes/Vigilante#^vigilante-social-talent|social talent]] (Ex)._

The vigilante is so well known that his name precedes him, even to other communities. It only takes 4 hours of effort to get the word out to transfer his renown benefits to a new community.

A vigilante must be at least 13th level and have both the [[rangoric-srd/class-options/social-talents/Incredible Renown (Social Talent)|incredible renown]] and [[rangoric-srd/class-options/social-talents/Triumphant Return (Social Talent)|triumphant return]] social talents to select this talent.
