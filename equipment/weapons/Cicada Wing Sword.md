---
srd-type: "weapon"
section: "Equipment"
table-name: "Sword, cicada wing"
proficiency: "exotic"
category: "two-handed"
cost-gp: 120
damage-small: "1d4/1d4"
damage-medium: "1d6/1d6"
critical: "19–20/x2"
weight-lb: 10
damage-type: "Slashing"
special: ["double"]
status: draft
pi-review: 2026-11-11
tags: [item, eastern, weapon-group/heavy-blades, weapon-group/double]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: cicada-wing-sword
    base: breaks-as-two-handed-blade
    name: "Cicada Wing Sword"
    tags: [item, weapon, held, exotic, two-handed, melee, double, weapon-group/heavy-blades, weapon-group/double]
    uses: 2
    settable-values: [size, uses]
    weight: 100
    cost: 12000
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: cicada-wing-sword-first-end
            name: "First end"
            die-count: 1
            die-sides: 6
            threat: 2
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: cicada-wing-sword-second-end
            name: "Second end"
            die-count: 1
            die-sides: 6
            threat: 2
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-cicada-wing-sword
    name: "Weapon Proficiency (Cicada Wing Sword)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: cicada-wing-sword
---

# Cicada Wing Sword

_Exotic two-handed melee weapon (double)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6/1d6 (Small 1d4/1d4)
- **Critical** 19–20/x2
- **Type** Slashing
- **Cost** 120 gp
- **Weight** 10 lb.

^stats

(_Chan Zi Dao_): Also called a butterfly wing sword, the cicada wing sword is a two-foot iron bar with a short, single-edged sword blade at each end, and two sharp crescent-shaped hand guards affixed to the bar. A cicada wing sword is a double weapon, and may be used as if fighting with two weapons, but doing so incurs all of the normal attack penalties associated with fighting with two weapons (although the off-hand weapon is considered light). A creature using a cicada wing sword in one hand cannot use it as a double weapon.
