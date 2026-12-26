---
srd-type: "class-option"
section: "Class Options"
option-type: "order"
class: ["Cavalier"]
tags: [option-type/order]
status: draft
pi-review: 2026-11-08
cards:
  - id: order-of-the-tome
    name: "Order of the Tome"
    tags: [option-type/order]
    decks:
      - id: order-of-the-tome-class-skills
        name: "Class Skills"
        cards: [class-skill-arcana, class-skill-theology]
      - id: order-of-the-tome-features
        name: "Order Features"
        cards: [order-of-the-tome-challenge]
  - id: order-of-the-tome-challenge
    name: "Order of the Tome Challenge"
  - id: order-of-the-tome-specialized-knowledge
    name: "Specialized Knowledge"
    tags: [order-ability/2]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: order-of-the-tome
        count: 1
    decks:
      - id: order-of-the-tome-specialized-knowledge-skill
        name: "Chosen Skill"
        capacity:
          - tag: order-choice/tome-knowledge
            value: 1
  - id: order-of-the-tome-powerful-knowledge
    name: "Powerful Knowledge"
    tags: [order-ability/8]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: order-of-the-tome
        count: 1
  - id: order-of-the-tome-defensive-knowledge
    name: "Defensive Knowledge"
    tags: [order-ability/15]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: order-of-the-tome
        count: 1
  - id: order-of-the-tome-specialized-knowledge-arcana
    name: "Specialized Knowledge (Arcana)"
    short-name: "Arcana"
    tags: [order-choice/tome-knowledge]
    on: Arcana Untrained Use
    type: base
    magnitude: 1
  - id: order-of-the-tome-specialized-knowledge-theology
    name: "Specialized Knowledge (Theology)"
    short-name: "Theology"
    tags: [order-choice/tome-knowledge]
    on: Theology Untrained Use
    type: base
    magnitude: 1
---

# Order of the Tome

_A [[rangoric-srd/classes/Cavalier#^cavalier-order|cavalier order]]._

Knowledge is the stepping stone of both truth and power. The members of this order devote themselves to the preservation of knowledge. Most would protect written knowledge at all costs, but there are members that believe there is such thing as knowledge too dangerous to be allowed to exist, and seek to destroy it.

**Edicts**: An order of the tome cavalier must protect written knowledge (or at least approved knowledge) at all costs. Some are also devoted to the destruction of proscribed knowledge and are equally zealous in the pursuit of its destruction. Most of these cavaliers believe that the preservation of a written work is more important than a single life, even their own, as it ensures future generations benefit from its wisdom.

**Challenge**: Whenever an order of the tome cavalier issues a challenge, he receives a +2 bonus on all defenses against spells or spell-like abilities cast by the subject of his challenge and a +2 bonus on all [[rangoric-srd/skills/Deception|Deception]] and [[rangoric-srd/skills/Sense Motive|Sense Motive]] checks involving the subject of his challenge.

**Skills**: An order of the tome cavalier adds [[rangoric-srd/skills/Arcana|Arcana]] and [[rangoric-srd/skills/Theology|Theology]] to his list of class skills, and gains a +2 bonus on [[rangoric-srd/skills/Linguistics|Linguistics]] checks. Furthermore, he can use Linguistics untrained. If he has ranks in Linguistics, he receives a bonus on the check equal to 1/2 his cavalier level (minimum +1).

## Order Abilities

A cavalier belonging to the order of the tome gains the following abilities as he increases in level.

**Specialized Knowledge (Ex)**: At 2nd level, an order of the tome cavalier chooses either Arcana or Theology. He can make the chosen skill checks untrained. He cannot change his chosen skill later. If he has ranks in his chosen skill, he receives a bonus on the check equal to 1/2 his cavalier level (minimum +1) as long as that check involves a book, tome, scroll, or any other form of written knowledge.

**Powerful Knowledge (Ex)**: At 8th level, the cavalier gains the ability to read scrolls and cast arcane or divine spells from a scroll as if he had a caster level of his cavalier level –4. He can decipher all scrolls, using his Linguistics skill in place of Arcana, and does not need to cast _[[rangoric-srd/spells/Read Magic|read magic]]_ in order to decipher a scroll. Which type of spell the cavalier can cast is based on the skill he chose for specialized knowledge. If he chose Arcana, he can cast any arcane spells from a scroll. If he chose Theology, he can cast any divine spells from a scroll. Furthermore, he gains a +1 bonus to an ability score for purposes of determining the level of spells he can cast from a scroll, and this bonus increases by +1 at 10th level and every 5 levels thereafter (to a maximum of +4 at 20th level). The ability score that gains the bonus is dependent on which skill the cavalier picked for his specialized knowledge ability. If the cavalier picked Arcana, he gains the bonus to Intelligence. If he picked Theology, he gains the bonus to Wisdom.

**Defensive Knowledge (Ex)**: At 15th level, an order of the tome cavalier can grant nearby allies some of the boons of his cavalier challenge. While allies are adjacent to the cavalier, they gain a +2 bonus on all defenses against spells or spell-like abilities cast by the subject of the cavalier's challenge. In addition, as an immediate action, a number of times per day equal to the cavalier's Intelligence modifier (minimum 1) or Wisdom modifier (minimum 1), the cavalier can make a spell or spell-like ability from the target of his challenge that hit an ally adjacent to him reroll its attack against that ally. The ally must be able to see and hear the cavalier in order to gain this reroll. The ability score that determines how many times per day a cavalier can use this ability depends on which skill the cavalier picked for specialized knowledge. If the cavalier picked Arcana, the number of times per day this ability can be used is based on Intelligence. If he picked Theology it is based on Wisdom.
