---
srd-type: "weapon"
section: "Equipment"
table-name: "Stones, stun (20)"
category: "ammunition"
cost-gp: 1
damage-small: "1d4"
damage-medium: "1d4"
critical: "x2"
range-note: "–10 ft."
weight-lb: 5
damage-type: "Bludgeoning"
quantity: 20
status: draft
pi-review: 2026-11-11
tags: [item]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: stun-stones
    name: "Stun Stones"
    tags: [item, weapon, ammunition, ammunition-kind/sling-bullets]
    settable-values: [size, material, alignment]
    weight: 50
    weight-per: 20
    cost: 100
    scalars:
      - id: quantity
        start: 20
    effects:
      - on: Deals Nonlethal # a sling shot made with these deals only nonlethal damage
        type: base
        magnitude: 1
        for: self
---

# Stun Stones

_Ammunition (20)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d4
- **Critical** x2
- **Type** Bludgeoning
- **Range** –10 ft.
- **Cost** 1 gp
- **Weight** 5 lb.

^stats

Typically, sling stones are made of baked clay and are designed to injure or kill. However, some cultures use specialized weighted stones made from soft, unbaked clay designed to stun. This is particularly valuable when the victim needs to be taken alive, and as a result slavers in particular favor this ammunition. Wet clay is more limited in range (40 ft range increment instead of 50), but deals only nonlethal damage. On a critical hit, damage is doubled as normal, and the blow attacks the victim’s Fortitude, its attack bonus the attacker’s base ranged attack bonus; on a hit, it is [[rangoric-srd/rules/Special Abilities and Conditions#^stunned|stunned]] for one round.
