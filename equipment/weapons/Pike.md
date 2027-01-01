---
srd-type: "weapon"
section: "Equipment"
table-name: "Pike"
proficiency: "martial"
category: "two-handed"
cost-gp: 7
damage-small: "1d6"
damage-medium: "1d8"
critical: "x3"
weight-lb: 13
damage-type: "Piercing"
status: draft
pi-review: 2026-11-11
tags: [item, weapon-group/spears]
image: "[[rangoric-art/pictures/weapon-default.png]]"
cssclasses: [srd-card, srd-weapon]
cards:
  - id: pike
    base: breaks-as-two-handed-hafted
    name: "Pike"
    tags: [item, weapon, held, two-handed, melee, reach, weapon-group/spears]
    uses: 2
    settable-values: [size, uses]
    weight: 130
    cost: 700
    decks:
      - id: attacks
        name: "Attacks"
        cards:
          - id: pike-long # the grip a pike is made for: no attacks of opportunity and no full attack
            name: "Long Grip"
            tags: [martial, no-attacks-of-opportunity, no-full-attacks]
            die-count: 1
            die-sides: 8
            multiplier: 3
            reach: 15
            damage-types: [piercing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
            effects:
              - on: Attack Barred
                type: base
                magnitude: 1
                for: self
                for-query: query-pike-held-as-longspear
          - id: pike-as-longspear # gripped further up the pole. A masterwork pike's -2 isn't read, as no weapon's masterwork quality is. Proficiency in this grip is the longspear's: a simple weapon, and counts-as for a pick of it
            name: "As Longspear"
            tags: [simple]
            counts-as: longspear
            die-count: 1
            die-sides: 8
            multiplier: 3
            reach: 10
            damage-types: [piercing]
            attack-query: query-weapon-melee-attack
            damage-query: query-weapon-strength-damage
            effects:
              - on: Attack
                type: penalty
                magnitude: -4
                for: self
              - on: Attack Barred
                type: base
                magnitude: 1
                for: self
                for-query: query-pike-not-held-as-longspear
      - id: grip # holds Pike Held as a Longspear while it is. Two pikes held at once (one-handed, by a Large character) share one grip
        name: "Grip"
        capacity: unlimited
      - id: actions
        name: "Actions"
        cards: [action-grip-pike-as-longspear, action-grip-pike-full-reach, action-grip-pike-as-longspear-quick-draw, action-grip-pike-full-reach-quick-draw]
  - id: pike-held-as-longspear
    name: "Pike Held as a Longspear"
    tags: [unique]
  - id: query-pike-held-as-longspear # 1 while the pike is held as a longspear
    name: "Pike Held as a Longspear"
    tags: [query]
    steps:
      - count-cards-by-template: pike-held-as-longspear
      - at-most: 1
  - id: query-pike-not-held-as-longspear
    name: "Pike Held at Full Reach"
    tags: [query]
    steps:
      - add: 1
      - subtract-query: query-pike-held-as-longspear
  - id: action-grip-pike-as-longspear # "an action equivalent to drawing a weapon"; a free one with Quick Draw, below
    name: "Grip the Pike as a Longspear"
    tags: [action]
    action-type: move
    actor-prerequisites:
      - query: query-pike-held-as-longspear
        maximum: 0
      - query: query-card-by-id
        query-params:
          id: quick-draw
        maximum: 0
    recoil:
      - add-card: pike-held-as-longspear
        deck: grip
        of: pike
  - id: action-grip-pike-full-reach
    name: "Grip the Pike at Full Reach"
    tags: [action]
    action-type: move
    actor-prerequisites:
      - query: query-pike-held-as-longspear
        minimum: 1
      - query: query-card-by-id
        query-params:
          id: quick-draw
        maximum: 0
    recoil:
      - remove-card: pike-held-as-longspear
  - id: action-grip-pike-as-longspear-quick-draw
    base: action-grip-pike-as-longspear
    action-type: free
    actor-prerequisites:
      - query: query-pike-held-as-longspear
        maximum: 0
      - query: query-card-by-id
        query-params:
          id: quick-draw
        minimum: 1
  - id: action-grip-pike-full-reach-quick-draw
    base: action-grip-pike-full-reach
    action-type: free
    actor-prerequisites:
      - query: query-pike-held-as-longspear
        minimum: 1
      - query: query-card-by-id
        query-params:
          id: quick-draw
        minimum: 1
  - id: weapon-proficiency-pike
    name: "Weapon Proficiency (Pike)"
    short-name: "Pike"
    tags: [proficiency, weapon-proficiency/martial]
    on: Proficient
    type: base
    magnitude: 1
    for: pike-long # the longspear grip asks for longspear proficiency
---

# Pike

_Martial two-handed melee weapon_

![[rangoric-art/pictures/weapon-default.png|300]]

- **Damage** 1d8 (Small 1d6)
- **Critical** x3
- **Type** Piercing
- **Cost** 7 gp
- **Weight** 13 lb.

^stats

The pike has the longest reach of any weapon available to Medium sized creatures, but its unwieldy nature makes it a weapon more suited to armies than adventurers. Pikes are typically used in a battle formation where the first rank has tower shields, the second has a polearm of some type, and the third is equipped with pikes. Missile troops are usually placed behind the pikemen.

A pike has a 15-foot reach and does double damage when readied against a charge. However, it cannot be used to make either attacks of opportunity or full-attacks. It is possible to grip the pike further up its pole than usual and use it as a longspear with a –4 circumstance penalty to attack rolls. This stacks with the –4 proficiency penalty if the character is not proficient with the longspear. When used as a longspear, the pike may be used to make full-attacks and attacks of opportunity, but has only a 10-foot reach. Changing between using a pike normally or as a longspear is an action equivalent to drawing a weapon. A masterwork pike cuts the circumstance penalty for using it as a longspear in half (to –2) in addition to the regular benefits of being a masterwork weapon.
