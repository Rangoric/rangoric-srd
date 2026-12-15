---
srd-type: "class-option"
section: "Class Options"
option-type: "order"
class: ["Cavalier"]
tags: [option-type/order]
status: draft
pi-review: 2026-11-08
cards:
  - id: order-of-the-seal
    name: "Order of the Seal"
    tags: [option-type/order]
    decks:
      - id: order-of-the-seal-class-skills
        name: "Class Skills"
        cards: [class-skill-engineering, class-skill-sleight-of-hand]
      - id: order-of-the-seal-features
        name: "Order Features"
        cards: [order-of-the-seal-challenge]
  - id: order-of-the-seal-challenge
    name: "Order of the Seal Challenge"
  - id: order-of-the-seal-keeper
    name: "Keeper"
    tags: [order-ability/2]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: order-of-the-seal
        count: 1
  - id: order-of-the-seal-i-shall-not-be-moved
    name: "I Shall Not Be Moved"
    tags: [order-ability/8]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: order-of-the-seal
        count: 1
  - id: order-of-the-seal-staggering-assault
    name: "Staggering Assault"
    tags: [order-ability/15]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: order-of-the-seal
        count: 1
---

# Order of the Seal

_A [[rangoric-srd/classes/Cavalier#^cavalier-order|cavalier order]]._

Cavaliers of the order of the seal are a secretive order, each charged with the protection of a specific object (such as a dangerous magic item), place (a lost temple), or secret (that a certain peasant is actually the last descendant of the royal line). Such cavaliers are the defenders of ancient traditions or the servants of rulers with important secrets to hide, sometimes having to search out such secrets in order to properly protect and preserve them.

**Edicts**: The cavalier must guard his sworn charge with all he has: his health, his honor, and his very life. If his charge is a place, he must keep intruders out. If it is a thing, he must keep it safe from thieves—and restore the item to its rightful place if taken.

**Challenge**: An order of the seal cavalier can make a free [[rangoric-srd/combat/Combat Maneuvers#Bull Rush|bull rush]] or [[rangoric-srd/combat/Combat Maneuvers#Trip|trip]] combat maneuver anytime he takes the full-attack action against the target of his challenge. This free combat maneuver does not provoke an attack of opportunity.

**Skills**: An order of the seal cavalier adds [[rangoric-srd/skills/Engineering|Engineering]] (Int) and [[rangoric-srd/skills/Sleight of Hand|Sleight of Hand]] (Dex) to his list of class skills, and gains a +2 bonus on [[rangoric-srd/skills/Linguistics|Linguistics]] checks. Whenever the cavalier uses [[rangoric-srd/skills/Deception|Deception]] to conceal information about his sworn charge, he receives a competence bonus equal to 1/2 his cavalier level (minimum +1).

## Order Abilities

A cavalier belonging to the order of the seal gains the following abilities as he increases in level.

**Keeper (Ex)**: At 2nd level, once per day the cavalier must select a location, or a secret that he has sworn to protect. If he chooses a location, he gains a +2 morale bonus on attack rolls when directly defending his charge. If he chooses a secret, he gains a +2 morale bonus on defenses and opposed checks to resist revealing information about his charge. He gains these bonuses until he picks a new object, location, or secret to protect.

**I Shall Not Be Moved (Ex)**: At 8th level, the cavalier can draw on his dedication to overcome physical weakness. Whenever the cavalier does not move more than a 5-foot step, he receives a +2 dodge bonus to his CMD to resist bull rush, overrun, reposition, and trip combat maneuvers until his next turn.

**Staggering Assault (Ex)**: At 15th level, the cavalier can drive opponents back without giving ground. As a full action, the cavalier can make a single attack at his highest attack bonus. If the attack hits, the attack does damage as normal, and the cavalier may attempt a [[rangoric-srd/combat/Combat Maneuvers#Bull Rush|bull rush]] against the target. The cavalier gains a bonus on the bull rush combat maneuver check equal to half the amount of damage dealt on the initial attack.
