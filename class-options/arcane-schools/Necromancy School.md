---
srd-type: "class-option"
section: "Class Options"
option-type: "arcane-school"
class: ["Wizard"]
school-type: "core"
tags: [option-type/arcane-school]
status: draft
pi-review: 2026-11-07
cards:
  - id: necromancy-school
    name: "Necromancy School"
    tags: [option-type/arcane-school]
    on: Wizard School Slots
    type: base
    magnitude: 1
    decks:
      - id: necromancy-school-powers
        name: "School Powers"
        cards: [necromancy-power-over-undead, necromancy-grave-touch]
      - id: necromancy-school-opposition
        name: "Opposition Schools"
        capacity:
          - tag: opposition-school
            value: 2
          - tag: opposition-school/element
            value: 0
      - id: necromancy-school-power-8
        name: "School Power"
        capacity:
          - tag: arcane-school-power/life-sight
            value: query-wizard-school-power-8
  - id: necromancy-power-over-undead
    name: "Power over Undead"
    tags: [arcane-school-power]
    decks:
      - id: necromancy-power-over-undead-feat
        name: "Bonus Feat"
        granted: true
        capacity:
          - tag: arcane-school-choice/power-over-undead
            value: 1
  - id: necromancy-grave-touch
    name: "Grave Touch"
    tags: [arcane-school-power, action, provokes]
    action-type: standard
    scalars:
      - id: uses-spent
        max: query-arcane-school-power-uses
    decks:
      - id: necromancy-grave-touch-attack
        name: "Touch"
        cards: [necromancy-grave-touch-touch]
    do:
      - id: hit
        attack: necromancy-grave-touch-attack
    apply:
      - damage: hit # deals 0; records the attacked event, hit or miss
      - add-card: necromancy-grave-touch-shaken # a living creature it hits is shaken for 1/2 the wizard level in rounds (minimum 1)
        deck: penalties
        on-hit: hit
        scalars:
          duration-remaining: query-arcane-school-half-level-minimum-1
        prerequisites:
          - query: query-living
            minimum: 1
      - add-card: necromancy-grave-touch-frightened # a shaken living creature (as handed, before this touch's shaken) with fewer Hit Dice than the wizard level is frightened for 1 round
        deck: penalties
        on-hit: hit
        prerequisites:
          - query: query-living
            minimum: 1
          - query: query-shaken
            minimum: 1
          - query: query-hit-dice-plus-1
            maximum-query: query-arcane-school-level
      - remove-card: feinted # a feint is used up by the next melee attack at the target, hit or miss (combat/Combat Special Attacks, Feint)
        prerequisites:
          - query: query-weapon-melee-not-maneuver
            about: hit
            minimum: 1
    recoil:
      - spend: uses-spent
  - id: necromancy-grave-touch-touch # a melee touch attack; it deals no damage
    name: "Grave Touch"
    tags: [melee]
    attack-query: query-melee-touch-attack
    defense: query-ac-touch
  - id: necromancy-grave-touch-shaken
    name: "Grave Touch (Shaken)"
    base: shaken
    when-added: [] # Grave Touch's own text decides (rules call)
    scalars:
      - id: duration-remaining
    each-round:
      - count-down: duration-remaining
  - id: necromancy-grave-touch-frightened
    name: "Grave Touch (Frightened)"
    base: frightened
    when-added: [] # Grave Touch's own text decides (rules call)
    scalars:
      - id: duration-remaining
        start: 1
    each-round:
      - count-down: duration-remaining
  - id: necromancy-life-sight
    name: "Life Sight"
    tags: [arcane-school-power, arcane-school-power/life-sight]
    scalars:
      - id: rounds-spent
        max: query-arcane-school-level
---

# Necromancy School

_An [[rangoric-srd/classes/Wizard#^wizard-arcane-school|arcane school]]._

The dread and feared necromancer commands undead and uses the foul power of unlife against his enemies.

**Power over Undead (Su)**: You receive [[rangoric-srd/feats/Command Undead (Feat)|Command Undead]] or [[rangoric-srd/feats/Turn Undead|Turn Undead]] as a bonus feat. You can [[rangoric-srd/combat/Combat Special Attacks#Channel Energy|channel energy]] a number of times per day equal to 3 + your Intelligence modifier, but only to use the selected feat. You can take other feats to add to this ability, such as Extra Channel and Improved Channel, but not feats that alter this ability, such as Elemental Channel and Alignment Channel. The attack bonus of these feats is equal to 1/2 your wizard level + your Charisma modifier. At 20th level, undead cannot add their channel resistance to their defense against this ability.

**Grave Touch (Sp)**: As a standard action, you can make a melee touch attack that causes a living creature to become [[rangoric-srd/rules/conditions/Shaken (Condition)|shaken]] for a number of rounds equal to 1/2 your wizard level (minimum 1). If you touch a shaken creature with this ability, it becomes frightened for 1 round if it has fewer Hit Dice than your wizard level. You can use this ability a number of times per day equal to 3 + your Intelligence modifier.

**Life Sight (Su)**: At 8th level, you gain blindsight to a range of 10 feet for a number of rounds per day equal to your wizard level. This ability only allows you to detect living creatures and undead creatures. This sight also tells you whether a creature is living or undead. Constructs and other creatures that are neither living nor undead cannot be seen with this ability. The range of this ability increases by 10 feet at 12th level, and by an additional 10 feet for every four levels beyond 12th. These rounds do not need to be consecutive.
