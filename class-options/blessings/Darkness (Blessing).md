---
srd-type: "class-option"
section: "Class Options"
option-type: "blessing"
class: ["Warpriest"]
tags: [option-type/blessing]
status: draft
pi-review: 2026-11-10
cards:
  - id: darkness-blessing
    name: "Darkness Blessing"
    tags: [option-type/blessing, unique]
    decks:
      - id: darkness-blessing-minor
        name: "Minor Power"
        cards: [darkness-blessing-enshrouding-darkness]
      - id: darkness-blessing-major
        name: "Major Power"
        capacity:
          - tag: blessing-power/darkness
            value: query-warpriest-major-blessing
  - id: darkness-blessing-enshrouding-darkness
    name: "Enshrouding Darkness"
    tags: [blessing-power]
  - id: darkness-blessing-darkened-vision
    name: "Darkened Vision"
    tags: [blessing-power, blessing-power/darkness]
---

# Darkness Blessing

_A [[rangoric-srd/classes/Warpriest#^warpriest-blessings|warpriest blessing]], granted by deities that grant the [[rangoric-srd/class-options/domains/Darkness Domain|Darkness domain]]._

**Enshrouding Darkness (minor)**: At 1st level, you can touch an ally and bestow a darkness blessing. For 1 minute, the ally becomes enshrouded in shadows while in combat, granting it concealment (20%). Creatures that are normally able to see in supernatural darkness ignore this concealment.

**Darkened Vision (major)**: At 10th level, you can place a shroud of darkness around the eyes of one foe within 30 feet. It attacks the target’s Will, and on a hit the target is blinded for 1 minute (as _[[rangoric-srd/spells/Blindness-Deafness|blindness/deafness]]_).
