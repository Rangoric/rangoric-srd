---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["air"]
talent-type: "utility"
talent-level: 5
burn: "0"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-windsight-greater
    name: "Windsight, Greater"
    tags: [option-type/wild-talent, wild-talent-type/utility, wild-talent-level/5, unique]
    prerequisites:
      - query: query-kinetic-elements-1
        query-params:
          first: kinetic-element/air
        minimum: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: wild-talent-windsight
        count: 1
        as-of: levels
---

# Windsight, Greater

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Utility Wild Talents|utility wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Air Element|air]]
- **Type**: utility (Su)
- **Level**: 5
- **Burn**: 0
- **Prerequisite**: [[rangoric-srd/class-options/wild-talents/Windsight|windsight]]

You can send a slight breeze in a path up to 480 feet long and then back to where you wait. This allows you to use your [[rangoric-srd/class-options/wild-talents/Windsight|windsight]] wild talent to catch a quick glimpse and hear a tiny snippet from any location that could be reached by the wind traveling that distance (the wind’s path can’t pass through openings smaller than 1 inch in diameter). The breeze travels 100 feet per round, so what you see and hear is delayed by 1 round for every 50 feet of the path. If you spend at least 10 minutes to set up a steady flow of wind, you can concentrate for up to 1 minute per level to gain continuous visual and auditory information for as long as you concentrate, delayed by 1 round for every 100 feet the wind travels (since the steady flow of wind has to travel only one way). While there is no invisible sensor to detect with this ability, creatures along the path of the breeze may notice a light wind, though it may not seem out of the ordinary.
