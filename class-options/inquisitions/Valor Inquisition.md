---
srd-type: "class-option"
section: "Class Options"
option-type: "inquisition"
class: ["Inquisitor"]
tags: [option-type/inquisition]
status: draft
pi-review: 2026-11-10
cards:
  - id: valor-inquisition
    name: "Valor Inquisition"
    tags: [option-type/inquisition, cleric-domain, unique]
    decks:
      - id: valor-inquisition-powers
        name: "Granted Powers"
        cards: [valor-inquisition-touch-of-resolve]
      - id: valor-inquisition-power-8
        name: "Granted Power"
        capacity:
          - tag: inquisition-power/fearless
            value: query-domain-power-8
  - id: valor-inquisition-touch-of-resolve
    name: "Touch of Resolve"
    tags: [inquisition-power]
  - id: valor-inquisition-fearless
    name: "Fearless"
    tags: [inquisition-power, inquisition-power/fearless]
---

# Valor Inquisition

_An [[rangoric-srd/class-options/inquisitions/Inquisitions|inquisition]], which an [[rangoric-srd/classes/Inquisitor (Class)|inquisitor]] can choose in place of a domain with her [[rangoric-srd/classes/Inquisitor (Class)#^inquisitor-domain|Domain]] feature._

## Granted Powers

It takes courage to confront the enemies of your faith.

**Touch of Resolve (Sp)**: You may use _[[rangoric-srd/spells/Remove Fear|remove fear]]_ on a single creature a number of times per day equal to your 3 + your Wisdom bonus.

**Fearless (Su)**: At 8th level, you become immune to fear.
