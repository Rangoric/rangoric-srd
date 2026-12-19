---
srd-type: "class-option"
section: "Class Options"
option-type: "ki-power"
class: ["Monk"]
level: 8
tags: [option-type/ki-power]
status: draft
pi-review: 2026-11-02
cards:
  - id: ki-power-wind-jump
    name: "Wind Jump"
    tags: [option-type/ki-power, ki-power-level/8, unique, action]
    action-type: move
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: ki-power-high-jump
        count: 1
        as-of: levels
    recoil:
      - spend: ki-spent
        of-tags: ki-pool
---

# Wind Jump

_A [[rangoric-srd/classes/Monk#^monk-ki-powers|ki power]] (Su)._

A monk with this ki power can spend 1 point from his ki pool as a move action to grant himself a fly speed (with perfect maneuverability) equal to his base land speed. He must end his movement each round on solid ground (or some other surface that can support his weight) or fall as normal. Once activated, this ability lasts for 1 minute. A monk must be at least 8th level and have the [[rangoric-srd/class-options/ki-powers/High Jump (Ki Power)|high jump ki power]] before selecting this ki power.
