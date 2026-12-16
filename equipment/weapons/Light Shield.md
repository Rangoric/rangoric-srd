---
srd-type: "weapon"
section: "Equipment"
table-name: "Shield, light"
proficiency: "martial"
category: "light"
cost-gp: "special"
damage-small: "1d2"
damage-medium: "1d3"
critical: "x2"
weight-lb: "special"
damage-type: "Bludgeoning"
status: draft
pi-review: scanned 2026-10-15
tags: [item, weapon-group/close]
cards:
  - id: light-shield-bash
    name: "Light Shield"
    tags: [weapon, martial, light-weapon, melee, weapon-group/close]
    settable-values: [size]
    die-count: 1
    die-sides: 3
    damage-types: [bludgeoning]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
    effects:
      - on: Attack Barred # a spiked shield bashes with its spikes instead
        type: base
        magnitude: 1
        for: self
        for-query: query-weapon-spiked
---

# Light Shield

_Martial light melee weapon._ Cost special; Dmg 1d2 (S), 1d3 (M); Critical x2; Weight special; Type Bludgeoning. ^stats

You can bash with a shield instead of using it for defense. See Armor for details.
