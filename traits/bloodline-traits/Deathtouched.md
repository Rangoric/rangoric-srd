---
srd-type: "trait"
section: "Traits"
trait-type: "bloodline"
tags: [trait-type/bloodline]
status: draft
pi-review: 2026-11-24
kind: "Bloodline ancestral trait"
summary: "You gain either a +1 trait bonus on Fortitude Defense or a +2 trait bonus on defenses against mind-affecting effects (your choice)."
cssclasses: [srd-card, srd-trait]
cards:
  - id: trait-deathtouched
    name: "Deathtouched"
    tags: [trait, trait-type/bloodline, trait-type/ancestral]
    decks:
      - id: trait-deathtouched-choice
        name: "Choice"
        capacity:
          - tag: trait-choice/deathtouched
            value: 1
  - id: trait-deathtouched-fortitude
    name: "Deathtouched (Fortitude)"
    short-name: "Fortitude"
    tags: [trait-choice/deathtouched]
    on: Fortitude
    type: trait
    magnitude: 1
  - id: trait-deathtouched-mind-affecting
    name: "Deathtouched (Mind-Affecting)"
    short-name: "Mind-Affecting"
    tags: [trait-choice/deathtouched]
    effects:
      - on: Fortitude
        type: trait
        magnitude: 2
        for-tags: mind-affecting
      - on: Reflex
        type: trait
        magnitude: 2
        for-tags: mind-affecting
      - on: Will
        type: trait
        magnitude: 2
        for-tags: mind-affecting
---

# Deathtouched

_[[rangoric-srd/traits/Character Traits#Bloodline Ancestral Traits|Bloodline ancestral trait]]_

At some point you were tainted with the corruption of the undead, and you have gained some of their defenses. You gain either a +1 [[rangoric-srd/traits/Character Traits#^trait-bonus|trait bonus]] on Fortitude Defense or a +2 trait bonus on defenses against mind-affecting effects (your choice).
