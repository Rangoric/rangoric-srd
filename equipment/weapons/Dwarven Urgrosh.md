---
srd-type: "weapon"
section: "Equipment"
table-name: "Urgrosh, dwarven"
proficiency: "exotic"
category: "two-handed"
cost-gp: 50
damage-small: "1d6/1d4"
damage-medium: "1d8/1d6"
critical: "x3"
weight-lb: 12
damage-type: "Slashing or piercing"
special: ["double", "brace"]
status: draft
pi-review: scanned 2026-10-15
tags: [item, weapon-group/double]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: dwarven-urgrosh
    base: breaks-as-two-handed-hafted
    name: "Dwarven Urgrosh"
    tags: [item, weapon, held, exotic, two-handed, melee, double, brace, weapon-familiarity/dwarven, weapon-group/double]
    uses: 2
    settable-values: [size, uses]
    weight: 120
    cost: 5000
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: dwarven-urgrosh-first-end
            name: "First end"
            die-count: 1
            die-sides: 8
            multiplier: 3
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: dwarven-urgrosh-second-end
            name: "Second end"
            die-count: 1
            die-sides: 6
            multiplier: 3
            damage-types: [piercing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-dwarven-urgrosh
    name: "Weapon Proficiency (Dwarven Urgrosh)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: dwarven-urgrosh
---

# Dwarven Urgrosh

_Exotic two-handed melee weapon (double, brace)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8/1d6 (Small 1d6/1d4)
- **Critical** x3
- **Type** Slashing or piercing
- **Cost** 50 gp
- **Weight** 12 lb.

^stats

A dwarven urgrosh is a double weapon. You can fight with it as if fighting with two weapons, but if you do, you incur all the normal attack penalties associated with fighting with two weapons, just as if you were using a one-handed weapon and a light weapon. The urgrosh’s axe head is a slashing weapon that deals 1d8 points of damage. Its spear head is a piercing weapon that deals 1d6 points of damage. You can use either head as the primary weapon. The other is the off-hand weapon. A creature wielding a dwarven urgrosh in one hand can’t use it as a double weapon—only one end of the weapon can be used in any given round.

If you use a ready action to set an urgrosh against a charge, you deal double damage if you score a hit against a charging character. If you use an urgrosh against a charging character, the spear head is the part of the weapon that deals damage.

Dwarves treat dwarven urgroshes as martial weapons.
