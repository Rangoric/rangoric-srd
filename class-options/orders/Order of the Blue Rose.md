---
srd-type: "class-option"
section: "Class Options"
option-type: "order"
class: ["Cavalier"]
tags: [option-type/order]
status: draft
pi-review: 2026-11-08
cards:
  - id: order-of-the-blue-rose
    name: "Order of the Blue Rose"
    tags: [option-type/order]
    decks:
      - id: order-of-the-blue-rose-class-skills
        name: "Class Skills"
        cards: [class-skill-society]
      - id: order-of-the-blue-rose-features
        name: "Order Features"
        cards: [order-of-the-blue-rose-challenge]
  - id: order-of-the-blue-rose-challenge
    name: "Order of the Blue Rose Challenge"
  - id: order-of-the-blue-rose-flat-of-the-blade
    name: "Flat of the Blade"
    tags: [order-ability/2]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: order-of-the-blue-rose
        count: 1
    effects:
      - on: Nonlethal Without Penalty # no -4 using a lethal weapon to deal nonlethal damage
        type: base
        magnitude: 1
      - on: Damage # +2 on damage rolls when dealing nonlethal damage
        type: untyped
        magnitude: 2
        for-query: query-weapon-nonlethal
  - id: order-of-the-blue-rose-inner-peace
    name: "Inner Peace"
    tags: [order-ability/8]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: order-of-the-blue-rose
        count: 1
  - id: order-of-the-blue-rose-shield-of-blades
    name: "Shield of Blades"
    tags: [order-ability/15]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: order-of-the-blue-rose
        count: 1
---

# Order of the Blue Rose

_A [[rangoric-srd/classes/Cavalier#^cavalier-order|cavalier order]]._

The cavaliers of the order of the blue rose dedicate themselves to promoting peace in the lands they roam. Skilled warriors and adept diplomats, these cavaliers counsel wisdom, patience, and understanding, but are ever mindful of the need to take up arms to strike down aggressors, tyrants, or evil usurpers. Although they believe wholeheartedly in peace as an aim and a final goal, cavaliers of the blue rose are warriors first, and embrace their role as guardians of those who cannot or will not take up arms to defend themselves.

**Edicts**: The cavalier must guard against needless violence, protecting both the land and its people from wars they neither started nor wish to fight. He must seek to stop conflict with a minimum of bloodshed, to encourage peaceful resolutions to disagreements between intelligent creatures, and to mend the wounds opened by battle. He must also honor quarter when he gives it, protecting captives who have surrendered from his own allies if need be.

**Challenge**: Whenever an order of the blue rose cavalier issues a challenge, he receives a +1 morale bonus on attack rolls made against the target of his challenge, if the target is an intelligent creature to whom the cavalier offered the chance to surrender (by taking a standard action to offer terms). This bonus increases by +1 for every four levels the cavalier possesses (to a maximum of +5 at 17th level).

**Skills**: An order of the blue rose cavalier adds [[rangoric-srd/skills/Society|Society]] (Int) to his list of class skills. Whenever an order of the blue rose cavalier uses [[rangoric-srd/skills/Persuasion|Persuasion]] to try to mediate a dispute between two parties that do not include him, he receives a bonus on the check equal to 1/2 his cavalier level (minimum +1).

## Order Abilities

A cavalier belonging to the order of the blue rose gains the following abilities as he increases in level.

**Flat of the Blade (Ex)**: At 2nd level, the cavalier of the order of the blue rose gains the ability to moderate his attacks in order to take an enemy alive. He no longer takes a –4 penalty when attacking with a lethal weapon to deal nonlethal damage. When dealing nonlethal damage, the cavalier receives a +2 bonus on damage rolls. When the cavalier makes use of this ability, he must attempt to subdue his target without killing it; dealing lethal damage after using this ability, or allowing his allies to kill the target, is considered a violation of his edicts.

**Inner Peace (Ex)**: At 8th level, the cavalier has learned that while not all things in the world will go as he wishes, he must remain calm and centered. Once per day as an immediate action, the cavalier may ignore an amount of damage from a single source (one attack, spell, or effect) equal to his cavalier level plus his Charisma modifier. He can only ignore hit point damage in this fashion. The cavalier can use this ability one additional time per day at 12th level and every four levels thereafter (to a maximum of four times per day at 20th level).

**Shield of Blades (Ex)**: At 15th level, the cavalier gains an expert sense of impending violence around him. When taking the total defense action, the cavalier can extend his protection to those around him, granting a +2 circumstance bonus to AC to all adjacent allies. In addition, while taking the total defense action, as an immediate action, the cavalier can attempt to deflect an attack by making an attack roll opposed by the attacker's original attack roll. If successful, the attack is deflected and deals no damage.
