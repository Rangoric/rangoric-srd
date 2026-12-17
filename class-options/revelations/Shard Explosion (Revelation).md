---
srd-type: "class-option"
section: "Class Options"
option-type: "revelation"
class: ["Oracle"]
mystery: ["Stone"]
tags: [option-type/revelation]
status: draft
pi-review: 2026-11-10
cards:
  - id: revelation-shard-explosion
    name: "Shard Explosion (Revelation)"
    tags: [option-type/revelation, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: stone-mystery
        count: 1
---

# Shard Explosion

_A [[rangoric-srd/classes/Oracle#^oracle-revelation|revelation]] (Su) of the [[rangoric-srd/class-options/mysteries/Stone Mystery|stone]] mystery._

As a swift action, you can cause jagged pieces of stone to explode outward from your body. These shards deal 1d6 points of piercing damage per two oracle levels (minimum 1d6) to all creatures within a 10-foot burst. It attacks Reflex, and a miss halves this damage. In addition, the broken shards make the area difficult terrain until your next turn. You can use this ability once per day, plus one additional time per day at 5th level and every five levels thereafter.
