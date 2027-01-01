---
srd-type: "feat"
section: "Feats"
prerequisites: "Shield Focus, Tower Shield Proficiency, base attack bonus +11 or fighter level 8th."
status: draft
pi-review: 2026-11-02
tags: [fighter-bonus, shield-mastery]
kind: "Fighter bonus, shield mastery feat"
summary: "The armor check penalty of a tower shield is 3 lower for you, and if you have the armor training class feature, you modify the armor check penalty and maximum Dexterity bonus of tower shields as if they were armor."
cssclasses: [srd-card, srd-feat]
cards:
  - id: tower-shield-specialist
    name: "Tower Shield Specialist"
    tags: [feat, fighter-bonus, magus-bonus, shield-mastery, unique]
    prerequisites:
      - query: query-shield-mastery-focus
        minimum: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: tower-shield-proficiency
        count: 1
        as-of: levels
      - query: query-shield-mastery-attack-or-fighter-level
        query-params:
          attack: 11
          fighter: 8
        minimum: 1
        as-of: levels
    effects:
      - on: Armor Check Penalty
        type: shield-reduction
        magnitude: 3
        conditional-when-tags: tower-shield
      - on: Armor Check Penalty
        type: shield-reduction
        magnitude: 1
        conditional-when-tags: tower-shield
        conditional-when-query: query-fighter-armor-training
        conditional-minimum: 1
      - on: Armor Check Penalty
        type: shield-reduction
        magnitude: 1
        conditional-when-tags: tower-shield
        conditional-when-query: query-fighter-armor-training
        conditional-minimum: 2
      - on: Armor Check Penalty
        type: shield-reduction
        magnitude: 1
        conditional-when-tags: tower-shield
        conditional-when-query: query-fighter-armor-training
        conditional-minimum: 3
      - on: Armor Check Penalty
        type: shield-reduction
        magnitude: 1
        conditional-when-tags: tower-shield
        conditional-when-query: query-fighter-armor-training
        conditional-minimum: 4
      - on: AC
        limit: query-dexterity-modifier
        raise: 1
        raise-tags: [tower-shield]
        conditional-when-query: query-fighter-armor-training
        conditional-minimum: 1
      - on: AC
        limit: query-dexterity-modifier
        raise: 1
        raise-tags: [tower-shield]
        conditional-when-query: query-fighter-armor-training
        conditional-minimum: 2
      - on: AC
        limit: query-dexterity-modifier
        raise: 1
        raise-tags: [tower-shield]
        conditional-when-query: query-fighter-armor-training
        conditional-minimum: 3
      - on: AC
        limit: query-dexterity-modifier
        raise: 1
        raise-tags: [tower-shield]
        conditional-when-query: query-fighter-armor-training
        conditional-minimum: 4
---

# Tower Shield Specialist

_Fighter bonus, shield mastery feat_

- **Prerequisites** [[rangoric-srd/feats/Shield Focus|Shield Focus]], [[rangoric-srd/feats/Tower Shield Proficiency|Tower Shield Proficiency]], base attack bonus +11 or fighter level 8th

You wield tower shields with ease.

**Benefit**: The armor check penalty of a tower shield is 3 lower for you, and if you have the [[rangoric-srd/classes/Fighter#^fighter-armor-training|armor training]] class feature, you modify the armor check penalty and maximum Dexterity bonus of tower shields as if they were armor.
