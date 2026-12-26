---
srd-type: "weapon"
section: "Equipment"
table-name: "Bow, light war"
proficiency: "martial"
category: "ranged"
cost-gp: 45
damage-small: "1d4"
damage-medium: "1d6"
critical: "x3"
range-ft: 60
weight-lb: 2
damage-type: "Piercing"
ammunition: ["[[rangoric-srd/equipment/weapons/Arrows|Arrows]]"]
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/bows]
cards:
  - id: light-war-bow
    base: breaks-as-projectile-weapon
    name: "Light War Bow"
    tags: [item, weapon, held, martial, ranged, projectile, weapon-group/bows]
    uses: 2
    settable-values: [size]
    takes-ammunition: ammunition-kind/arrows
    weight: 20
    cost: 4500
    die-count: 1
    die-sides: 6
    multiplier: 3
    range: 60
    damage-types: [piercing]
    attack-query: query-weapon-ranged-attack
    damage-query: query-weapon-bow-damage
  - id: weapon-proficiency-light-war-bow
    name: "Weapon Proficiency (Light War Bow)"
    short-name: "Light War Bow"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: light-war-bow
---

# Light War Bow

_Martial ranged weapon._ Cost 45 gp; Dmg 1d4 (S), 1d6 (M); Critical x3; Range Increment 60 ft.; Weight 2 lb.; Type Piercing. ^stats

Well made, the light war bow is a stout weapon—a strong draw but a short body. The advantage of this bow is that it does not make the archer as prominent a target as a larger bow would, since the draw is accomplished much sooner and the required stance less dramatic. As with all bows, both hands are required to use this weapon. Optionally, those already proficient with bows may fire this bow as if they had the Rapid Shot feat (although they do not gain the bonus of the prerequisite Point Blank Shot feat as well). This bonus does not stack with Rapid Shot if the user already has this feat.
