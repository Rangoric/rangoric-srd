---
srd-type: "class-option"
section: "Class Options"
option-type: "revelation"
class: ["Oracle"]
mystery: ["Battle"]
tags: [option-type/revelation]
status: draft
pi-review: 2026-11-10
cards:
  - id: revelation-resiliency
    name: "Resiliency (Revelation)"
    tags: [option-type/revelation, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: battle-mystery
        count: 1
    effects:
      - on: Standard Action Without Damage # at 11th level, no point of damage for a standard action while disabled (query-standard-action-damage)
        type: base
        magnitude: 1
        conditional-when-query: query-oracle-level
        conditional-minimum: 11
---

# Resiliency

_A [[rangoric-srd/classes/Oracle#^oracle-revelation|revelation]] (Ex) of the [[rangoric-srd/class-options/mysteries/Battle Mystery|battle]] mystery._

You are not disabled and you do not gain the staggered condition if you are reduced to exactly 0 hit points. At 7th level, you gain [[rangoric-srd/feats/Diehard|Diehard]] as a bonus feat. At 11th level, you do not lose a hit point when you take a standard action while disabled. You do not need to meet the prerequisite to receive the Diehard feat.
