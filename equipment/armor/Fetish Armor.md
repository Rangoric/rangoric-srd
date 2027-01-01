---
srd-type: "armor"
section: "Equipment"
table-name: "Fetish"
category: "light"
cost-gp: 25
armor-bonus: 0
max-dex: 8
check-penalty: 0
speed-30: 30
speed-20: 20
weight-lb: 5
dr-armor-bonus: 0
damage-reduction: "none"
status: draft
pi-review: 2026-11-11
tags: [item]
image: "[[rangoric-art/pictures/fetish-armor.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: fetish-armor
    base: breaks-as-leather-armor
    name: "Fetish Armor"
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
    to: 8
    weight: 50
    cost: 2500
---

# Fetish Armor

_Light armor_

![[rangoric-art/pictures/fetish-armor.png|300]]

- **Armor Bonus** 0
- **Max Dex Bonus** +8
- **Check Penalty** 0
- **Speed** Not reduced
- **Cost** 25 gp
- **Weight** 5 lb.

^stats

Fetish armor is made up of tiny pouches holding divine spell components and tied onto a leather harness. Nonmagical fetish armor provides no protection whatsoever, and most suits are therefore magical.

Fetish armor does not count as armor for the purposes of [[rangoric-srd/rules/Wilderness, Weather, and Environment#Heat Dangers|heat exposure]]. It can be donned in 1 minute, donned hastily in 5 rounds, and removed in 1 minute.
