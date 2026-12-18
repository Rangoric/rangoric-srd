---
srd-type: "feat"
section: "Feats"
prerequisites: "Minor Spell Expertise, ability to cast 9th-level spells."
status: draft
pi-review: 2026-11-06
cards:
  - id: major-spell-expertise
    name: "Major Spell Expertise"
    tags: [feat]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: minor-spell-expertise
        count: 1
        as-of: levels
      - query: query-casts-spell-level
        query-params:
          casting: spellcasting
          spell-level: 9
        minimum: 1
        as-of: levels
---

# Major Spell Expertise

You can cast a single low-level spell as a spell-like ability.

**Prerequisites**: [[rangoric-srd/feats/Minor Spell Expertise|Minor Spell Expertise]], ability to cast 9th-level spells.

**Benefit**: Choose one spell of 5th level or lower that you know. You can cast it twice per day as a [[rangoric-srd/rules/Special Abilities and Conditions|spell-like ability]]. Its caster level equals your caster level in the class whose spell list it comes from, and its attack bonus is Charisma-based. You can’t choose a spell with an expensive focus or material component, and you can’t apply metamagic feats to it.

**Special**: You can take this feat multiple times. Its effects don’t stack. Each time, it applies to a new spell.
