---
srd-type: "class-option"
section: "Class Options"
option-type: "blessing"
class: ["Warpriest"]
tags: [option-type/blessing]
status: draft
pi-review: 2026-11-10
cards:
  - id: war-blessing
    name: "War Blessing"
    tags: [option-type/blessing, unique]
    decks:
      - id: war-blessing-minor
        name: "Minor Power"
        cards: [war-blessing-war-mind]
      - id: war-blessing-major
        name: "Major Power"
        capacity:
          - tag: blessing-power/war
            value: query-warpriest-major-blessing
  - id: war-blessing-war-mind
    name: "War Mind"
    tags: [blessing-power]
  - id: war-blessing-battle-lust
    name: "Battle Lust"
    tags: [blessing-power, blessing-power/war]
---

# War Blessing

_A [[rangoric-srd/classes/Warpriest#^warpriest-blessings|warpriest blessing]], granted by deities that grant the [[rangoric-srd/class-options/domains/War Domain|War domain]]._

**War Mind (minor)**: At 1st level, you can touch an ally and grant it a tactical advantage for 1 minute. At the start of its turn each round, it can select one of the following bonuses: +10 feet to base land speed, +1 dodge bonus to AC, +1 insight bonus on attack rolls, or a +1 luck bonus on defenses. Each bonus selected lasts for 1 round.

**Battle Lust (major)**: At 10th level, you can touch an ally and grant it a thirst for battle. All of the ally’s melee attacks are treated as if they had the _[[rangoric-srd/magic-items/weapon-abilities/Vicious|vicious]]_ weapon special ability, but the additional damage dealt to the ally from that special ability is nonlethal. In addition, the ally receives a +4 insight bonus on attack rolls made to confirm critical hits. These benefits last for 1 minute.
