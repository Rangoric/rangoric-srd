---
srd-type: "class-option"
section: "Class Options"
option-type: "blessing"
class: ["Warpriest"]
tags: [option-type/blessing]
status: draft
pi-review: 2026-11-10
cards:
  - id: strength-blessing
    name: "Strength Blessing"
    tags: [option-type/blessing, unique]
    decks:
      - id: strength-blessing-minor
        name: "Minor Power"
        cards: [strength-blessing-strength-surge]
      - id: strength-blessing-major
        name: "Major Power"
        capacity:
          - tag: blessing-power/strength
            value: query-warpriest-major-blessing
  - id: strength-blessing-strength-surge
    name: "Strength Surge"
    tags: [blessing-power]
  - id: strength-blessing-strength-of-will
    name: "Strength of Will"
    tags: [blessing-power, blessing-power/strength]
---

# Strength Blessing

_A [[rangoric-srd/classes/Warpriest#^warpriest-blessings|warpriest blessing]], granted by deities that grant the [[rangoric-srd/class-options/domains/Strength Domain|Strength domain]]._

**Strength Surge (minor)**: At 1st level, as a swift action you can focus your own strength. You gain an enhancement bonus equal to 1/2 your warpriest level (minimum +1) on melee attack rolls, combat maneuver checks that rely on Strength, Strength-based skills, and Strength checks for 1 round.

**Strength of Will (major)**: At 10th level, as a swift action you can ignore the movement penalties caused by wearing medium or heavy armor or by carrying a medium or heavy load. This effect lasts for 1 minute. During this time, you can add your Strength modifier to your defenses against effects that would cause you to become entangled, staggered, or paralyzed.
