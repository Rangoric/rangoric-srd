---
srd-type: "weapon"
section: "Equipment"
table-name: "Snag net"
proficiency: "exotic"
category: "ranged"
cost-gp: 30
range-ft: 10
weight-lb: 10
damage-type: "Piercing"
special: ["trip"]
status: draft
pi-review: 2026-11-21
tags: [item, weapon-group/thrown]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: snag-net
    base: breaks-as-rope-weapon
    name: "Snag Net"
    tags: [item, weapon, held, exotic, ranged, thrown, trip, entangles, weapon-group/thrown] # a hit entangles as a net does
    settable-values: [size]
    hit-points: 5
    weight: 100
    cost: 3000
    range: 10
    attack-query: query-weapon-ranged-attack
    defense: query-ac-touch
    effects:
      - on: Entangle Escape DC # Escape Artist DC 22; otherwise a net's: Strength DC 25
        type: base
        magnitude: 22
        for: self
      - on: Entangle Burst DC
        type: base
        magnitude: 25
        for: self
  - id: weapon-proficiency-snag-net
    name: "Weapon Proficiency (Snag Net)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: snag-net
---

# Snag Net

_Exotic ranged weapon (trip)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Type** Piercing
- **Range** 10 ft.
- **Cost** 30 gp
- **Weight** 10 lb.

^stats

This short, wide net is covered in barbed loops and slipknots. It works like a typical [[rangoric-srd/equipment/weapons/Net|net]] exotic weapon, except it has the trip weapon special feature. If you [[rangoric-srd/rules/Special Abilities and Conditions#^entangled|entangle]] an opponent and hold the trailing rope, on your turn in place of a melee attack you may make a [[rangoric-srd/combat/Combat Maneuvers#Trip|trip]] combat maneuver check against that opponent; if you succeed, you may trip the opponent or deal 1 point of piercing damage to the opponent. The [[rangoric-srd/rules/Concentration (Check)|concentration]] DC to cast while entangled in a snag net is 17 + the spell's level. The [[rangoric-srd/skills/Escape Artist|Escape Artist]] DC to escape a snag net is 22.
