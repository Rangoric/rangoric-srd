---
srd-type: "class-option"
section: "Class Options"
option-type: "order"
class: ["Cavalier"]
tags: [option-type/order]
status: draft
pi-review: 2026-11-17
cards:
  - id: order-of-the-eastern-star
    name: "Order of the Eastern Star"
    tags: [option-type/order]
    effects:
      - on: Arcana Untrained Use
        type: base
        magnitude: 1
      - on: Theology Untrained Use
        type: base
        magnitude: 1
    decks:
      - id: order-of-the-eastern-star-class-skills
        name: "Class Skills"
        cards: [class-skill-arcana, class-skill-theology]
      - id: order-of-the-eastern-star-features
        name: "Order Features"
        cards: [order-of-the-eastern-star-challenge]
      - id: order-of-the-eastern-star-feat
        name: "Bonus Feat"
        granted: true
        cards: [psychic-sensitivity]
  - id: order-of-the-eastern-star-challenge
    name: "Order of the Eastern Star Challenge"
  - id: order-of-the-eastern-star-guarded
    name: "Guarded"
    tags: [order-ability/2]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: order-of-the-eastern-star
        count: 1
  - id: order-of-the-eastern-star-pierce-the-guard
    name: "Pierce the Guard"
    tags: [order-ability/8]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: order-of-the-eastern-star
        count: 1
  - id: order-of-the-eastern-star-one-purpose
    name: "One Purpose"
    tags: [order-ability/15]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: order-of-the-eastern-star
        count: 1
---

# Order of the Eastern Star

_A [[rangoric-srd/classes/Cavalier#^cavalier-order|cavalier order]]._

Cavaliers of this order keep dangerous secrets hidden from the world and secretly protect it against threats from beyond the mortal realms, concerned less with morality than with the survival of society itself.

**Edicts**: The cavalier must preserve the secrets of his order while acting to protect civilization against occult threats. He must thwart the schemes of otherworldly horrors and must give his order a full accounting of any potential threats.

**Challenge**: Whenever a cavalier of the order of the eastern star issues a challenge, he receives a +1 dodge bonus to AC and a +1 insight bonus on defenses against the attacks and abilities of the target of his challenge. He must be wearing light armor and carrying no more than a [[rangoric-srd/rules/Carrying, Movement, and Exploration#Carrying Capacity|light load]] to receive these bonuses. These bonuses increase by 1 for every 4 class levels the cavalier possesses.

**Skills**: A cavalier belonging to the order of the eastern star adds [[rangoric-srd/skills/Arcana|Arcana]] (Int) and [[rangoric-srd/skills/Theology|Theology]] (Int) to his class skills. He can attempt Arcana and Theology checks untrained. If he has ranks in these skills, as long as a check involves knowledge of the occult or supernatural, he receives a bonus on the check equal to 1/2 his cavalier level (minimum +1).

**Feats**: A cavalier of this order gains [[rangoric-srd/feats/Psychic Sensitivity|Psychic Sensitivity]] as a bonus feat.

## Order Abilities

A cavalier belonging to this order gains the following abilities as he increases in level.

**Guarded (Ex)**: At 2nd level, the cavalier gains DR 1/— and a +2 morale bonus on defenses when wearing light armor or no armor and [[rangoric-srd/combat/Combat Actions#^fighting-defensively-as-a-standard-action|fighting defensively]] or using [[rangoric-srd/feats/Combat Expertise|Combat Expertise]]. At 6th level and every 4 levels thereafter, this DR increases by 1. He loses the benefits of this ability if carrying a medium or heavier load.

**Pierce the Guard (Ex)**: At 8th level, when attacking with a light or one-handed weapon, the cavalier ignores the penalty for fighting defensively or using Combat Expertise on his first melee attack roll each round. If fighting with two weapons, he ignores the penalty for the first attack with each weapon, as long as the off-hand weapon is a light weapon. The cavalier can’t use this ability with double weapons.

**One Purpose (Ex)**: At 15th level, the cavalier’s [[rangoric-srd/classes/Cavalier#^cavalier-mount|mount]] shares the benefits of the cavalier’s guarded ability as long as both are wearing light or no armor and carrying no more than a light load. The cavalier must fight defensively or use Combat Expertise to grant these benefits, but the mount need not. In addition, the mount gains all the benefits of the cavalier’s challenge, regardless of what [[rangoric-srd/equipment/gear/Barding|barding]] it wears.
