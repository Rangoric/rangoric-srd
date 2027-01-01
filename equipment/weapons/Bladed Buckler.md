---
srd-type: "weapon"
section: "Equipment"
table-name: "Buckler, bladed"
proficiency: "exotic"
category: "one-handed"
cost-gp: 20
damage-small: "1d4"
damage-medium: "1d6"
critical: "x2"
weight-lb: 6
damage-type: "Slashing"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/close]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: bladed-buckler # a buckler a proficient wielder bashes with
    base: breaks-as-buckler
    name: "Bladed Buckler"
    tags: [item, shield, arms, buckler, weapon, weapon-group/close, material/metal]
    settable-values: [size]
    weight: 60
    cost: 2000
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: bladed-buckler-bash
            name: "Bash"
            tags: [exotic, one-handed, melee]
            die-count: 1
            die-sides: 6
            damage-types: [slashing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
            effects:
              - on: Attack Barred # nonproficient: only a buckler
                type: base
                magnitude: 1
                for: self
                for-query: query-weapon-not-proficient
    effects: # the buckler's three, as equipment/armor/Buckler writes them
      - on: Shield
        type: base
        magnitude: 1
      - on: Armor Check Penalty
        type: shield
        magnitude: -1
      - on: Attack # the shield arm helping wield a weapon
        type: penalty
        magnitude: -1
        for-query: query-buckler-arm-attack
  - id: weapon-proficiency-bladed-buckler
    name: "Weapon Proficiency (Bladed Buckler)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: bladed-buckler
---

# Bladed Buckler

_Exotic one-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d6 (Small 1d4)
- **Critical** x2
- **Type** Slashing
- **Cost** 20 gp
- **Weight** 6 lb.

^stats

A bladed buckler looks like a streamlined steel buckler with sharp blades on the top and bottom. Nonproficient wielders may use a bladed buckler only as a normal buckler. Proficient wielders may make shield bash attacks with the bladed buckler, dealing 1d6 points of damage with each successful hit. A shield bash attack with this weapon does not suffer the usual -1 penalty for wielding a weapon with the buckler arm. However, if you make a shield bash attack with a bladed buckler, you do not gain its armor bonus to AC for that action. It takes a full action that provokes an attack of opportunity to attach a bladed buckler so it can be used as a weapon. This also applies to removing the buckler.

A bladed buckler can have both armor and weapon enhancements and special abilities. Both combine and count as weapon enhancements for the purpose of determining price. When representing the shield’s bonuses, the weapon and armor portions are separated, with the weapon portion shown first. Thus a bladed buckler with a +2 enhancement bonus on attacks and damage and a +1 enhancement bonus to Armor Class would be represented as a _+2/+1 bladed buckler_ and priced as a +3 weapon.
