---
srd-type: "feat"
section: "Feats"
prerequisites: "Aura of courage class feature, caster level 8th."
status: draft
pi-review: 2026-11-08
cards:
  - id: dragonbane-aura
    name: "Dragonbane Aura"
    tags: [feat, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: paladin-aura-of-courage
        count: 1
        as-of: levels
      - query: query-caster-level
        minimum: 8
        as-of: levels
---

# Dragonbane Aura

Those within your dragonbane aura gain the same protection that you do.

**Prerequisites**: [[rangoric-srd/classes/Paladin#^paladin-aura-of-courage|Aura of courage]] class feature, caster level 8th.

**Benefit**: When fighting dragons, your aura of courage expands to a 20-foot-radius emanation, and allies in the aura gain a morale bonus on defenses against dragon breath equal to your aura of courage’s bonus against fear effects.

**Normal**: The aura of courage reaches only as far as the [[rangoric-srd/classes/Paladin#^paladin-aura-of-courage|class feature]] says, and its bonus applies only against [[rangoric-srd/rules/Special Abilities and Conditions#Fear|fear]] effects.
