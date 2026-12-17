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
  - id: revelation-assumed-form
    name: "Assumed Form (Revelation)"
    tags: [option-type/revelation, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: intrigue-mystery
        count: 1
---

# Assumed Form

_A [[rangoric-srd/classes/Oracle#^oracle-revelation|revelation]] (Sp) of the [[rangoric-srd/class-options/mysteries/Intrigue Mystery|intrigue]] mystery._

You can change your appearance at will, as _[[rangoric-srd/spells/Disguise Self|disguise self]]_ with a caster level equal to your oracle level.

At 7th level, you can choose to actually transform, which works the same way but counts as a polymorph effect instead of an illusion and can’t be disbelieved.

At 11th level, the ability lasts until you dismiss it or use it again, allowing you to even keep it active while you sleep.

At 15th level, when you use this ability as a polymorph effect, you can gain the size bonus to your ability scores and additional ancestry abilities as if using _[[rangoric-srd/spells/Alter Self|alter self]]_.
