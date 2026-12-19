---
srd-type: "class-option"
section: "Class Options"
option-type: "ki-power"
class: ["Monk"]
level: 4
tags: [option-type/ki-power]
status: draft
pi-review: 2026-11-02
cards:
  - id: ki-power-sudden-speed
    name: "Sudden Speed"
    tags: [option-type/ki-power, unique, action]
    action-type: swift
    recoil:
      - spend: ki-spent
        of-tags: ki-pool
      - add-card: ki-power-sudden-speed-active
        deck: buffs
  - id: ki-power-sudden-speed-active
    name: "Sudden Speed (+30 ft.)"
    tags: [buff, unique]
    on: Speed
    type: untyped
    magnitude: 30
    scalars:
      - id: duration-remaining
        start: 10
    each-round:
      - count-down: duration-remaining
---

# Sudden Speed

_A [[rangoric-srd/classes/Monk#^monk-ki-powers|ki power]] (Su)._

A monk with this ki power can spend 1 point from his ki pool as a swift action to grant himself a sudden burst of speed. This increases the monk's base land speed by 30 feet for 1 minute.
