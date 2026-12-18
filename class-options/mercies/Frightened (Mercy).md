---
srd-type: "class-option"
section: "Class Options"
option-type: "mercy"
class: ["Paladin"]
level: 9
tags: [option-type/mercy]
status: draft
pi-review: 2026-11-02
cards:
  - id: mercy-frightened
    name: "Frightened"
    tags: [option-type/mercy, mercy-level/9, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: mercy-shaken
        count: 1
        as-of: levels
---

# Frightened

_A [[rangoric-srd/classes/Paladin#^paladin-mercy|mercy]], available from 9th level._

The target is no longer [[rangoric-srd/rules/Special Abilities and Conditions#^frightened|frightened]]. The paladin must have the [[rangoric-srd/class-options/mercies/Shaken (Mercy)|shaken mercy]] before selecting this mercy.
