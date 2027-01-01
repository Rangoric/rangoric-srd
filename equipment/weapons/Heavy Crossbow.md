---
srd-type: "weapon"
section: "Equipment"
table-name: "Crossbow, heavy"
proficiency: "simple"
category: "ranged"
cost-gp: 50
damage-small: "1d8"
damage-medium: "1d10"
critical: "19–20/x2"
range-ft: 120
weight-lb: 8
damage-type: "Piercing"
ammunition: ["[[rangoric-srd/equipment/weapons/Crossbow Bolts|Crossbow Bolts]]"]
status: draft
pi-review: scanned 2026-10-15
tags: [item, weapon-group/crossbows]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: heavy-crossbow
    base: breaks-as-projectile-weapon
    name: "Heavy Crossbow"
    tags: [item, weapon, held, simple, ranged, projectile, weapon-group/crossbows, rapid-reload-type]
    uses: 2
    settable-values: [size]
    takes-ammunition: ammunition-kind/crossbow-bolts
    weight: 80
    cost: 5000
    die-count: 1
    die-sides: 10
    threat: 2
    range: 120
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
        cards: [action-load-heavy-crossbow]
  - id: action-load-heavy-crossbow # a full action, a move action with Rapid Reload, and it provokes
    name: "Load"
    tags: [action, provokes]
    action-type: full
    quicker-query: query-load-heavy-crossbow-quicker
    recoil:
      - load-rounds: 1
        prerequisites:
          - query: query-hands-full # the weapon's own hands, nothing else in the other
            maximum: 2
  - id: query-load-heavy-crossbow-quicker # Rapid Reload takes a heavy crossbow from a full action to a move action, two steps
    name: "Load Heavy Crossbow Quicker"
    tags: [query]
    steps:
      - add-query: query-load-quicker
      - multiply: 2
  - id: weapon-proficiency-heavy-crossbow
    name: "Weapon Proficiency (Heavy Crossbow)"
    short-name: "Heavy Crossbow"
    tags: [proficiency, weapon-proficiency/simple]
    on: Proficient
    type: base
    magnitude: 1
    for: heavy-crossbow
---

# Heavy Crossbow

_Simple ranged weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d10 (Small 1d8)
- **Critical** 19–20/x2
- **Type** Piercing
- **Range** 120 ft.
- **Cost** 50 gp
- **Weight** 8 lb.

^stats

You draw a heavy crossbow back by turning a small winch. Loading a heavy crossbow is a full action that provokes attacks of opportunity.

Normally, operating a heavy crossbow requires two hands. However, you can shoot, but not load, a heavy crossbow with one hand at a –4 penalty on attack rolls. You can shoot a heavy crossbow with each hand, but you take a penalty on attack rolls as if attacking with two one-handed weapons. This penalty is cumulative with the penalty for one-handed firing.
