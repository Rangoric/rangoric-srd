---
srd-type: "class-option"
section: "Class Options"
option-type: "investigator-talent"
class: ["Investigator"]
studied: false
level: 19
tags: [option-type/investigator-talent]
status: draft
pi-review: 2026-11-10
cards:
  - id: investigator-talent-greater-combat-inspiration
    name: "Greater Combat Inspiration"
    tags: [option-type/investigator-talent, investigator-talent-level/19, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: investigator-talent-combat-inspiration
        minimum: 1
        as-of: levels
---

# Greater Combat Inspiration

_An [[rangoric-srd/classes/Investigator#^investigator-investigator-talent|investigator talent]] (Ex)._

Choose a single weapon type (such as sword cane or short sword). As long as the investigator has at least 1 inspiration point in his inspiration pool, he no longer has to expend a use of inspiration to use that ability with attacks made with this weapon. An investigator must have the [[rangoric-srd/class-options/investigator-talents/Combat Inspiration (Investigator Talent)|combat inspiration]] investigator talent and be at least 19th level to select this talent.
