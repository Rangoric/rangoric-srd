---
srd-type: "weapon"
section: "Equipment"
table-name: "Axe, orc double"
proficiency: "exotic"
category: "two-handed"
cost-gp: 60
damage-small: "1d6/1d6"
damage-medium: "1d8/1d8"
critical: "x3"
weight-lb: 15
damage-type: "Slashing"
special: ["double"]
status: draft
pi-review: scanned 2026-10-15
tags: [item, weapon-group/axes, weapon-group/double]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: orc-double-axe
    base: breaks-as-two-handed-hafted
    name: "Orc Double Axe"
    tags: [item, weapon, held, exotic, two-handed, melee, double, weapon-familiarity/orc, weapon-group/axes, weapon-group/double]
    uses: 2
    settable-values: [size, uses]
    weight: 150
    cost: 6000
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: orc-double-axe-first-end
            name: "First end"
            die-count: 1
            die-sides: 8
            multiplier: 3
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: orc-double-axe-second-end
            name: "Second end"
            die-count: 1
            die-sides: 8
            multiplier: 3
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-orc-double-axe
    name: "Weapon Proficiency (Orc Double Axe)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: orc-double-axe
---

# Orc Double Axe

_Exotic two-handed melee weapon (double)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8/1d8 (Small 1d6/1d6)
- **Critical** x3
- **Type** Slashing
- **Cost** 60 gp
- **Weight** 15 lb.

^stats

An orc double axe is a double weapon. You can fight with it as if fighting with two weapons, but if you do, you incur all the normal attack penalties associated with fighting with two weapons, just as if you were using a one-handed weapon and a light weapon. A creature wielding an orc double axe in one hand can’t use it as a double weapon—only one end of the weapon can be used in any given round.
