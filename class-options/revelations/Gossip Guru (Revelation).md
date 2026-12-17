---
srd-type: "class-option"
section: "Class Options"
option-type: "revelation"
class: ["Oracle"]
mystery: ["Intrigue"]
tags: [option-type/revelation]
status: draft
pi-review: 2026-11-10
cards:
  - id: revelation-gossip-guru
    name: "Gossip Guru (Revelation)"
    tags: [option-type/revelation, oracle-revelation-level/7, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: intrigue-mystery
        count: 1
---

# Gossip Guru

_A [[rangoric-srd/classes/Oracle#^oracle-revelation|revelation]] (Sp) of the [[rangoric-srd/class-options/mysteries/Intrigue Mystery|intrigue]] mystery._

You sit in a web of intrigue like a spider, subtly tracing the course of rumors and gossip in order to understand the ties that bind those around you. You can use the _[[rangoric-srd/spells/Rumormonger|rumormonger]]_ spell once per day as a spell-like ability, using your oracle level as your caster level. Each time you do so, it ends the duration of any previous activation.

At 11th level, you can use this ability three times per day, and at 15th level, you can use it at will, but regardless, each use still ends the duration of any previous activation.

You must be at least 7th level to select this revelation.
