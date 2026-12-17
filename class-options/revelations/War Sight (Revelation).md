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
  - id: revelation-war-sight
    name: "War Sight (Revelation)"
    tags: [option-type/revelation, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: battle-mystery
        count: 1
---

# War Sight

_A [[rangoric-srd/classes/Oracle#^oracle-revelation|revelation]] (Su) of the [[rangoric-srd/class-options/mysteries/Battle Mystery|battle]] mystery._

Whenever you roll for initiative, you can roll twice and take either result. At 7th level, you can always act in the surprise round, but if you fail to notice the ambush, you act last, regardless of your initiative result (you act in the normal order in following rounds). At 11th level, you can roll for initiative three times and take any one of the results.
