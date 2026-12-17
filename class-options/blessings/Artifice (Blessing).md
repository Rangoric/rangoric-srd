---
srd-type: "class-option"
section: "Class Options"
option-type: "blessing"
class: ["Warpriest"]
tags: [option-type/blessing]
status: draft
pi-review: 2026-11-10
cards:
  - id: artifice-blessing
    name: "Artifice Blessing"
    tags: [option-type/blessing, unique]
    decks:
      - id: artifice-blessing-minor
        name: "Minor Power"
        cards: [artifice-blessing-crafters-wrath]
      - id: artifice-blessing-major
        name: "Major Power"
        capacity:
          - tag: blessing-power/artifice
            value: query-warpriest-major-blessing
  - id: artifice-blessing-crafters-wrath
    name: "Crafter’s Wrath"
    tags: [blessing-power]
  - id: artifice-blessing-transfer-magic
    name: "Transfer Magic"
    tags: [blessing-power, blessing-power/artifice]
---

# Artifice Blessing

_A [[rangoric-srd/classes/Warpriest#^warpriest-blessings|warpriest blessing]], granted by deities that grant the [[rangoric-srd/class-options/domains/Artifice Domain|Artifice domain]]._

**Crafter’s Wrath (minor)**: At 1st level, you can touch one melee weapon and grant it greater power to harm and destroy crafted objects. For 1 minute, whenever this weapon deals damage to constructs or objects, it bypasses hardness and damage reduction.

**Transfer Magic (major)**: At 10th level, you can temporarily transfer a weapon special ability from one weapon to another. The bearers of each of the weapons must be willing, and you must be touching both weapons to activate this ability. You can transfer a weapon special ability with a base price modifier of +1 or +2. If you are using this ability on a double weapon, only one end of the double weapon is affected. The transfer lasts for 1 minute, after which the transferred weapon special ability automatically returns to the source weapon. You can use this ability multiple times on the same weapon or weapons. Alternatively, you can use transfer magic to move a +1 or +2 armor special ability from one touched suit of armor to another, or move a +1 or +2 armor or weapon enhancement bonus to another armor or weapon.
