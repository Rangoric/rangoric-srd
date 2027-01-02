---
srd-type: "feat"
section: "Feats"
prerequisites: "Str 13."
status: draft
pi-review: scanned 2026-10-15
kind: "Feat"
summary: "When a foe’s movement out of a square you threaten grants you an attack of opportunity, you can give up that attack and instead attempt to stop your foe in his tracks. Make your attack of opportunity normally."
cssclasses: [srd-card, srd-feat]
cards:
  - id: stand-still
    name: "Stand Still"
    tags: [feat, unique]
    prerequisites:
      - query: query-strength
        minimum: 13
        as-of: levels
    decks:
      - id: actions
        name: "Actions"
        cards: [action-stand-still]
  - id: action-stand-still # in place of an attack of opportunity for movement: the blow is given up, to halt the mover
    base: action-attack-of-opportunity
    name: "Stand Still"
    effects:
      - on: Attack Barred # only movement out of a threatened square
        type: base
        magnitude: 1
        for: self
        for-query: query-weapon-not-provoked-by-movement
    do:
      - id: hit
        attack: equipped
        threat-query: query-weapon-threat
        multiplier-query: query-weapon-multiplier
        confirm-query: query-weapon-automatic-confirmation
        hands-query: query-weapon-hands
        nonlethal-query: query-weapon-nonlethal
        misfire-query: query-weapon-misfire
      - id: stop # the blow against his Reflex, its bonus the damage rolled
        attack-defense: query-reflex
        damage-rolled-of: hit
    apply: # no damage, and nothing a hit leaves behind
      - add-card: halted
        deck: penalties
        on-hit: stop
      - remove-card: feinted # a feint is used up by the next melee attack at the target, hit or miss (combat/Combat Special Attacks, Feint)
        prerequisites:
          - query: query-weapon-melee-not-maneuver
            about: hit
            minimum: 1
    recoil: # of the base's, those a melee attack of opportunity meets
      - add-card: shield-hand-used
        deck: penalties
        prerequisites:
          - query: query-weapon-shield-hand-loses-ac
            about: hit
            minimum: 1
          - query: query-card-by-id
            query-params:
              id: shield-hand-used
            maximum: 0
      - add-card: shield-hand-traded
        deck: buffs
        prerequisites:
          - query: query-shield-hand-holds-firearm
            minimum: 1
          - query: query-weapon-trades-shield-hand
            about: hit
            minimum: 1
          - query: query-card-by-id
            query-params:
              id: shield-hand-traded
            maximum: 0
  - id: query-weapon-not-provoked-by-movement # 1 for an attack movement didn't provoke
    name: "Not Provoked by Movement"
    tags: [query]
    steps:
      - add: 1
      - subtract-query: query-weapon-has-tag
        query-params:
          tag: provoked-by-movement
      - at-least: 0
---

# Stand Still

_Feat_

- **Prerequisites** Str 13

You can prevent foes from fleeing or closing.

**Benefit**: When a foe’s movement out of a square you threaten grants you an attack of opportunity, you can give up that attack and instead attempt to stop your foe in his tracks. Make your attack of opportunity normally. If you hit your foe, the blow attacks his Reflex, its attack bonus your damage roll (the opponent does not actually take damage); on a hit, he immediately halts as if he had used up his move actions for the round.

Since you use the Stand Still feat in place of your attack of opportunity, you can do so only a number of times per round equal to the number of times per round you could make an attack of opportunity (normally just one).

**Normal**: Attacks of opportunity cannot halt your foes in their tracks.
