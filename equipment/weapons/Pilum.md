---
srd-type: "weapon"
section: "Equipment"
table-name: "Pilum"
proficiency: "martial"
category: "ranged"
cost-gp: 5
damage-small: "1d6"
damage-medium: "1d8"
critical: "x2"
range-ft: 20
weight-lb: 4
damage-type: "Piercing"
status: draft
pi-review: 2026-11-23
tags: [item, weapon-group/spears, weapon-group/thrown]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: pilum
    base: breaks-as-one-handed-hafted
    name: "Pilum"
    tags: [item, weapon, held, martial, ranged, thrown, destroyed-on-hit, lodges-in-shield, weapon-group/spears, weapon-group/thrown] # a thrown pilum that hits its target is destroyed, its remnants in a shield
    settable-values: [size]
    weight: 40
    cost: 500
    die-count: 1
    die-sides: 8
    range: 20
    damage-types: [piercing]
    attack-query: query-weapon-ranged-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-pilum
    name: "Weapon Proficiency (Pilum)"
    short-name: "Pilum"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: pilum
  - id: query-weapon-lodges-in-shield # 1 for an attack whose weapon lodges in a shield-using foe's shield on a hit (a pilum)
    name: "Lodges in Shield"
    tags: [query]
    steps:
      - count-subject-tags: lodges-in-shield
  - id: pilum-in-shield # a pilum's remnants in the shield: none of its AC bonuses until pried out
    name: "Pilum in Shield"
    tags: [penalty]
    on: AC
    limit: query-shield
    to: 0
    decks:
      - id: actions
        name: "Actions"
        cards: [action-pry-pilum]
  - id: action-pry-pilum # a standard action
    name: "Pry Pilum from Shield"
    tags: [action]
    action-type: standard
    recoil:
      - remove-card: pilum-in-shield
---

# Pilum

_Martial ranged weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** x2
- **Type** Piercing
- **Range** 20 ft.
- **Cost** 5 gp
- **Weight** 4 lb.

^stats

The tip of this heavy [[rangoric-srd/equipment/weapons/Javelin|javelin]] is designed to break off and embed itself into a shield once it hits. Like ammunition, a thrown pilum that hits its target is destroyed. If you hit a shield-using opponent with a pilum, he loses the AC bonuses from that shield until he takes a standard action to pry the remnants of the pilum from his shield.

See also the [[rangoric-srd/equipment/weapons/Pilam|pilam]], a similar javelin with a barbed spearhead.

This weapon uses the one-handed hafted row of [[rangoric-srd/rules/Carrying, Movement, and Exploration#Breaking Items|Breaking Items]].
