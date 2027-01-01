---
srd-type: "feat"
section: "Feats"
prerequisites: "Ability to cast divine spells, domain or mystery class feature."
status: draft
pi-review: 2026-11-08
kind: "Feat"
summary: "You gain a +1 bonus on initiative checks and a +2 bonus on concentration checks made to cast a spell or use a spell-like ability when casting defensively or while grappled."
cssclasses: [srd-card, srd-feat]
cards:
  - id: warrior-priest
    name: "Warrior Priest"
    tags: [feat, unique]
    prerequisites:
      - query: query-casts-spells
        query-params:
          casting: spell-type/divine
        minimum: 1
        as-of: levels
      - query: query-domain-or-mystery
        minimum: 1
        as-of: levels
    effects:
      - on: Initiative
        type: untyped
        magnitude: 1
      - on: Concentration
        type: untyped
        magnitude: 2
        for-tags: on-the-defensive
  - id: query-domain-or-mystery # 1 with a domain (or the subdomain in its place) or a mystery
    name: "Domain or Mystery"
    tags: [query]
    steps:
      - count-cards-by-tags: option-type/domain
      - count-cards-by-tags: option-type/subdomain
      - count-cards-by-tags: option-type/mystery
      - at-most: 1
---

# Warrior Priest

_Feat_

- **Prerequisites** Ability to cast divine spells, [[rangoric-srd/class-options/domains/Domains|domain]] or mystery class feature

Your religion is both a shield and a weapon in battle.

**Benefit**: You gain a +1 bonus on initiative checks and a +2 bonus on [[rangoric-srd/rules/Concentration (Check)|concentration checks]] made to cast a spell or use a spell-like ability when casting defensively or while grappled.
