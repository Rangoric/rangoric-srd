---
srd-type: "weapon"
section: "Equipment"
table-name: "Pike"
proficiency: "martial"
category: "two-handed"
cost-gp: 7
damage-small: "1d6"
damage-medium: "1d8"
critical: "x3"
weight-lb: 13
damage-type: "Piercing"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/spears]
cards:
  - id: pike
    base: breaks-as-two-handed-hafted
    name: "Pike"
    tags: [item, weapon, held, martial, two-handed, melee, reach, no-attacks-of-opportunity, weapon-group/spears]
    uses: 2
    settable-values: [size, uses]
    weight: 130
    cost: 700
    die-count: 1
    die-sides: 8
    multiplier: 3
    reach: 15
    damage-types: [piercing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-pike
    name: "Weapon Proficiency (Pike)"
    short-name: "Pike"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: pike
---

# Pike

_Martial two-handed melee weapon._ Cost 7 gp; Dmg 1d6 (S), 1d8 (M); Critical x3; Weight 13 lb.; Type Piercing. ^stats

The pike has the longest reach of any weapon available to Medium sized creatures, but its unwieldy nature makes it a weapon more suited to armies than adventurers. Pikes are typically used in a battle formation where the first rank has tower shields, the second has a polearm of some type, and the third is equipped with pikes. Missile troops are usually placed behind the pikemen.

A pike has a 15-foot reach and does double damage when readied against a charge. However, it cannot be used to make either attacks of opportunity or full-attacks. It is possible to grip the pike further up its pole than usual and use it as a longspear with a –4 circumstance penalty to attack rolls. This stacks with the –4 proficiency penalty if the character is not proficient with the longspear. When used as a longspear, the pike may be used to make full-attacks and attacks of opportunity, but has only a 10-foot reach. Changing between using a pike normally or as a longspear is an action equivalent to drawing a weapon. A masterwork pike cuts the circumstance penalty for using it as a longspear in half (to –2) in addition to the regular benefits of being a masterwork weapon.
