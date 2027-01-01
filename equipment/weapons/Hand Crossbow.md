---
srd-type: "weapon"
section: "Equipment"
table-name: "Crossbow, hand"
proficiency: "exotic"
category: "ranged"
cost-gp: 100
damage-small: "1d3"
damage-medium: "1d4"
critical: "19–20/x2"
range-ft: 30
weight-lb: 2
damage-type: "Piercing"
ammunition: ["[[rangoric-srd/equipment/weapons/Hand Crossbow Bolts|Hand Crossbow Bolts]]"]
status: draft
pi-review: scanned 2026-10-15
tags: [item, weapon-group/crossbows]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: hand-crossbow
    base: breaks-as-projectile-weapon
    name: "Hand Crossbow"
    tags: [item, weapon, held, exotic, ranged, projectile, weapon-group/crossbows, rapid-reload-type]
    settable-values: [size]
    takes-ammunition: ammunition-kind/crossbow-bolts
    weight: 20
    cost: 10000
    die-count: 1
    die-sides: 4
    threat: 2
    range: 30
    damage-types: [piercing]
    attack-query: query-weapon-ranged-attack
    damage-query: query-weapon-no-strength-damage
    decks:
      - id: loaded
        name: "Loaded"
        capacity:
          - tag: ammunition
            value: 1
      - id: actions
        name: "Actions"
        cards: [action-load-hand-crossbow]
  - id: action-load-hand-crossbow # a move action, free with Rapid Reload, and it provokes
    name: "Load"
    tags: [action, provokes]
    action-type: move
    quicker-query: query-load-quicker
    recoil:
      - load-rounds: 1
        prerequisites:
          - query: query-hands-full # the weapon's own hands, nothing else in the other
            maximum: 1
  - id: weapon-proficiency-hand-crossbow
    name: "Weapon Proficiency (Hand Crossbow)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: hand-crossbow
---

# Hand Crossbow

_Exotic ranged weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d4 (Small 1d3)
- **Critical** 19–20/x2
- **Type** Piercing
- **Range** 30 ft.
- **Cost** 100 gp
- **Weight** 2 lb.

^stats

You can draw a hand crossbow back by hand. Loading a hand crossbow is a move action that provokes attacks of opportunity. A hand crossbow fires standard crossbow bolts, like those used by light and heavy crossbows.

You can shoot, but not load, a hand crossbow with one hand at no penalty. You can shoot a hand crossbow with each hand, but you take a penalty on attack rolls as if attacking with two light weapons.
