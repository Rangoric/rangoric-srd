---
srd-type: "weapon"
section: "Equipment"
table-name: "Shield, heavy"
proficiency: "martial"
category: "one-handed"
cost-gp: "special"
damage-small: "1d3"
damage-medium: "1d4"
critical: "x2"
weight-lb: "special"
damage-type: "Bludgeoning"
status: draft
pi-review: scanned 2026-10-15
tags: [item, weapon-group/close]
cards:
  - id: heavy-shield-bash
    name: "Heavy Shield"
    tags: [weapon, martial, one-handed, melee, weapon-group/close]
    settable-values: [size]
    die-count: 1
    die-sides: 4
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

# Heavy Shield

_Martial one-handed melee weapon._ Cost special; Dmg 1d3 (S), 1d4 (M); Critical x2; Weight special; Type Bludgeoning. ^stats

You can bash with a shield instead of using it for defense. See Armor for details.
