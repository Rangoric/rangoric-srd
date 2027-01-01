---
srd-type: "trait"
section: "Traits"
trait-type: "campaign"
tags: [trait-type/campaign]
status: draft
pi-review: 2026-11-24
kind: "Campaign trait"
summary: "You've studied magic intensely, and hope to increase that knowledge by adding ancient lore."
cssclasses: [srd-card, srd-trait]
cards:
  - id: trait-outlander-lore-seeker
    name: "Outlander (Lore Seeker)"
    tags: [trait, trait-type/campaign]
    on: Arcana
    type: trait
    magnitude: 1
    decks:
      - id: trait-outlander-lore-seeker-class-skills
        name: "Class Skills"
        cards: [class-skill-arcana]
      - id: trait-outlander-lore-seeker-spells
        name: "Spells"
        capacity:
          - tag: trait-choice/outlander-lore-seeker
            value: query-outlander-lore-seeker-spells
  - id: trait-outlander-exile
    name: "Outlander (Exile)"
    tags: [trait, trait-type/campaign]
    on: Initiative
    type: trait
    magnitude: 2
  - id: trait-outlander-missionary
    name: "Outlander (Missionary)"
    tags: [trait, trait-type/campaign]
    on: Theology
    type: trait
    magnitude: 1
    decks:
      - id: trait-outlander-missionary-class-skills
        name: "Class Skills"
        cards: [class-skill-theology]
      - id: trait-outlander-missionary-spells
        name: "Spells"
        capacity:
          - tag: trait-choice/outlander-missionary
            value: query-outlander-missionary-spells
  - id: trait-outlander-spell # one of the three: each reason has its own, held to the list its reason names
    name: "Outlander Spell"
    tags: [unique, abstract]
    pick-tags: [spell]
    effects:
      - on: Caster Level
        type: untyped
        magnitude: 1
        for: pick
      - on: Spell Attack
        type: untyped
        magnitude: 1
        for: pick
  - id: trait-outlander-lore-seeker-spell
    base: trait-outlander-spell
    name: "Outlander Spell (Lore Seeker)"
    tags: [trait-choice/outlander-lore-seeker]
    prerequisites:
      - query: query-on-spell-list
        query-params:
          casting: spell-type/arcane
        about: pick
        minimum: 1
  - id: trait-outlander-missionary-spell
    base: trait-outlander-spell
    name: "Outlander Spell (Missionary)"
    tags: [trait-choice/outlander-missionary]
    prerequisites:
      - query: query-on-spell-list
        query-params:
          casting: spell-type/divine
        about: pick
        minimum: 1
  - id: query-outlander-lore-seeker-spells # three for a character who casts arcane spells
    name: "Outlander Spells (Lore Seeker)"
    tags: [query]
    steps:
      - add-query: query-casts-spells
        query-params:
          casting: spell-type/arcane
      - multiply: 3
  - id: query-outlander-missionary-spells # three for a character who casts divine spells
    name: "Outlander Spells (Missionary)"
    tags: [query]
    steps:
      - add-query: query-casts-spells
        query-params:
          casting: spell-type/divine
      - multiply: 3
---

# Outlander

_[[rangoric-srd/traits/Character Traits#Campaign Traits|Campaign trait]]_

You are not from town; you've recently come from somewhere else and are hoping to make your fortune here. Pick one of the following reasons to be a newcomer to the area.

**Lore Seeker**: The secrets of an ancient fallen civilization intrigue you, particularly the magical traditions of its highly mystical culture. You've studied magic intensely, and hope to increase that knowledge by adding ancient lore. You've come to the region to pursue that study, and chose the town as your base because it was out of the way of bigger cities—meaning less competition to study the ancient monuments in the region, you hope! You gain a +1 [[rangoric-srd/traits/Character Traits#^trait-bonus|trait bonus]] on [[rangoric-srd/skills/Arcana|Arcana]] checks, and [[rangoric-srd/skills/Arcana|Arcana]] is a class skill for you. If you cast arcane spells, pick three spells on your spell list. You are particularly adept at casting these spells, so they function at +1 caster level when you cast them, and their attack bonuses against defenses (if any) gain a +1 bonus.

**Exile**: For whatever reason, you were forced to flee your homeland. Chance or fate has brought you to town, and it's here that your money ran out, leaving you stranded in this small town. You are also being pursued by enemies from your homeland, and that has made you paranoid and quick to react to danger. You gain a +2 trait bonus on Initiative checks.

**Missionary**: You have come to town to see about expanding the presence of your chosen faith after receiving visions that told you your faith is needed in the region—what that need is, though, you're not quite sure. You gain a +1 trait bonus on [[rangoric-srd/skills/Theology|Theology]] checks, and [[rangoric-srd/skills/Theology|Theology]] is a class skill for you. If you cast divine spells, pick three spells on your spell list. You are particularly adept at casting these spells, so they function at +1 caster level when you cast them, and their attack bonuses against defenses (if any) gain a +1 bonus.
