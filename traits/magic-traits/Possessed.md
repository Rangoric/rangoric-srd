---
srd-type: "trait"
section: "Traits"
trait-type: "magic"
tags: [trait-type/magic]
status: draft
pi-review: 2026-11-24
kind: "Magic trait"
summary: "If you can normally use that skill untrained, you gain a +2 trait bonus on the check."
cssclasses: [srd-card, srd-trait]
cards:
  - id: trait-possessed
    name: "Possessed"
    tags: [trait, trait-type/magic]
    decks:
      - id: actions
        name: "Actions"
        cards: [possessed-knowledge]
  - id: possessed-knowledge # taken just before the check
    name: "Possessed: Knowledge Check"
    tags: [action, purely-mental]
    scalars:
      - id: uses-spent
        max: query-possessed-uses
    recoil:
      - spend: uses-spent
      - remove-card: possessed-knowledge-active # one left from an earlier day
      - add-card: possessed-knowledge-active
        deck: buffs
  - id: query-possessed-uses
    name: "Possessed Uses"
    tags: [query]
    steps:
      - add: 1
  - id: query-possessed-knowledge-cards
    name: "Possessed: Knowledge Check Cards"
    tags: [query]
    find:
      - cards-by-template: possessed-knowledge
  - id: query-possessed-use-spent # 1 from the day's use until the game resets it
    name: "Possessed Use Spent"
    tags: [query]
    within: query-possessed-knowledge-cards
    steps:
      - add-scalar: uses-spent
      - at-least: 0
      - at-most: 1
  - id: possessed-knowledge-active # for one Knowledge check of the player's choice, then possessed-knowledge-done; off once the day's use is reset
    name: "Possessed (Knowledge check)"
    tags: [buff, unique]
    applies-when-query: query-possessed-use-spent
    decks:
      - id: actions
        name: "Actions"
        cards: [possessed-knowledge-done]
    effects:
      - on: Knowledge Untrained Use
        type: base
        magnitude: 1
      - on: Arcana
        type: trait
        magnitude: 2
        conditional-when-query: query-skill-arcana-usable-untrained
      - on: Dungeoneering
        type: trait
        magnitude: 2
        conditional-when-query: query-skill-dungeoneering-usable-untrained
      - on: Nature
        type: trait
        magnitude: 2
        conditional-when-query: query-skill-nature-usable-untrained
      - on: Psionics
        type: trait
        magnitude: 2
        conditional-when-query: query-skill-psionics-usable-untrained
      - on: Psychic
        type: trait
        magnitude: 2
        conditional-when-query: query-skill-psychic-usable-untrained
      - on: Society
        type: trait
        magnitude: 2
        conditional-when-query: query-skill-society-usable-untrained
      - on: Tactics
        type: trait
        magnitude: 2
        conditional-when-query: query-skill-tactics-usable-untrained
      - on: Theology
        type: trait
        magnitude: 2
        conditional-when-query: query-skill-theology-usable-untrained
      - on: Background (astrology)
        type: trait
        magnitude: 2
        conditional-when-query: query-skill-background-lore-usable-untrained
      - on: Background (dragons)
        type: trait
        magnitude: 2
        conditional-when-query: query-skill-background-lore-usable-untrained
      - on: Background (fey)
        type: trait
        magnitude: 2
        conditional-when-query: query-skill-background-lore-usable-untrained
      - on: Background (folk tales)
        type: trait
        magnitude: 2
        conditional-when-query: query-skill-background-lore-usable-untrained
      - on: Background (heraldry)
        type: trait
        magnitude: 2
        conditional-when-query: query-skill-background-lore-usable-untrained
      - on: Background (poisons)
        type: trait
        magnitude: 2
        conditional-when-query: query-skill-background-lore-usable-untrained
      - on: Background (runes)
        type: trait
        magnitude: 2
        conditional-when-query: query-skill-background-lore-usable-untrained
  - id: possessed-knowledge-done # taken as soon as the check is made
    name: "Possessed: Check Made"
    tags: [action, purely-mental]
    recoil:
      - remove-card: possessed-knowledge-active
---

# Possessed

_[[rangoric-srd/traits/Character Traits#Magic Traits|Magic trait]]_

You were, or are, possessed in some way by another entity that grants you occasional access to its knowledge. Once per day, you can attempt a [[rangoric-srd/skills/Knowledge|Knowledge]] check of your choice even if you are not trained in that skill and it is not usually possible to use that skill untrained. If you can normally use that skill untrained, you gain a +2 [[rangoric-srd/traits/Character Traits#^trait-bonus|trait bonus]] on the check.
