---
srd-type: "armor"
section: "Equipment"
table-name: "Spiderweave, silver"
category: "light"
cost-gp: 1500
armor-bonus: 4
max-dex: 4
check-penalty: -2
spell-failure: 25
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
  - id: silver-spiderweave
    base: breaks-as-metal-armor
    name: "Silver Spiderweave"
    tags: [item, armor, light-armor, material/metal]
    settable-values: [size, spiked, cost, weight]
    hit-points: 20
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 150
    cost: 150000
    effects:
      - on: Armor
        type: base
        magnitude: 4
      - on: AC
        limit: query-dexterity-modifier
        to: 4
      - on: Armor Check Penalty
        type: armor
        magnitude: -2
---

# Silver Spiderweave

_Light armor_

![[rangoric-art/pictures/armor-default.png|300]]

- **Armor Bonus** +4
- **Max Dex Bonus** +4
- **Check Penalty** –2
- **Arcane Spell Failure** 25%
- **Speed** Not reduced
- **Cost** 1,500 gp
- **Weight** 15 lb.

^stats

Despite its appearance, spiderweave is a very light and effective armor style created by elven artisans. Intricate patterns of silver and leather are joined in a spider web pattern. The combination of metal and leather makes this style of spiderweave unsuitable for magic-using adventurers.
