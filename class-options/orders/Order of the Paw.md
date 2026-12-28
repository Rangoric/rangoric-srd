---
srd-type: "class-option"
section: "Class Options"
option-type: "order"
class: ["Cavalier"]
ancestry: "[[rangoric-srd/ancestries/Halfling|halflings]]"
tags: [option-type/order]
status: draft
pi-review: 2026-11-08
cards:
  - id: order-of-the-paw
    name: "Order of the Paw"
    tags: [option-type/order]
    prerequisites:
      - query: query-ancestry-halfling
        count: 1
        as-of: levels
    on: Nature Untrained Use
    type: base
    magnitude: 1
    decks:
      - id: order-of-the-paw-class-skills
        name: "Class Skills"
        cards: [class-skill-nature, class-skill-fieldcraft]
      - id: order-of-the-paw-features
        name: "Order Features"
        cards: [order-of-the-paw-challenge]
  - id: order-of-the-paw-challenge
    name: "Order of the Paw Challenge"
  - id: order-of-the-paw-danger-ward
    name: "Danger Ward"
    tags: [order-ability/2]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: order-of-the-paw
        count: 1
  - id: order-of-the-paw-canine-ferocity
    name: "Canine Ferocity"
    tags: [order-ability/8]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: order-of-the-paw
        count: 1
  - id: order-of-the-paw-giant-slayer
    name: "Giant Slayer"
    tags: [order-ability/15]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: order-of-the-paw
        count: 1
---

# Order of the Paw

_A [[rangoric-srd/classes/Cavalier#^cavalier-order|cavalier order]]._

Only cavaliers who ride dogs or wolves are eligible to join this order. When they do, they pledge to defend their communities and other innocent folks by patrolling the wilderness and seeking out possible threats to both individuals and whole communities. These cavaliers hunt down potential danger with a ruthless efficiency and determination that others find surprising and even somewhat alarming.

**Ancestry**: an order of [[rangoric-srd/ancestries/Halfling|halfling]] cavaliers, from the halfling's ancestry options.

**Edicts**: The cavalier must strive to protect his community from rampaging monsters and fearsome conquerors alike. His first priority is to aid his own community, but he also is sworn to protect those who cannot protect themselves from such threats in the wild. He must never take any action that would put his community or an innocent creature in jeopardy. An order of the paw cavalier must take either a wolf or a dog as his mount.

**Challenge**: Whenever an order of the paw cavalier issues a challenge, his mount gains a +1 dodge bonus to AC as long as it is threatening the target of the cavalier's challenge and the cavalier is riding the mount. This bonus increases by +1 for every four levels the cavalier possesses.

**Skills**: An order of the paw cavalier adds [[rangoric-srd/skills/Nature|Nature]] and [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] to his list of class skills. He can make Nature checks untrained. Also, an order of the paw cavalier is adept at following tracks while mounted, using his mount's speed rather than his own to determine the penalty for tracking while moving, whether he is mounted or not.

## Order Abilities

A cavalier belonging to the order of the paw gains the following abilities as he increases in level.

**Danger Ward (Ex)**: At 2nd level, the cavalier can ready his allies for impending danger. As a standard action, he can ready all allies within 30 feet of the danger ahead, granting a bonus to a single defense (Fortitude, Reflex or Will) that he chooses when he grants this boon. At any point in the next minute, when an attack against that defense hits these allies, they can choose to make the attack reroll, with a +4 competence bonus to their defense, as an immediate action, but must take the result of the reroll even if it is worse for them. He can use this ability up to three times per day, once for each defense.

**Canine Ferocity (Ex)**: At 8th level, when the cavalier uses his wolf or dog mount to perform a [[rangoric-srd/combat/Combat Maneuvers#Bull Rush|bull rush]] or [[rangoric-srd/combat/Combat Maneuvers#Overrun|overrun]] maneuver, the mount is considered to be one size category larger for the purposes of determining the size of creature it is maneuvering against and the mount's CMB. He also receives a bonus feat, chosen from the following list: [[rangoric-srd/feats/Mounted Combat|Mounted Combat]], [[rangoric-srd/feats/Ride-By Attack|Ride-By Attack]], [[rangoric-srd/feats/Skill Focus|Skill Focus]] (Animal Handling), [[rangoric-srd/feats/Spirited Charge|Spirited Charge]], [[rangoric-srd/feats/Trample|Trample]], or [[rangoric-srd/feats/Unseat|Unseat]]. He must qualify for the feat selected.

**Giant Slayer (Ex)**: At 15th level, when the cavalier hits the target of his challenge with a melee attack, and that target is at least two size categories larger than the cavalier, he gains a bonus on damage rolls equal to 1/2 his cavalier level. This damage is multiplied on a critical hit.
