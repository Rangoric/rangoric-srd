---
srd-type: "weapon"
section: "Equipment"
table-name: "Helmet, dwarven boulder"
aliases:
  - "Helmet, Dwarven Boulder"
proficiency: "exotic"
category: "light"
cost-gp: 20
damage-small: "1d3"
damage-medium: "1d4"
critical: "x2"
weight-lb: 10
damage-type: "Bludgeoning"
armor-row:
  table-name: "Helmet, dwarven boulder"
  category: "extra"
  cost-gp: 20
  spell-failure: "+20%"
  weight-lb: 10
  weight-adds: true
status: draft
pi-review: 2026-11-22
tags: [item, weapon-group/close]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: dwarven-boulder-helmet
    base: breaks-as-light-metal-hafted
    name: "Dwarven Boulder Helmet"
    tags: [item, weapon, head, exotic, light-weapon, melee, weapon-familiarity/dwarven, weapon-group/close]
    settable-values: [size]
    weight: 100
    cost: 2000
    die-count: 1
    die-sides: 4
    damage-types: [bludgeoning]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-dwarven-boulder-helmet
    name: "Weapon Proficiency (Dwarven Boulder Helmet)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: dwarven-boulder-helmet
---

# Dwarven Boulder Helmet

_Exotic light melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d4 (Small 1d3)
- **Critical** x2
- **Type** Bludgeoning
- **Cost** 20 gp
- **Weight** 10 lb.

^stats

This heavy, reinforced helmet can be used to make melee attacks. The wearer may also use the helmet when attempting [[rangoric-srd/combat/Combat Maneuvers#Bull Rush|bull rush]] maneuvers, granting a +2 circumstance bonus on the check, but after completing the maneuver (whether successful or not), the wearer is [[rangoric-srd/rules/Special Abilities and Conditions#^staggered|staggered]] until the end of his next turn. In addition, the helmet grants a +2 circumstance bonus to the wearer's AC against critical hit confirmation rolls. A dwarven boulder helmet adds 20% to the wearer's [[rangoric-srd/equipment/Equipment Armor#^arcane-spell-failure|arcane spell failure]] chance. It occupies the head slot and is made of metal, not stone, meaning that it can be crafted from unusual materials as a metal weapon. A dwarven boulder helmet can be enchanted as a weapon (not as armor, despite providing some protection).

This weapon uses the light metal-hafted row of [[rangoric-srd/rules/Carrying, Movement, and Exploration#Breaking Items|Breaking Items]].
