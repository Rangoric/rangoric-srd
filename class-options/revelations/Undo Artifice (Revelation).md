---
srd-type: "class-option"
section: "Class Options"
option-type: "revelation"
class: ["Oracle"]
mystery: ["Nature"]
tags: [option-type/revelation]
status: draft
pi-review: 2026-11-10
cards:
  - id: revelation-undo-artifice
    name: "Undo Artifice (Revelation)"
    tags: [option-type/revelation, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: nature-mystery
        count: 1
---

# Undo Artifice

_A [[rangoric-srd/classes/Oracle#^oracle-revelation|revelation]] (Sp) of the [[rangoric-srd/class-options/mysteries/Nature Mystery|nature]] mystery._

At 11th-level, you gain the ability to reduce a nonliving item to its component parts, essentially erasing the hand of artifice and rendering the item into a pile of raw natural materials. This effect acts as the spell _[[rangoric-srd/spells/Polymorph Any Object|polymorph any object]]_, working on both magical and nonmagical nonliving objects. The duration is always permanent. Unlike _[[rangoric-srd/spells/Polymorph Any Object|polymorph any object]]_, it cannot be used to mimic the effects of other spells. The effect attacks the Fortitude of items subject to it, and a miss negates it. Magic items gain a circumstance bonus to their Fortitude Defense against it equal to +1 for every 5,000 gp in the item's value. You may use undo artifice a number of times per day equal to your Charisma modifier.
