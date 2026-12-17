---
srd-type: "class-option"
section: "Class Options"
option-type: "revelation"
class: ["Oracle"]
mystery: ["Battle", "Life"]
tags: [option-type/revelation]
status: draft
pi-review: 2026-11-10
cards:
  - id: revelation-combat-healer
    name: "Combat Healer (Revelation)"
    tags: [option-type/revelation, oracle-revelation-level/7, unique]
    prerequisites:
      - query: query-either-card-by-id
        query-params:
          first: battle-mystery
          second: life-mystery
        minimum: 1
---

# Combat Healer

_A [[rangoric-srd/classes/Oracle#^oracle-revelation|revelation]] (Su) of the [[rangoric-srd/class-options/mysteries/Battle Mystery|battle]] and [[rangoric-srd/class-options/mysteries/Life Mystery|life]] mysteries._

Whenever you cast a cure spell (a spell with “cure” in its name), you can cast it as a swift action, as if using the [[rangoric-srd/feats/Quicken Spell|Quicken Spell]] feat, by expending two spell slots. This does not increase the level of the spell. You can use this ability once per day at 7th level and one additional time per day for every four levels beyond 7th. You must be at least 7th level to select this revelation.
