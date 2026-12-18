---
srd-type: "class-option"
section: "Class Options"
option-type: "ki-power"
class: ["Monk"]
level: 10
tags: [option-type/ki-power]
status: draft
pi-review: 2026-11-02
cards:
  - id: ki-power-ki-hurricane
    name: "Ki Hurricane"
    tags: [option-type/ki-power, ki-power-level/10, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: ki-power-sudden-speed
        count: 1
        as-of: levels
---

# Ki Hurricane

_A [[rangoric-srd/classes/Monk#^monk-ki-powers|ki power]] (Ex)._

As a full action, a monk with this ability can move up to twice his speed. At any point in that movement, the monk can spend 1 ki point to make the first attack in his flurry of blows. He can later spend another ki point to make the next attack in his flurry of blows, and so on, until he either stops spending ki points or has exhausted all the attacks from his flurry of blows. A monk must be at least 10th level and possess the [[rangoric-srd/class-options/ki-powers/Sudden Speed (Ki Power)|sudden speed ki power]] before selecting this ki power.
