---
srd-type: "weapon"
section: "Equipment"
table-name: "Battle Aspergillum"
proficiency: "simple"
category: "light"
cost-gp: 5
damage-small: "1d4"
damage-medium: "1d6"
critical: "x2"
weight-lb: 4
damage-type: "Bludgeoning"
status: draft
pi-review: 2026-11-23
tags: [item, weapon-group/hammers]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: battle-aspergillum
    base: breaks-as-light-hafted
    name: "Battle Aspergillum"
    tags: [item, weapon, held, simple, light-weapon, melee, weapon-group/hammers]
    settable-values: [size, uses]
    weight: 40
    cost: 500
    die-count: 1
    die-sides: 6
    damage-types: [bludgeoning]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-battle-aspergillum
    name: "Weapon Proficiency (Battle Aspergillum)"
    short-name: "Battle Aspergillum"
    tags: [proficiency, weapon-proficiency/simple]
    on: Proficient
    type: base
    magnitude: 1
    for: battle-aspergillum
---

# Battle Aspergillum

_Simple light melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6 (Small 1d4)
- **Critical** x2
- **Type** Bludgeoning
- **Cost** 5 gp
- **Weight** 4 lb.

^stats

Named for the common aspergillum, a mace-like tool used by priests to sprinkle holy water, this [[rangoric-srd/equipment/weapons/Light Mace|light mace]] has a hollow head and a metal plug to fit the hollow's neck. When the mace strikes a creature, holy water sprinkles out through tiny holes throughout the weapon's head; creatures subject to damage from holy water take 1 point of damage in addition to the normal effect of being struck by the mace (a nonmagical aspergillum can deal holy water damage to an incorporeal creature in this manner, even if the mace itself deals no damage). After 5 hits, the battle aspergillum is empty and needs to be refilled. Filling it with [[rangoric-srd/equipment/gear/Holy Water|holy water]] is a standard action that provokes an [[rangoric-srd/combat/Combat Initiative and Attacks of Opportunity|attack of opportunity]] (like drinking a potion). A filled aspergillum is normally carried upright, otherwise the holy water leaks out as the weapon moves.
