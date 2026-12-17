---
srd-type: "class-option"
section: "Class Options"
option-type: "inquisition"
class: ["Inquisitor"]
tags: [option-type/inquisition]
status: draft
pi-review: 2026-11-10
cards:
  - id: conversion-inquisition
    name: "Conversion Inquisition"
    tags: [option-type/inquisition, cleric-domain, unique]
    decks:
      - id: conversion-inquisition-powers
        name: "Granted Powers"
        cards: [conversion-inquisition-charm-of-wisdom]
      - id: conversion-inquisition-power-8
        name: "Granted Power"
        capacity:
          - tag: inquisition-power/swaying-word
            value: query-domain-power-8
  - id: conversion-inquisition-charm-of-wisdom
    name: "Charm of Wisdom"
    tags: [inquisition-power]
  - id: conversion-inquisition-swaying-word
    name: "Swaying Word"
    tags: [inquisition-power, inquisition-power/swaying-word]
---

# Conversion Inquisition

_An [[rangoric-srd/class-options/inquisitions/Inquisitions|inquisition]], which an [[rangoric-srd/classes/Inquisitor (Class)|inquisitor]] can choose in place of a domain with her [[rangoric-srd/classes/Inquisitor (Class)#^inquisitor-domain|Domain]] feature._

## Granted Powers

You are a powerful persuader. A honeyed tongue empowered by divine argumentation sways the indifferent and adversarial to your side.

**Charm of Wisdom (Ex)**: You use your Wisdom modifier instead of your Charisma modifier when making Deception, Persuasion, and Intimidation checks.

**Swaying Word (Sp)**: At 8th level, once per day you may speak a word of divinely inspired wisdom that causes a single creature to switch its alliance to you. The target must be within line of sight and able to hear you. If it hits his Will, he is affected by _[[rangoric-srd/spells/Dominate Person|dominate person]]_, except the duration is only 1 minute.
