---
srd-type: "spell"
section: "Spells"
school: "Transmutation"
descriptor:
  - "Air"
  - "Poison"
level:
  - "Alc 4"
  - "Sor/Wiz 4"
components:
  - "S"
  - "M"
duration: "1 minute/level"
defense: "None; see text"
spell-resistance: "No"
tags: [school/transmutation, air, poison]
status: draft
pi-review: 2026-11-06
cards:
  - id: spell-miasmatic-form
    base: spell
    name: "Miasmatic Form"
    tags: [spell-level/alchemist-4, spell-level/sorcerer-wizard-4, school/transmutation, air, poison]
    action-type: standard
---

# Miasmatic Form

_Transmutation \[Air, Poison\]_

- **Level**: Alc 4, Sor/Wiz 4
- **Components**: S, M (contact or inhaled poison worth 100 gp)
- **Duration**: 1 minute/level
- **Defense**: None; see text
- **Spell Resistance**: No

This spell functions like _[[rangoric-srd/spells/Gaseous Form|gaseous form]]_, except the target's vaporous body is dangerous to creatures that touch it. On a creature’s turn, the vapors attack its Fortitude (attack bonus +4 + your Intelligence modifier), and it resists them on a miss. When you cast this spell, you select one of the following options.

**Stinking cloud**: The target's body nauseates creatures it hits, as _[[rangoric-srd/spells/Stinking Cloud|stinking cloud]]_ (vs Fortitude, see text). This form of the spell does not require a material component.

**Poisonous cloud**: The target's body is deadly poison, dealing 1d2 points of Constitution damage to creatures it hits (vs Fortitude; a miss halves). This form of the spell requires a material component.
