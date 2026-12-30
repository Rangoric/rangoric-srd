---
srd-type: "class-option"
section: "Class Options"
option-type: "revelation"
class: ["Oracle"]
mystery: ["Life"]
tags: [option-type/revelation]
status: draft
pi-review: 2026-11-10
cards:
  - id: revelation-safe-curing
    name: "Safe Curing (Revelation)"
    tags: [option-type/revelation, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: life-mystery
        count: 1
    effects: # "a spell that cures the target of hit point damage": the spells whose casting itself cures
      - on: Casting Without Provoking
        type: base
        magnitude: 1
        for: spell-cure-minor-wounds
      - on: Casting Without Provoking
        type: base
        magnitude: 1
        for: spell-cure-light-wounds
      - on: Casting Without Provoking
        type: base
        magnitude: 1
        for: spell-cure-moderate-wounds
      - on: Casting Without Provoking
        type: base
        magnitude: 1
        for: spell-cure-serious-wounds
      - on: Casting Without Provoking
        type: base
        magnitude: 1
        for: spell-cure-critical-wounds
      - on: Casting Without Provoking
        type: base
        magnitude: 1
        for: spell-cure-light-wounds-mass
      - on: Casting Without Provoking
        type: base
        magnitude: 1
        for: spell-cure-moderate-wounds-mass
      - on: Casting Without Provoking
        type: base
        magnitude: 1
        for: spell-cure-serious-wounds-mass
      - on: Casting Without Provoking
        type: base
        magnitude: 1
        for: spell-cure-critical-wounds-mass
      - on: Casting Without Provoking
        type: base
        magnitude: 1
        for: spell-heal
      - on: Casting Without Provoking
        type: base
        magnitude: 1
        for: spell-heal-mass
      - on: Casting Without Provoking
        type: base
        magnitude: 1
        for: spell-heal-mount
      - on: Casting Without Provoking
        type: base
        magnitude: 1
        for: spell-breath-of-life
      - on: Casting Without Provoking
        type: base
        magnitude: 1
        for: spell-cleanse
      - on: Casting Without Provoking
        type: base
        magnitude: 1
        for: spell-poisonous-balm
      - on: Casting Without Provoking
        type: base
        magnitude: 1
        for: spell-regenerate
      - on: Casting Without Provoking
        type: base
        magnitude: 1
        for: spell-rejuvenate-eidolon
      - on: Casting Without Provoking
        type: base
        magnitude: 1
        for: spell-rejuvenate-eidolon-lesser
      - on: Casting Without Provoking
        type: base
        magnitude: 1
        for: spell-rejuvenate-eidolon-greater
      - on: Casting Without Provoking
        type: base
        magnitude: 1
        for: spell-repair-undead
      - on: Casting Without Provoking
        type: base
        magnitude: 1
        for: spell-repair-undead-mass
      - on: Casting Without Provoking
        type: base
        magnitude: 1
        for: spell-divine-transfer
      - on: Casting Without Provoking
        type: base
        magnitude: 1
        for: spell-blaze-of-glory
---

# Safe Curing

_A [[rangoric-srd/classes/Oracle#^oracle-revelation|revelation]] (Su) of the [[rangoric-srd/class-options/mysteries/Life Mystery|life]] mystery._

Whenever you cast a spell that cures the target of hit point damage, you do not provoke attacks of opportunity for spellcasting.
