---
srd-type: "weapon"
section: "Equipment"
table-name: "Spiked shield, light"
proficiency: "martial"
category: "light"
cost-gp: "special"
damage-small: "1d3"
damage-medium: "1d4"
critical: "x2"
weight-lb: "special"
damage-type: "Piercing"
status: draft
pi-review: scanned 2026-10-15
tags: [item, weapon-group/close]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: light-spiked-shield-bash
    name: "Light Spiked Shield"
    tags: [weapon, martial, light-weapon, melee, weapon-group/close]
    settable-values: [size]
    die-count: 1
    die-sides: 4
    damage-types: [piercing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
    effects:
      - on: Attack Barred # only with spikes
        type: base
        magnitude: 1
        for: self
        for-query: query-weapon-unspiked
---

# Light Spiked Shield

_Martial light melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d4 (Small 1d3)
- **Critical** x2
- **Type** Piercing
- **Cost** special
- **Weight** special

^stats

You can bash with a spiked shield instead of using it for defense. See Armor for details.
