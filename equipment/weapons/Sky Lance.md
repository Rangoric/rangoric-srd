---
srd-type: "weapon"
section: "Equipment"
table-name: "Lance, sky"
proficiency: "exotic"
category: "two-handed"
cost-gp: 1060
damage-small: "1d10"
damage-medium: "1d12"
critical: "x3"
weight-lb: 10
damage-type: "Piercing"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/spears]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: sky-lance
    base: breaks-as-two-handed-hafted
    name: "Sky Lance"
    tags: [item, weapon, held, exotic, two-handed, melee, weapon-group/spears]
    uses: 2
    settable-values: [size, uses]
    weight: 100
    cost: 106000
    die-count: 1
    die-sides: 12
    multiplier: 3
    damage-types: [piercing]
    attack-query: query-weapon-melee-attack
    damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-sky-lance
    name: "Weapon Proficiency (Sky Lance)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: sky-lance
---

# Sky Lance

_Exotic two-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d12 (Small 1d10)
- **Critical** x3
- **Type** Piercing
- **Cost** 1,060 gp
- **Weight** 10 lb.

^stats

A sky lance is meant for use from the back of an aerial mount. Due to the size of such mounts, especially their wingspan, the lance is exceptionally long, typically about 30 feet. A lance made of normal material would be impossibly difficult to wield, so it is usually created from [[rangoric-srd/equipment/Special Materials#^aeroglass|aeroglass]]. This type of lance inflicts double damage if charging, and triple damage if diving from a great height.
