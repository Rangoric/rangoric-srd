---
srd-type: "armor"
section: "Equipment"
table-name: "Sap hide"
category: "light"
cost-gp: 450
armor-bonus: 4
max-dex: 6
check-penalty: -1
spell-failure: 10
speed-30: 30
speed-20: 20
weight-lb: 15
dr-armor-bonus: 2
damage-reduction: "2/–"
status: draft
pi-review: 2026-11-11
tags: [item]
image: "[[rangoric-art/pictures/armor-default.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: sap-hide
    base: breaks-as-leather-armor
    name: "Sap Hide"
    tags: [item, armor, light-armor]
    settable-values: [size, spiked, cost, weight]
    hit-points: 20
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 150
    cost: 45000
    effects:
      - on: Armor
        type: base
        magnitude: 4
      - on: AC
        limit: query-dexterity-modifier
        to: 6
      - on: Armor Check Penalty
        type: armor
        magnitude: -1
---

# Sap Hide

_Light armor_

![[rangoric-art/pictures/armor-default.png|300]]

- **Armor Bonus** +4
- **Max Dex Bonus** +6
- **Check Penalty** –1
- **Arcane Spell Failure** 10%
- **Speed** Not reduced
- **Cost** 450 gp
- **Weight** 15 lb.

^stats

Sap hide is a lightweight, yet durable armor made from the boiled and processed sap of the bowery tree. Sap hide must be carefully custom fitted to the body, which makes it not only fairly expensive, but difficult to transfer from one person to another. Sap hide is slightly thicker than leather, but much more flexible and more resistant to cuts. Sap hide has a firm but spongy feel to it and a smooth matte appearance. Sap hide is highly prized as it is comfortable enough to sleep in. Typically a suit of sap hide is made to cover the entire body, but it is not uncommon to see partial versions of the armor.

Any creature that wears a suit of sap hide that was not specifically tailored for him incurs an Armor Check penalty increase to -4. Masterwork sap hide does not have an increased armor bonus, it is simply fit for enchantment.
