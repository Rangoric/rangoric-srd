---
srd-type: "feat"
section: "Feats"
prerequisites: "Str 13."
status: draft
pi-review: scanned 2026-10-15
tags: [fighter-bonus]
cards:
  - id: power-attack
    name: "Power Attack"
    tags: [bloodrager-bonus/abyssal, bloodrager-bonus/arcane, bloodrager-bonus/draconic, bloodrager-bonus/elemental, combat-style/two-handed-weapon, feat, fighter-bonus, magus-bonus, sorcerer-bonus/abyssal, sorcerer-bonus/boreal, sorcerer-bonus/djinni, sorcerer-bonus/draconic, sorcerer-bonus/efreeti, sorcerer-bonus/elemental, sorcerer-bonus/ghoul, sorcerer-bonus/marid, sorcerer-bonus/shaitan, unique]
    prerequisites:
      - query: query-strength
        minimum: 13
        as-of: levels
      - query: query-base-attack-bonus
        minimum: 1
        as-of: levels
---

# Power Attack

**Prerequisite**: Str 13.

**Benefit**: On your action, before making attack rolls for a round, you may choose to subtract a number from all melee attack rolls and add the same number to all melee damage rolls. This number may not exceed your base attack bonus. The penalty on attacks and bonus on damage apply until your next turn.

**Special**: If you attack with a two-handed weapon, or with a one-handed weapon wielded in two hands, instead add twice the number subtracted from your attack rolls. You can’t add the bonus from Power Attack to the damage dealt with a light weapon (except with unarmed strikes or natural weapon attacks), even though the penalty on attack rolls still applies. (Normally, you treat a double weapon as a one-handed weapon and a light weapon. If you choose to use a double weapon like a two-handed weapon, attacking with only one end of it in a round, you treat it as a two-handed weapon.)
