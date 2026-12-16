---
srd-type: "weapon"
section: "Equipment"
table-name: "Spiked armor"
proficiency: "martial"
category: "light"
cost-gp: "special"
damage-small: "1d4"
damage-medium: "1d6"
critical: "x2"
weight-lb: "special"
damage-type: "Piercing"
status: draft
pi-review: scanned 2026-10-15
tags: [item, weapon-group/close]
cards:
  - id: spiked-armor-bash
    name: "Spiked Armor"
    tags: [weapon, martial, light-weapon, melee, weapon-group/close]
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

# Spiked Armor

_Martial light melee weapon._ Cost special; Dmg 1d4 (S), 1d6 (M); Critical x2; Weight special; Type Piercing. ^stats

You can outfit your armor with spikes, which can deal damage in a grapple or as a separate attack. See Armor for details.
