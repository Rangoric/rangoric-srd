---
srd-type: "feat"
section: "Feats"
prerequisites: "Wis 13, Int or Cha 13, able to cast 1st-level arcane spells, able to cast 1st-level divine spells."
status: draft
pi-review: 2026-11-06
kind: "Feat"
summary: "You can strengthen your divine spells with arcane energy, and your arcane spells with divine energy."
cssclasses: [srd-card, srd-feat]
cards:
  - id: theurgy
    name: "Theurgy"
    tags: [feat, unique]
    prerequisites:
      - query: query-wisdom
        minimum: 13
        as-of: levels
      - query: query-intelligence-or-charisma-at-least
        query-params:
          score: 13
        minimum: 1
        as-of: levels
      - query: query-casts-spell-level
        query-params:
          casting: spell-type/arcane
          spell-level: 1
        minimum: 1
        as-of: levels
      - query: query-casts-spell-level
        query-params:
          casting: spell-type/divine
          spell-level: 1
        minimum: 1
        as-of: levels
---

# Theurgy

_Feat_

- **Prerequisites** Wis 13, Int or Cha 13, able to cast 1st-level arcane spells, able to cast 1st-level divine spells

You can blend the power of arcane and divine magic.

**Benefit**: You can strengthen your divine spells with arcane energy, and your arcane spells with divine energy.

When you cast a divine spell, you can give up an arcane spell slot or prepared arcane spell of that spell’s level or higher as a swift action. The divine spell’s caster level increases by 1.

When you cast an arcane spell, you can give up a divine spell slot or prepared divine spell of the same level or higher as a swift action. Half the damage the arcane spell deals becomes holy (if you channel positive energy) or unholy (if you channel negative energy).
