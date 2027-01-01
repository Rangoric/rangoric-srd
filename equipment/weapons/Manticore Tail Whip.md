---
srd-type: "weapon"
section: "Equipment"
table-name: "Whip, manticore tail"
proficiency: "exotic"
category: "one-handed"
cost-gp: 50
damage-small: "1d3 + poison"
damage-medium: "1d3 + poison"
critical: "19–20/x2"
range-note: "10 ft. (max)"
weight-lb: 2
damage-type: "Slashing"
special: ["reach", "disarm", "trip"]
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/flails]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: manticore-tail-whip
    base: breaks-as-leather-weapon
    name: "Manticore Tail Whip"
    tags: [item, weapon, held, exotic, one-handed, melee, reach, disarm, trip, weapon-group/flails]
    settable-values: [size, uses]
    weight: 20
    cost: 5000
    die-count: 1
    die-sides: 3
    threat: 2
    reach: 10
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-manticore-tail-whip
    name: "Weapon Proficiency (Manticore Tail Whip)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: manticore-tail-whip
---

# Manticore Tail Whip

_Exotic one-handed melee weapon (reach, disarm, trip)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d3 + poison
- **Critical** 19–20/x2
- **Type** Slashing
- **Range** 10 ft. (max)
- **Cost** 50 gp
- **Weight** 2 lb.

^stats

The manticore tail is an unusual whip that ends in a leather cocoon with long hooked needles protruding from the tip, giving it an appearance similar to the tail of the legendary manticore. This cocoon hides a deadly secret, for it is a reservoir for poison. Centrifugal force generated when the whip is spun overhead pushes the poison slowly through the narrow, hollow needles at the tip, which is then delivered to the victim’s blood stream upon a successful strike by the hooks. The needles are designed such that the poison can only run through them if sufficient force is applied, so the manticore tail does not leak when it is not in use. The leather reservoir is firm enough that it is difficult to squeeze the poison out by hand. Unlike the whip the manticore tail causes real damage. It can be used to make trip attacks and to disarm your opponent.
