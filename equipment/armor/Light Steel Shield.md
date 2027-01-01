---
srd-type: "shield"
section: "Equipment"
table-name: "Shield, light steel"
category: "shield"
cost-gp: 9
armor-bonus: 1
check-penalty: -1
spell-failure: 5
weight-lb: 6
status: draft
pi-review: scanned 2026-10-15
tags: [item]
image: "[[rangoric-art/pictures/light-shield.png]]"
cssclasses: [srd-card, srd-shield]
cards:
  - id: light-steel-shield
    base: breaks-as-light-steel-shield
    name: "Light Steel Shield"
    tags: [item, shield, held, material/metal]
    settable-values: [size, spiked, cost, weight]
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - light-shield-bash
          - light-spiked-shield-bash
    weight: 60
    cost: 900
    effects:
      - on: Shield
        type: base
        magnitude: 1
      - on: Armor Check Penalty
        type: shield
        magnitude: -1
---

# Light Steel Shield

_Shield_

![[rangoric-art/pictures/light-shield.png|300]]

- **Shield Bonus** +1
- **Check Penalty** –1
- **Arcane Spell Failure** 5%
- **Cost** 9 gp
- **Weight** 6 lb.

^stats

You strap a light steel shield to your forearm and grip it with your hand. A light shield’s weight lets you carry other items in that hand, although you cannot use weapons with it. Whether wooden or steel, a light shield offers the same basic protection and attack benefits, though the two varieties respond differently to some spells and effects (such as _[[rangoric-srd/spells/Rusting Grasp|rusting grasp]]_).

_Wooden or Steel_: Wooden and steel shields offer the same basic protection, though they respond differently to special attacks.

_Shield Bash Attacks_: You can bash an opponent with a light shield, using it as an off-hand weapon. See Table: Weapons for the damage dealt by a shield bash. Used this way, a light shield is a martial bludgeoning weapon. For the purpose of penalties on attack rolls, treat a light shield as a light weapon. If you use your shield as a weapon, you lose its AC bonus until your next action (usually until the next round). An enhancement bonus on a shield does not improve the effectiveness of a shield bash made with it, but the shield can be made into a magic weapon in its own right.
