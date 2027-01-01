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
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: buckler-blade # a buckler with a punching dagger its hand attacks with
    base: breaks-as-buckler
    name: "Buckler-Blade"
    tags: [item, shield, arms, buckler, weapon, weapon-group/close, material/metal]
    settable-values: [size]
    weight: 60
    cost: 3000
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: buckler-blade-blade
            name: "Blade"
            tags: [exotic, one-handed, melee, shield-hand]
            die-count: 1
            die-sides: 4
            multiplier: 3
            damage-types: [piercing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
    effects: # the buckler's three, as equipment/armor/Buckler writes them
      - on: Shield
        type: base
        magnitude: 1
      - on: Armor Check Penalty
        type: shield
        magnitude: -1
      - on: Attack # the shield arm helping wield a weapon
        type: penalty
        magnitude: -1
        for-query: query-buckler-arm-attack
  - id: weapon-proficiency-buckler-blade
    name: "Weapon Proficiency (Buckler-Blade)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: buckler-blade
---

# Buckler-Blade

_Exotic one-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d4 (Small 1d3)
- **Critical** x3
- **Type** Piercing
- **Cost** 30 gp
- **Weight** 6 lb.

^stats

The buckler-blade consists of a buckler that is strapped to the wrist in a normal fashion, plus a retractable punching dagger of Small size. The blade can be extended past the fist and locked in place, allowing it to be used as an effective weapon. The advantage of the buckler-blade is that when using the full defense option, it provides the protection of a buckler. If a hero wishes to attack, he has a capable weapon. Attacking with the buckler-blade negates the +1 armor bonus, but does not cause the normal –1 penalty to attack when using a buckler and a weapon with the same hand. The buckler blade functions as a buckler when not used to attack.
