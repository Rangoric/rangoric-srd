---
srd-type: "armor"
section: "Equipment"
table-name: "Armored robe"
category: "light"
cost-gp: 2
armor-bonus: 1
max-dex: 8
check-penalty: 0
spell-failure: 3
speed-30: 30
speed-20: 20
weight-lb: 5
dr-armor-bonus: 1
damage-reduction: "none"
status: draft
pi-review: 2026-11-11
tags: [item]
image: "[[rangoric-art/pictures/armored-robe.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: armored-robe
    base: breaks-as-cloth-armor
    name: "Armored Robe"
    tags: [item, armor, light-armor]
    settable-values: [size, spiked, cost, weight]
    hit-points: 5
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 50
    cost: 200
    effects:
      - on: Armor
        type: base
        magnitude: 1
      - on: AC
        limit: query-dexterity-modifier
        to: 8
---

# Armored Robe

_Light armor_

![[rangoric-art/pictures/armored-robe.png|300]]

- **Armor Bonus** +1
- **Max Dex Bonus** +8
- **Check Penalty** 0
- **Arcane Spell Failure** 3%
- **Speed** Not reduced
- **Cost** 2 gp
- **Weight** 5 lb.

^stats

This nonmagical robe is designed to provide arcane spellcasters slight protection against harm without interfering too much in their spellcasting. It is essentially an ordinary wizard’s robe with leather strips sewn within the lining of the fabric. The arms of the robe are unarmored, leaving the arms of the wearer free for somatic gestures.
