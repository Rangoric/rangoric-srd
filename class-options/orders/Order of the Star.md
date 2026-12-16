---
srd-type: "class-option"
section: "Class Options"
option-type: "order"
class: ["Cavalier"]
tags: [option-type/order]
status: draft
pi-review: 2026-11-08
cards:
  - id: order-of-the-star
    name: "Order of the Star"
    tags: [option-type/order]
    effects:
      - on: Theology Untrained Use
        type: base
        magnitude: 1
    decks:
      - id: order-of-the-star-class-skills
        name: "Class Skills"
        cards: [class-skill-fieldcraft, class-skill-medicine, class-skill-theology]
      - id: order-of-the-star-features
        name: "Order Features"
        cards: [order-of-the-star-challenge]
  - id: order-of-the-star-challenge
    name: "Order of the Star Challenge"
  - id: order-of-the-star-calling
    name: "Calling"
    tags: [order-ability/2]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: order-of-the-star
        count: 1
  - id: order-of-the-star-for-the-faith
    name: "For the Faith"
    tags: [order-ability/8]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: order-of-the-star
        count: 1
  - id: order-of-the-star-retribution
    name: "Retribution"
    tags: [order-ability/15]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: order-of-the-star
        count: 1
---

# Order of the Star

_A [[rangoric-srd/classes/Cavalier#^cavalier-order|cavalier order]]._

Cavaliers who join the order of the star dedicate themselves to the protection and service of a faith and its members. Cavaliers belonging to this order tend to follow many of the tenets and guides of the religion that they serve. When a cavalier joins this order, he should select a single religion to serve.

**Edicts**: The cavalier must strive to protect the faith and all those who follow its teachings, from priest to common man. He must adhere to the strictures of the faith, promote its cause whenever possible, and serve the agents of the divine.

**Challenge**: Whenever an order of the star cavalier issues a challenge, he receives a +1 morale bonus on all his defenses as long as he is threatening the target of his challenge. This bonus increases by +1 for every four levels the cavalier possesses.

**Skills**: An order of the star cavalier adds [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] (Wis), [[rangoric-srd/skills/Medicine|Medicine]] (Int) and [[rangoric-srd/skills/Theology|Theology]] (Int) to his list of class skills. An order of the star cavalier can make Theology checks untrained. If he has ranks in the skill, he receives a bonus on the check equal to 1/2 his cavalier level (minimum +1) as long as the check involves his chosen faith.

## Order Abilities

An order of the star cavalier gains the following abilities as he increases in level.

**Calling (Ex)**: At 2nd level, the cavalier can make a short prayer as a standard action, filling him with confidence in his abilities. At any point in the next minute, he can receive a competence bonus on an ability check, attack roll, defense, or skill check equal to his Charisma modifier. He must declare that he is using this bonus before the roll is made. He can use this ability up to four times per day, once for each type of check or roll. In addition, the cavalier adds 1/2 his cavalier level to any levels of paladin or cleric he might possess for the purposes of determining the effects of [[rangoric-srd/combat/Combat Special Attacks#Channel Energy|channel energy]] or [[rangoric-srd/classes/Paladin#^paladin-lay-on-hands|lay on hands]].

**For the Faith (Ex)**: At 8th level, the cavalier can call upon his faith to bolster himself in combat. As a free action, the cavalier can call out the name of his deity, granting him a morale bonus on attack rolls equal to his Charisma modifier for 1 round. In addition, any allies within 30 feet that share his faith also receive half this bonus (minimum +1). The cavalier can use this ability once per day, plus one additional time per day at 12th level and every four levels thereafter.

**Retribution (Ex)**: At 15th level, the cavalier can take retribution on those who dare to strike an agent of his faith. Whenever an enemy makes a successful melee attack against the cavalier or an adjacent ally devoted to the same faith as the cavalier, the enemy provokes an attack of opportunity from the cavalier. The cavalier receives a +2 morale bonus on the attack of opportunity. If the attack made by the enemy was a critical hit, the cavalier may treat the enemy as the target of his challenge for the attack of opportunity. The cavalier can use this ability once per round.
