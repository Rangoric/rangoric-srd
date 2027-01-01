---
srd-type: "armor"
section: "Equipment"
table-name: "Web"
category: "light"
cost-gp: 100
armor-bonus: 2
max-dex: 8
check-penalty: 0
spell-failure: 7
speed-30: 30
speed-20: 20
weight-lb: 5
dr-armor-bonus: 1
damage-reduction: "1/–"
status: draft
pi-review: 2026-11-11
tags: [item]
image: "[[rangoric-art/pictures/armor-default.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: web-armor
    base: breaks-as-cloth-armor
    name: "Web Armor"
    tags: [item, armor, light-armor]
    settable-values: [size, spiked, cost, weight]
    hit-points: 10
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 50
    cost: 10000
    effects:
      - on: Armor
        type: base
        magnitude: 2
      - on: AC
        limit: query-dexterity-modifier
        to: 8
---

# Web Armor

_Light armor_

![[rangoric-art/pictures/armor-default.png|300]]

- **Armor Bonus** +2
- **Max Dex Bonus** +8
- **Check Penalty** 0
- **Arcane Spell Failure** 7%
- **Speed** Not reduced
- **Cost** 100 gp
- **Weight** 5 lb.

^stats

Web armor is made from light but resilient silk harvested from domesticated monstrous spider. The armor provides as much protection as leather, but its lighter weight is less inhibiting. Even some arcane spellcasters are willing to wear web armor because of its low chance to inhibit spellcasting.
