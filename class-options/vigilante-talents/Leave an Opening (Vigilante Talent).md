---
srd-type: "class-option"
section: "Class Options"
option-type: "vigilante-talent"
class: ["Vigilante"]
hidden-strike: true
tags: [option-type/vigilante-talent]
status: draft
pi-review: 2026-11-10
cards:
  - id: vigilante-talent-leave-an-opening
    name: "Leave an Opening"
    tags: [option-type/vigilante-talent, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: vigilante-stalker
        count: 1
---

# Leave an Opening

_A [[rangoric-srd/classes/Vigilante#^vigilante-vigilante-talent|vigilante talent]] (Ex)\*._

The vigilante’s [[rangoric-srd/classes/Vigilante#^vigilante-specialization|hidden strike]] leaves an unbalancing opening in a foe’s defenses, setting up the foe to be attacked again. At the beginning of the foe’s next turn, if the vigilante threatens the foe, the foe provokes an attack of opportunity from the vigilante. Multiple attacks against the same foe don’t create multiple attacks of opportunity in the same round (but attacks against several foes can cause each to provoke one attack of opportunity).

Only a stalker vigilante can select this talent.
