---
srd-type: "weapon"
section: "Equipment"
table-name: "Fighting Fan"
proficiency: "exotic"
category: "light"
cost-gp: 5
damage-small: "1d3"
damage-medium: "1d4"
critical: "x3"
damage-type: "Slashing or piercing"
special: ["distracting", "monk"]
status: draft
pi-review: 2026-11-23
tags: [item, weapon-group/close, weapon-group/monk, eastern]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: fighting-fan
    base: breaks-as-light-metal-hafted
    name: "Fighting Fan"
    tags: [item, weapon, held, exotic, light-weapon, melee, distracting, monk, weapon-group/close, weapon-group/monk]
    settable-values: [size, uses]
    cost: 500
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: fighting-fan-slashing
            name: "Slashing"
            die-count: 1
            die-sides: 4
            multiplier: 3
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: fighting-fan-piercing
            name: "Piercing"
            die-count: 1
            die-sides: 4
            multiplier: 3
            damage-types: [piercing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-fighting-fan
    name: "Weapon Proficiency (Fighting Fan)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: fighting-fan
---

# Fighting Fan

_Exotic light melee weapon (distracting, monk)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d4 (Small 1d3)
- **Critical** x3
- **Type** Slashing or piercing
- **Cost** 5 gp
- **Weight** —

^stats

Made to resemble a courtier's fan, this device consists of silk paper stretched and folded over a folding frame of hardened steel. Folding fans are typically wielded in pairs using a technique that distracts the opponent. The fans sport sharp tips, which can be [[rangoric-srd/rules/Afflictions#Poison|poisoned]].

A fighting fan is a [[rangoric-srd/equipment/Equipment Weapons#^weapon-distracting|distracting]] weapon. A fighting fan is a special [[rangoric-srd/classes/Monk|monk]] weapon.
