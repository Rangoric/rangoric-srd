---
srd-type: "weapon"
section: "Equipment"
table-name: "Greataxe"
proficiency: "martial"
category: "two-handed"
cost-gp: 20
damage-small: "1d10"
damage-medium: "1d12"
critical: "x3"
weight-lb: 12
damage-type: "Slashing"
status: draft
pi-review: scanned 2026-10-15
tags: [item, weapon-group/axes]
image: "[[rangoric-art/pictures/greataxe.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: greataxe
    base: breaks-as-two-handed-hafted
    name: "Greataxe"
    tags: [item, weapon, held, martial, two-handed, melee, weapon-group/axes]
    uses: 2
    settable-values: [size, uses]
    weight: 120
    cost: 2000
    die-count: 1
    die-sides: 12
    multiplier: 3
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-greataxe
    name: "Weapon Proficiency (Greataxe)"
    short-name: "Greataxe"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: greataxe
---

# Greataxe

_Martial two-handed melee weapon_

![[rangoric-art/pictures/greataxe.png|300]]

- **Damage** 1d12 (Small 1d10)
- **Critical** x3
- **Type** Slashing
- **Cost** 20 gp
- **Weight** 12 lb.

^stats

This two-handed battle axe is heavy enough that you can’t wield it with one hand. The head may have one blade or two, and may be "bearded" (meaning hooked or trailing at the bottom) to increase cleaving power and help pull down enemy shields. The haft is usually 3 to 4 feet long.
