---
srd-type: "spell"
section: "Spells"
school: "Abjuration"
level:
  - "Brd 5"
  - "Clr 6"
  - "Drd 6"
  - "Hun 6"
  - "Inq 6"
  - "Mag 6"
  - "Occ 5"
  - "Psy 6"
  - "Sha 6"
  - "Skd 5"
  - "Sor/Wiz 6"
  - "Spi 6"
  - "Sum 5"
  - "Wit 6"
tags: [school/abjuration]
status: draft
pi-review: scanned 2026-10-15
cards:
  - id: spell-dispel-magic-greater
    base: spell
    name: "Dispel Magic, Greater"
    tags: [spell-level/bard-5, spell-level/cleric-6, spell-level/druid-6, spell-level/hunter-6, spell-level/inquisitor-6, spell-level/magus-6, spell-level/occultist-5, spell-level/psychic-6, spell-level/shaman-6, spell-level/skald-5, spell-level/sorcerer-wizard-6, spell-level/spiritualist-6, spell-level/summoner-5, spell-level/witch-6, school/abjuration]
    action-type: standard
---

# Dispel Magic, Greater

_Abjuration_

- **Level**: Brd 5, Clr 6, Drd 6, Hun 6, Inq 6, Mag 6, Occ 5, Psy 6, Sha 6, Skd 5, Sor/Wiz 6, Spi 6, Sum 5, Wit 6

This spell functions like [[rangoric-srd/spells/Dispel Magic|dispel magic]], except that it can end more than one spell on a target and it can be used to target multiple creatures.

You choose to use greater dispel magic in one of three ways: a targeted dispel, area dispel, or a counterspell:

_Targeted Dispel_: This functions as a targeted [[rangoric-srd/spells/Dispel Magic|dispel magic]], but it can dispel one spell for every four caster levels you possess, starting with the highest level spells and proceeding to lower level spells.

Additionally, greater dispel magic has a chance to dispel any effect that remove curse can remove, even if dispel magic can’t dispel that effect. The DC of this check is equal to the curse’s DC.

_Area Dispel_: When greater dispel magic is used in this way, the spell affects everything within a 20-foot-radius burst. Roll one dispel check and apply that check to each creature in the area, as if targeted by [[rangoric-srd/spells/Dispel Magic|dispel magic]]. For each object within the area that is the target of one or more spells, apply the dispel check as with creatures. Magic items are not affected by an area dispel.

For each ongoing area or effect spell whose point of origin is within the area of the greater dispel magic spell, apply the dispel check to dispel the spell. For each ongoing spell whose area overlaps that of the greater dispel magic spell, apply the dispel check to end the effect, but only within the overlapping area.

If an object or creature that is the effect of an ongoing spell (such as a monster summoned by summon monster) is in the area, apply the dispel check to end the spell that conjured that object or creature (returning it whence it came) in addition to attempting to dispel one spell targeting the creature or object.

You may choose to automatically succeed on dispel checks against any spell that you have cast.

_Counterspell_: This functions as [[rangoric-srd/spells/Dispel Magic|dispel magic]], but you receive a +4 bonus on your dispel check to counter the other spellcaster’s spell.
