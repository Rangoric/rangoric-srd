---
srd-type: "armor"
section: "Equipment"
table-name: "Wooden plate"
category: "medium"
cost-gp: 50
armor-bonus: 4
max-dex: 3
check-penalty: -4
spell-failure: 22
speed-30: 20
speed-20: 15
weight-lb: 25
dr-armor-bonus: 2
damage-reduction: "2/–"
status: draft
pi-review: 2026-11-11
tags: [item]
image: "[[rangoric-art/pictures/armor-default.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: wooden-plate
    base: breaks-as-wooden-armor
    name: "Wooden Plate"
    tags: [item, armor, medium-armor, material/wood]
    settable-values: [size, spiked, cost, weight]
    hit-points: 20
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 250
    cost: 5000
    effects:
      - on: Armor
        type: base
        magnitude: 4
      - on: AC
        limit: query-dexterity-modifier
        to: 3
      - on: Armor Check Penalty
        type: armor
        magnitude: -4
---

# Wooden Plate

_Medium armor_

![[rangoric-art/pictures/armor-default.png|300]]

- **Armor Bonus** +4
- **Max Dex Bonus** +3
- **Check Penalty** –4
- **Arcane Spell Failure** 22%
- **Speed** 20 ft. (15 ft. if base is 20 ft.)
- **Cost** 50 gp
- **Weight** 25 lb.

^stats

Carved from thick wooden plates, this armor hinders movement and is typically limited only to inflexible areas of the body, such as the forearms, shins and chest.

In warm or humid weather, the armor is more comfortable than studded leather. Wooden armor causes its wearer to suffer only a -3 penalty to Fortitude Defense against nonlethal damage from [[rangoric-srd/rules/Wilderness, Weather, and Environment#Heat Dangers|heat exposure]], instead of the usual -4. Wooden armor can be donned in 4 minutes, donned hastily in 1 minute, and removed in 1 minute.
