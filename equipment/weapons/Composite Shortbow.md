---
srd-type: "weapon"
section: "Equipment"
table-name: "Shortbow, composite"
proficiency: "martial"
category: "ranged"
cost-gp: 75
damage-small: "1d4"
damage-medium: "1d6"
critical: "x3"
range-ft: 70
weight-lb: 2
damage-type: "Piercing"
ammunition: ["[[rangoric-srd/equipment/weapons/Arrows|Arrows]]"]
status: draft
pi-review: scanned 2026-10-15
tags: [item, weapon-group/bows]
image: "[[rangoric-art/pictures/composite-shortbow.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: composite-shortbow
    base: breaks-as-projectile-weapon
    name: "Composite Shortbow"
    tags: [item, weapon, held, martial, ranged, projectile, elf-paragon-focus-weapon, weapon-group/bows]
    uses: 2
    settable-values: [size, strength-rating, cost]
    takes-ammunition: ammunition-kind/arrows
    counts-as: shortbow
    strength-rating: 0
    weight: 20
    cost: 7500
    die-count: 1
    die-sides: 6
    multiplier: 3
    range: 70
    damage-types: [piercing]
    attack-query: query-weapon-composite-attack
    damage-query: query-weapon-composite-damage
---

# Composite Shortbow

_Martial ranged weapon_

![[rangoric-art/pictures/composite-shortbow.png|300]]

- **Damage** 1d6 (Small 1d4)
- **Critical** x3
- **Type** Piercing
- **Range** 70 ft.
- **Cost** 75 gp
- **Weight** 2 lb.

^stats

You need at least two hands to use a bow, regardless of its size. You can use a composite shortbow while mounted. All composite bows are made with a particular strength rating (that is, each requires a minimum Strength modifier to use with proficiency). If your Strength bonus is lower than the strength rating of the composite bow, you can’t effectively use it, so you take a –2 penalty on attacks with it. The default composite shortbow requires a Strength modifier of +0 or higher to use with proficiency. A composite shortbow can be made with a high strength rating to take advantage of an above-average Strength score; this feature allows you to add your Strength bonus to damage, up to the maximum bonus indicated for the bow. Each point of Strength bonus granted by the bow adds 75 gp to its cost.

For the purposes of weapon proficiency, Weapon Focus, and similar feats, a composite shortbow is treated as if it were a shortbow.
