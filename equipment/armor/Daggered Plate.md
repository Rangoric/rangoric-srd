---
srd-type: "armor"
section: "Equipment"
table-name: "Daggered plate"
category: "heavy"
cost-gp: 800
armor-bonus: 7
max-dex: 0
check-penalty: -7
spell-failure: 45
speed-30: 20
speed-20: 15
weight-lb: 50
dr-armor-bonus: 4
damage-reduction: "3/–"
status: draft
pi-review: 2026-11-11
tags: [item]
cards:
  - id: daggered-plate
    base: breaks-as-metal-armor
    name: "Daggered Plate"
    tags: [item, armor, heavy-armor, material/metal]
    settable-values: [size, spiked, cost, weight]
    hit-points: 35
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 500
    cost: 65000
    fixed-cost: 15000 # masterwork, the same at any size
    effects:
      - on: Armor
        type: base
        magnitude: 7
      - on: AC
        limit: query-dexterity-modifier
        to: 0
      - on: Armor Check Penalty
        type: armor
        magnitude: -7
---

# Daggered Plate

_Heavy armor._ Cost 800 gp; Armor Bonus +7; Maximum Dex Bonus 0; Armor Check Penalty –7; Arcane Spell Failure 45%; Speed 20 ft. (2) (30 ft.), 15 ft. (2) (20 ft.); Weight 50 lb. ^stats

This impressive suit of masterwork half-plate armor looks quite ornate, with exquisitely designed interlocking plates. At the shoulders, two blades are attached that, unless carefully examined, appear to be nothing more than part of the decoration. In order to discover the true nature of this type of armor, anyone examining it must succeed at an [[rangoric-srd/skills/Investigation|Investigation]] check (DC 20).

This type of armor is often used when infiltrating areas where weapons are forbidden. The main feature of the armor is that the blades on each shoulder can be unlocked from their positions and wielded as daggers. This armor is very, very uncommon, and never mass-produced. This ensures that the sequence of twists to unlock the blades is unique, thereby fooling suspicious individuals who try to remove the blades when searching the wearer. These suits of armor have saved many adventurers’ necks, although they have brought disaster upon others who have been discovered wearing them in the wrong place.
