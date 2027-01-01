---
srd-type: "weapon"
section: "Equipment"
table-name: "Staff-Spear"
proficiency: "simple"
category: "two-handed"
cost-gp: 45
damage-small: "1d4/1d4"
damage-medium: "1d6/1d6"
critical: "x2"
weight-lb: 5
damage-type: "Bludgeoning or piercing"
special: ["double"]
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/double, weapon-group/spears]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: staff-spear
    base: breaks-as-two-handed-hafted
    name: "Staff-Spear"
    tags: [item, weapon, held, simple, two-handed, melee, double, weapon-group/double, weapon-group/spears]
    uses: 2
    settable-values: [size, uses]
    weight: 50
    cost: 4500
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: staff-spear-first-end
            name: "First end"
            die-count: 1
            die-sides: 6
            damage-types: [bludgeoning]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: staff-spear-second-end
            name: "Second end"
            die-count: 1
            die-sides: 6
            damage-types: [piercing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-staff-spear
    name: "Weapon Proficiency (Staff-Spear)"
    short-name: "Staff-Spear"
    tags: [proficiency, weapon-proficiency/simple]
    on: Proficient
    type: base
    magnitude: 1
    for: staff-spear
---

# Staff-Spear

_Simple two-handed melee weapon (double)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6/1d6 (Small 1d4/1d4)
- **Critical** x2
- **Type** Bludgeoning or piercing
- **Cost** 45 gp
- **Weight** 5 lb.

^stats

This weapon resembles a normal quarterstaff and can be used as such. However, pressing two switches on the handle causes spear-heads to spring forth at each end of the staff, either simultaneously or one at time.

Characters that coordinate the release of the spear head with a successful attack roll inflict a bonus of +1d6 damage. Retracting a spear head is a standard action that does not provoke an attack of opportunity, and users can retract both heads as a full action. The spearstaff may be used as a double weapon. Fighting with a spearstaff as a double weapon incurs all the normal penalties associated with fighting with two weapons as if the user was wielding a one-handed weapon and a light weapon.
