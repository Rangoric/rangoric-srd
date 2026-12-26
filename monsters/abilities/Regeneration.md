---
srd-type: "monster-ability"
section: "Monsters"
ability-type: ["Ex"]
kind: ["defense"]
tags: [ability-kind/defense, ability-type/ex]
status: draft
pi-review: 2026-11-13
cards:
  - id: regeneration # can't die from injury while it works; nonlethal damage accrues past maximum hit points (query-nonlethal-uncapped)
    name: "Regeneration"
    on: Cannot Die From Injury # read by query-cannot-die-from-injury (combat/Injury and Death)
    type: base
    magnitude: 1
    conditional-when-query: query-regeneration-works
  - id: regeneration-stopped # it can die normally: damage that stops its regeneration adds this to `penalties` for 1 round (query-damage-type-stops-regeneration and the two after it)
    name: "Regeneration Stopped"
    tags: [penalty, regeneration-stopped]
    scalars:
      - id: duration-remaining # by the attacker's turn; a game that adds the card itself starts it at 2 (Card Frontmatter, States and rounds)
        start: 1
    each-round:
      - count-down: duration-remaining
        prerequisites: # never comes off a dead creature: its regeneration would work again
          - query: query-is-dead
            maximum: 0
  - id: query-regeneration-works # 1 while nothing the character holds stops regeneration; 0 for a creature with no Constitution score, which can't have it
    name: "Regeneration Works"
    tags: [query]
    steps:
      - count-cards-by-tags: regeneration-stopped
      - at-most: 1
      - multiply: -1
      - add: 1
      - multiply-query: query-has-constitution # monsters/Monster Types, Sybtypes, and Special Abilities
  - id: query-damage-type-stops-regeneration # 1 while damage of one type stops the character's regeneration: its card's effect on that type (`on: fire`, `type: stops-regeneration`)
    name: "Damage Type Stops Regeneration"
    tags: [query]
    params: [damage-type]
    steps:
      - add-value: $damage-type
        best-of: [stops-regeneration]
      - at-least: 0
      - at-most: 1
  - id: query-weapon-quality-stops-regeneration # 1 while a weapon of one material or alignment stops it (`on: good`, `type: weapon-stops-regeneration`)
    name: "Weapon Quality Stops Regeneration"
    tags: [query]
    params: [quality]
    steps:
      - add-value: $quality
        best-of: [weapon-stops-regeneration]
      - at-least: 0
      - at-most: 1
  - id: query-spell-quality-stops-regeneration # the same for a spell with that descriptor (`type: spell-stops-regeneration`)
    name: "Spell Quality Stops Regeneration"
    tags: [query]
    params: [quality]
    steps:
      - add-value: $quality
        best-of: [spell-stops-regeneration]
      - at-least: 0
      - at-most: 1
---

# Regeneration

_[[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^special-abilities|Extraordinary]] (Ex). In a stat block_: “regeneration 5 (fire, acid)”, on the Special Qualities line.

A creature with this ability is difficult to kill. Creatures with regeneration heal damage at a fixed rate, as with [[rangoric-srd/monsters/abilities/Fast Healing|fast healing]], but they cannot die as long as their regeneration is still functioning (although creatures with regeneration still fall [[rangoric-srd/rules/Special Abilities and Conditions#^unconscious|unconscious]] when their hit points are below 0). Certain attack forms, typically fire and acid, cause a creature’s regeneration to stop functioning on the round following the attack. During this round, the creature does not heal any damage and can die normally. Every creature with regeneration names what stops it in its stat block, as “regeneration 5 (fire, acid)”; its text can add more.

Attack forms that don’t deal hit point damage are not healed by regeneration. Regeneration also does not restore hit points lost from starvation, thirst, or suffocation. Regenerating creatures can regrow lost portions of their bodies and can reattach severed limbs or body parts if they are brought together within 1 hour of severing. Severed parts that are not reattached wither and die normally.

A creature must have a Constitution score to have the regeneration ability.
