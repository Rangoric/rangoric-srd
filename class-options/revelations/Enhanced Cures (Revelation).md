---
srd-type: "class-option"
section: "Class Options"
option-type: "revelation"
class: ["Oracle"]
mystery: ["Life"]
tags: [option-type/revelation]
status: draft
pi-review: 2026-11-10
cards:
  - id: revelation-enhanced-cures
    name: "Enhanced Cures (Revelation)"
    tags: [option-type/revelation, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: life-mystery
        count: 1
---

# Enhanced Cures

_A [[rangoric-srd/classes/Oracle#^oracle-revelation|revelation]] (Su) of the [[rangoric-srd/class-options/mysteries/Life Mystery|life]] mystery._

Whenever you cast a cure spell, the maximum number of hit points healed is based on your oracle level, not the limit based on the spell. For example, an 11th-level oracle of life with this revelation may cast _[[rangoric-srd/spells/Cure Light Wounds|cure light wounds]]_ to heal 1d8+11 hit points instead of the normal 1d8+5 maximum.

_The shaman has a hex of the same name: [[rangoric-srd/class-options/hexes/Enhanced Cures (Hex)|enhanced cures]]._
