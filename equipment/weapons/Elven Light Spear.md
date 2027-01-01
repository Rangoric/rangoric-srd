---
srd-type: "weapon"
section: "Equipment"
table-name: "Spear, elven light"
proficiency: "exotic"
category: "one-handed"
cost-gp: 15
damage-small: "1d6"
damage-medium: "1d8"
critical: "x2"
range-ft: 20
weight-lb: 4
damage-type: "Piercing"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/spears, weapon-group/thrown]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: elven-light-spear
    base: breaks-as-one-handed-hafted
    name: "Elven Light Spear"
    tags: [item, weapon, held, exotic, one-handed, finesse, elf-paragon-focus-weapon, weapon-familiarity/elven, weapon-group/spears, weapon-group/thrown]
    settable-values: [size, uses]
    weight: 40
    cost: 1500
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: elven-light-spear-melee
            name: "Melee"
            tags: [melee]
            die-count: 1
            die-sides: 8
            damage-types: [piercing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: elven-light-spear-thrown
            name: "Thrown"
            tags: [ranged, thrown]
            die-count: 1
            die-sides: 8
            range: 20
            damage-types: [piercing]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-elven-light-spear
    name: "Weapon Proficiency (Elven Light Spear)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: elven-light-spear
---

# Elven Light Spear

_Exotic one-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** x2
- **Type** Piercing
- **Range** 20 ft.
- **Cost** 15 gp
- **Weight** 4 lb.

^stats

Essentially a shortspear with a longer, thinner blade, the elven light spear is quick and deadly in the hands of a skilled wielder. Those not trained in its use find it unbalanced and encumbering. Experts favor this weapon because they can wield it effectively and yet carry a shield in their off-hand. Martial artists and monks can wield light elven spears in their off-hands as if they were light weapons.

If the wielder readies an action to set this spear against a charge, double damage is dealt on a successful hit against a charging creature. The Weapon Finesse feat may be used to apply a Dexterity modifier instead of a Strength modifier to attack rolls with this weapon.
