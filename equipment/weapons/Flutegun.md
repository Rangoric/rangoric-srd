---
srd-type: "weapon"
section: "Equipment"
table-name: "Flutegun"
proficiency: "exotic"
category: "ranged"
cost-gp: 15
range-ft: 30
weight-lb: 3
damage-type: "Piercing"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/thrown]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: flutegun
    base: breaks-as-projectile-weapon
    name: "Flutegun"
    tags: [item, weapon, held, exotic, weapon-group/thrown]
    settable-values: [size]
    weight: 30
    cost: 1500
  - id: weapon-proficiency-flutegun
    name: "Weapon Proficiency (Flutegun)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: flutegun
---

# Flutegun

_Exotic ranged weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Type** Piercing
- **Range** 30 ft.
- **Cost** 15 gp
- **Weight** 3 lb.

^stats

A favorite weapon of bardic assassins, this ordinary-looking flute contains a hidden blowgun mechanism. This is an exotic ranged weapon that can be played as a flute and used as a missile weapon at the same time. The needles fired by the flutegun do no damage, but can deliver a potent dose of poison. The gun only holds one needle at a time, but can be reloaded while playing with a successful [[rangoric-srd/skills/Performance|Performance]] check (DC 10). The total [[rangoric-srd/skills/Performance|Performance]] check becomes the DC for any opposed [[rangoric-srd/skills/Perception|Perception]] checks to notice the reloading.
