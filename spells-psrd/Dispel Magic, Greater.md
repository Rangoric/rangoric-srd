---
system: "path srd 3.5"
srd-type: "spell"
section: "Spell"
summary: "As dispel magic, but with multiple targets."
school: "Abjuration"
level:
  - "Arcanist 6"
  - "Bard 5"
  - "Cleric 6"
  - "Druid 6"
  - "Hunter 6"
  - "Hunter 6"
  - "Inquisitor 6"
  - "Magus 6"
  - "Oracle 6"
  - "Shaman 6"
  - "Skald 5"
  - "Sorcerer 6"
  - "Summoner 5"
  - "Warpriest 6"
  - "Witch 6"
  - "Wizard 6"
components:
  - "V"
  - "S"
target-or-area: "one spellcaster, creature, or object; or a 20-ft.-radius burst"
saving-throw: "none"
spell-resistance: "no"
casting-time: "1 standard action"
range: "medium (100 ft. + 10 ft./level)"
duration: "instantaneous"
tags: [srd, srd/spell]
---

# Dispel Magic, Greater

- **School**: Abjuration
- **Level**: Arcanist: 6; Bard: 5; Cleric: 6; Druid: 6; Hunter: 6; Hunter: 6; Inquisitor: 6; Magus: 6; Oracle: 6; Shaman: 6; Skald: 5; Sorcerer: 6; Summoner: 5; Warpriest: 6; Witch: 6; Wizard: 6
- **Casting time**: 1 standard action
- **Components**: V, S
- **Range**: medium (100 ft. + 10 ft./level)
- **Target or area**: one spellcaster, creature, or object; or a 20-ft.-radius burst
- **Duration**: instantaneous
- **Saving throw**: none
- **Spell resistance**: no

This spell functions like _[[path srd 3.5/spells/Dispel Magic|dispel magic]]_, except that it can end more than one spell on a target and it can be used to target multiple creatures.

You choose to use _greater dispel magic_ in one of three ways: a targeted dispel, area dispel, or a counterspell:

_Targeted Dispel_: This functions as a targeted _[[path srd 3.5/spells/Dispel Magic|dispel magic]]_, but it can dispel one spell for every four caster levels you possess, starting with the highest level spells and proceeding to lower level spells.

Additionally, _greater dispel magic_ has a chance to dispel any effect that _[[path srd 3.5/spells/Remove Curse|remove curse]]_ can remove, even if _[[path srd 3.5/spells/Dispel Magic|dispel magic]]_ can't dispel that effect. The DC of this check is equal to the curse's DC.

_Area Dispel_: When _greater dispel magic_ is used in this way, the spell affects everything within a 20-foot-radius burst. Roll one dispel check and apply that check to each creature in the area, as if targeted by _[[path srd 3.5/spells/Dispel Magic|dispel magic]]_. For each object within the area that is the target of one or more spells, apply the dispel check as with creatures. Magic items are not affected by an area dispel.

For each ongoing area or effect spell whose point of origin is within the area of the _greater dispel magic_ spell, apply the dispel check to dispel the spell. For each ongoing spell whose area overlaps that of the _greater dispel magic_ spell, apply the dispel check to end the effect, but only within the overlapping area.

If an object or creature that is the effect of an ongoing spell (such as a monster summoned by _summon monster_) is in the area, apply the dispel check to end the spell that conjured that object or creature (returning it whence it came) in addition to attempting to dispel one spell targeting the creature or object.

You may choose to automatically succeed on dispel checks against any spell that you have cast.

_Counterspell_: This functions as _[[path srd 3.5/spells/Dispel Magic|dispel magic]]_, but you receive a +4 bonus on your dispel check to counter the other spellcaster's spell.
