---
srd-type: "class-option"
section: "Class Options"
option-type: "revelation"
class: ["Oracle"]
mystery: ["Wood"]
tags: [option-type/revelation]
status: draft
pi-review: 2026-11-10
cards:
  - id: revelation-lignification
    name: "Lignification (Revelation)"
    tags: [option-type/revelation, oracle-revelation-level/11, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: wood-mystery
        count: 1
---

# Lignification

_A [[rangoric-srd/classes/Oracle#^oracle-revelation|revelation]] (Su) of the [[rangoric-srd/class-options/mysteries/Wood Mystery|wood]] mystery._

Once per day, you can turn a creature into wood. As a standard action, you may direct your gaze against a single creature within 30 feet. It attacks the Fortitude of the targeted creature, and on a hit the creature (along with all its carried gear) turns into a mindless, inert statue made out of wood for a number of rounds equal to 1/2 your oracle level. This ability otherwise functions as a _[[rangoric-srd/spells/Flesh to Stone|flesh to stone]]_ spell, except the target turns to wood instead of stone. This can be reverse by any effect that can reverse _[[rangoric-srd/spells/Flesh to Stone|flesh to stone]]_. At 15th level, you can use this ability twice per day. You must be at least 11th level to select this revelation.
