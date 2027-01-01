---
srd-type: "shield"
section: "Equipment"
table-name: "Shield, heavy steel"
category: "shield"
cost-gp: 20
armor-bonus: 2
check-penalty: -2
spell-failure: 15
weight-lb: 15
status: draft
pi-review: scanned 2026-10-15
tags: [item]
image: "[[rangoric-art/pictures/heavy-steel-shield.png]]"
cssclasses: [srd-card, srd-shield]
cards:
  - id: heavy-steel-shield
    base: breaks-as-heavy-steel-shield
    name: "Heavy Steel Shield"
    tags: [item, shield, held, material/metal]
    settable-values: [size, spiked, cost, weight]
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - heavy-shield-bash
          - heavy-spiked-shield-bash
    weight: 150
    cost: 2000
    effects:
      - on: Shield
        type: base
        magnitude: 2
      - on: Armor Check Penalty
        type: shield
        magnitude: -2
---

# Heavy Steel Shield

_Shield_

![[rangoric-art/pictures/heavy-steel-shield.png|300]]

- **Shield Bonus** +2
- **Check Penalty** –2
- **Arcane Spell Failure** 15%
- **Cost** 20 gp
- **Weight** 15 lb.

^stats

You strap a heavy steel shield to your forearm and grip it with your hand. A heavy shield is so heavy that you can’t use your shield hand for anything else. Whether wooden or steel, a heavy shield offers the same basic protection and attack benefits, though the two versions respond differently to some spells and effects (such as _[[rangoric-srd/spells/Rusting Grasp|rusting grasp]]_).

_Wooden or Steel_: Wooden and steel shields offer the same basic protection, though they respond differently to special attacks.

_Shield Bash Attacks_: You can bash an opponent with a heavy shield, using it as an off-hand weapon. See Table: Weapons for the damage dealt by a shield bash. Used this way, a heavy shield is a martial bludgeoning weapon. For the purpose of penalties on attack rolls, treat a heavy shield as a one-handed weapon. If you use your shield as a weapon, you lose its AC bonus until your next action (usually until the next round). An enhancement bonus on a shield does not improve the effectiveness of a shield bash made with it, but the shield can be made into a magic weapon in its own right.
