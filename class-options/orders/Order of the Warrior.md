---
srd-type: "class-option"
section: "Class Options"
option-type: "order"
class: ["Samurai", "Cavalier"]
tags: [option-type/order]
status: draft
pi-review: 2026-11-08
cards:
  - id: order-of-the-warrior
    name: "Order of the Warrior"
    tags: [option-type/order]
    effects:
      - on: Society Untrained Use
        type: base
        magnitude: 1
    decks:
      - id: order-of-the-warrior-class-skills
        name: "Class Skills"
        cards: [class-skill-society]
      - id: order-of-the-warrior-features
        name: "Order Features"
        cards: [order-of-the-warrior-challenge]
  - id: order-of-the-warrior-challenge
    name: "Order of the Warrior Challenge"
  - id: order-of-the-warrior-honor-in-all-things
    name: "Honor in All Things"
    tags: [order-ability/2]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: order-of-the-warrior
        count: 1
  - id: order-of-the-warrior-way-of-the-samurai
    name: "Way of the Samurai"
    tags: [order-ability/8]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: order-of-the-warrior
        count: 1
  - id: order-of-the-warrior-strike-true
    name: "Strike True"
    tags: [order-ability/15]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: order-of-the-warrior
        count: 1
---

# Order of the Warrior

_A [[rangoric-srd/classes/Samurai#^samurai-order|samurai]] and [[rangoric-srd/classes/Cavalier#^cavalier-order|cavalier]] order._

Most samurai swear themselves to the code of the warrior, which emphasizes duty, honor, loyalty, and obedience. This code extends not only to the samurai's lord and master, but also to his comrades and family. Samurai who follow the order of the warrior are among the most trusted and feared warriors in the land.

**Edicts**: The samurai must protect the life and lands of his lord with his life. He must be truthful and courageous, respectful to his elders and his masters, and loyal to his friends and liege. He must conduct himself with honor and dignity.

**Challenge**: Whenever an order of the warrior samurai declares a challenge, he receives damage reduction 1/— against attacks made by the target of his challenge. This DR increases by +1 for every four levels the samurai possesses.

**Skills**: An order of the warrior samurai adds [[rangoric-srd/skills/Society|Society]] (Int) to his list of class skills. An order of the warrior samurai can make Society checks untrained. If he has ranks in the skill, he receives a bonus on the check equal to 1/2 his samurai level (minimum +1) as long as the check involves the nobles or politics of his land.

## Order Abilities

A samurai who belongs to the order of the warrior gains the following abilities as he increases in level.

**Honor in All Things (Ex)**: At 2nd level, the order of the warrior samurai draws strength from his sense of honor. Whenever the samurai makes a skill check or is attacked against a defense, he can call upon his honor as a free action to grant him a +4 morale bonus on the check or to the defense. He can use this ability once per day at 2nd level, plus one additional time per day for every four levels beyond 2nd (maximum of five times per day at 18th level).

**Way of the Samurai (Ex)**: At 8th level, the order of the warrior samurai's sense of honor and loyalty drives him to accomplish seemingly impossible tasks. The samurai can, as a standard action, focus his mind and will. Once during the next minute, he can choose to [[rangoric-srd/rules/Basics#Fortune and Misfortune|roll an attack roll or skill check three times and take the best result]], or make an attack against his defense roll three times and take the worst result. He must decide to use this ability before the roll is made. Using this ability expends one daily use of his [[rangoric-srd/classes/Samurai#^samurai-resolve|resolve]].

**Strike True (Ex)**: At 15th level, the order of the warrior samurai can use his years of training and focus to make the perfect strike. When he uses this ability, the samurai makes an attack as normal. If the attack hits, it is a critical threat. The samurai must roll to confirm the critical as normal. The attack deals the maximum amount of damage, although additional dice from weapon qualities, sneak attack, and additional dice from a critical hit are rolled normally. The damage from this attack ignores any damage reduction the target might have and also causes the target to become [[rangoric-srd/rules/Special Abilities and Conditions#^blinded|blinded]], [[rangoric-srd/rules/Special Abilities and Conditions#^deafened|deafened]], [[rangoric-srd/rules/Special Abilities and Conditions#^sickened|sickened]], or [[rangoric-srd/rules/Special Abilities and Conditions#^staggered|staggered]] for 1d4 rounds (the samurai's choice). Making this attack is a standard action. The samurai can use this ability once per day.
