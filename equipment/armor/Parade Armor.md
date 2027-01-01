---
srd-type: "armor"
section: "Equipment"
table-name: "Parade"
aliases:
  - "Parade"
category: "light"
cost-gp: 25
armor-bonus: 3
max-dex: 5
check-penalty: -1
spell-failure: 15
speed-30: 30
speed-20: 20
weight-lb: 20
status: draft
pi-review: 2026-11-22
tags: [item]
image: "[[rangoric-art/pictures/parade-armor.png]]"
cssclasses: [srd-card, srd-armor]
cards:
  - id: parade-armor
    base: breaks-as-leather-armor
    name: "Parade Armor (Leather)"
    tags: [item, armor, light-armor]
    settable-values: [size, spiked, cost, weight]
    hit-points: 15
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - spiked-armor-bash
    weight: 200
    cost: 2500
    effects:
      - on: Armor
        type: base
        magnitude: 3
      - on: AC
        limit: query-dexterity-modifier
        to: 5
      - on: Armor Check Penalty
        type: armor
        magnitude: -1
  - id: parade-armor-metal
    base: parade-armor
    name: "Parade Armor (Metal)"
    tags: [material/metal]
    hardness: 10
    counts-as: parade-armor
---

# Parade Armor

_Light armor_

![[rangoric-art/pictures/parade-armor.png|300]]

- **Armor Bonus** +3
- **Max Dex Bonus** +5
- **Check Penalty** –1
- **Arcane Spell Failure** 15%
- **Speed** Not reduced
- **Cost** 25 gp
- **Weight** 20 lb.

^stats

Most wealthy countries with standing armies have a different uniform for use in showy noncombat situations such as parades, coronation ceremonies, and so on. The appearance of this armor varies by the country of origin and the branch of the military, but still provides some protection in case the soldier needs to fight while in parade dress. For example, one country's parade armor may be a chain shirt, tabard, leather greaves, and a winged helm. If you're wearing a country's parade armor, you gain a +2 circumstance bonus on [[rangoric-srd/skills/Persuasion|Persuasion]] and [[rangoric-srd/skills/Intimidation|Intimidation]] checks to influence a person from that country. Depending on the country, parade armor is crafted from leather, metal, or a mixture of both. Whether it counts as metal armor is chosen when it is made or bought; its statistics are the same either way.
