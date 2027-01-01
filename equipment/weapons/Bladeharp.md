---
srd-type: "weapon"
section: "Equipment"
table-name: "Bladeharp"
proficiency: "exotic"
category: "two-handed"
cost-gp: 150
damage-small: "1d6/1d6"
damage-medium: "1d8/1d8"
critical: "19–20/x2"
weight-lb: 20
damage-type: "Slashing"
special: ["double"]
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/heavy-blades, weapon-group/double]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: bladeharp
    base: breaks-as-two-handed-hafted
    name: "Bladeharp"
    tags: [item, weapon, held, exotic, two-handed, melee, double, weapon-group/heavy-blades, weapon-group/double]
    uses: 2
    settable-values: [size, uses]
    weight: 200
    cost: 15000
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: bladeharp-first-end
            name: "First end"
            die-count: 1
            die-sides: 8
            threat: 2
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: bladeharp-second-end
            name: "Second end"
            die-count: 1
            die-sides: 8
            threat: 2
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-bladeharp
    name: "Weapon Proficiency (Bladeharp)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: bladeharp
---

# Bladeharp

_Exotic two-handed melee weapon (double)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8/1d8 (Small 1d6/1d6)
- **Critical** 19–20/x2
- **Type** Slashing
- **Cost** 150 gp
- **Weight** 20 lb.

^stats

A bladeharp is a sturdily crafted harp, fit with blades around the outside edges. It can either be played as a harp or wielded as a weapon. The harp is constructed from steel-reinforced wood so as not to break when it is employed in combat.

This weapon uses the two-handed hafted row of [[rangoric-srd/rules/Carrying, Movement, and Exploration#Breaking Items|Breaking Items]].
