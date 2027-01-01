---
srd-type: "weapon"
section: "Equipment"
table-name: "Lasso"
proficiency: "exotic"
category: "ranged"
cost-gp: 0.1
weight-lb: 5
status: draft
pi-review: 2026-11-23
tags: [item, weapon-group/thrown]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: lasso
    base: breaks-as-rope-weapon
    name: "Lasso"
    tags: [item, weapon, held, exotic, ranged, thrown, entangles, weapon-group/thrown] # a hit entangles as a net does
    settable-values: [size]
    weight: 50
    cost: 10
    attack-query: query-weapon-ranged-attack
    defense: query-ac-touch
    effects:
      - on: Entangle Escape DC # Escape Artist DC 15, Strength DC 23 to break it
        type: base
        magnitude: 15
        for: self
      - on: Entangle Burst DC
        type: base
        magnitude: 23
        for: self
  - id: weapon-proficiency-lasso
    name: "Weapon Proficiency (Lasso)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: lasso
---

# Lasso

_Exotic ranged weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Cost** 1 sp
- **Weight** 5 lb.

^stats

This thrown weapon is a length of rope with a simple open knot on one end that allows you to entangle a foe like you would using a [[rangoric-srd/equipment/weapons/Net|net]]. The DC to cast a spell while entangled with a lasso is 10 + the spell level being cast. An entangled creature can slip free with a DC 15 [[rangoric-srd/skills/Escape Artist|Escape Artist]] check as a full action. The lasso has 2 hit points and AC 10. It requires a DC 23 Strength check to break it. On a successful hit, the lasso tightens; to use it again you must spend a standard action sliding the knot to enlarge the loop.
