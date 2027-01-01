---
srd-type: "feat"
section: "Feats"
prerequisites: "Cha 13, Theology 5 ranks, ability to cast 2nd-level divine spells; blessings, domains or mystery class feature."
status: draft
pi-review: 2026-11-08
kind: "Feat"
summary: "You gain a bonus equal to your Charisma modifier on all defenses. If your Charisma modifier is already applied as a bonus on all defenses (such as from the divine grace class feature), you instead gain a +1 bonus on all defenses."
cssclasses: [srd-card, srd-feat]
cards:
  - id: divine-protection
    name: "Divine Protection"
    tags: [feat, unique]
    prerequisites:
      - query: query-charisma
        minimum: 13
        as-of: levels
      - query: query-skill-ranks
        query-params:
          skill: Theology
        minimum: 5
        as-of: levels
      - query: query-casts-spell-level
        query-params:
          casting: spell-type/divine
          spell-level: 2
        minimum: 1
        as-of: levels
      - query: query-divine-protection-feature
        minimum: 1
        as-of: levels
  - id: query-divine-protection-feature # 1 with blessings, a domain or a mystery
    name: "Divine Protection Feature"
    tags: [query]
    steps:
      - add-query: query-domain-or-mystery
      - count-cards-by-tags: option-type/blessing
      - at-most: 1
---

# Divine Protection

_Feat_

- **Prerequisites** Cha 13, [[rangoric-srd/skills/Theology|Theology]] 5 ranks, ability to cast 2nd-level divine spells; blessings, [[rangoric-srd/class-options/domains/Domains|domains]] or mystery class feature

Your deity protects you against deadly attacks.

**Benefit**: You gain a bonus equal to your Charisma modifier on all defenses. If your Charisma modifier is already applied as a bonus on all defenses (such as from the [[rangoric-srd/classes/Paladin#^paladin-divine-grace|divine grace]] class feature), you instead gain a +1 bonus on all defenses.
