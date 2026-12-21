---
srd-type: "class-option"
section: "Class Options"
option-type: "ki-power"
class: ["Monk"]
level: 7
tags: [option-type/ki-power]
status: draft
pi-review: 2026-11-02
cards:
  - id: ki-power-furious-defense
    name: "Furious Defense"
    tags: [option-type/ki-power, ki-power-level/7, unique, action]
    action-type: immediate
    recoil:
      - spend: ki-spent
        of-tags: ki-pool
      - add-card: ki-power-furious-defense-active
        deck: buffs
  - id: ki-power-furious-defense-active
    name: "Furious Defense (+4 dodge)"
    tags: [buff, unique]
    on: AC
    type: dodge
    magnitude: 4
    scalars:
      - id: duration-remaining
        start: 1
    ends-at: turn-end # until the end of his next turn (workshop #2194)
    each-round:
      - count-down: duration-remaining
---

# Furious Defense

_A [[rangoric-srd/classes/Monk#^monk-ki-powers|ki power]] (Ex)._

By spending 1 point from his ki pool as an immediate action, a monk with this ki power can grant himself a +4 dodge bonus to AC until the end of his next turn. The monk can activate this ability and the [[rangoric-srd/class-options/ki-powers/Formless Mastery (Ki Power)|formless mastery ki power]] with the same immediate action for a total cost of 3 ki points. A monk must be at least 7th level before selecting this ki power.
