---
srd-type: "class-option"
section: "Class Options"
option-type: "slayer-talent"
class: ["Slayer"]
advanced: false
sneak-attack: false
level: 2
tags: [option-type/slayer-talent]
status: draft
pi-review: 2026-11-08
cards:
  - id: slayer-talent-trapfinding
    name: "Trapfinding"
    tags: [option-type/slayer-talent, unique]
    effects:
      - on: Trapfinding
        type: base
        magnitude: 1
      - on: Investigation to find traps
        type: trapfinding
        magnitude: 1
        conditional-when-query: query-slayer-level
        conditional-minimum: 1
      - on: Investigation to find traps
        type: trapfinding
        magnitude: 2
        conditional-when-query: query-slayer-level
        conditional-minimum: 4
      - on: Investigation to find traps
        type: trapfinding
        magnitude: 3
        conditional-when-query: query-slayer-level
        conditional-minimum: 6
      - on: Investigation to find traps
        type: trapfinding
        magnitude: 4
        conditional-when-query: query-slayer-level
        conditional-minimum: 8
      - on: Investigation to find traps
        type: trapfinding
        magnitude: 5
        conditional-when-query: query-slayer-level
        conditional-minimum: 10
      - on: Investigation to find traps
        type: trapfinding
        magnitude: 6
        conditional-when-query: query-slayer-level
        conditional-minimum: 12
      - on: Investigation to find traps
        type: trapfinding
        magnitude: 7
        conditional-when-query: query-slayer-level
        conditional-minimum: 14
      - on: Investigation to find traps
        type: trapfinding
        magnitude: 8
        conditional-when-query: query-slayer-level
        conditional-minimum: 16
      - on: Investigation to find traps
        type: trapfinding
        magnitude: 9
        conditional-when-query: query-slayer-level
        conditional-minimum: 18
      - on: Investigation to find traps
        type: trapfinding
        magnitude: 10
        conditional-when-query: query-slayer-level
        conditional-minimum: 20
      - on: Engineering to disarm traps
        type: trapfinding
        magnitude: 1
        conditional-when-query: query-slayer-level
        conditional-minimum: 1
      - on: Engineering to disarm traps
        type: trapfinding
        magnitude: 2
        conditional-when-query: query-slayer-level
        conditional-minimum: 4
      - on: Engineering to disarm traps
        type: trapfinding
        magnitude: 3
        conditional-when-query: query-slayer-level
        conditional-minimum: 6
      - on: Engineering to disarm traps
        type: trapfinding
        magnitude: 4
        conditional-when-query: query-slayer-level
        conditional-minimum: 8
      - on: Engineering to disarm traps
        type: trapfinding
        magnitude: 5
        conditional-when-query: query-slayer-level
        conditional-minimum: 10
      - on: Engineering to disarm traps
        type: trapfinding
        magnitude: 6
        conditional-when-query: query-slayer-level
        conditional-minimum: 12
      - on: Engineering to disarm traps
        type: trapfinding
        magnitude: 7
        conditional-when-query: query-slayer-level
        conditional-minimum: 14
      - on: Engineering to disarm traps
        type: trapfinding
        magnitude: 8
        conditional-when-query: query-slayer-level
        conditional-minimum: 16
      - on: Engineering to disarm traps
        type: trapfinding
        magnitude: 9
        conditional-when-query: query-slayer-level
        conditional-minimum: 18
      - on: Engineering to disarm traps
        type: trapfinding
        magnitude: 10
        conditional-when-query: query-slayer-level
        conditional-minimum: 20
---

# Trapfinding

_A [[rangoric-srd/classes/Slayer#^slayer-talents|slayer talent]] (Ex)._

The slayer gains [[rangoric-srd/skills/Engineering|Engineering]] and [[rangoric-srd/skills/Sleight of Hand|Sleight of Hand]] as class skills. The slayer also gains the rogue's [[rangoric-srd/classes/Rogue#^rogue-trapfinding|trapfinding]] and [[rangoric-srd/classes/Rogue#^rogue-trap-sense|danger sense]] (which counts as trap sense), using his slayer level as his effective rogue level. For trapfinding, this adds to his levels in any other class that gives it, as that feature says.
