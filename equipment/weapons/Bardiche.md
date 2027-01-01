---
srd-type: "weapon"
section: "Equipment"
table-name: "Bardiche"
proficiency: "martial"
category: "two-handed"
cost-gp: 13
damage-small: "1d8"
damage-medium: "1d10"
critical: "19–20/x2"
weight-lb: 14
damage-type: "Slashing"
special: ["brace", "reach"]
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/pole-arms]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: bardiche
    base: breaks-as-two-handed-hafted
    name: "Bardiche"
    tags: [item, weapon, held, martial, two-handed, melee, brace, reach, weapon-group/pole-arms]
    uses: 2
    settable-values: [size, uses]
    weight: 140
    cost: 1300
    die-count: 1
    die-sides: 10
    threat: 2
    reach: 10
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-bardiche
    name: "Weapon Proficiency (Bardiche)"
    short-name: "Bardiche"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: bardiche
---

# Bardiche

_Martial two-handed melee weapon (brace, reach)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d10 (Small 1d8)
- **Critical** 19–20/x2
- **Type** Slashing
- **Cost** 13 gp
- **Weight** 14 lb.

^stats

This is a heavy axe with a long, broad blade 2 to 3 ft. in length mounted by two rings onto a 4 ft. shaft. This is a two-handed weapon when wielded by a medium-sized or smaller creature.

The crescent axe-blade of this polearm is attached to the haft at two points: the center of the blade attaches to a socket at the top of the haft, and the lower point of the blade attaches to a secondary mount point. The blade is often very long, sometimes almost as long as the haft. You gain a +2 bonus to your CMD to resist sunder attempts against a bardiche.

A bardiche has reach. You can strike opponents 10 feet away with it, but you can’t use it against an adjacent foe. A bardiche is a [[rangoric-srd/equipment/Equipment Weapons#^weapon-brace|brace]] weapon.
