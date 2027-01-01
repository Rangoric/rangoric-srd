---
srd-type: "weapon"
section: "Equipment"
table-name: "Sawtooth Sabre"
proficiency: "exotic"
category: "one-handed"
cost-gp: 35
damage-small: "1d6"
damage-medium: "1d8"
critical: "19–20/x2"
weight-lb: 2
damage-type: "Slashing"
status: draft
pi-review: 2026-11-23
tags: [item, weapon-group/heavy-blades]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: sawtooth-sabre
    base: breaks-as-one-handed-blade
    name: "Sawtooth Sabre"
    tags: [item, weapon, held, one-handed, melee, weapon-group/heavy-blades]
    settable-values: [size, uses]
    weight: 20
    cost: 3500
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: sawtooth-sabre-exotic
            name: "Exotic"
            tags: [exotic]
            die-count: 1
            die-sides: 8
            threat: 2
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: sawtooth-sabre-martial
            name: "Martial"
            tags: [martial]
            counts-as: longsword
            die-count: 1
            die-sides: 8
            threat: 2
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-sawtooth-sabre
    name: "Weapon Proficiency (Sawtooth Sabre)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: sawtooth-sabre
---

# Sawtooth Sabre

_Exotic one-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** 19–20/x2
- **Type** Slashing
- **Cost** 35 gp
- **Weight** 2 lb.

^stats

The signature weapon of certain assassin cults, the sawtooth sabre is a cruelly efficient weapon. You may use a sawtooth sabre as a Martial Weapon (in which case it functions identically to a [[rangoric-srd/equipment/weapons/Longsword|longsword]]). If you have the [[rangoric-srd/feats/Exotic Weapon Proficiency|Exotic Weapon Proficiency]] (sawtooth sabre) feat, for the purpose of two-weapon fighting you can treat it as a light melee weapon; for all other purposes it is a one-handed melee weapon.
