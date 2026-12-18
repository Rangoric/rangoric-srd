---
srd-type: "class-option"
section: "Class Options"
option-type: "cruelty"
class: ["Antipaladin"]
level: 9
tags: [option-type/cruelty]
status: draft
pi-review: 2026-11-08
cards:
  - id: cruelty-frightened
    name: "Frightened"
    tags: [option-type/cruelty, cruelty-level/9, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: cruelty-shaken
        count: 1
        as-of: levels
---

# Frightened

_A [[rangoric-srd/classes/Antipaladin#^antipaladin-cruelty|cruelty]], available from 9th level._

The target is [[rangoric-srd/rules/Special Abilities and Conditions#^frightened|frightened]] for 1 round per two levels of the antipaladin.

The antipaladin must have the [[rangoric-srd/class-options/cruelties/Shaken (Cruelty)|shaken]] cruelty before selecting this cruelty.
