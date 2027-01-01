---
srd-type: "armor"
section: "Equipment"
table-name: "Silken web"
category: "light"
cost-gp: 100
armor-bonus: 0
max-dex: 12
check-penalty: 0
speed-30: 30
speed-20: 20
weight-lb: 10
dr-armor-bonus: 0
damage-reduction: "none"
status: draft
pi-review: 2026-11-11
tags: [item]
image: "[[rangoric-art/pictures/armor-default.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: silken-web
    base: breaks-as-cloth-armor
    name: "Silken Web"
    tags: [item, armor, light-armor]
    settable-values: [size, spiked, cost, weight]
    hit-points: 1
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    on: AC
    limit: query-dexterity-modifier
    to: 12
    weight: 100
    cost: 10000
---

# Silken Web

_Light armor_

![[rangoric-art/pictures/armor-default.png|300]]

- **Armor Bonus** 0
- **Max Dex Bonus** +12
- **Check Penalty** 0
- **Speed** Not reduced
- **Cost** 100 gp
- **Weight** 10 lb.

^stats

This very light and flexible cloth is woven from the silk of the fearsome [[rangoric-srd/monsters/Ebon Spider|ebon spider]]. It offers no special protection on its own, although the material is strong enough to hold enchantments. A +2 silken web suit for example, would grant its wearer a +2 enhancement bonus to his AC. Silken web clothing can also hold any magical armor quality unless otherwise specified.
