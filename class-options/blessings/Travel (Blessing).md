---
srd-type: "class-option"
section: "Class Options"
option-type: "blessing"
class: ["Warpriest"]
tags: [option-type/blessing]
status: draft
pi-review: 2026-11-10
cards:
  - id: travel-blessing
    name: "Travel Blessing"
    tags: [option-type/blessing, unique]
    decks:
      - id: travel-blessing-minor
        name: "Minor Power"
        cards: [travel-blessing-agile-feet]
      - id: travel-blessing-major
        name: "Major Power"
        capacity:
          - tag: blessing-power/travel
            value: query-warpriest-major-blessing
  - id: travel-blessing-agile-feet
    name: "Agile Feet"
    tags: [blessing-power]
  - id: travel-blessing-dimensional-hop
    name: "Dimensional Hop"
    tags: [blessing-power, blessing-power/travel]
---

# Travel Blessing

_A [[rangoric-srd/classes/Warpriest#^warpriest-blessings|warpriest blessing]], granted by deities that grant the [[rangoric-srd/class-options/domains/Travel Domain|Travel domain]]._

**Agile Feet (minor)**: At 1st level, as a swift action you gain increased mobility. For 1 round, you ignore all difficult terrain (including magical terrain) and take no penalties for moving through it.

**Dimensional Hop (major)**: At 10th level, you can teleport up to 20 feet as a move action. You can increase this distance by expending another use of your blessing—each use spent grants an additional 20 feet. You must have line of sight to your destination. This teleportation doesn’t provoke attacks of opportunity. You can bring other willing creatures with you, but each such creature requires expending one additional use of your blessing, regardless of the distance traveled. (For example, transporting yourself 40 feet costs 2 uses of your blessing, and transporting an additional person this distance costs 1 more use.)
