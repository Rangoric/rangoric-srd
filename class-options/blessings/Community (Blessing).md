---
srd-type: "class-option"
section: "Class Options"
option-type: "blessing"
class: ["Warpriest"]
tags: [option-type/blessing]
status: draft
pi-review: 2026-11-10
cards:
  - id: community-blessing
    name: "Community Blessing"
    tags: [option-type/blessing, unique]
    decks:
      - id: community-blessing-minor
        name: "Minor Power"
        cards: [community-blessing-communal-aid]
      - id: community-blessing-major
        name: "Major Power"
        capacity:
          - tag: blessing-power/community
            value: query-warpriest-major-blessing
  - id: community-blessing-communal-aid
    name: "Communal Aid"
    tags: [blessing-power]
  - id: community-blessing-fight-as-one
    name: "Fight as One"
    tags: [blessing-power, blessing-power/community]
---

# Community Blessing

_A [[rangoric-srd/classes/Warpriest#^warpriest-blessings|warpriest blessing]], granted by deities that grant the [[rangoric-srd/class-options/domains/Community Domain|Community domain]]._

**Communal Aid (minor)**: At 1st level, you can touch an ally and grant it the blessing of community. For the next minute, whenever that ally uses the aid another action, the bonus granted increases to +4. You can instead use this ability on yourself as a swift action.

**Fight as One (major)**: At 10th level, you can rally your allies to fight together. For 1 minute, whenever you make a successful melee or ranged attack against a foe, allies within 10 feet of you gain a +2 insight bonus on attacks of the same type you made against that foe—melee attacks if you made a melee attack, or ranged attacks if you made a ranged attack. If you score a critical hit, this bonus increases to +4 until the start of your next turn.
