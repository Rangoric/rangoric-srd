---
srd-type: "weapon"
section: "Equipment"
table-name: "Bolas bolt"
proficiency: "exotic"
category: "ammunition"
cost-gp: 20
weight-lb: 4
used-with: "slaver's crossbows"
status: draft
pi-review: 2026-11-16
tags: [item]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: bolas-bolts
    name: "Bolas Bolts"
    tags: [item, weapon, ammunition, ammunition-kind/bolas-bolts]
    settable-values: [size, material, alignment]
    weight: 40
    weight-per: 1
    cost: 2000
    scalars:
      - id: quantity
        start: 1
---

# Bolas Bolts

_Ammunition for slaver's crossbows_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Cost** 20 gp
- **Weight** 4 lb.

^stats

Bolas bolts are bolas-like projectiles used as ammunition for slaver's crossbows. If you hit a target with a bolas bolt fired from a slaver's crossbow, attempt a [[rangoric-srd/combat/Combat Maneuvers#Trip|trip combat maneuver]] against your target (don't add your Strength bonus when attempting the combat maneuver check). You can't be tripped during your own trip attempt when using a bolas bolt.

On a critical hit, instead of dealing extra damage, the bolas bolt ensnares its target. Your target is [[rangoric-srd/rules/Special Abilities and Conditions#^entangled|entangled]] until it or an ally succeeds at a DC 15 Strength check to break the bolas cords. A [[rangoric-srd/equipment/weapons/Light Slaver's Crossbow|light slaver's crossbow]] can entangle a target up to the same size as its intended wielder, and a [[rangoric-srd/equipment/weapons/Heavy Slaver's Crossbow|heavy slaver's crossbow]] can entangle a creature up to one size larger. A masterwork bolas bolt or one with an enhancement bonus of at least +1 increases the DC of the Strength check to break the bolas to 20.

If the attack trips and entangles a target, the creature cannot move from its square until it breaks free of the bolas cords.
