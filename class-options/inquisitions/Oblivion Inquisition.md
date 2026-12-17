---
srd-type: "class-option"
section: "Class Options"
option-type: "inquisition"
class: ["Inquisitor"]
tags: [option-type/inquisition]
status: draft
pi-review: 2026-11-10
cards:
  - id: oblivion-inquisition
    name: "Oblivion Inquisition"
    tags: [option-type/inquisition, cleric-domain, unique]
    decks:
      - id: oblivion-inquisition-powers
        name: "Granted Powers"
        cards: [oblivion-inquisition-life-anchor]
      - id: oblivion-inquisition-power-8
        name: "Granted Power"
        capacity:
          - tag: inquisition-power/stare-of-oblivion
            value: query-domain-power-8
  - id: oblivion-inquisition-life-anchor
    name: "Life Anchor"
    tags: [inquisition-power]
  - id: oblivion-inquisition-stare-of-oblivion
    name: "Stare of Oblivion"
    tags: [inquisition-power, inquisition-power/stare-of-oblivion]
---

# Oblivion Inquisition

_An [[rangoric-srd/class-options/inquisitions/Inquisitions|inquisition]], which an [[rangoric-srd/classes/Inquisitor (Class)|inquisitor]] can choose in place of a domain with her [[rangoric-srd/classes/Inquisitor (Class)#^inquisitor-domain|Domain]] feature._

## Granted Powers

Some inquisitors believe that without faith there is only oblivion. But there are some divine servants who know enough about the darkness that lies beyond faith to use it as a tool… and a weapon.

**Life Anchor (Su)**: You gain a 10-foot-radius aura that helps dying creatures cling to life. Within this aura, a dying creature (including yourself) adds your Wisdom bonus to it stabilization checks (in addition to any other modifiers to stabilization checks).

**Stare of Oblivion (Sp)**: At 8th level, you can use _[[rangoric-srd/spells/Feeblemind|feeblemind]]_ as a [[rangoric-srd/rules/Special Abilities and Conditions#Gaze Attacks|gaze attack]] against one creature (vs Will). This effect lasts 1d4 rounds. You can use this ability once per day at 8th level, and one additional time per day for every four levels beyond 8th.
