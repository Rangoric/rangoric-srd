---
srd-type: "weapon"
section: "Equipment"
table-name: "Sword, double short"
proficiency: "exotic"
category: "two-handed"
cost-gp: 30
damage-small: "1d4/1d4"
damage-medium: "1d6/1d6"
critical: "19–20/x2"
weight-lb: 5
damage-type: "Piercing"
special: ["double"]
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/heavy-blades, weapon-group/double]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: double-short-sword
    base: breaks-as-two-handed-blade
    name: "Double Short Sword"
    tags: [item, weapon, held, exotic, two-handed, melee, finesse, double, weapon-group/heavy-blades, weapon-group/double]
    uses: 2
    settable-values: [size, uses]
    weight: 50
    cost: 3000
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: double-short-sword-first-end
            name: "First end"
            die-count: 1
            die-sides: 6
            threat: 2
            damage-types: [piercing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: double-short-sword-second-end
            name: "Second end"
            die-count: 1
            die-sides: 6
            threat: 2
            damage-types: [piercing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-double-short-sword
    name: "Weapon Proficiency (Double Short Sword)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: double-short-sword
---

# Double Short Sword

_Exotic two-handed melee weapon (double)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6/1d6 (Small 1d4/1d4)
- **Critical** 19–20/x2
- **Type** Piercing
- **Cost** 30 gp
- **Weight** 5 lb.

^stats

A double short sword is a double weapon. The wielder can fight with it as if fighting with two weapons, but if he does, all normal attack penalties are incurred. A creature wielding a double weapon in one hand can’t use it as a double weapon. However, a Medium-size creature proficient in the double short sword may wield it with two hands when using it as a double weapon. The Weapon Finesse feat may be used to apply its Dexterity modifier instead of its Strength modifier to attack rolls with both ends.
