---
srd-type: "feat"
section: "Feats"
prerequisites: "Ability to cast 3rd-level arcane spells, 10 hit points."
status: draft
pi-review: 2026-11-10
kind: "Feat"
summary: "You may cast extra spells by causing hit point damage to yourself. Wizards may cast any spell they have currently prepared using this ability and sorcerers may cast any spell they know."
cssclasses: [srd-card, srd-feat]
cards:
  - id: blood-power
    name: "Blood Power"
    tags: [feat, unique]
    prerequisites:
      - query: query-casts-spell-level
        query-params:
          casting: spell-type/arcane
          spell-level: 3
        minimum: 1
        as-of: levels
      - query: query-hit-points
        minimum: 10
        as-of: levels
---

# Blood Power

_Feat_

- **Prerequisites** Ability to cast 3rd-level arcane spells, 10 hit points

You are able to use your life force to power arcane spells, enabling you to cast more spells per day in exchange for taking physical damage.

**Benefit**: You may cast extra spells by causing hit point damage to yourself. Wizards may cast any spell they have currently prepared using this ability and sorcerers may cast any spell they know. When using this ability, the spell is cast normally, including casting time, [[rangoric-srd/rules/Concentration (Check)|concentration checks]] and attacks of opportunity. If the spell is successfully cast, the spellcaster takes 5 hit points of damage per level of the spell cast, including any modifiers for using a metamagic feat, but does not expend a spell slot. If a spellcaster knocks himself unconscious using this feat, the spell is cast and the spellcaster collapses immediately afterward. If a spellcaster kills himself using this feat, the spell is cast but the spellcaster dies immediately thereafter. A blood mage dying from such overexertion may only be brought back to life by a _[[rangoric-srd/spells/Resurrection|resurrection]]_ or _[[rangoric-srd/spells/True Resurrection|true resurrection]]_ spell. Damage taken from using the Blood Power feat does not heal naturally.

**Special**: This feat is part of [[rangoric-srd/rules/blood-magic/Blood Magic|blood magic]]. A [[rangoric-srd/prestige-classes/Blood Mage|blood mage]]’s [[rangoric-srd/prestige-classes/Blood Mage#^blood-mage-blood-fuel|blood fuel]] lowers its cost.
