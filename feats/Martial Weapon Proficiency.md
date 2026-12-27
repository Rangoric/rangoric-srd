---
srd-type: "feat"
section: "Feats"
status: draft
pi-review: scanned 2026-10-15
cards:
  - id: martial-weapon-proficiency
    name: "All Martial Weapons"
    tags: [proficiency]
    on: Proficient
    type: base
    magnitude: 1
    for-tags: [martial]
  - id: martial-weapon-proficiency-feat
    name: "Martial Weapon Proficiency"
    tags: [feat, sorcerer-bonus/rakshasa, unique]
    pick-tags: [weapon, martial]
    prerequisites:
      - query: query-card-for-good-by-id
        query-params:
          id: martial-weapon-proficiency
        maximum: 0
        as-of: levels
        choosing-only: true
      - query: query-martial-weapon-not-proficient
        about: pick
        minimum: 1
        as-of: levels
        choosing-only: true
    on: Proficient
    type: base
    magnitude: 1
    for: pick
    for-tags: [martial]
  - id: query-martial-weapon-not-proficient # 1 for a martial attack the character isn't proficient with for good (a bastard sword's two-handed one)
    name: "Not Proficient with a Martial Weapon"
    tags: [query]
    steps:
      - count-subject-tags: martial
      - subtract-query: query-weapon-proficient-for-good
      - at-least: 0
---

# Martial Weapon Proficiency

Choose a type of martial weapon. You understand how to use that type of martial weapon in combat.

**Benefit**: You make attack rolls with the selected weapon normally.

**Normal**: When using a weapon with which you are not proficient, you take a –4 penalty on attack rolls.

**Special**: Barbarians, fighters, paladins, and rangers are proficient with all martial weapons. They need not select this feat.

You can gain Martial Weapon Proficiency multiple times. Each time you take the feat, it applies to a new type of weapon.

A cleric who chooses the War domain automatically gains the Martial Weapon Proficiency feat related to his deity’s favored weapon as a bonus feat, if the weapon is a martial one. He need not select it.
