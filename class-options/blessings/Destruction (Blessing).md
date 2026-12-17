---
srd-type: "class-option"
section: "Class Options"
option-type: "blessing"
class: ["Warpriest"]
tags: [option-type/blessing]
status: draft
pi-review: 2026-11-10
cards:
  - id: destruction-blessing
    name: "Destruction Blessing"
    tags: [option-type/blessing, unique]
    decks:
      - id: destruction-blessing-minor
        name: "Minor Power"
        cards: [destruction-blessing-destructive-attacks]
      - id: destruction-blessing-major
        name: "Major Power"
        capacity:
          - tag: blessing-power/destruction
            value: query-warpriest-major-blessing
  - id: destruction-blessing-destructive-attacks
    name: "Destructive Attacks"
    tags: [blessing-power]
  - id: destruction-blessing-heart-of-carnage
    name: "Heart of Carnage"
    tags: [blessing-power, blessing-power/destruction]
---

# Destruction Blessing

_A [[rangoric-srd/classes/Warpriest#^warpriest-blessings|warpriest blessing]], granted by deities that grant the [[rangoric-srd/class-options/domains/Destruction Domain|Destruction domain]]._

**Destructive Attacks (minor)**: At 1st level, you can touch an ally and bless it with the power of destruction. For 1 minute, the ally gains a morale bonus on weapon damage rolls equal to half your level (minimum 1).

**Heart of Carnage (major)**: At 10th level, you can touch an ally and bless it with even greater destructive power. For 1 minute, the ally gains a +4 insight bonus on attack rolls made to confirm critical hits and has a 50% chance to treat any critical hit or sneak attack against it as a normal hit.
