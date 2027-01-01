---
srd-type: "weapon"
section: "Equipment"
table-name: "Double Crossbow"
proficiency: "exotic"
category: "ranged"
cost-gp: 300
damage-small: "1d6"
damage-medium: "1d8"
critical: "19–20/x2"
range-ft: 80
weight-lb: 18
damage-type: "Piercing"
ammunition: ["[[rangoric-srd/equipment/weapons/Crossbow Bolts|Crossbow Bolts]]"]
status: draft
pi-review: 2026-11-23
tags: [item, weapon-group/crossbows]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: double-crossbow
    base: breaks-as-projectile-weapon
    name: "Double Crossbow"
    tags: [item, weapon, held, exotic, ranged, projectile, weapon-group/crossbows]
    uses: 2
    settable-values: [size]
    takes-ammunition: ammunition-kind/crossbow-bolts
    weight: 180
    cost: 30000
    die-count: 1
    die-sides: 8
    damage-rolls: 2
    threat: 2
    range: 80
    damage-types: [piercing]
    attack-query: query-weapon-ranged-attack
    damage-query: query-weapon-no-strength-damage
    effects:
      - on: Attack
        type: penalty
        magnitude: -4
        for: self
  - id: weapon-proficiency-double-crossbow
    name: "Weapon Proficiency (Double Crossbow)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: double-crossbow
---

# Double Crossbow

_Exotic ranged weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** 19–20/x2
- **Type** Piercing
- **Range** 80 ft.
- **Cost** 300 gp
- **Weight** 18 lb.

^stats

This heavy weapon fires a pair of iron-tipped bolts with a single squeeze of the trigger. Due to its size and weight, you take a –4 penalty on your attack roll if you're proficient with it, or –8 if you're not. If the attack hits, the target takes damage from both bolts. Critical hits, sneak attack damage, and other precision-based damage only apply to the first bolt. Reloading one bolt is a standard action; the [[rangoric-srd/feats/Rapid Reload|Rapid Reload]] feat reduces this to a move action. [[rangoric-srd/feats/Crossbow Mastery|Crossbow Mastery]] allows you to reload both bolts as a move action

See also the [[rangoric-srd/equipment/weapons/Dual Crossbow|dual crossbow]], a similar weapon with two mechanisms on one stock.
