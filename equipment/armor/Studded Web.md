---
srd-type: "armor"
section: "Equipment"
table-name: "Studded web"
category: "light"
cost-gp: 200
armor-bonus: 3
max-dex: 7
check-penalty: -1
spell-failure: 10
speed-30: 30
speed-20: 20
weight-lb: 10
dr-armor-bonus: 2
damage-reduction: "1/–"
status: draft
pi-review: 2026-11-11
tags: [item]
image: "[[rangoric-art/pictures/armor-default.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: studded-web
    base: breaks-as-cloth-armor
    name: "Studded Web (Chitin or Bone)"
    tags: [item, armor, light-armor]
    settable-values: [size, spiked, cost, weight]
    hit-points: 15
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 100
    cost: 20000
    effects:
      - on: Armor
        type: base
        magnitude: 3
      - on: AC
        limit: query-dexterity-modifier
        to: 7
      - on: Armor Check Penalty
        type: armor
        magnitude: -1
  - id: studded-web-metal
    base: studded-web
    name: "Studded Web (Metal)"
    tags: [material/metal]
    counts-as: studded-web
---

# Studded Web

_Light armor_

![[rangoric-art/pictures/armor-default.png|300]]

- **Armor Bonus** +3
- **Max Dex Bonus** +7
- **Check Penalty** –1
- **Arcane Spell Failure** 10%
- **Speed** Not reduced
- **Cost** 200 gp
- **Weight** 10 lb.

^stats

Studded web armor is simply web armor that has been reinforced with studs of metal, chitin or bone, chosen when it is made or bought. It counts as metal armor only with metal studs. Somewhat more restrictive than web armor, it offers superior protection.
