---
srd-type: "shield"
section: "Equipment"
table-name: "Shield, tower"
category: "shield"
cost-gp: 30
armor-bonus: 4
max-dex: 2
check-penalty: -10
spell-failure: 50
weight-lb: 45
special: ["cover"]
status: draft
pi-review: scanned 2026-10-15
tags: [item]
image: "[[rangoric-art/pictures/tower-shield.png]]"
cssclasses: [srd-card, srd-shield]
cards:
  - id: tower-shield
    base: breaks-as-tower-shield
    name: "Tower Shield"
    tags: [item, shield, held, tower-shield, material/wood]
    settable-values: [size]
    weight: 450
    cost: 3000
    effects:
      - on: Shield
        type: base
        magnitude: 4
      - on: AC
        limit: query-dexterity-modifier
        to: 2
      - on: Armor Check Penalty
        type: shield
        magnitude: -10
      - on: Attack
        type: penalty
        magnitude: -2
---

# Tower Shield

_Shield_

![[rangoric-art/pictures/tower-shield.png|300]]

- **Shield Bonus** +4, or cover
- **Max Dex Bonus** +2
- **Check Penalty** –10
- **Arcane Spell Failure** 50%
- **Cost** 30 gp
- **Weight** 45 lb.

^stats

This massive wooden shield is nearly as tall as you are. In most situations, it provides the indicated shield bonus to your AC. However, you can instead use it as total cover, though you must give up your attacks to do so. The shield does not, however, provide cover against targeted spells; a spellcaster can cast a spell on you by targeting the shield you are holding. You cannot bash with a tower shield, nor can you use your shield hand for anything else.

When employing a tower shield in combat, you take a –2 penalty on attack rolls because of the shield’s encumbrance.
