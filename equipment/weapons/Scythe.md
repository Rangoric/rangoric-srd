---
srd-type: "weapon"
section: "Equipment"
table-name: "Scythe"
proficiency: "martial"
category: "two-handed"
cost-gp: 18
damage-small: "1d6"
damage-medium: "2d4"
critical: "x4"
weight-lb: 10
damage-type: "Piercing or slashing"
special: ["trip"]
status: draft
pi-review: scanned 2026-10-15
tags: [item, weapon-group/heavy-blades]
image: "[[rangoric-art/pictures/scythe.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: scythe
    base: breaks-as-two-handed-hafted
    name: "Scythe"
    tags: [item, weapon, held, martial, two-handed, melee, trip, weapon-group/heavy-blades]
    uses: 2
    settable-values: [size, uses]
    weight: 100
    cost: 1800
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: scythe-piercing
            name: "Piercing"
            die-count: 2
            die-sides: 4
            multiplier: 4
            damage-types: [piercing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: scythe-slashing
            name: "Slashing"
            die-count: 2
            die-sides: 4
            multiplier: 4
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-scythe
    name: "Weapon Proficiency (Scythe)"
    short-name: "Scythe"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: scythe
---

# Scythe

_Martial two-handed melee weapon (trip)_

![[rangoric-art/pictures/scythe.png|300]]

- **Damage** 2d4 (Small 1d6)
- **Critical** x4
- **Type** Piercing or slashing
- **Cost** 18 gp
- **Weight** 10 lb.

^stats

This weapon consists of a long wooden shaft with protruding handles and a sharp curved blade set at a right angle. Derived from a farm tool used to mow down crops, a scythe requires two hands to use, and is unwieldy but capable of inflicting grievous wounds. Its connotations as a symbol of death due to its association with reaping also make the scythe a particularly intimidating weapon. A scythe can be used to make trip attacks. If you are tripped during your own trip attempt, you can drop the scythe to avoid being tripped.

This weapon uses the two-handed hafted row of [[rangoric-srd/rules/Carrying, Movement, and Exploration#Breaking Items|Breaking Items]].
