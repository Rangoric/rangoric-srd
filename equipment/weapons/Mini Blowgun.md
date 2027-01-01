---
srd-type: "weapon"
section: "Equipment"
table-name: "Blowgun, mini"
proficiency: "exotic"
category: "ranged"
cost-gp: 0.5
range-ft: 10
weight-lb: 0.3
damage-type: "Piercing"
ammunition: ["[[rangoric-srd/equipment/weapons/Blowgun Darts|Blowgun Darts]]"]
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/thrown]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: mini-blowgun
    base: breaks-as-projectile-weapon
    name: "Mini Blowgun"
    tags: [item, weapon, held, exotic, weapon-group/thrown]
    settable-values: [size]
    weight: 3
    cost: 50
  - id: weapon-proficiency-mini-blowgun
    name: "Weapon Proficiency (Mini Blowgun)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: mini-blowgun
---

# Mini Blowgun

_Exotic ranged weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Type** Piercing
- **Range** 10 ft.
- **Cost** 5 sp
- **Weight** 0.3 lb.

^stats

The mini-blowgun is a thin tube approximately 12” to 16” in length. Although this weapon has a very limited range (increment 10ft.) it is highly concealable. The weapon is used one-handed but can be fired using only the mouth, but the attack roll suffers a –4 circumstance penalty to hit.
