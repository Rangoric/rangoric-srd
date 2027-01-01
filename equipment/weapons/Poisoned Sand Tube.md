---
srd-type: "weapon"
section: "Equipment"
table-name: "Poisoned Sand Tube"
proficiency: "martial"
category: "ranged"
cost-gp: 1
damage-small: "special"
damage-medium: "special"
weight-lb: 1
status: draft
pi-review: 2026-11-23
tags: [item, weapon-group/thrown, eastern]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: poisoned-sand-tube
    base: breaks-as-projectile-weapon
    name: "Poisoned Sand Tube"
    tags: [item, weapon, held, martial, weapon-group/thrown]
    settable-values: [size]
    weight: 10
    cost: 100
  - id: weapon-proficiency-poisoned-sand-tube
    name: "Weapon Proficiency (Poisoned Sand Tube)"
    short-name: "Poisoned Sand Tube"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: poisoned-sand-tube
---

# Poisoned Sand Tube

_Martial ranged weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** special
- **Cost** 1 gp
- **Weight** 1 lb.

^stats

Resembling a slender bamboo or metal scroll case, this tube is filled with fine sand that is soaked or coated with inhaled or contact [[rangoric-srd/rules/Afflictions#Poison|poison]]. When loaded with 3 doses of these types of poison, the wielder blows into the tube, dispersing the poisoned sand into her enemies' faces in a 15-foot cone. Each creature in the cone is affected as if afflicted with 1 dose of the [[rangoric-srd/rules/Afflictions#Poison|poison]]. Even when loaded with unpoisoned sand, the tube lets loose a powerful irritant, and it attacks the Fortitude of an opponent struck at +2; on a hit, it is [[rangoric-srd/rules/Special Abilities and Conditions#^dazzled|dazzled]] for 1 round. Once expended, the tube must be repacked before it can be used again. Repacking a tube requires a full action, or a standard action if the wielder has the [[rangoric-srd/feats/Rapid Reload|Rapid Reload]] feat.

This weapon uses the projectile row of [[rangoric-srd/rules/Carrying, Movement, and Exploration#Breaking Items|Breaking Items]].
