---
srd-type: "class-option"
section: "Class Options"
option-type: "blessing"
class: ["Warpriest"]
tags: [option-type/blessing]
status: draft
pi-review: 2026-11-10
cards:
  - id: rune-blessing
    name: "Rune Blessing"
    tags: [option-type/blessing, unique]
    decks:
      - id: rune-blessing-minor
        name: "Minor Power"
        cards: [rune-blessing-blast-rune]
      - id: rune-blessing-major
        name: "Major Power"
        capacity:
          - tag: blessing-power/rune
            value: query-warpriest-major-blessing
  - id: rune-blessing-blast-rune
    name: "Blast Rune"
    tags: [blessing-power]
  - id: rune-blessing-spell-storing-weapon
    name: "Spell-Storing Weapon"
    tags: [blessing-power, blessing-power/rune]
---

# Rune Blessing

_A [[rangoric-srd/classes/Warpriest#^warpriest-blessings|warpriest blessing]], granted by deities that grant the [[rangoric-srd/class-options/domains/Rune Domain|Rune domain]]._

**Blast Rune (minor)**: At 1st level, you can create a blast rune in any adjacent square. Any creature entering this square takes an amount of damage equal to 1d6 + 1/2 your warpriest level. This rune deals either acid, cold, electricity, or fire damage, designated when you create the rune. The rune is invisible, and lasts a number of rounds equal to your warpriest level or until discharged. You cannot create a blast rune in a square occupied by another creature. This rune counts as a 1st-level spell for the purposes of dispelling. It can be discovered with a successful DC 26 Perception skill check and disarmed with a successful DC 26 Engineering skill check.

**Spell-Storing Weapon (major)**: At 10th level, you can cast a spell into a magic weapon as if it had the _[[rangoric-srd/magic-items/weapon-abilities/Spell Storing|spell storing]]_ weapon special ability. If the stored spell is not used within 10 minutes, it dissipates.
