---
srd-type: "class-option"
section: "Class Options"
option-type: "order"
class: ["Cavalier"]
tags: [option-type/order]
status: draft
pi-review: 2026-11-17
cards:
  - id: order-of-the-shroud
    name: "Order of the Shroud"
    tags: [option-type/order]
    effects:
      - on: Theology Untrained Use
        type: base
        magnitude: 1
    decks:
      - id: order-of-the-shroud-class-skills
        name: "Class Skills"
        cards: [class-skill-society, class-skill-theology]
      - id: order-of-the-shroud-features
        name: "Order Features"
        cards: [order-of-the-shroud-challenge]
  - id: order-of-the-shroud-challenge
    name: "Order of the Shroud Challenge"
  - id: order-of-the-shroud-spiritual-shield
    name: "Spiritual Shield"
    tags: [order-ability/2]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: order-of-the-shroud
        count: 1
  - id: order-of-the-shroud-destroyer-of-the-undead
    name: "Destroyer of the Undead"
    tags: [order-ability/8]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: order-of-the-shroud
        count: 1
  - id: order-of-the-shroud-stand-against-darkness
    name: "Stand Against Darkness"
    tags: [order-ability/15]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: order-of-the-shroud
        count: 1
---

# Order of the Shroud

_A [[rangoric-srd/classes/Cavalier#^cavalier-order|cavalier order]]._

Cavaliers of this order seek out and destroy undead and those who harbor or create them. They scour old crypts, graveyards, and battlefields to bring eternal rest.

**Edicts**: The cavalier must protect the common folk from the scourge of the undead. He must seek out and destroy the restless dead and give aid to those haunted by them. He must protect those who cannot defend themselves, and root out sources that birth the corruption of life and death.

**Challenge**: Whenever an order of the shroud cavalier issues a challenge to an undead creature, he receives a +1 morale bonus on attack rolls against the target of his challenge for 1 minute. The bonus increases by 1 for every 4 class levels the cavalier possesses.

**Skills**: An order of the shroud cavalier adds [[rangoric-srd/skills/Society|Society]] (Int) and [[rangoric-srd/skills/Theology|Theology]] (Int) to his list of class skills. An order of the shroud cavalier can attempt Theology checks untrained. If he has ranks in that skill, as long as a Theology check involves undead or haunts, he receives a bonus on the check equal to 1/2 his cavalier level (minimum +1).

## Order Abilities

A cavalier belonging to the order of the shroud gains the following abilities as he increases in level.

**Spiritual Shield (Su)**: At 2nd level, the cavalier can call upon the spirits of the fallen for protection. Once per day as an immediate action when attacked by an undead target of his challenge, the cavalier can gain a deflection bonus equal to his Charisma modifier to his AC against that attack. The cavalier must decide to use this ability before the attack roll.

**Destroyer of the Undead (Su)**: At 8th level, the cavalier’s weapons are treated as having the cavalier’s alignment for the purpose of overcoming the damage reduction of undead creatures. Against an undead target of his challenge, the cavalier automatically overcomes all damage reduction that undead possesses.

**Stand Against Darkness (Ex or Su)**: At 15th level, the cavalier can take revenge on undead that dare strike him or those he seeks to protect. Whenever an undead creature that is the subject of his challenge hits the cavalier or an adjacent ally with a melee attack, the creature provokes an attack of opportunity from the cavalier. The cavalier gains a +2 morale bonus on attacks of opportunity provoked as a result of this ability. If an undead subject of the cavalier’s challenge threatens a critical hit against the cavalier, the cavalier gains a deflection bonus equal to his Charisma modifier against the confirmation roll. This bonus functions as a supernatural ability.
