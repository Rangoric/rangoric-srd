---
srd-type: "class-option"
section: "Class Options"
option-type: "vigilante-talent"
class: ["Vigilante"]
tags: [option-type/vigilante-talent]
status: draft
pi-review: 2026-11-10
cards:
  - id: vigilante-talent-hide-in-plain-sight
    name: "Hide in Plain Sight"
    tags: [option-type/vigilante-talent, vigilante-talent-level/8, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: vigilante-stalker
        count: 1
---

# Hide in Plain Sight

_A [[rangoric-srd/classes/Vigilante#^vigilante-vigilante-talent|vigilante talent]] (Ex)._

The vigilante can use [[rangoric-srd/skills/Stealth|Stealth]] to hide even when being observed. As long as he is within 10 feet of dim light (his own shadow doesn’t count), he can hide without anything to actually hide behind.

Only a stalker vigilante of at least 8th level can select this talent.
