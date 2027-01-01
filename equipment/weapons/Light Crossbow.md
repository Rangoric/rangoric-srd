---
srd-type: "weapon"
section: "Equipment"
table-name: "Crossbow, light"
proficiency: "simple"
category: "ranged"
cost-gp: 35
damage-small: "1d6"
damage-medium: "1d8"
critical: "19–20/x2"
range-ft: 80
weight-lb: 4
damage-type: "Piercing"
ammunition: ["[[rangoric-srd/equipment/weapons/Crossbow Bolts|Crossbow Bolts]]"]
status: draft
pi-review: scanned 2026-10-15
tags: [item, weapon-group/crossbows]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: light-crossbow
    base: breaks-as-projectile-weapon
    name: "Light Crossbow"
    tags: [item, weapon, held, simple, ranged, projectile, weapon-group/crossbows, rapid-reload-type]
    uses: 2
    settable-values: [size]
    takes-ammunition: ammunition-kind/crossbow-bolts
    weight: 40
    cost: 3500
    die-count: 1
    die-sides: 8
    threat: 2
    range: 80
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
        cards: [action-load-light-crossbow]
  - id: action-load-light-crossbow # a move action, free with Rapid Reload, and it provokes
    name: "Load"
    tags: [action, provokes]
    action-type: move
    quicker-query: query-load-quicker
    recoil:
      - load-rounds: 1
        prerequisites:
          - query: query-hands-full # the weapon's own hands, nothing else in the other
            maximum: 2
  - id: weapon-proficiency-light-crossbow
    name: "Weapon Proficiency (Light Crossbow)"
    short-name: "Light Crossbow"
    tags: [proficiency, weapon-proficiency/simple]
    on: Proficient
    type: base
    magnitude: 1
    for: light-crossbow
---

# Light Crossbow

_Simple ranged weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** 19–20/x2
- **Type** Piercing
- **Range** 80 ft.
- **Cost** 35 gp
- **Weight** 4 lb.

^stats

You draw a light crossbow back by pulling a lever. Loading a light crossbow is a move action that provokes attacks of opportunity.

Normally, operating a light crossbow requires two hands. However, you can shoot, but not load, a light crossbow with one hand at a –2 penalty on attack rolls. You can shoot a light crossbow with each hand, but you take a penalty on attack rolls as if attacking with two light weapons. This penalty is cumulative with the penalty for one-handed firing.
