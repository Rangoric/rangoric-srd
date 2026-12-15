---
srd-type: "class-option"
section: "Class Options"
option-type: "order"
class: ["Cavalier"]
tags: [option-type/order]
status: draft
pi-review: 2026-11-08
cards:
  - id: order-of-the-dragon
    name: "Order of the Dragon"
    tags: [option-type/order]
    decks:
      - id: order-of-the-dragon-class-skills
        name: "Class Skills"
        cards: [class-skill-perception, class-skill-investigation, class-skill-fieldcraft]
      - id: order-of-the-dragon-features
        name: "Order Features"
        cards: [order-of-the-dragon-challenge]
  - id: order-of-the-dragon-challenge
    name: "Order of the Dragon Challenge"
  - id: order-of-the-dragon-aid-allies
    name: "Aid Allies"
    tags: [order-ability/2]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: order-of-the-dragon
        count: 1
  - id: order-of-the-dragon-strategy
    name: "Strategy"
    tags: [order-ability/8]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: order-of-the-dragon
        count: 1
  - id: order-of-the-dragon-act-as-one
    name: "Act as One"
    tags: [order-ability/15]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: order-of-the-dragon
        count: 1
---

# Order of the Dragon

_A [[rangoric-srd/classes/Cavalier#^cavalier-order|cavalier order]]._

Cavaliers belonging to the order of the dragon dedicate themselves to a group of like-minded individuals, be it a mercenary company or a small band of adventurers. These cavaliers believe in loyalty and friendship, and are willing to lay down their lives to protect their allies.

**Edicts**: The cavalier must remain loyal to his allies and must always work to further the aims of the group. He must protect his allies from harm and defend their honor when called into doubt.

**Challenge**: Whenever an order of the dragon cavalier issues a challenge, his allies receive a +1 circumstance bonus on melee attack rolls against the target of his challenge whenever he is threatening the target. This bonus increases by +1 for every four levels the cavalier possesses.

**Skills**: An order of the dragon cavalier adds [[rangoric-srd/skills/Perception|Perception]] (Wis), [[rangoric-srd/skills/Investigation|Investigation]] (Int) and [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] (Wis) to his list of class skills. In addition, whenever an order of the dragon cavalier uses Fieldcraft to provide food and water for his allies or to protect his allies from harsh weather, he receives a bonus on the check equal to 1/2 his cavalier level (minimum +1).

## Order Abilities

A cavalier that belongs to the order of the dragon gains the following abilities as he increases in level.

**Aid Allies (Ex)**: At 2nd level, whenever an order of the dragon cavalier uses the [[rangoric-srd/combat/Combat Special Attacks#Aid Another|aid another]] action to assist one of his allies, the ally receives a +3 bonus to his Armor Class, attack roll, defense, or skill check. At 8th level, and every six levels thereafter, this bonus increases by an additional +1.

**Strategy (Ex)**: At 8th level, the cavalier can spend a standard action to grant one of a number of bonuses to all allies within 30 feet (including himself). The allies must be able to see or hear the cavalier to receive this bonus. The cavalier can grant a +2 dodge bonus to AC for 1 round, a +2 morale bonus on all attack rolls for 1 round, or the ability to move up to their speed as an immediate action once. The cavalier can grant a different bonus to each ally within range, but allies can only benefit from this ability once per combat.

**Act as One (Ex)**: At 15th level, the cavalier can spend a standard action to move up to his speed and make a melee attack. All allies within 30 feet can also move up to their speed and make a melee attack as an immediate action. This movement and attack can be made as a charge if the movement qualifies. All attacks are made at a +2 bonus (this stacks with the bonus from a charge) and all participants receive a +2 dodge bonus to their AC for 1 round. A cavalier can use this ability once per combat.
