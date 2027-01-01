---
srd-type: "weapon"
section: "Equipment"
table-name: "Dagger, triple-bladed"
proficiency: "exotic"
category: "light"
cost-gp: 45
damage-small: "1d4"
damage-medium: "1d6"
critical: "18–20/x2"
weight-lb: 3
damage-type: "Piercing or slashing"
special: ["disarm"]
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/light-blades]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: triple-bladed-dagger
    base: breaks-as-light-blade
    name: "Triple-Bladed Dagger"
    tags: [item, weapon, held, exotic, light-weapon, melee, disarm, weapon-group/light-blades]
    settable-values: [size, uses]
    weight: 30
    cost: 4500
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: triple-bladed-dagger-piercing
            name: "Piercing"
            die-count: 1
            die-sides: 6
            threat: 3
            damage-types: [piercing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: triple-bladed-dagger-slashing
            name: "Slashing"
            die-count: 1
            die-sides: 6
            threat: 3
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-triple-bladed-dagger
    name: "Weapon Proficiency (Triple-Bladed Dagger)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: triple-bladed-dagger
---

# Triple-Bladed Dagger

_Exotic light melee weapon (disarm)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6 (Small 1d4)
- **Critical** 18–20/x2
- **Type** Piercing or slashing
- **Cost** 45 gp
- **Weight** 3 lb.

^stats

This weapon is favored by duelists as an off-hand parrying weapon. To all appearances, this is a normal main gauche with a broad quillion for parrying. A release catch in the hilt allows the blade to separate into three parts, forming a tridentlike weapon that can be more efficiently used for trapping an opponent’s weapon. If the opened dagger is used to disarm an opponent, the wielder receives a +3 bonus on the [[rangoric-srd/combat/Combat Maneuvers#Disarm|combat maneuver check]].
