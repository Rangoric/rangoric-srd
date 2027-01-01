---
srd-type: "weapon"
section: "Equipment"
table-name: "Katana"
proficiency: "exotic"
category: "one-handed"
cost-gp: 50
damage-small: "1d8"
damage-medium: "1d10"
critical: "19–20/x2"
weight-lb: 6
damage-type: "Slashing"
special: ["deadly"]
status: draft
pi-review: 2026-11-10
tags: [item, weapon-group/heavy-blades, eastern]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: katana
    base: breaks-as-one-handed-blade
    name: "Katana"
    tags: [item, weapon, held, melee, deadly, weapon-group/heavy-blades, weapon-category/one-handed]
    settable-values: [size, uses]
    weight: 60
    cost: 5000
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: katana-one-handed
            name: "One-handed"
            tags: [exotic, one-handed]
            uses: 1
            die-count: 1
            die-sides: 10
            threat: 2
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: katana-two-handed
            name: "Two-handed"
            tags: [martial, two-handed]
            uses: 2
            die-count: 1
            die-sides: 10
            threat: 2
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-katana
    name: "Weapon Proficiency (Katana)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: katana
---

# Katana

_Exotic one-handed melee weapon (deadly)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d10 (Small 1d8)
- **Critical** 19–20/x2
- **Type** Slashing
- **Cost** 50 gp
- **Weight** 6 lb.

^stats

Specifically constructed for samurai, katanas employ multiple types of steel combined in a distinctive forging process. The results are swords noted for their wickedly sharp yet slender, gently curved blades, designed to make graceful hacking strokes capable of severing opponents’ heads and limbs. Though finely balanced, these blades are difficult to master. A character can use a katana two-handed as a martial weapon, but must take the Exotic Weapon Proficiency (katana) feat to use it one-handed. A katana is [[rangoric-srd/equipment/Equipment Weapons#^weapon-deadly|deadly]].
