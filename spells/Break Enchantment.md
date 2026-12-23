---
srd-type: "spell"
section: "Spells"
school: "Abjuration"
level:
  - "Adept 5"
  - "Brd 4"
  - "Clr 5"
  - "Inq 5"
  - "Luck 5"
  - "Med 4"
  - "Mes 4"
  - "Occ 4"
  - "Pal 4"
  - "Psy 4"
  - "Sha 5"
  - "Skd 4"
  - "Sor/Wiz 5"
  - "Spi 5"
  - "Wit 5"
components:
  - "V"
  - "S"
casting-time: "1 minute"
range: "Close (25 ft. + 5 ft./2 levels)"
targets: "Up to one creature per level, all within 30 ft. of each other"
duration: "Instantaneous"
defense: "See text"
spell-resistance: "No"
tags: [school/abjuration]
status: draft
pi-review: scanned 2026-10-15
cards:
  - id: spell-break-enchantment
    base: spell
    name: "Break Enchantment"
    tags: [spell-level/adept-5, spell-level/bard-4, spell-level/cleric-5, spell-level/inquisitor-5, spell-level/medium-4, spell-level/mesmerist-4, spell-level/occultist-4, spell-level/paladin-4, spell-level/psychic-4, spell-level/shaman-5, spell-level/skald-4, spell-level/sorcerer-wizard-5, spell-level/spiritualist-5, spell-level/witch-5, school/abjuration]
    action-type: full
    action-rounds: 10
---

# Break Enchantment

_Abjuration_

- **Level**: Adept 5, Brd 4, Clr 5, Inq 5, Luck 5, Med 4, Mes 4, Occ 4, Pal 4, Psy 4, Sha 5, Skd 4, Sor/Wiz 5, Spi 5, Wit 5
- **Components**: V, S
- **Casting Time**: 1 minute
- **Range**: Close (25 ft. + 5 ft./2 levels)
- **Targets**: Up to one creature per level, all within 30 ft. of each other
- **Duration**: Instantaneous
- **Defense**: See text
- **Spell Resistance**: No

This spell frees victims from enchantments, transmutations, and curses. Break enchantment can reverse even an instantaneous effect. For each such effect, you make a caster level check (1d20 + caster level, maximum +15) against a DC of 11 + caster level of the effect. Success means that the creature is free of the spell, curse, or effect.

For a curse with a DC of its own, such as a cursed magic item or a [[rangoric-srd/rules/Afflictions#Curse|curse affliction]], the DC is equal to the DC of the curse.

If the spell is one that cannot be dispelled by _[[rangoric-srd/spells/Dispel Magic|dispel magic]]_ or _[[rangoric-srd/spells/Stone to Flesh|stone to flesh]]_, _break enchantment_ works only if that spell is 5th level or lower.

If the effect comes from a permanent magic item, _break enchantment_ does not remove the curse from the item, but it does free the victim from the item’s effects.
