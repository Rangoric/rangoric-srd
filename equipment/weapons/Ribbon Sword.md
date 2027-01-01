---
srd-type: "weapon"
section: "Equipment"
table-name: "Sword, ribbon"
proficiency: "exotic"
category: "two-handed"
cost-gp: 15
damage-small: "1d6"
damage-medium: "1d8"
critical: "x3"
weight-lb: 3
damage-type: "Slashing"
special: ["trip", "disarm"]
status: draft
pi-review: 2026-11-11
tags: [item, eastern, weapon-group/heavy-blades]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: ribbon-sword
    base: breaks-as-two-handed-blade
    name: "Ribbon Sword"
    tags: [item, weapon, held, exotic, two-handed, melee, trip, disarm, weapon-group/heavy-blades]
    uses: 2
    settable-values: [size, uses]
    weight: 30
    cost: 1500
    die-count: 1
    die-sides: 8
    multiplier: 3
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-ribbon-sword
    name: "Weapon Proficiency (Ribbon Sword)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: ribbon-sword
---

# Ribbon Sword

_Exotic two-handed melee weapon (trip, disarm)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** x3
- **Type** Slashing
- **Cost** 15 gp
- **Weight** 3 lb.

^stats

(_Shuang Dao_): A common weapon in many lands, the ribbon sword is often used in pairs. It has a single-edged blade, three-quarters of which is long and straight; the last quarter curves outward slightly and widens before tapering to a point. The hilt curves slightly and has a pair of long silk strips attached to the pommel. Users with the Exotic Weapon proficiency use the silk cloths to their advantage in battle. As long as he wields two shuang dao and is engaged in melee, the user receives a +1 circumstance Armor Class bonus as the twirling silks mask some of his movements and potentially distracts his opponents, making it more difficult for them to accurately strike him.

Some ribbon swords have nine large rings looped through the outside, unsharpened edge. These rings allow the wielder to “tangle” his opponent’s weapon. A nine-ringed shuang dao increases the sword’s weight by two pounds and allows the wielder to disarm opponents, granting a +1 circumstance bonus to such attacks.
