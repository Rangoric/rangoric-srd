---
srd-type: "spell"
section: "Spells"
school: "Evocation"
descriptor:
  - "Fire"
level:
  - "Adept 1"
  - "Blr 1"
  - "Fire 1"
  - "Mag 1"
  - "Occ 1"
  - "Sha 1"
  - "Sor/Wiz 1"
  - "Wit 1"
components:
  - "V"
  - "S"
casting-time: "1 standard action"
range: "15 ft."
area: "Cone-shaped burst"
duration: "Instantaneous"
defense: "Reflex half"
spell-resistance: "Yes"
tags: [school/evocation, fire]
status: draft
pi-review: scanned 2026-10-15
cards:
  - id: spell-burning-hands
    base: spell
    name: "Burning Hands"
    tags: [spell-level/adept-1, spell-level/bloodrager-1, spell-level/magus-1, spell-level/occultist-1, spell-level/shaman-1, spell-level/sorcerer-wizard-1, spell-level/witch-1, school/evocation, fire]
    action-type: standard
    target: area
    do:
      - id: burn
        roll: query-burning-hands-dice
        die-sides: 4
        damage-types: fire
      - id: burn-defense
        attack-defense: query-reflex
        attack-query: query-spell-attack
    apply:
      - damage: burn
        half-on-miss: burn-defense
  - id: query-burning-hands-dice # 1d4 per caster level, at most 5d4
    name: "Burning Hands Dice"
    tags: [query]
    params: [caster-level]
    steps:
      - add: $caster-level
      - at-most: 5
---

# Burning Hands

_Evocation \[Fire\]_

- **Level**: Adept 1, Blr 1, Fire 1, Mag 1, Occ 1, Sha 1, Sor/Wiz 1, Wit 1
- **Components**: V, S
- **Casting Time**: 1 standard action
- **Range**: 15 ft.
- **Area**: Cone-shaped burst
- **Duration**: Instantaneous
- **Defense**: Reflex half
- **Spell Resistance**: Yes

A cone of searing flame shoots from your fingertips. Any creature in the area of the flames takes 1d4 points of fire damage per caster level (maximum 5d4). Flammable materials burn if the flames touch them. A character can extinguish burning items as a full action.
