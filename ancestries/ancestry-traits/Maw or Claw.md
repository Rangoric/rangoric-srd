---
srd-type: "ancestry-trait"
section: "Ancestries"
ancestry: "[[rangoric-srd/ancestries/Tiefling|Tiefling]]"
replaces: "spell-like ability"
status: draft
pi-review: 2026-11-10
cards:
  - id: tiefling-maw-or-claw
    name: "Maw or Claw"
    tags: [ancestry-slot/tiefling-spell-like-ability]
    decks:
      - id: tiefling-maw-or-claw-choice
        name: "Maw or Claw"
        capacity:
          - tag: ancestry-choice/tiefling-maw-or-claw
            value: 1
  - id: tiefling-maw
    name: "Maw"
    tags: [ancestry-choice/tiefling-maw-or-claw]
    effects:
      - on: Base Damage # an aspect's bite in this one's place keeps these dice when they are better
        die-count: 1
        die-sides: 6
        for-tags: [shifter-alternate, natural-weapon/bite]
    decks:
      - id: natural-weapons
        name: "Natural Weapons"
        cards: [bite]
  - id: tiefling-claws
    name: "Claws"
    tags: [ancestry-choice/tiefling-maw-or-claw]
    decks:
      - id: natural-weapons
        name: "Natural Weapons"
        cards: [claw, claw-second]
---

# Maw or Claw

**Ancestry**: [[rangoric-srd/ancestries/Tiefling|Tiefling]]. **Replaces**: spell-like ability.

Some tieflings take on the more bestial aspects of their fiendish ancestors. These tieflings exhibit either powerful, toothy maws or dangerous claws. The tiefling can choose a bite attack that deals 1d6 points of damage or two claws that each deal 1d4 points of damage. These attacks are primary [[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^natural-weapons|natural attacks]].
