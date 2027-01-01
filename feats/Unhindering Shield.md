---
srd-type: "feat"
section: "Feats"
prerequisites: "Shield Focus, base attack bonus +6 or fighter level 4th, proficiency with bucklers."
status: draft
pi-review: 2026-12-07
tags: [fighter-bonus, shield-mastery]
kind: "Fighter bonus, shield mastery feat"
summary: "You still gain a buckler’s bonus to AC even if you use your shield hand for some other purpose."
cssclasses: [srd-card, srd-feat]
cards:
  - id: unhindering-shield
    name: "Unhindering Shield"
    tags: [feat, fighter-bonus, magus-bonus, shield-mastery, unique]
    prerequisites:
      - query: query-shield-mastery-focus
        minimum: 1
        as-of: levels
      - query: query-shield-mastery-attack-or-fighter-level
        query-params:
          attack: 6
          fighter: 4
        minimum: 1
        as-of: levels
      - query: query-either-card-by-id
        query-params:
          first: shield-proficiency
          second: shield-proficiency-buckler
        minimum: 1
        as-of: levels
    on: Monk Ignores Shield
    type: base
    magnitude: 1
    conditional-when-tags: buckler
    conditional-when-query: query-shield-mastery-shield
  - id: query-free-buckler-hand
    name: "Free Buckler Hand"
    tags: [query]
    steps:
      - count-cards-by-tags: [buckler, arms]
      - at-most: 1
      - multiply-query: query-card-by-id
        query-params:
          id: unhindering-shield
      - at-most: 1
      - multiply-query: query-shield-mastery-shield
  - id: query-weapon-finesse-shield-counts
    name: "Shield Counts for Weapon Finesse"
    tags: [query]
    steps:
      - add: 1
      - subtract-query: query-free-buckler-hand
      - count-cards-by-tags: [shield, held]
      - at-most: 1
---

# Unhindering Shield

_Fighter bonus, shield mastery feat_

- **Prerequisites** [[rangoric-srd/feats/Shield Focus|Shield Focus]], base attack bonus +6 or fighter level 4th, [[rangoric-srd/feats/Shield Proficiency|proficiency with bucklers]]

You are accustomed to fighting with your shield.

**Benefit**: You still gain a buckler’s bonus to AC even if you use your shield hand for some other purpose. When you wield a buckler, your shield hand is considered free for the purposes of casting spells, wielding weapons, and using any other abilities that require you to have a free hand or interact with your shield, such as the swashbuckler’s [[rangoric-srd/class-options/deeds/Precise Strike (Deed)|precise strike]] deed or the [[rangoric-srd/feats/Weapon Finesse|Weapon Finesse]] feat.

**Special**: A [[rangoric-srd/classes/Monk|monk]] with this feat is not considered to be using a shield for the purposes of his [[rangoric-srd/classes/Monk#^monk-ac-bonus|AC bonus]], [[rangoric-srd/classes/Monk#^monk-fast-movement|fast movement]], or [[rangoric-srd/classes/Monk#^monk-flurry-of-blows|flurry of blows]].
