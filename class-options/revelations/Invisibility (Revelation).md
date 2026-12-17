---
srd-type: "class-option"
section: "Class Options"
option-type: "revelation"
class: ["Oracle"]
mystery: ["Wind"]
tags: [option-type/revelation]
status: draft
pi-review: 2026-11-10
cards:
  - id: revelation-invisibility
    name: "Invisibility (Revelation)"
    tags: [option-type/revelation, oracle-revelation-level/3, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: wind-mystery
        count: 1
---

# Invisibility

_A [[rangoric-srd/classes/Oracle#^oracle-revelation|revelation]] (Su) of the [[rangoric-srd/class-options/mysteries/Wind Mystery|wind]] mystery._

As a standard action, you can become invisible (as per the _[[rangoric-srd/spells/Invisibility|invisibility]]_ spell). You can remain invisible for 1 minute per day per oracle level. This duration does not need to be consecutive, but it must be spent in 1-minute increments. Starting at 9th level, each time you activate this ability you can treat it as _[[rangoric-srd/spells/Invisibility, Greater|greater invisibility]]_, though each round spent this way counts as 1 minute of your normal*[[rangoric-srd/spells/Invisibility|invisibility]]* duration. You must be at least 3rd level to select this revelation.
