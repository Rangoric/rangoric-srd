---
srd-type: "weapon"
section: "Equipment"
table-name: "Greatsword, angel’s blade"
proficiency: "martial"
category: "two-handed"
cost-gp: 150
damage-small: "1d10"
damage-medium: "2d6"
critical: "19–20/x2"
weight-lb: 8
damage-type: "Slashing"
accessories: ["[[rangoric-srd/equipment/weapons/Adamantine Strip|Adamantine Strip]]", "[[rangoric-srd/equipment/weapons/Cold Iron Strip|Cold Iron Strip]]", "[[rangoric-srd/equipment/weapons/Silver Strip|Silver Strip]]"]
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/heavy-blades]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: angels-blade
    base: breaks-as-two-handed-blade
    name: "Angel's Blade"
    tags: [item, weapon, held, martial, two-handed, melee, weapon-group/heavy-blades]
    uses: 2
    settable-values: [size, uses]
    weight: 80
    cost: 15000
    die-count: 2
    die-sides: 6
    threat: 2
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-angels-blade
    name: "Weapon Proficiency (Angel's Blade)"
    short-name: "Angel's Blade"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: angels-blade
---

# Angel's Blade

_Martial two-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 2d6 (Small 1d10)
- **Critical** 19–20/x2
- **Type** Slashing
- **Cost** 150 gp
- **Weight** 8 lb.

^stats

These large greatswords look just like normal greatswords except for the rectangular groove cut into the center of the blade. This groove accepts special slotted metal strips that are fitted to the sword to allow it to bypass damage reduction based on a weapon’s composition. Thus, a character might fit a silver strip into the slot in order to more effectively fight a lycanthrope, or a strip of cold iron when attacking a creature from the lower planes.

It requires a full action that provokes an attack of opportunity to add or remove a strip from the weapon. The weapon does not gain any special abilities of the metal used in the strip, such as the enhancement bonus of adamantine.
