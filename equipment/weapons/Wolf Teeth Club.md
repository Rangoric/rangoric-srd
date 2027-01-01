---
srd-type: "weapon"
section: "Equipment"
table-name: "Club, wolf teeth"
proficiency: "martial"
category: "two-handed"
cost-gp: 8
damage-small: "1d6"
damage-medium: "1d8"
critical: "x3"
weight-lb: 5
damage-type: "Bludgeoning and piercing"
status: draft
pi-review: 2026-11-11
tags: [item, eastern, weapon-group/hammers]
image: "[[rangoric-art/pictures/wolf-teeth-club.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: wolf-teeth-club
    base: breaks-as-two-handed-hafted
    name: "Wolf Teeth Club"
    tags: [item, weapon, held, martial, two-handed, melee, weapon-group/hammers]
    uses: 2
    settable-values: [size, uses]
    weight: 50
    cost: 800
    die-count: 1
    die-sides: 8
    multiplier: 3
    damage-types: [bludgeoning, piercing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-wolf-teeth-club
    name: "Weapon Proficiency (Wolf Teeth Club)"
    short-name: "Wolf Teeth Club"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: wolf-teeth-club
---

# Wolf Teeth Club

_Martial two-handed melee weapon_

![[rangoric-art/pictures/wolf-teeth-club.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** x3
- **Type** Bludgeoning and piercing
- **Cost** 8 gp
- **Weight** 5 lb.

^stats

(_Lan Ya Ban_): A large bludgeoning tool, the wolf teeth club is essentially a large, spiked head affixed to a slender five-foot pole.
