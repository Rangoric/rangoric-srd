---
srd-type: "weapon"
section: "Equipment"
table-name: "Degger"
proficiency: "exotic"
category: "light"
cost-gp: 4
damage-small: "1d4"
damage-medium: "1d6"
critical: "19–20/x2"
weight-lb: 2
damage-type: "Piercing"
special: ["disarm"]
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/light-blades]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: deggar
    base: breaks-as-light-blade
    name: "Deggar"
    tags: [item, weapon, held, exotic, light-weapon, melee, disarm, weapon-group/light-blades]
    settable-values: [size, uses]
    weight: 20
    cost: 400
    die-count: 1
    die-sides: 6
    threat: 2
    damage-types: [piercing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-deggar
    name: "Weapon Proficiency (Deggar)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: deggar
---

# Deggar

_Exotic light melee weapon (disarm)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6 (Small 1d4)
- **Critical** 19–20/x2
- **Type** Piercing
- **Cost** 4 gp
- **Weight** 2 lb.

^stats

The deggar is a two-bladed knife that is useful for quickly cutting ropes, skinning fish, and disarming opponents. The two blades are slightly angled in the pommel and offset to create a small opening in which blades can be trapped momentarily. A proficient user that attempts to disarm an opponent with a deggar gains a +2 circumstance bonus to the attempt. In addition, because of its strange construction, a deggar’s wielder gains a +2 circumstance bonus on any attempts to avoid being disarmed.

Part of the training with a deggar is learning to catch weapons in the space between the two blades. As a result, if the character wielding the deggar readies an action he may attempt to disarm any opponent that attacks him as an attack of opportunity. This does not provoke an attack of opportunity, although a normal disarm attempt still does.
