---
srd-type: "weapon"
section: "Equipment"
table-name: "Halberd"
proficiency: "martial"
category: "two-handed"
cost-gp: 10
damage-small: "1d8"
damage-medium: "1d10"
critical: "x3"
weight-lb: 12
damage-type: "Piercing or slashing"
special: ["trip", "brace"]
status: draft
pi-review: scanned 2026-10-15
tags: [item, weapon-group/pole-arms]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: halberd
    base: breaks-as-two-handed-hafted
    name: "Halberd"
    tags: [item, weapon, held, martial, two-handed, melee, trip, brace, weapon-group/pole-arms]
    uses: 2
    settable-values: [size, uses]
    weight: 120
    cost: 1000
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: halberd-piercing
            name: "Piercing"
            die-count: 1
            die-sides: 10
            multiplier: 3
            damage-types: [piercing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: halberd-slashing
            name: "Slashing"
            die-count: 1
            die-sides: 10
            multiplier: 3
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-halberd
    name: "Weapon Proficiency (Halberd)"
    short-name: "Halberd"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: halberd
---

# Halberd

_Martial two-handed melee weapon (trip, brace)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d10 (Small 1d8)
- **Critical** x3
- **Type** Piercing or slashing
- **Cost** 10 gp
- **Weight** 12 lb.

^stats

A halberd is similar to a 5-foot-long spear, but it also has a small, axe-like head mounted near the tip. If you use a ready action to set a halberd against a charge, you deal double damage on a successful hit against a charging character.

You can use a halberd to make trip attacks. If you are tripped during your own trip attempt, you can drop the halberd to avoid being tripped.
