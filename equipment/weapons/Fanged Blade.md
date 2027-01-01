---
srd-type: "weapon"
section: "Equipment"
table-name: "Blade, fanged"
proficiency: "martial"
category: "one-handed"
cost-gp: 450
damage-small: "1d6+1"
damage-medium: "1d8+1"
critical: "19–20/x2"
weight-lb: 3
damage-type: "Slashing"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/heavy-blades]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: fanged-blade
    base: breaks-as-one-handed-hafted
    name: "Fanged Blade"
    tags: [item, weapon, held, martial, one-handed, melee, weapon-group/heavy-blades]
    settable-values: [size, uses]
    weight: 30
    cost: 45000
    die-count: 1
    die-sides: 8
    threat: 2
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
    effects:
      - on: Damage
        type: untyped
        magnitude: 1
        for: self
  - id: weapon-proficiency-fanged-blade
    name: "Weapon Proficiency (Fanged Blade)"
    short-name: "Fanged Blade"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: fanged-blade
---

# Fanged Blade

_Martial one-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8+1 (Small 1d6+1)
- **Critical** 19–20/x2
- **Type** Slashing
- **Cost** 450 gp
- **Weight** 3 lb.

^stats

This blade is similar in length to a longsword, but it is constructed from a rare wood called [[rangoric-srd/equipment/Special Materials#^steelwood|steelwood]] and lined with a series of razor sharp spikes. The hilt of the weapon is normally wrapped in leather, and is often decorated with hanging beadwork and feathers. Many barbarians and druids favor this weapon.

This weapon uses the one-handed hafted row of [[rangoric-srd/rules/Carrying, Movement, and Exploration#Breaking Items|Breaking Items]].
