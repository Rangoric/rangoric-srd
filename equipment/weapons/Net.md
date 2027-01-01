---
srd-type: "weapon"
section: "Equipment"
table-name: "Net"
proficiency: "exotic"
category: "ranged"
cost-gp: 20
range-ft: 10
weight-lb: 6
status: draft
pi-review: scanned 2026-10-15
tags: [item, weapon-group/thrown]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: net
    base: breaks-as-rope-weapon
    name: "Net"
    tags: [item, weapon, held, exotic, ranged, thrown, entangles, weapon-group/thrown] # a hit entangles the target
    settable-values: [size]
    hit-points: 5
    weight: 60
    cost: 2000
    range: 10
    range-max: 10
    attack-query: query-weapon-ranged-attack
    defense: query-ac-touch
    effects:
      - on: Entangle Escape DC # Escape Artist DC 20, Strength DC 25 to burst it
        type: base
        magnitude: 20
        for: self
      - on: Entangle Burst DC
        type: base
        magnitude: 25
        for: self
  - id: weapon-proficiency-net
    name: "Weapon Proficiency (Net)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: net
  - id: query-weapon-entangles # 1 for an attack whose hit entangles its target (a net, lasso, snag net or dueling cloak)
    name: "Entangles"
    tags: [query]
    steps:
      - count-subject-tags: entangles
  - id: query-weapon-entangle-escape-dc # the Escape Artist DC to slip free of what this attack entangles with
    name: "Entangle Escape DC"
    tags: [query]
    steps:
      - add-value: Entangle Escape DC
        best-of: [base]
  - id: query-weapon-entangle-burst-dc # the Strength DC to burst or break what this attack entangles with
    name: "Entangle Burst DC"
    tags: [query]
    steps:
      - add-value: Entangle Burst DC
        best-of: [base]
  - id: query-weapon-entangle-hit-points # the hit points of what this attack entangles with
    name: "Entangle Hit Points"
    tags: [query]
    steps:
      - add-query: query-item-hit-points
---

# Net

_Exotic ranged weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Range** 10 ft.
- **Cost** 20 gp
- **Weight** 6 lb.

^stats

A net is used to entangle enemies. When you throw a net, you make a ranged touch attack against your target. A net’s maximum range is 10 feet. If you hit, the target is entangled. An entangled creature takes a –2 penalty on attack rolls and a –4 penalty on Dexterity, can move at only half speed, and cannot charge or run. If you control the trailing rope by succeeding on an opposed Strength check while holding it, the entangled creature can move only within the limits that the rope allows. If the entangled creature attempts to cast a spell, it must make a DC 15 Concentration check or be unable to cast the spell. ^net

An entangled creature can escape with a DC 20 Escape Artist check (a full action). The net has 5 hit points and can be burst with a DC 25 Strength check (also a full action).

A net is useful only against creatures within one size category of you.

A net must be folded to be thrown effectively. The first time you throw your net in a fight, you make a normal ranged touch attack roll. After the net is unfolded, you take a –4 penalty on attack rolls with it. It takes 2 rounds for a proficient user to fold a net and twice that long for a nonproficient one to do so.
