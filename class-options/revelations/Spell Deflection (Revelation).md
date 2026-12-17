---
srd-type: "class-option"
section: "Class Options"
option-type: "revelation"
class: ["Oracle"]
mystery: ["Ascetic"]
tags: [option-type/revelation]
status: draft
pi-review: 2026-11-10
cards:
  - id: revelation-spell-deflection
    name: "Spell Deflection (Revelation)"
    tags: [option-type/revelation, oracle-revelation-level/11, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: ascetic-mystery
        count: 1
---

# Spell Deflection

_A [[rangoric-srd/classes/Oracle#^oracle-revelation|revelation]] (Su) of the [[rangoric-srd/class-options/mysteries/Ascetic Mystery|ascetic]] mystery._

You can use a readied action to counterspell any spell being cast on you or an adjacent ally that requires a ranged touch attack (such as a ray). In order to successfully counter the spell, you must make an unarmed attack roll. If the result of this attack roll is higher than 20 + the spell’s caster level, the spell is negated with no effect.

At 17th level, any spell you successfully negate is reflected back at the caster with the same ranged touch attack result.

You must be at least 11th level before selecting this revelation.
