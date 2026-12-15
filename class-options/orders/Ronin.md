---
srd-type: "class-option"
section: "Class Options"
option-type: "order"
class: ["Samurai", "Cavalier"]
tags: [option-type/order]
status: draft
pi-review: 2026-11-08
cards:
  - id: ronin
    name: "Ronin"
    tags: [option-type/order]
    decks:
      - id: ronin-class-skills
        name: "Class Skills"
        cards: [class-skill-society, class-skill-fieldcraft]
      - id: ronin-features
        name: "Order Features"
        cards: [ronin-challenge]
  - id: ronin-challenge
    name: "Ronin Challenge"
  - id: ronin-self-reliant
    name: "Self Reliant"
    tags: [order-ability/2]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: ronin
        count: 1
  - id: ronin-without-master
    name: "Without Master"
    tags: [order-ability/8]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: ronin
        count: 1
  - id: ronin-chosen-destiny
    name: "Chosen Destiny"
    tags: [order-ability/15]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: ronin
        count: 1
---

# Ronin

_A [[rangoric-srd/classes/Samurai#^samurai-order|samurai]] and [[rangoric-srd/classes/Cavalier#^cavalier-order|cavalier]] order._

While most samurai belong to the order of the warrior, dedicating their considerable skills to the service of a lord, land, and people, some find themselves without a master, either as a result of disgrace or death, or occasionally by choice. Known as ronin, these samurai wander the lands, serving their own code of ideals. While ronin are significantly freer to do as they please, they do not receive the same respect and support that a more dedicated samurai can count on. Note that cavaliers can select this order, but they are typically called knights errant instead of ronin.

**Becoming Ronin**: Normally, when a samurai wishes to change his order, he must undergo a lengthy process that requires him to adhere to the edicts of his new order for a period of time before receiving any benefits. This is not the case with ronin. Once a samurai decides to become a ronin, he immediately loses all of the bonuses, skills, and abilities of his old order and gains those of the ronin order. If he wishes to once again dedicate himself to another order, he must do so using the normal rules.

**Edicts**: Ronin follow their own personal code of ethics and honor. As such, their edicts are extremely flexible and subject to change. Each ronin should determine his own edicts, which should include at least three provisions. These edicts are subject to GM approval.

**Challenge**: Whenever a ronin is the target of a challenge, a smite, a quarry, or similar effect, and he issues a challenge against that character in return, the ronin receives a +1 morale bonus on attack rolls made against the target of his challenge and a +1 dodge bonus to his AC against attacks made by the target of his challenge. These bonuses increase by +1 for every four class levels the samurai possesses (to a maximum of +6 at 20th level).

**Skills**: A ronin adds [[rangoric-srd/skills/Society|Society]] (Int) and [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] (Wis) to his list of class skills.

## Order Abilities

A ronin samurai gains the following abilities as he increases in level.

**Self Reliant (Ex)**: At 2nd level, the ronin learns to rely solely on himself, even in the most difficult of times. Whenever an effect with a duration greater than 1 round hits the ronin’s Will, he can make it attack him again at the end of the second round of the effect. If it misses, it has the same effect as if the original attack had missed (negating part or all of the effect). In addition, whenever a ronin is brought below 0 hit points, on his next turn he can [[rangoric-srd/rules/Basics#Fortune and Misfortune|roll twice]] to [[rangoric-srd/rules/Special Abilities and Conditions#^stable|stabilize]], taking the better result.

**Without Master (Ex)**: At 8th level, the ronin's fierce independence allows him to overcome staggering odds. The ronin can summon up this willpower as an immediate action, and can use it in one of three ways. He can use his willpower whenever an attack would reduce him to fewer than 0 hit points but wouldn't kill him, to instead be at 1 hit point and conscious. He can use his willpower after making an attack roll to confirm a critical hit in order to reroll the confirmation roll. Finally, he can use his willpower to take 10 on a skill check during combat, even if the situation or the skill would not normally allow him to take 10. A ronin can use this ability once during a combat.

**Chosen Destiny (Ex)**: At 15th level, the ronin is the master of his own destiny. Whenever a charm or compulsion effect attacks the ronin’s defense, he may make it [[rangoric-srd/rules/Basics#Fortune and Misfortune|roll twice and take the worse result]]. In addition, once per day, the ronin can treat any one d20 roll as if the result were a natural 20. He must declare the use of this ability before the roll is made.
