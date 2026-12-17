---
srd-type: "class-option"
section: "Class Options"
option-type: "blessing"
class: ["Warpriest"]
tags: [option-type/blessing]
status: draft
pi-review: 2026-11-10
cards:
  - id: liberation-blessing
    name: "Liberation Blessing"
    tags: [option-type/blessing, unique]
    decks:
      - id: liberation-blessing-minor
        name: "Minor Power"
        cards: [liberation-blessing-liberation]
      - id: liberation-blessing-major
        name: "Major Power"
        capacity:
          - tag: blessing-power/liberation
            value: query-warpriest-major-blessing
  - id: liberation-blessing-liberation
    name: "Liberation"
    tags: [blessing-power]
  - id: liberation-blessing-freedoms-shout
    name: "Freedom’s Shout"
    tags: [blessing-power, blessing-power/liberation]
---

# Liberation Blessing

_A [[rangoric-srd/classes/Warpriest#^warpriest-blessings|warpriest blessing]], granted by deities that grant the [[rangoric-srd/class-options/domains/Liberation Domain|Liberation domain]]._

**Liberation (minor)**: At 1st level, for 1 round as a swift action, you can ignore impediments to your mobility and effects that cause paralysis (as _[[rangoric-srd/spells/Freedom of Movement|freedom of movement]]_). You can activate this blessing even if you’re otherwise unable to take actions, but not if you’re unconscious.

**Freedom’s Shout (major)**: At 10th level, as a swift action you can emit a 30-foot aura that affects all allies with the liberation blessing described above. This effect lasts for 1 round.
