---
srd-type: "weapon"
section: "Equipment"
table-name: "Longbow, composite"
proficiency: "martial"
category: "ranged"
cost-gp: 100
damage-small: "1d6"
damage-medium: "1d8"
critical: "x3"
range-ft: 110
weight-lb: 3
damage-type: "Piercing"
ammunition: ["[[rangoric-srd/equipment/weapons/Arrows|Arrows]]"]
status: draft
pi-review: scanned 2026-10-15
tags: [item, weapon-group/bows]
image: "[[rangoric-art/pictures/composite-longbow.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: composite-longbow
    base: breaks-as-projectile-weapon
    name: "Composite Longbow"
    tags: [item, weapon, held, martial, ranged, projectile, elf-paragon-focus-weapon, weapon-group/bows]
    uses: 2
    settable-values: [size, strength-rating, cost]
    takes-ammunition: ammunition-kind/arrows
    counts-as: longbow
    strength-rating: 0
    weight: 30
    cost: 10000
    die-count: 1
    die-sides: 8
    multiplier: 3
    range: 110
    damage-types: [piercing]
    attack-query: query-weapon-composite-attack
    damage-query: query-weapon-composite-damage
---

# Composite Longbow

_Martial ranged weapon_

![[rangoric-art/pictures/composite-longbow.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** x3
- **Type** Piercing
- **Range** 110 ft.
- **Cost** 100 gp
- **Weight** 3 lb.

^stats

You need at least two hands to use a bow, regardless of its size. You can use a composite longbow while mounted. All composite bows are made with a particular strength rating (that is, each requires a minimum Strength modifier to use with proficiency). If your Strength bonus is less than the strength rating of the composite bow, you can’t effectively use it, so you take a –2 penalty on attacks with it. The default composite longbow requires a Strength modifier of +0 or higher to use with proficiency. A composite longbow can be made with a high strength rating to take advantage of an above-average Strength score; this feature allows you to add your Strength bonus to damage, up to the maximum bonus indicated for the bow. Each point of Strength bonus granted by the bow adds 100 gp to its cost.

For purposes of weapon proficiency and similar feats, a composite longbow is treated as if it were a longbow.
