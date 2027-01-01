---
srd-type: "weapon"
section: "Equipment"
table-name: "Knife, black"
proficiency: "simple"
category: "light"
cost-gp: 2
damage-small: "1d2"
damage-medium: "1d3"
critical: "19–20/x2"
weight-lb: 0.5
damage-type: "Piercing"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/light-blades]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: black-knife
    base: breaks-as-light-blade
    name: "Black Knife"
    tags: [item, weapon, held, simple, light-weapon, melee, weapon-group/light-blades]
    settable-values: [size, uses]
    weight: 5
    cost: 200
    die-count: 1
    die-sides: 3
    threat: 2
    damage-types: [piercing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-black-knife
    name: "Weapon Proficiency (Black Knife)"
    short-name: "Black Knife"
    tags: [proficiency, weapon-proficiency/simple]
    on: Proficient
    type: base
    magnitude: 1
    for: black-knife
---

# Black Knife

_Simple light melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d3 (Small 1d2)
- **Critical** 19–20/x2
- **Type** Piercing
- **Cost** 2 gp
- **Weight** 1/2 lb.

^stats

No honest rogue would ever be caught unarmed, and to these ends many carry a black knife. This diminutive knife is usually hidden somewhere on the body as a last resort, but can be placed visibly in the top of a stocking or boot as a gesture of peace to a trusted host. The hilt is often made of common materials like wood or stag horn, but can be richly decorated with gem-stones or insignia. The single-edged blade is only a few inches long, and the slim profile makes it easy to conceal, enabling deadly, unexpected attacks. A black knife confers a +2 circumstance bonus to [[rangoric-srd/skills/Imitation|Imitation]] checks made to conceal it somewhere on a character’s body.
