---
srd-type: "class-option"
section: "Class Options"
option-type: "vigilante-talent"
class: ["Vigilante"]
tags: [option-type/vigilante-talent]
status: draft
pi-review: 2026-11-10
cards:
  - id: vigilante-talent-mad-rush
    name: "Mad Rush"
    tags: [option-type/vigilante-talent, vigilante-talent-level/12, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: vigilante-avenger
        count: 1
---

# Mad Rush

_A [[rangoric-srd/classes/Vigilante#^vigilante-vigilante-talent|vigilante talent]] (Ex)._

Whenever the vigilante charges, he can make a full attack. Whenever he uses this ability, he takes a –4 penalty to his AC until the start of his next turn (in addition to the AC penalty for charging).

Only an avenger vigilante of at least 12th level can select this talent.
