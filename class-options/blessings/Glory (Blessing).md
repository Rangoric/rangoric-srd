---
srd-type: "class-option"
section: "Class Options"
option-type: "blessing"
class: ["Warpriest"]
tags: [option-type/blessing]
status: draft
pi-review: 2026-11-10
cards:
  - id: glory-blessing
    name: "Glory Blessing"
    tags: [option-type/blessing, unique]
    decks:
      - id: glory-blessing-minor
        name: "Minor Power"
        cards: [glory-blessing-glorious-presence]
      - id: glory-blessing-major
        name: "Major Power"
        capacity:
          - tag: blessing-power/glory
            value: query-warpriest-major-blessing
  - id: glory-blessing-glorious-presence
    name: "Glorious Presence"
    tags: [blessing-power]
  - id: glory-blessing-demoralizing-glory
    name: "Demoralizing Glory"
    tags: [blessing-power, blessing-power/glory]
---

# Glory Blessing

_A [[rangoric-srd/classes/Warpriest#^warpriest-blessings|warpriest blessing]], granted by deities that grant the [[rangoric-srd/class-options/domains/Glory Domain|Glory domain]]._

**Glorious Presence (minor)**: At 1st level, you can touch an ally and grant it a glorious blessing. For 1 minute, the ally becomes mesmerizing to her foes. This functions as _[[rangoric-srd/spells/Sanctuary|sanctuary]]_, except if the ally attacks an opponent, this effect ends with respect to only that opponent. This is a mind-affecting effect.

**Demoralizing Glory (major)**: At 10th level, when you successfully damage an opponent with a melee attack or attack spell, as a swift action you can attempt to demoralize that opponent with the [[rangoric-srd/skills/Intimidation|Intimidation]] skill using your ranks in Intimidation or your warpriest level, whichever is higher.
