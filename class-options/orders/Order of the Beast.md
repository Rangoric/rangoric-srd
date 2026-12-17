---
srd-type: "class-option"
section: "Class Options"
option-type: "order"
class: ["Cavalier"]
tags: [option-type/order]
status: draft
pi-review: 2026-11-08
cards:
  - id: order-of-the-beast
    name: "Order of the Beast"
    tags: [option-type/order]
    effects:
      - on: Fieldcraft to follow tracks
        type: untyped
        magnitude: 1
        conditional-when-query: query-cavalier-level
        conditional-minimum: 1
      - on: Fieldcraft to follow tracks
        type: untyped
        magnitude: 1
        conditional-when-query: query-cavalier-level
        conditional-minimum: 4
      - on: Fieldcraft to follow tracks
        type: untyped
        magnitude: 1
        conditional-when-query: query-cavalier-level
        conditional-minimum: 6
      - on: Fieldcraft to follow tracks
        type: untyped
        magnitude: 1
        conditional-when-query: query-cavalier-level
        conditional-minimum: 8
      - on: Fieldcraft to follow tracks
        type: untyped
        magnitude: 1
        conditional-when-query: query-cavalier-level
        conditional-minimum: 10
      - on: Fieldcraft to follow tracks
        type: untyped
        magnitude: 1
        conditional-when-query: query-cavalier-level
        conditional-minimum: 12
      - on: Fieldcraft to follow tracks
        type: untyped
        magnitude: 1
        conditional-when-query: query-cavalier-level
        conditional-minimum: 14
      - on: Fieldcraft to follow tracks
        type: untyped
        magnitude: 1
        conditional-when-query: query-cavalier-level
        conditional-minimum: 16
      - on: Fieldcraft to follow tracks
        type: untyped
        magnitude: 1
        conditional-when-query: query-cavalier-level
        conditional-minimum: 18
      - on: Fieldcraft to follow tracks
        type: untyped
        magnitude: 1
        conditional-when-query: query-cavalier-level
        conditional-minimum: 20
    decks:
      - id: order-of-the-beast-class-skills
        name: "Class Skills"
        cards: [class-skill-nature, class-skill-fieldcraft]
      - id: order-of-the-beast-features
        name: "Order Features"
        cards: [order-of-the-beast-challenge]
  - id: order-of-the-beast-challenge
    name: "Order of the Beast Challenge"
  - id: order-of-the-beast-wild-empathy
    name: "Wild Empathy"
    tags: [order-ability/2]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: order-of-the-beast
        count: 1
    effects:
      - override: query-wild-empathy-by-animal-handling
      - override: query-wild-empathy-animal-companion-by-animal-handling
  - id: query-wild-empathy-level-order-of-the-beast
    name: "Wild Empathy Level (Order of the Beast)"
    tags: [query]
    steps:
      - count-cards-by-template: order-of-the-beast-wild-empathy
      - multiply-query: query-cavalier-level
  - id: order-of-the-beast-wild-mount-shape
    name: "Wild Mount Shape"
    tags: [order-ability/8]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: order-of-the-beast
        count: 1
  - id: order-of-the-beast-ferocious-charge
    name: "Ferocious Charge"
    tags: [order-ability/15]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: order-of-the-beast
        count: 1
---

# Order of the Beast

_A [[rangoric-srd/classes/Cavalier#^cavalier-order|cavalier order]]._

A cavalier who belongs to this order serves nature in all its forms. These cavaliers believe that animals make the most loyal companions, and keep close to woodland creatures.

**Edicts**: An order of the beast cavalier must strive to protect nature—including animals and magical beasts—from the encroachment of civilization and from those that seek to harm it. He can slay hostile animals and magical beasts only when attempts to calm or pacify them fail.

**Challenge**: Whenever an order of the beast cavalier issues a challenge, his mount gains a +1 circumstance bonus on melee attack rolls against the target of his challenge whenever the cavalier is threatening the target. This bonus increases by 1 for every 4 cavalier levels beyond 1st level.

**Skills**: An order of the beast cavalier adds [[rangoric-srd/skills/Nature|Nature]] and [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] to his list of class skills. When he uses Fieldcraft to follow tracks, he gains a bonus on the check equal to 1/2 his cavalier level (minimum +1).

## Order Abilities

An order of the beast cavalier gains the following abilities as he increases in level.

**Wild Empathy (Ex)**: At 2nd level, the cavalier can improve the attitude of an animal. This ability functions as the [[rangoric-srd/classes/Druid#^druid-wild-empathy|druid ability]] of the same name. The cavalier uses his level as his effective druid level when using this ability.

**Wild Mount Shape (Su)**: At 8th level, the cavalier gains the ability to turn his mount into a different Medium or Large animal and back again once per day. His options for new forms include all creatures with the animal type. This ability functions as _[[rangoric-srd/spells/Beast Shape II|beast shape II]]_, except as noted here. The effect lasts for 1 hour per cavalier level, or until the cavalier chooses to change his mount back. Changing the mount's form (to a different animal or back to normal) requires the cavalier to touch his mount as a standard action that does not provoke an attack of opportunity. The form chosen must be that of an animal the cavalier is familiar with. The mount does not change in size, but does gain the bonuses (not the penalty) noted in _[[rangoric-srd/spells/Beast Shape II|beast shape II]]_ for a Large animal.

The cavalier can use this ability an additional time per day at 10th level and every 4 levels thereafter (to a maximum of four times per day at 18th level).

At 15th level, the cavalier can use this ability to change his mount into a Medium or Large dragon. When taking this form, the cavalier's wild mount shape now functions as _[[rangoric-srd/spells/Form of the Dragon I|form of the dragon I]]_, except as noted above.

**Ferocious Charge (Ex)**: At 15th level, the cavalier is the embodiment of nature's fury. When the cavalier charges a creature, he can attempt an [[rangoric-srd/skills/Intimidation|Intimidation]] check to [[rangoric-srd/skills/Intimidation|demoralize]] his enemy as a free action. If he succeeds at this check, the target is frightened.
