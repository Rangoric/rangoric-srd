---
srd-type: "class-option"
section: "Class Options"
option-type: "revelation"
class: ["Oracle"]
mystery: ["Bones"]
tags: [option-type/revelation]
status: draft
pi-review: 2026-11-10
cards:
  - id: revelation-bleeding-wounds
    name: "Bleeding Wounds (Revelation)"
    tags: [option-type/revelation, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: bones-mystery
        count: 1
---

# Bleeding Wounds

_A [[rangoric-srd/classes/Oracle#^oracle-revelation|revelation]] (Su) of the [[rangoric-srd/class-options/mysteries/Bones Mystery|bones]] mystery._

Whenever a creature takes damage from one of your spells or effects that causes negative energy damage (such as _[[rangoric-srd/spells/Inflict Light Wounds|inflict light wounds]]_ or the death's touch revelation), it begins to bleed, taking 1 point of damage each round. At 5th level, and every five levels thereafter, this damage increases by 1. The bleeding can be stopped by a DC 15 Medicine check or any effect that heals damage.
