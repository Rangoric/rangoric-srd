---
srd-type: "class-option"
section: "Class Options"
option-type: "blessing"
class: ["Warpriest"]
tags: [option-type/blessing]
status: draft
pi-review: 2026-11-10
cards:
  - id: luck-blessing
    name: "Luck Blessing"
    tags: [option-type/blessing, unique]
    decks:
      - id: luck-blessing-minor
        name: "Minor Power"
        cards: [luck-blessing-lucky-presence]
      - id: luck-blessing-major
        name: "Major Power"
        capacity:
          - tag: blessing-power/luck
            value: query-warpriest-major-blessing
  - id: luck-blessing-lucky-presence
    name: "Lucky Presence"
    tags: [blessing-power]
  - id: luck-blessing-unlucky-enemy
    name: "Unlucky Enemy"
    tags: [blessing-power, blessing-power/luck]
---

# Luck Blessing

_A [[rangoric-srd/classes/Warpriest#^warpriest-blessings|warpriest blessing]], granted by deities that grant the [[rangoric-srd/class-options/domains/Luck Domain|Luck domain]]._

**Lucky Presence (minor)**: At 1st level, you can touch an ally and grant it a lucky presence. The target of this luck can call upon it to [[rangoric-srd/rules/Basics#Fortune and Misfortune|roll any one ability check, attack roll, or skill check twice and take the better result]], or to make one attack against its defense roll twice and take the worse result. The decision to use this ability must be made before the roll is made. Once used, the effect ends.

**Unlucky Enemy (major)**: At 10th level, as an immediate action you can force an adjacent opponent to reroll an attack (against AC or a defense), or a skill or ability check it just attempted; it must take the lower of the two rolls. You must declare this after the roll is made but before the result is revealed.
