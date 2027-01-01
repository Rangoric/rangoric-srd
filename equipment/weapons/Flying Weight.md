---
srd-type: "weapon"
section: "Equipment"
table-name: "Flying weight"
proficiency: "exotic"
category: "two-handed"
cost-gp: 5
damage-small: "1d4"
damage-medium: "1d6"
critical: "19–20/x2"
range-ft: 10
weight-lb: 1.5
damage-type: "Bludgeoning"
special: ["reach", "trip", "disarm"]
status: draft
pi-review: 2026-11-11
tags: [item, eastern, weapon-group/flails, weapon-group/thrown]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: flying-weight
    base: breaks-as-rope-weapon
    name: "Flying Weight"
    tags: [item, weapon, held, exotic, two-handed, finesse, reach, reach-adjacent, trip, disarm, weapon-group/flails, weapon-group/thrown]
    uses: 2
    settable-values: [size, uses]
    weight: 15
    cost: 500
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: flying-weight-melee
            name: "Melee"
            tags: [melee]
            die-count: 1
            die-sides: 6
            threat: 2
            reach: 15
            damage-types: [bludgeoning]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: flying-weight-thrown
            name: "Thrown"
            tags: [ranged, thrown]
            die-count: 1
            die-sides: 6
            threat: 2
            range: 10
            damage-types: [bludgeoning]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-flying-weight
    name: "Weapon Proficiency (Flying Weight)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: flying-weight
---

# Flying Weight

_Exotic two-handed melee weapon (reach, trip, disarm)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6 (Small 1d4)
- **Critical** 19–20/x2
- **Type** Bludgeoning
- **Range** 10 ft.
- **Cost** 5 gp
- **Weight** 1-1/2 lb.

^stats

(_Shuang Tao Fei Chui_): The flying weight is an oval or conical, egg-sized metal weight attached at the end of a cord of up to 15 feet in length. The flying weight is spun in the air and twirled around various parts of the body to gain tremendous momentum. The flying weight is a reach weapon that can strike opponents up to 15 feet away. Unlike other reach weapons, the weight can also strike at adjacent foes. The wielder makes trip and disarm attacks at a +1 bonus with a flying weight, and if tripped during a trip attempt, he can drop it to avoid being tripped. Characters may use the Weapon Finesse feat to add Dexterity instead of Strength modifiers to attack rolls with a flying weight.

Wandering monks and clerics sometimes carry specially constructed aspergillums that double as flying weights. When filled with holy water, these become devastating weapons against the undead. Another variation on the flying weight is to replace the round weight with a longer, narrower pointed one. This “rope javelin” changes the weapon type to “piercing” but decreases the damage to 1d6. A flying weight also makes a good impromptu grapple, giving its user a +1 circumstance bonus to [[rangoric-srd/skills/Athletics|Athletics]] checks when used to scale walls and other structures.
