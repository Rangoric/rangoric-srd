---
srd-type: "weapon"
section: "Equipment"
table-name: "Gae bolga"
proficiency: "martial"
category: "two-handed"
cost-gp: 20
damage-small: "1d6"
damage-medium: "1d8"
critical: "x3"
range-ft: 15
weight-lb: 10
damage-type: "Piercing"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/spears, weapon-group/thrown]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: gae-bolga
    base: breaks-as-two-handed-hafted
    name: "Gae Bolga"
    tags: [item, weapon, held, martial, two-handed, weapon-group/spears, weapon-group/thrown]
    uses: 2
    settable-values: [size, uses]
    weight: 100
    cost: 2000
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: gae-bolga-melee
            name: "Melee"
            tags: [melee]
            die-count: 1
            die-sides: 8
            multiplier: 3
            damage-types: [piercing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: gae-bolga-thrown
            name: "Thrown"
            tags: [ranged, thrown]
            die-count: 1
            die-sides: 8
            multiplier: 3
            range: 15
            damage-types: [piercing]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-gae-bolga
    name: "Weapon Proficiency (Gae Bolga)"
    short-name: "Gae Bolga"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: gae-bolga
---

# Gae Bolga

_Martial two-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** x3
- **Type** Piercing
- **Range** 15 ft.
- **Cost** 20 gp
- **Weight** 10 lb.

^stats

A heavy shortspear with a wickedly barbed head, the gae bolga is a feared weapon wielded by the mightiest warriors of certain barbarian tribes. When thrust into a wound, the barbs catch on the flesh and organs. When the spear is with-drawn, it tears the victim’s entrails out in a rather messy fashion.

If a critical hit is inflicted, the head imbeds into the wound. A character may remove it by making a successful Strength check with a DC equal to one-half the damage inflicted by the critical hit. When the gae bolga is removed, it inflicts an extra 2d4 points of damage. This damage may be halved if it is removed with a successful [[rangoric-srd/skills/Medicine|Medicine]] check (DC 15).
