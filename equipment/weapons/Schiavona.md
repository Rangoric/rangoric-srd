---
srd-type: "weapon"
section: "Equipment"
table-name: "Sword, schiavona"
proficiency: "martial"
category: "one-handed"
cost-gp: 25
damage-small: "1d6"
damage-medium: "1d8"
critical: "18–20/x2"
weight-lb: 3
damage-type: "Piercing or slashing"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/heavy-blades]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: schiavona
    base: breaks-as-one-handed-blade
    name: "Schiavona"
    tags: [item, weapon, held, martial, one-handed, melee, weapon-group/heavy-blades]
    settable-values: [size, uses]
    weight: 30
    cost: 2500
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: schiavona-piercing
            name: "Piercing"
            die-count: 1
            die-sides: 8
            threat: 3
            damage-types: [piercing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: schiavona-slashing
            name: "Slashing"
            die-count: 1
            die-sides: 8
            threat: 3
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-schiavona
    name: "Weapon Proficiency (Schiavona)"
    short-name: "Schiavona"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: schiavona
---

# Schiavona

_Martial one-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** 18–20/x2
- **Type** Piercing or slashing
- **Cost** 25 gp
- **Weight** 3 lb.

^stats

The schiavona soldier’s sword is suitable for both cutting and thrusting. Its extreme ease of use and excellent balance makes it equally suitable for both foot soldiers and cavalry. The hilt is a complex assembly of iron bars, which forms a basket that provides very good protection for the wielder’s hand without the bulk associated with most basket hilts. On the inner side of the cross guard is an iron thumb loop. A type of schiavona with a more elaborate guard in the form of interlocking leaves and stems is a favored sword among elves.

The sword’s blade is typically a bit less than four feet long with little taper until the very end, where it comes to a point. In most regards, the sword resembles a claymore and is commonly used in combination with a buckler.
