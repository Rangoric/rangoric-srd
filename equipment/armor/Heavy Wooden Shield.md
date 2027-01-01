---
srd-type: "shield"
section: "Equipment"
table-name: "Shield, heavy wooden"
category: "shield"
cost-gp: 7
armor-bonus: 2
check-penalty: -2
spell-failure: 15
weight-lb: 10
status: draft
pi-review: scanned 2026-10-15
tags: [item]
image: "[[rangoric-art/pictures/heavy-shield.png]]"
cssclasses: [srd-card, srd-shield]
cards:
  - id: heavy-wooden-shield
    base: breaks-as-heavy-wooden-shield
    name: "Heavy Wooden Shield"
    tags: [item, shield, held, material/wood]
    settable-values: [size, spiked, cost, weight]
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - heavy-shield-bash
          - heavy-spiked-shield-bash
    weight: 100
    cost: 700
    effects:
      - on: Shield
        type: base
        magnitude: 2
      - on: Armor Check Penalty
        type: shield
        magnitude: -2
---

# Heavy Wooden Shield

_Shield_

![[rangoric-art/pictures/heavy-shield.png|300]]

- **Shield Bonus** +2
- **Check Penalty** –2
- **Arcane Spell Failure** 15%
- **Cost** 7 gp
- **Weight** 10 lb.

^stats

A heavy wooden shield is essentially the same as a heavy steel shield, except that it responds differently to some spells and effects (such as _[[rangoric-srd/spells/Rusting Grasp|rusting grasp]]_). You strap a shield to your forearm and grip it with your hand. A heavy shield is so heavy that you can’t use your shield hand for anything else.

_Wooden or Steel_: Wooden and steel shields offer the same basic protection, though they respond differently to special attacks.

_Shield Bash Attacks_: You can bash an opponent with a heavy shield, using it as an off-hand weapon. See Table: Weapons for the damage dealt by a shield bash. Used this way, a heavy shield is a martial bludgeoning weapon. For the purpose of penalties on attack rolls, treat a heavy shield as a one-handed weapon. If you use your shield as a weapon, you lose its AC bonus until your next action (usually until the next round). An enhancement bonus on a shield does not improve the effectiveness of a shield bash made with it, but the shield can be made into a magic weapon in its own right.
