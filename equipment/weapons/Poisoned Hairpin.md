---
srd-type: "weapon"
section: "Equipment"
table-name: "Hairpin, poisoned"
proficiency: "exotic"
category: "light"
cost-gp: 15
damage-small: "1d2"
damage-medium: "1d2"
critical: "x2"
weight-lb: 0.1
damage-type: "Piercing"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/light-blades]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: poisoned-hairpin
    base: breaks-as-light-blade
    name: "Poisoned Hairpin"
    tags: [item, weapon, held, exotic, light-weapon, melee, weapon-group/light-blades]
    settable-values: [size, uses]
    weight: 1
    cost: 1500
    die-count: 1
    die-sides: 2
    damage-types: [piercing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-poisoned-hairpin
    name: "Weapon Proficiency (Poisoned Hairpin)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: poisoned-hairpin
---

# Poisoned Hairpin

_Exotic light melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d2
- **Critical** x2
- **Type** Piercing
- **Cost** 15 gp
- **Weight** 1/10 lb.

^stats

This six-inch hairpin appears little different from the normal variety. A poison hairpin is usually made of silver, and its end is often ornately decorated or inlaid with precious metals, shells, or rare woods. These hairpins are usually worn in pairs and are used to draw up long hair to the back or to the side. The hairpin can be used as a weapon and is equipped with a secret poison reserve. The poison can be released upon piercing an opponent by the depression of a small catch. The reserve holds enough poison for two strikes. Not surprisingly, a great number of these weapons have found their way into many a royal court and harems.
