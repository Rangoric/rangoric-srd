---
srd-type: "weapon"
section: "Equipment"
table-name: "Spade, monk’s"
proficiency: "exotic"
category: "two-handed"
cost-gp: 30
damage-small: "1d8/1d6"
damage-medium: "1d10/2d4"
critical: "x2"
weight-lb: 11
damage-type: "Bludgeoning, piercing, or slashing"
special: ["double", "monk", "trip", "disarm"]
status: draft
pi-review: 2026-11-11
tags: [item, eastern, weapon-group/double, weapon-group/monk, weapon-group/pole-arms]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: monks-spade
    base: breaks-as-two-handed-hafted
    name: "Monk's Spade"
    tags: [item, weapon, held, exotic, two-handed, melee, double, monk, trip, disarm, weapon-group/double, weapon-group/monk, weapon-group/pole-arms]
    uses: 2
    settable-values: [size, uses]
    weight: 110
    cost: 3000
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: monks-spade-first-end-bludgeoning
            name: "First end, bludgeoning"
            die-count: 1
            die-sides: 10
            damage-types: [bludgeoning]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: monks-spade-first-end-piercing
            name: "First end, piercing"
            die-count: 1
            die-sides: 10
            damage-types: [piercing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: monks-spade-first-end-slashing
            name: "First end, slashing"
            die-count: 1
            die-sides: 10
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: monks-spade-second-end-bludgeoning
            name: "Second end, bludgeoning"
            die-count: 2
            die-sides: 4
            damage-types: [bludgeoning]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: monks-spade-second-end-piercing
            name: "Second end, piercing"
            die-count: 2
            die-sides: 4
            damage-types: [piercing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: monks-spade-second-end-slashing
            name: "Second end, slashing"
            die-count: 2
            die-sides: 4
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-monks-spade
    name: "Weapon Proficiency (Monk's Spade)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: monks-spade
---

# Monk's Spade

_Exotic two-handed melee weapon (double, monk, trip, disarm)_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d10/2d4 (Small 1d8/1d6)
- **Critical** x2
- **Type** Bludgeoning, piercing, or slashing
- **Cost** 30 gp
- **Weight** 11 lb.

^stats

(_Yue Ya Chan_): The monk’s spade is a stout staff topped at one end with a flat, sharpened spade head, and at the other with a crescent-shaped blade. Frequently, steel rings hang from the shovel blade, jingling like bells as it strikes in battle. The monk spade makes a good weapon for taking on multiple opponents or going against those on horseback. Bracing the weapon against an immobile surface, the wielder gets a +4 circumstance bonus to Armor Class against charging or mounted attacks. The monk’s spade does many types of damage. What type of damage it deals depends on how it is wielded, with the spade side able to bludgeon or slash and the crescent side able to jab, slash, and pierce.

A monk’s spade is a double weapon. One can fight with it as if fighting with two weapons, incurring all of the normal attack penalties associated with fighting with two weapons (although the offhand weapon is considered light). A creature using a monk’s spade in one hand cannot use it as a double weapon. A monk must take the Exotic Weapon Proficiency feat to use it.

The monk’s spade can be used to disarm opponents by first catching their weapon, then twisting and either snapping it or propelling it some distance away. Disarm attacks made in this manner receive a +1 bonus. Monks often favor this weapon because of its utilitarian value; they dangle bundles of clothes or equipment from one end while balancing the other end over their shoulders. The shovel blade also makes for an excellent impromptu frying pan.

A monk’s spade is a special [[rangoric-srd/classes/Monk|monk]] weapon.
