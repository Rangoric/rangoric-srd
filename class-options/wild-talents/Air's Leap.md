---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["air"]
talent-type: "utility"
talent-level: 1
burn: "0"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-airs-leap
    name: "Air's Leap"
    tags: [option-type/wild-talent, wild-talent-type/utility, unique]
    prerequisites:
      - query: query-kinetic-elements-1
        query-params:
          first: kinetic-element/air
        minimum: 1
        as-of: levels
    effects:
      - on: Athletics to jump
        type: untyped
        magnitude: 1
        conditional-when-query: query-kineticist-level
        conditional-minimum: 1
      - on: Athletics to jump
        type: untyped
        magnitude: 1
        conditional-when-query: query-kineticist-level
        conditional-minimum: 2
      - on: Athletics to jump
        type: untyped
        magnitude: 1
        conditional-when-query: query-kineticist-level
        conditional-minimum: 3
      - on: Athletics to jump
        type: untyped
        magnitude: 1
        conditional-when-query: query-kineticist-level
        conditional-minimum: 4
      - on: Athletics to jump
        type: untyped
        magnitude: 1
        conditional-when-query: query-kineticist-level
        conditional-minimum: 5
      - on: Athletics to jump
        type: untyped
        magnitude: 1
        conditional-when-query: query-kineticist-level
        conditional-minimum: 6
      - on: Athletics to jump
        type: untyped
        magnitude: 1
        conditional-when-query: query-kineticist-level
        conditional-minimum: 7
      - on: Athletics to jump
        type: untyped
        magnitude: 1
        conditional-when-query: query-kineticist-level
        conditional-minimum: 8
      - on: Athletics to jump
        type: untyped
        magnitude: 1
        conditional-when-query: query-kineticist-level
        conditional-minimum: 9
      - on: Athletics to jump
        type: untyped
        magnitude: 1
        conditional-when-query: query-kineticist-level
        conditional-minimum: 10
      - on: Athletics to jump
        type: untyped
        magnitude: 1
        conditional-when-query: query-kineticist-level
        conditional-minimum: 11
      - on: Athletics to jump
        type: untyped
        magnitude: 1
        conditional-when-query: query-kineticist-level
        conditional-minimum: 12
      - on: Athletics to jump
        type: untyped
        magnitude: 1
        conditional-when-query: query-kineticist-level
        conditional-minimum: 13
      - on: Athletics to jump
        type: untyped
        magnitude: 1
        conditional-when-query: query-kineticist-level
        conditional-minimum: 14
      - on: Athletics to jump
        type: untyped
        magnitude: 1
        conditional-when-query: query-kineticist-level
        conditional-minimum: 15
      - on: Athletics to jump
        type: untyped
        magnitude: 1
        conditional-when-query: query-kineticist-level
        conditional-minimum: 16
      - on: Athletics to jump
        type: untyped
        magnitude: 1
        conditional-when-query: query-kineticist-level
        conditional-minimum: 17
      - on: Athletics to jump
        type: untyped
        magnitude: 1
        conditional-when-query: query-kineticist-level
        conditional-minimum: 18
      - on: Athletics to jump
        type: untyped
        magnitude: 1
        conditional-when-query: query-kineticist-level
        conditional-minimum: 19
      - on: Athletics to jump
        type: untyped
        magnitude: 1
        conditional-when-query: query-kineticist-level
        conditional-minimum: 20
      - on: Always Running Start
        type: base
        magnitude: 1
---

# Air's Leap

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Utility Wild Talents|utility wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Air Element|air]]
- **Type**: utility (Su)
- **Level**: 1
- **Burn**: 0

You are always considered to have a running start when jumping, you add your kineticist level as a bonus on all [[rangoric-srd/skills/Athletics#Jumping|Athletics]] checks to jump, you jump twice as far or high as the results of your check indicate, and you can accept 1 point of [[rangoric-srd/classes/Kineticist#^kineticist-burn|burn]] when jumping to double the distance you jump again (to a total of four times as far).
