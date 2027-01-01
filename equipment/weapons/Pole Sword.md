---
srd-type: "weapon"
section: "Equipment"
table-name: "Sword, pole"
proficiency: "exotic"
category: "two-handed"
cost-gp: 10
damage-small: "1d6"
damage-medium: "1d8"
critical: "19–20/x2"
range-note: "5 ft."
weight-lb: 5
damage-type: "Slashing"
special: ["trip"]
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/heavy-blades, weapon-group/pole-arms]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: pole-sword
    base: breaks-as-two-handed-hafted
    name: "Pole Sword"
    tags: [item, weapon, held, exotic, two-handed, melee, trip, weapon-group/heavy-blades, weapon-group/pole-arms]
    uses: 2
    settable-values: [size, uses]
    weight: 50
    cost: 1000
    die-count: 1
    die-sides: 8
    threat: 2
    damage-types: [slashing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-pole-sword
    name: "Weapon Proficiency (Pole Sword)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: pole-sword
---

# Pole Sword

_Exotic two-handed melee weapon (trip)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** 19–20/x2
- **Type** Slashing
- **Range** 5 ft.
- **Cost** 10 gp
- **Weight** 5 lb.

^stats

The pole sword is a short hafted polearm with a long, wide blade at one end and a steel ring at the other. Often used as a sword because it is easily wielded in one hand, its ring and wooden haft make it easy to perform martial maneuvers that would be difficult using a regular sword or full-length polearm. Sometimes, colorful silk cloth or thin ropes are tied to the ring, allowing the wielder to extend the reach of the weapon by spinning it or throwing it short distances—when used in this way, it adds a +2 bonus to Trip attacks.

Warriors and monks like to use the pole sword when mounted on horseback because it affords more flexibility than standard melee weapons. Of course, it is still no match for a lance or spear in terms of reach and impact, but in one-on-one battles, or when taking on a poorly armed mob, it does the job quite well.

This weapon uses the two-handed hafted row of [[rangoric-srd/rules/Carrying, Movement, and Exploration#Breaking Items|Breaking Items]].
