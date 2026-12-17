---
srd-type: "class-option"
section: "Class Options"
option-type: "discovery"
class: ["Alchemist"]
bomb: false
tags: [option-type/discovery]
status: draft
pi-review: 2026-11-10
cards:
  - id: discovery-preserve-organs
    name: "Preserve Organs"
    tags: [option-type/discovery]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: discovery-preserve-organs
        maximum: 2
---

# Preserve Organs

_An [[rangoric-srd/classes/Alchemist#^alchemist-discovery|alchemist discovery]] (Ex)._

The alchemist learns how to preserve and protect his vital organs, reducing the chance of a mortal wound. When a critical hit or sneak attack is scored on the alchemist, there is a 25% chance that the critical hit or sneak attack is negated and damage is instead rolled normally. This does not stack with similar abilities that negate critical hits and sneak attacks (such as _fortification_ armor). An alchemist can take this discovery up to three times; the effects stack, increasing this chance to 50% and then 75%.
