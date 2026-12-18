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
  - id: cruelty-exhausted
    name: "Exhausted"
    tags: [option-type/cruelty, cruelty-level/9, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: cruelty-fatigued
        count: 1
        as-of: levels
---

# Exhausted

_A [[rangoric-srd/classes/Antipaladin#^antipaladin-cruelty|cruelty]], available from 9th level._

The target is [[rangoric-srd/rules/Special Abilities and Conditions#^exhausted|exhausted]].

The antipaladin must have the [[rangoric-srd/class-options/cruelties/Fatigued (Cruelty)|fatigued]] cruelty before selecting this cruelty.
