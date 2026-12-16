---
srd-type: "weapon"
section: "Equipment"
table-name: "Buckler-blade"
proficiency: "exotic"
category: "one-handed"
cost-gp: 30
damage-small: "1d3"
damage-medium: "1d4"
critical: "x3"
weight-lb: 6
damage-type: "Piercing"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/close]
cards:
  - id: buckler-blade
    name: "Buckler-Blade"
    tags: [item, weapon, held, exotic, one-handed, melee, weapon-group/close]
    settable-values: [size, uses]
    weight: 60
    cost: 3000
    die-count: 1
    die-sides: 4
    multiplier: 3
    damage-types: [piercing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-buckler-blade
    name: "Weapon Proficiency (Buckler-Blade)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: buckler-blade
---

# Buckler-Blade

_Exotic one-handed melee weapon._ Cost 30 gp; Dmg 1d3 (S), 1d4 (M); Critical x3; Weight 6 lb.; Type Piercing. ^stats

The buckler-blade consists of a buckler that is strapped to the wrist in a normal fashion, plus a retractable punching dagger of Small size. The blade can be extended past the fist and locked in place, allowing it to be used as an effective weapon. The advantage of the buckler-blade is that when using the full defense option, it provides the protection of a buckler. If a hero wishes to attack, he has a capable weapon. Attacking with the buckler-blade negates the +1 armor bonus, but does not cause the normal –1 penalty to attack when using a buckler and a weapon with the same hand. The buckler blade functions as a buckler when not used to attack.
