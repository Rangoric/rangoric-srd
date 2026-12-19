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
  - id: ki-power-high-jump
    name: "High Jump"
    tags: [option-type/ki-power, unique, action]
    action-type: swift
    recoil:
      - spend: ki-spent
        of-tags: ki-pool
      - add-card: ki-power-high-jump-active
        deck: buffs
    effects:
      - on: Athletics to jump
        type: untyped
        magnitude: 1
        conditional-when-query: query-monk-level
        conditional-minimum: 1
      - on: Athletics to jump
        type: untyped
        magnitude: 1
        conditional-when-query: query-monk-level
        conditional-minimum: 2
      - on: Athletics to jump
        type: untyped
        magnitude: 1
        conditional-when-query: query-monk-level
        conditional-minimum: 3
      - on: Athletics to jump
        type: untyped
        magnitude: 1
        conditional-when-query: query-monk-level
        conditional-minimum: 4
      - on: Athletics to jump
        type: untyped
        magnitude: 1
        conditional-when-query: query-monk-level
        conditional-minimum: 5
      - on: Athletics to jump
        type: untyped
        magnitude: 1
        conditional-when-query: query-monk-level
        conditional-minimum: 6
      - on: Athletics to jump
        type: untyped
        magnitude: 1
        conditional-when-query: query-monk-level
        conditional-minimum: 7
      - on: Athletics to jump
        type: untyped
        magnitude: 1
        conditional-when-query: query-monk-level
        conditional-minimum: 8
      - on: Athletics to jump
        type: untyped
        magnitude: 1
        conditional-when-query: query-monk-level
        conditional-minimum: 9
      - on: Athletics to jump
        type: untyped
        magnitude: 1
        conditional-when-query: query-monk-level
        conditional-minimum: 10
      - on: Athletics to jump
        type: untyped
        magnitude: 1
        conditional-when-query: query-monk-level
        conditional-minimum: 11
      - on: Athletics to jump
        type: untyped
        magnitude: 1
        conditional-when-query: query-monk-level
        conditional-minimum: 12
      - on: Athletics to jump
        type: untyped
        magnitude: 1
        conditional-when-query: query-monk-level
        conditional-minimum: 13
      - on: Athletics to jump
        type: untyped
        magnitude: 1
        conditional-when-query: query-monk-level
        conditional-minimum: 14
      - on: Athletics to jump
        type: untyped
        magnitude: 1
        conditional-when-query: query-monk-level
        conditional-minimum: 15
      - on: Athletics to jump
        type: untyped
        magnitude: 1
        conditional-when-query: query-monk-level
        conditional-minimum: 16
      - on: Athletics to jump
        type: untyped
        magnitude: 1
        conditional-when-query: query-monk-level
        conditional-minimum: 17
      - on: Athletics to jump
        type: untyped
        magnitude: 1
        conditional-when-query: query-monk-level
        conditional-minimum: 18
      - on: Athletics to jump
        type: untyped
        magnitude: 1
        conditional-when-query: query-monk-level
        conditional-minimum: 19
      - on: Athletics to jump
        type: untyped
        magnitude: 1
        conditional-when-query: query-monk-level
        conditional-minimum: 20
      - on: Always Running Start
        type: base
        magnitude: 1
  - id: ki-power-high-jump-active
    name: "High Jump (+20)"
    tags: [buff, unique]
    on: Athletics to jump
    type: untyped
    magnitude: 20
    scalars:
      - id: duration-remaining
        start: 1
    each-round:
      - count-down: duration-remaining
---

# High Jump

_A [[rangoric-srd/classes/Monk#^monk-ki-powers|ki power]] (Ex)._

A monk with this ki power adds his level as a bonus on all [[rangoric-srd/skills/Athletics|Athletics]] checks to [[rangoric-srd/skills/Athletics#Jumping|jump]], both for vertical jumps and horizontal jumps. In addition, he always counts as having a running start when attempting [[rangoric-srd/skills/Athletics|Athletics]] checks to [[rangoric-srd/skills/Athletics#Jumping|jump]]. By spending 1 point from his ki pool as a swift action, the monk gains a +20 bonus on [[rangoric-srd/skills/Athletics|Athletics]] checks to [[rangoric-srd/skills/Athletics#Jumping|jump]] for 1 round.
