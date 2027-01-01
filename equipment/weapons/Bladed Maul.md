---
srd-type: "weapon"
section: "Equipment"
table-name: "Maul, bladed"
proficiency: "martial"
category: "two-handed"
cost-gp: 9
damage-small: "1d8"
damage-medium: "1d10"
critical: "x2"
weight-lb: 10
damage-type: "Bludgeoning or slashing"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/hammers]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: bladed-maul
    base: breaks-as-two-handed-hafted
    name: "Bladed Maul"
    tags: [item, weapon, held, martial, two-handed, melee, weapon-group/hammers]
    uses: 2
    settable-values: [size, uses]
    weight: 100
    cost: 900
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: bladed-maul-bludgeoning
            name: "Bludgeoning"
            die-count: 1
            die-sides: 10
            damage-types: [bludgeoning]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: bladed-maul-slashing
            name: "Slashing"
            die-count: 1
            die-sides: 10
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-bladed-maul
    name: "Weapon Proficiency (Bladed Maul)"
    short-name: "Bladed Maul"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: bladed-maul
---

# Bladed Maul

_Martial two-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d10 (Small 1d8)
- **Critical** x2
- **Type** Bludgeoning or slashing
- **Cost** 9 gp
- **Weight** 10 lb.

^stats

The bladed maul is actually a whole class of weapons that consist of a sword-shaped cudgel or maul set with blades made of natural materials, like pieces of obsidian or sharks’ teeth. Like most cudgels, the body of the weapon is some form of hardwood and the majority of this weapon’s damage comes from crashing blows.

These weapons are favored by primitive cultures and by ancestries to whom the use of metal is either undesirable or uncommon. It is particularly favored by water-dwelling ancestries like merfolk and sahaugin.
