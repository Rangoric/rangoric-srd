---
srd-type: "weapon"
section: "Equipment"
table-name: "Fire lance"
proficiency: "exotic"
category: "ranged"
firearm: "early"
firearm-hands: "two-handed"
cost-gp: 25
damage-small: "1d4"
damage-medium: "1d6"
critical: "x4"
range-ft: 10
misfire: "1–4 (5 ft.)"
capacity: 1
weight-lb: 4
damage-type: "Piercing"
status: draft
pi-review: 2026-11-10
tags: [item, weapon-group/firearms]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: fire-lance
    name: "Fire Lance"
    base: firearm-early-two-handed
    tags: [item, weapon, held, exotic, two-handed, ranged, projectile, weapon-group/firearms]
    uses: 2
    settable-values: [size]
    misfire: 4
    weight: 40
    cost: 2500
    decks:
      - id: loaded
        name: "Loaded"
        capacity:
          - tag: ammunition
            value: 1
      - id: attacks
        name: "Attacks"
        cards:
          - id: fire-lance-near
            name: "Near"
            die-count: 1
            die-sides: 6
            multiplier: 4
            range: 10
            range-max: 10
            damage-types: [piercing]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-no-strength-damage
            defense: query-ac-touch
          - id: fire-lance-far
            name: "Far"
            die-count: 1
            die-sides: 6
            multiplier: 4
            range: 10
            range-max: 50
            damage-types: [piercing]
            attack-query: query-weapon-ranged-attack
            damage-query: query-weapon-no-strength-damage
---

# Fire Lance

_Exotic two-handed early firearm_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6 (Small 1d4)
- **Critical** x4
- **Type** Piercing
- **Range** 10 ft.
- **Misfire** 1–4 (5 ft.)
- **Capacity** 1
- **Cost** 25 gp
- **Weight** 4 lb.

^stats

This primitive firearm is nothing more than a long tube that, when ignited, propels a short gout of flame and a javelin. Unlike other firearms, the fire lance is wildly imprecise, and targets AC rather than touch AC. A fire lance is always treated as having the [[rangoric-srd/rules/conditions/Broken (Condition)|broken]] condition for the purpose of determining the effects of a misfire. A fire lance uses a javelin and 2 doses of black powder as ammunition.
