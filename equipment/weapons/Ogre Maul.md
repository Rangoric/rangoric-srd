---
srd-type: "weapon"
section: "Equipment"
table-name: "Maul, ogre"
proficiency: "martial"
category: "two-handed"
cost-gp: 70
damage-small: "1d10"
damage-medium: "2d8"
critical: "19–20/x3"
weight-lb: 50
damage-type: "Bludgeoning or piercing"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/hammers]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: ogre-maul
    base: breaks-as-two-handed-metal-hafted
    name: "Ogre Maul"
    tags: [item, weapon, held, martial, two-handed, melee, weapon-group/hammers]
    uses: 2
    settable-values: [size, uses]
    weight: 500
    cost: 7000
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: ogre-maul-bludgeoning
            name: "Bludgeoning"
            die-count: 2
            die-sides: 8
            threat: 2
            multiplier: 3
            damage-types: [bludgeoning]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
          - id: ogre-maul-piercing
            name: "Piercing"
            die-count: 2
            die-sides: 8
            threat: 2
            multiplier: 3
            damage-types: [piercing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
  - id: weapon-proficiency-ogre-maul
    name: "Weapon Proficiency (Ogre Maul)"
    short-name: "Ogre Maul"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: ogre-maul
---

# Ogre Maul

_Martial two-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 2d8 (Small 1d10)
- **Critical** 19–20/x3
- **Type** Bludgeoning or piercing
- **Cost** 70 gp
- **Weight** 50 lb.

^stats

A standard ogre maul is a Large exotic weapon, used for devastating double-handed attacks by Large-sized barbaric creatures of all types. Part hammer and part pickaxe, these weapons are massive clubs of raw iron, 7 ft. of crudely fashioned black metal topped with a blunt and pointed double-sided head.

Any creature of medium-size or smaller struck by a critical hit from an ogre maul is thrown backwards in addition to taking the critical damage. Critically hit creatures are flung backwards 10 ft., suffering an extra 1d10 hit points of damage in addition to any critical damage suffered. Creatures flung backwards must roll a Reflex (DC 12) or fall prone. Creatures of medium-size whose Strength score is less than 20 cannot use this weapon, small-sized creatures cannot use this weapon regardless of Strength.

This weapon uses the two-handed metal-hafted row of [[rangoric-srd/rules/Carrying, Movement, and Exploration#Breaking Items|Breaking Items]].
