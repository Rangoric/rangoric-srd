---
srd-type: "weapon"
section: "Equipment"
table-name: "Spiked shield, heavy"
proficiency: "martial"
category: "one-handed"
cost-gp: "special"
damage-small: "1d4"
damage-medium: "1d6"
critical: "x2"
weight-lb: "special"
damage-type: "Piercing"
status: draft
pi-review: scanned 2026-10-15
tags: [item, weapon-group/close]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: heavy-spiked-shield-bash
    name: "Heavy Spiked Shield"
    tags: [weapon, martial, one-handed, melee, weapon-group/close]
    settable-values: [size]
    die-count: 1
    die-sides: 6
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

# Heavy Spiked Shield

_Martial one-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6 (Small 1d4)
- **Critical** x2
- **Type** Piercing
- **Cost** special
- **Weight** special

^stats

You can bash with a spiked shield instead of using it for defense. See Armor for details.
