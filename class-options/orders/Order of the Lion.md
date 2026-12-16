---
srd-type: "class-option"
section: "Class Options"
option-type: "order"
class: ["Cavalier"]
tags: [option-type/order]
status: draft
pi-review: 2026-11-08
cards:
  - id: order-of-the-lion
    name: "Order of the Lion"
    tags: [option-type/order]
    effects:
      - on: Society Untrained Use
        type: base
        magnitude: 1
    decks:
      - id: order-of-the-lion-class-skills
        name: "Class Skills"
        cards: [class-skill-society]
      - id: order-of-the-lion-features
        name: "Order Features"
        cards: [order-of-the-lion-challenge]
  - id: order-of-the-lion-challenge
    name: "Order of the Lion Challenge"
  - id: order-of-the-lion-lions-call
    name: "Lion's Call"
    tags: [order-ability/2]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: order-of-the-lion
        count: 1
  - id: order-of-the-lion-for-the-king
    name: "For the King"
    tags: [order-ability/8]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: order-of-the-lion
        count: 1
  - id: order-of-the-lion-shield-of-the-liege
    name: "Shield of the Liege"
    tags: [order-ability/15]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: order-of-the-lion
        count: 1
---

# Order of the Lion

_A [[rangoric-srd/classes/Cavalier#^cavalier-order|cavalier order]]._

A cavalier who belongs to this order has pledged himself to a sovereign; be it a king, queen, or even the local warlord. Cavaliers of this order are stalwart and dedicated to their cause, willing to go any length to ensure the safety of their lord and his domain.

**Edicts**: The cavalier must protect the life and lands of his sovereign at all costs. He must obey the commands of his sovereign without question. He must strive to expand the power and prestige of his realm.

**Challenge**: Whenever an order of the lion cavalier issues a challenge, he receives a +1 dodge bonus to his AC against attacks made by the target of his challenge. This bonus increases by +1 for every four levels the cavalier possesses.

**Skills**: An order of the lion cavalier adds [[rangoric-srd/skills/Society|Society]] (Int) to his list of class skills. An order of the lion cavalier can make Society checks untrained. If he has ranks in the skill, he receives a bonus on the check equal to 1/2 his cavalier level (minimum +1) as long as the check involves his sovereign.

## Order Abilities

A cavalier belonging to the order of the lion gains the following abilities as he increases in level.

**Lion's Call (Ex)**: At 2nd level, an order of the lion cavalier gains the ability to rally his allies. As a standard action, he can give an encouraging speech which grants all allies within 60 feet a competence bonus to their defenses against fear equal to his Charisma modifier and a +1 competence bonus on attack rolls for a number of rounds equal to his cavalier level. If an ally within range is under the effect of a spell or ability that causes him to be frightened or panicked, he can immediately make the effect attack him again, and a miss ends it (if allowed).

**For the King (Ex)**: At 8th level, an order of the lion cavalier can call out to his allies, inspiring them to greatness. As a swift action, the cavalier can grant a competence bonus equal to his Charisma modifier on all attack and damage rolls to all allies within 30 feet. This bonus lasts for 1 round. This ability can be used once per combat.

**Shield of the Liege (Ex)**: At 15th level, an order of the lion cavalier can protect those around him. Allies that are adjacent to the cavalier receive a +2 shield bonus to their AC. In addition, as an immediate action, the cavalier can redirect an attack made at a creature adjacent to himself, as long as the creature making the attack is within the cavalier's reach. This ability must be declared before the attack roll is made. The attack is made against the cavalier's AC and defenses, even if the creature could not normally reach or attack the cavalier. The cavalier loses any cover or concealment bonuses when subject to the redirected attack.
