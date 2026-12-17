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
  - id: revelation-gaseous-form
    name: "Gaseous Form (Revelation)"
    tags: [option-type/revelation, oracle-revelation-level/7, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: wind-mystery
        count: 1
---

# Gaseous Form

_A [[rangoric-srd/classes/Oracle#^oracle-revelation|revelation]] (Su) of the [[rangoric-srd/class-options/mysteries/Wind Mystery|wind]] mystery._

As a standard action, you can assume _[[rangoric-srd/spells/Gaseous Form|gaseous form]]_ (as the spell). You can remain gaseous for 1 minute per day per oracle level. This duration does not need to be consecutive, but it must be spent in 1-minute increments. You must be at least 7th level to select this revelation. You can bring other creatures with you in gaseous form, but each passenger costs an additional minute per minute of travel.
