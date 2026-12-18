---
srd-type: "feat"
section: "Feats"
prerequisites: "Base attack bonus +1, gnome, proficient with all martial weapons."
status: draft
pi-review: 2026-11-10
tags: [fighter-bonus, ancestry-feat]
cards:
  - id: gnome-weapon-focus
    name: "Gnome Weapon Focus"
    tags: [feat, fighter-bonus, ancestry-feat, magus-bonus, unique]
    prerequisites:
      - query: query-base-attack-bonus
        minimum: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: gnome
        count: 1
        as-of: levels
      - query: query-has-martial-proficiency
        minimum: 1
        as-of: levels
    on: Attack
    type: untyped
    magnitude: 1
    for-tags: [weapon-familiarity/gnome]
---

# Gnome Weapon Focus

Your extensive training with traditional gnome weapons gives you an advantage.

**Prerequisites**: Base attack bonus +1, [[rangoric-srd/ancestries/Gnome|gnome]], proficient with all martial weapons.

**Benefit**: You gain a +1 bonus on attack rolls with gnome weapons (weapons with “gnome” in the title).
