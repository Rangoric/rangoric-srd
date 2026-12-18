---
srd-type: "feat"
section: "Feats"
prerequisites: "Weapon Focus, proficiency with the selected weapon."
status: draft
pi-review: 2026-11-06
tags: [fighter-bonus]
cards:
  - id: dazzling-display
    name: "Dazzling Display"
    tags: [combat-style/menacing, feat, fighter-bonus, magus-bonus, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: weapon-focus
        count: 1
        as-of: levels
---

# Dazzling Display

Your skill with your favored weapon can frighten enemies.

**Prerequisites**: [[rangoric-srd/feats/Weapon Focus|Weapon Focus]], proficiency with the selected weapon.

**Benefit**: While wielding the weapon in which you have Weapon Focus, you can perform a bewildering show of prowess as a full action. Make an [[rangoric-srd/skills/Intimidation|Intimidation]] check to demoralize all foes within 30 feet who can see your display.
