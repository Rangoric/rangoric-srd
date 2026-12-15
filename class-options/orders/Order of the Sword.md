---
srd-type: "class-option"
section: "Class Options"
option-type: "order"
class: ["Cavalier"]
tags: [option-type/order]
status: draft
pi-review: 2026-11-08
cards:
  - id: order-of-the-sword
    name: "Order of the Sword"
    tags: [option-type/order]
    decks:
      - id: order-of-the-sword-class-skills
        name: "Class Skills"
        cards: [class-skill-society, class-skill-theology]
      - id: order-of-the-sword-features
        name: "Order Features"
        cards: [order-of-the-sword-challenge]
  - id: order-of-the-sword-challenge
    name: "Order of the Sword Challenge"
  - id: order-of-the-sword-by-my-honor
    name: "By My Honor"
    tags: [order-ability/2]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: order-of-the-sword
        count: 1
  - id: order-of-the-sword-mounted-mastery
    name: "Mounted Mastery"
    tags: [order-ability/8]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: order-of-the-sword
        count: 1
  - id: order-of-the-sword-knights-challenge
    name: "Knight's Challenge"
    tags: [order-ability/15]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: order-of-the-sword
        count: 1
---

# Order of the Sword

_A [[rangoric-srd/classes/Cavalier#^cavalier-order|cavalier order]]._

Cavaliers who join the order of the sword dedicate their lives to the code of chivalry, living a life of honor, valor, and fairness. Cavaliers of this order tend to swear service to a lord or a lady. Of all the orders, the order of the sword is perhaps the broadest in terms of its focus and ideals.

**Edicts**: The cavalier must show courage in the face of danger, mercy to those who have wronged him, and charity to the poor and the meek. He must be just and honorable at all times and in all things. He must defend his honor and, above all else, the honor of those he serves.

**Challenge**: Whenever an order of the sword cavalier issues a challenge, he receives a +1 morale bonus on attack rolls against the target of his challenge so long as he is astride his mount. The bonus increases by +1 for every four levels the cavalier possesses.

**Skills**: An order of the sword cavalier adds [[rangoric-srd/skills/Society|Society]] (Int) and [[rangoric-srd/skills/Theology|Theology]] (Int) to his list of class skills. Whenever the cavalier uses [[rangoric-srd/skills/Sense Motive|Sense Motive]] to oppose a [[rangoric-srd/skills/Deception|Deception]] check, he receives a competence bonus on the check equal to 1/2 his cavalier level (minimum +1).

## Order Abilities

An order of the sword cavalier receives the following abilities as he increases in level.

**By My Honor (Ex)**: At 2nd level, the cavalier must select one alignment. As long as he maintains the selected alignment, he receives a +2 morale bonus to one defense of his choice.

**Mounted Mastery (Ex)**: At 8th level, the cavalier ignores the armor check penalty when using the [[rangoric-srd/skills/Animal Handling|Animal Handling]] skill to ride, regardless of whether or not the creature he is riding is his mount. Whenever he makes a charge attack while mounted, he receives a +4 dodge bonus to his AC to avoid attacks set against his charge. When making such an attack, he can add his mount's Strength modifier to the damage roll, in addition to his own. He also receives a bonus feat, chosen from the following list: [[rangoric-srd/feats/Mounted Combat|Mounted Combat]], [[rangoric-srd/feats/Ride-By Attack|Ride-By Attack]], [[rangoric-srd/feats/Skill Focus|Skill Focus]] (Animal Handling), [[rangoric-srd/feats/Spirited Charge|Spirited Charge]], [[rangoric-srd/feats/Trample|Trample]], or [[rangoric-srd/feats/Unseat|Unseat]]. He must qualify for the feat selected.

**Knight's Challenge (Ex)**: At 15th level, the cavalier can make a knight's challenge once per day. This functions like a normal challenge, but the cavalier adds his Charisma bonus on all attack rolls and damage rolls made against the target of his challenge. In addition, he receives a +4 circumstance bonus on attack rolls made to confirm critical hits against the target of his knight's challenge.
