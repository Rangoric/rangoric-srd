---
srd-type: "weapon"
section: "Equipment"
table-name: "Launcher, flask"
proficiency: "martial"
category: "ranged"
cost-gp: 50
critical: "19–20/x2"
range-ft: 60
weight-lb: 8
damage-type: "Slashing"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/crossbows]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: flask-launcher
    base: breaks-as-projectile-weapon
    name: "Flask Launcher"
    tags: [item, weapon, held, martial, weapon-group/crossbows]
    uses: 2
    settable-values: [size]
    weight: 80
    cost: 5000
  - id: weapon-proficiency-flask-launcher
    name: "Weapon Proficiency (Flask Launcher)"
    short-name: "Flask Launcher"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: flask-launcher
---

# Flask Launcher

_Martial ranged weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Critical** 19–20/x2
- **Type** Slashing
- **Range** 60 ft.
- **Cost** 50 gp
- **Weight** 8 lb.

^stats

The flask launcher is a basic light crossbow design fitted with a slotted tube along the top. The tube is padded to help protect the vial ammunition inside from damage and to keep it from slipping out while carried.

Flask launchers are usually sold with a padded case containing 10 empty test tube style vials. These can be filled with oil, Holy water, poison, acid, and so on. Each vial holds one dose of liquid. These vials are typical of those found in any alchemist’s shop, and any local glass blower can manufacture them for 1 gp per score (20).
