---
srd-type: "class-option"
section: "Class Options"
option-type: "order"
class: ["Cavalier"]
tags: [option-type/order]
status: draft
pi-review: 2026-11-08
cards:
  - id: order-of-the-cockatrice
    name: "Order of the Cockatrice"
    tags: [option-type/order]
    on: Demoralize DC Adds Charisma
    type: base
    magnitude: 1
    decks:
      - id: order-of-the-cockatrice-features
        name: "Order Features"
        cards: [order-of-the-cockatrice-challenge]
  - id: order-of-the-cockatrice-challenge
    name: "Order of the Cockatrice Challenge"
  - id: order-of-the-cockatrice-braggart
    name: "Braggart"
    tags: [order-ability/2]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: order-of-the-cockatrice
        count: 1
    decks:
      - id: order-of-the-cockatrice-braggart-feat
        name: "Bonus Feat"
        granted: true
        cards: [dazzling-display]
  - id: order-of-the-cockatrice-steal-glory
    name: "Steal Glory"
    tags: [order-ability/8]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: order-of-the-cockatrice
        count: 1
  - id: order-of-the-cockatrice-moment-of-triumph
    name: "Moment of Triumph"
    tags: [order-ability/15]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: order-of-the-cockatrice
        count: 1
---

# Order of the Cockatrice

_A [[rangoric-srd/classes/Cavalier#^cavalier-order|cavalier order]]._

A cavalier who belongs to this order serves only himself, working to further his own aims and increase his own prestige. Cavaliers of this order tend to be selfish and concerned only with personal goals and objectives.

**Edicts**: The cavalier must keep his own interests and aims above those of all others. He must always accept payment when it is due, rewards when earned, and an even (or greater) share of loot. The cavalier must take every opportunity to increase his own stature, prestige, and power.

**Challenge**: Whenever an order of the cockatrice cavalier issues a challenge, he receives a +1 morale bonus on all melee damage rolls made against the target of his challenge as long as he is the only creature threatening the target (not counting his mount). This bonus increases by +1 for every four levels the cavalier possesses.

**Skills**: An order of the cockatrice cavalier gains a +2 bonus on [[rangoric-srd/skills/Appraise|Appraise]] and [[rangoric-srd/skills/Performance|Performance]] checks. In addition, an order of the cockatrice cavalier adds his Charisma modifier to the DC on another creature's attempt to [[rangoric-srd/skills/Intimidation|demoralize]] him through [[rangoric-srd/skills/Intimidation|Intimidation]] (in addition to his Wisdom modifier, as normal).

## Order Abilities

A cavalier that belongs to the order of the cockatrice gains the following abilities as he increases in level.

**Braggart (Ex)**: At 2nd level, the cavalier can spend a standard action to extol his own accomplishments and battle prowess. He receives [[rangoric-srd/feats/Dazzling Display|Dazzling Display]] as a bonus feat. He does not need a weapon in hand to use this ability. The cavalier receives a +2 morale bonus on melee attack rolls made against demoralized targets.

**Steal Glory (Ex)**: At 8th level, the cavalier can steal the glory from another creature's successful strike. Whenever a creature other than the cavalier scores a critical hit against a target that the cavalier is threatening, he can make an attack of opportunity against the same target.

**Moment of Triumph (Ex)**: At 15th level, the cavalier can, as a free action, declare a moment of triumph. For 1 round, the cavalier receives a competence bonus equal to his Charisma modifier on all ability checks, attack rolls, damage rolls, defenses, and skill checks. This bonus is also added to his AC. In addition, any critical threats he makes are automatically confirmed. The cavalier can use this ability once per day.
