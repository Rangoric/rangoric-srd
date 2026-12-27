---
srd-type: "trait"
section: "Traits"
trait-type: "social"
tags: [trait-type/social]
status: draft
pi-review: 2026-11-24
cards:
  - id: trait-bruising-intellect
    name: "Bruising Intellect"
    tags: [trait, trait-type/social]
    decks:
      - id: trait-bruising-intellect-class-skills
        name: "Class Skills"
        cards: [class-skill-intimidation]
    override: query-skill-intimidation-ability-bruising-intellect
  - id: query-skill-intimidation-ability-bruising-intellect
    name: "Intimidation Ability Modifier (Intelligence, Bruising Intellect)"
    tags: [query]
    overrides: query-skill-intimidation-ability
    steps:
      - add-query: query-intelligence-modifier
---

# Bruising Intellect

**Category**: [[rangoric-srd/traits/Character Traits#Social Traits|social trait]].

Your sharp intellect and rapier-like wit bruise egos. [[rangoric-srd/skills/Intimidation|Intimidation]] is always a class skill for you, and you may use your Intelligence modifier when making Intimidation checks instead of your Charisma modifier.
