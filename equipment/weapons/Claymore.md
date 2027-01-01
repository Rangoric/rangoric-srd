---
srd-type: "weapon"
section: "Equipment"
table-name: "Sword, claymore"
proficiency: "martial"
category: "two-handed"
cost-gp: 60
damage-small: "1d10"
damage-medium: "1d12"
critical: "19–20/x2"
weight-lb: 15
damage-type: "Slashing"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/heavy-blades]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: claymore
    base: breaks-as-two-handed-blade
    name: "Claymore"
    tags: [item, weapon, held, martial, two-handed, melee, weapon-group/heavy-blades]
    uses: 2
    settable-values: [size, uses]
    weight: 150
    cost: 6000
    die-count: 1
    die-sides: 12
    threat: 2
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-claymore
    name: "Weapon Proficiency (Claymore)"
    short-name: "Claymore"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: claymore
---

# Claymore

_Martial two-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d12 (Small 1d10)
- **Critical** 19–20/x2
- **Type** Slashing
- **Cost** 60 gp
- **Weight** 15 lb.

^stats

The claymore is the famous Scottish greatsword. These weapons are usually between four and six feet long, with a double-edged blade and extended hilt for a two-handed grip. Some of these weapons feature drooping quillions, and most have a leather-covered ricasso, which allows the shoulder of the blade to be gripped for better control in close-quarter fighting. The claymore is a weapon that requires strength and control to wield effectively, and its weight and length gives it significant momentum that can be used to advantage when fighting multiple opponents. When used by a character with the Cleave feat, a successful Strength check (DC 15) allows one additional Cleave attack in a round.
