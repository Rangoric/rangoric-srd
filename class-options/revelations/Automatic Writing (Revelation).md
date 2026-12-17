---
srd-type: "class-option"
section: "Class Options"
option-type: "revelation"
class: ["Oracle"]
mystery: ["Lore"]
tags: [option-type/revelation]
status: draft
pi-review: 2026-11-10
cards:
  - id: revelation-automatic-writing
    name: "Automatic Writing (Revelation)"
    tags: [option-type/revelation, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: lore-mystery
        count: 1
---

# Automatic Writing

_A [[rangoric-srd/classes/Oracle#^oracle-revelation|revelation]] (Su) of the [[rangoric-srd/class-options/mysteries/Lore Mystery|lore]] mystery._

Once per day, you can spend a full hour in uninterrupted meditation. During this period, your hands produce mysterious writing that pertains to the future. At 1st level, the prophetic writing manifests as an _[[rangoric-srd/spells/Augury|augury]]_ spell with 90% effectiveness. At 5th level, the writing takes the form of a _[[rangoric-srd/spells/Divination|divination]]_ with 90% effectiveness. At 8th level, the writing manifests as a casting of _[[rangoric-srd/spells/Commune|commune]]_ with no material component required.
