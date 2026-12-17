---
srd-type: "class-option"
section: "Class Options"
option-type: "order"
class: ["Cavalier"]
tags: [option-type/order]
status: draft
pi-review: 2026-11-08
cards:
  - id: order-of-the-shield
    name: "Order of the Shield"
    tags: [option-type/order]
    decks:
      - id: order-of-the-shield-class-skills
        name: "Class Skills"
        cards: [class-skill-fieldcraft, class-skill-medicine, class-skill-society]
      - id: order-of-the-shield-features
        name: "Order Features"
        cards: [order-of-the-shield-challenge]
  - id: order-of-the-shield-challenge
    name: "Order of the Shield Challenge"
  - id: order-of-the-shield-resolute
    name: "Resolute"
    tags: [order-ability/2]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: order-of-the-shield
        count: 1
  - id: order-of-the-shield-stem-the-tide
    name: "Stem the Tide"
    tags: [order-ability/8]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: order-of-the-shield
        count: 1
    decks:
      - id: order-of-the-shield-stem-the-tide-feat
        name: "Bonus Feat"
        granted: true
        cards: [stand-still]
  - id: order-of-the-shield-protect-the-meek
    name: "Protect the Meek"
    tags: [order-ability/15]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: order-of-the-shield
        count: 1
---

# Order of the Shield

_A [[rangoric-srd/classes/Cavalier#^cavalier-order|cavalier order]]._

Cavaliers who join the order of the shield devote their lives to protecting the common folk, from the simple farmer to the honest craftsman. These cavaliers stand before the tide, protecting the innocent from roving marauders and hungry monsters.

**Edicts**: The cavalier must protect the lives and prosperity of the common folk, shielding them from the deprivations of those who would seek to cause them harm or exploit them. He must give charity when it is warranted and aid when needed. He must take no action that would cause harm or hardship to those who cannot defend themselves.

**Challenge**: Whenever an order of the shield cavalier issues a challenge, he receives a +1 morale bonus on attack rolls made against the target of his challenge if the target makes an attack against a target other than the cavalier. This bonus lasts for 1 minute. The bonus increases by +1 for every four levels the cavalier possesses.

**Skills**: An order of the shield cavalier adds [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] (Wis), [[rangoric-srd/skills/Medicine|Medicine]] (Int) and [[rangoric-srd/skills/Society|Society]] (Int) to his list of class skills. Whenever an order of the shield cavalier uses the Medicine skill on a creature other than himself, he receives a bonus on the check equal to 1/2 his cavalier level (minimum +1).

## Order Abilities

A cavalier belonging to the order of the shield gains the following abilities as he increases in level.

**Resolute (Ex)**: At 2nd level, whenever the cavalier takes damage from a melee or ranged attack while wearing heavy armor, the cavalier can convert 1 point of lethal damage to 1 point of nonlethal damage. He can use this ability once each time he takes damage. This ability cannot be used to convert ability damage, ability drain, or energy damage to nonlethal damage. At 6th level, and every four levels thereafter, the amount of damage the cavalier can convert increases by 1.

**Stem the Tide (Ex)**: At 8th level, the cavalier receives [[rangoric-srd/feats/Stand Still|Stand Still]] as a bonus feat, even if he does not meet the prerequisites. Instead of making a combat maneuver check to stop the creature from moving, a cavalier with this ability can elect to make a normal attack instead. If the attack hits and deals damage, the target must stop moving, just as if the cavalier had made a successful combat maneuver check.

**Protect the Meek (Ex)**: At 15th level, the cavalier can move to intercept foes. As an immediate action, he can move up to his speed (or his mount's speed, if mounted) and make a single melee attack. This movement provokes attacks of opportunity as normal. The cavalier must end his movement adjacent to an enemy. On his next turn, the cavalier is staggered and cannot use this ability again for 1 round.
