---
srd-type: "armor"
section: "Equipment"
table-name: "Doublet, shadow"
category: "light"
cost-gp: 50
armor-bonus: 1
max-dex: 8
check-penalty: -1
spell-failure: 12
speed-30: 30
speed-20: 20
weight-lb: 10
dr-armor-bonus: 1
damage-reduction: "none"
status: draft
pi-review: 2026-11-11
tags: [item]
image: "[[rangoric-art/pictures/armor-default.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: shadow-doublet
    base: breaks-as-leather-armor
    name: "Shadow Doublet"
    tags: [item, armor, light-armor]
    settable-values: [size, spiked, cost, weight]
    hit-points: 5
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 100
    cost: 5000
    effects:
      - on: Armor
        type: base
        magnitude: 1
      - on: AC
        limit: query-dexterity-modifier
        to: 8
      - on: Armor Check Penalty
        type: armor
        magnitude: -1
---

# Shadow Doublet

_Light armor_

![[rangoric-art/pictures/armor-default.png|300]]

- **Armor Bonus** +1
- **Max Dex Bonus** +8
- **Check Penalty** –1
- **Arcane Spell Failure** 12%
- **Speed** Not reduced
- **Cost** 50 gp
- **Weight** 10 lb.

^stats

This type of armor is referred to as a “shadow doublet” due to its construction of black or dark blue velvet. A thin lining of hardened leather is sewn to the inner lining of the jacket, offering some protection against blows. The wearer’s [[rangoric-srd/skills/Stealth|Stealth]] checks receive a circumstance bonus of +2 in dark or shadowy areas.
