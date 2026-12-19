---
srd-type: "spell"
section: "Spells"
school: "Conjuration"
subschool: "Creation"
level:
  - "Clr 9"
  - "Psy 9"
  - "Sor/Wiz 9"
  - "Wit 9"
components:
  - "V"
  - "S"
  - "F"
casting-time: "6 hours"
range: "0 ft."
effect: "Extradimensional demiplane, up to 20 10-ft. cubes/level (S)"
duration: "1 day/level"
defense: "None"
spell-resistance: "No"
tags: [school/conjuration, subschool/creation]
status: draft
pi-review: 2026-11-06
cards:
  - id: spell-create-demiplane-greater
    base: spell
    name: "Create Demiplane, Greater"
    tags: [spell-level/cleric-9, spell-level/psychic-9, spell-level/sorcerer-wizard-9, spell-level/witch-9, school/conjuration, subschool/creation]
    action-type: full
    action-rounds: 3600
---

# Create Demiplane, Greater

_Conjuration (Creation)_

- **Level**: Clr 9, Psy 9, Sor/Wiz 9, Wit 9
- **Components**: V, S, F (a forked metal rod worth at least 500 gp)
- **Casting Time**: 6 hours
- **Range**: 0 ft.
- **Effect**: Extradimensional demiplane, up to 20 10-ft. cubes/level (S)
- **Duration**: 1 day/level
- **Defense**: None
- **Spell Resistance**: No

This spell functions as _[[rangoric-srd/spells/Create Demiplane|create demiplane]]_, except the area is larger and you can add more features to the plane. You can use this spell to expand a demiplane you created with _[[rangoric-srd/spells/Create Demiplane, Lesser|lesser create demiplane]]_ or _[[rangoric-srd/spells/Create Demiplane|create demiplane]]_ (you do not need to create an entirely new plane using this spell), in which case it has a duration of 1 day/level. Alternatively, when cast within your demiplane, you may add to your demiplane (or remove from it) one of the following features (or any of the features described in _[[rangoric-srd/spells/Create Demiplane|create demiplane]]_) with each casting of the spell, in which case it has an instantaneous duration.

_Energy_: Your plane gains the (minor) negative- or positive-dominant energy trait (see Elemental and Energy Traits). A plane cannot have both the negative-dominant and positive-dominant energy traits.

_Magic_: Your plane gains the dead magic, enhanced magic, impeded magic, or wild magic planar trait (see Magic Traits). If you selected dead magic, you are trapped within your plane unless it has a permanent planar portal (such as the portal feature, below). If you selected enhanced or impeded magic, choose one type of magic to be enhanced or impeded, such as “effects with the fire descriptor or that manipulate fire” or “death spells and spells from the Death or Repose domains.” A plane cannot be enhanced and impeded for the same kinds of spells.

_Morphic_: You may use _[[rangoric-srd/spells/Move Earth|move earth]]_ at will in your demiplane at one-tenth of the spell's normal casting time, and can reshape normal plants in the same manner (such as by twisting trees into a fence or humanlike shapes). You are even able to affect rock formations with this ability, though the casting time for this is only half normal.

_Portal_: Your demiplane gains a permanent _[[rangoric-srd/spells/Gate|gate]]_ to one location on another plane, which can only be used for planar travel. This location must be very familiar to you. This _[[rangoric-srd/spells/Gate|gate]]_ is always open and usable from both sides, but you can secure it using normal means (such as by building a door around it).

_Time_: By default, time passes at the normal rate in your demiplane. By selecting this feature, you may make your plane have the erratic time, flowing time (half or double normal time), or timeless trait (see Time).

You can make this spell permanent with the _[[rangoric-srd/spells/Permanency|permanency]]_ spell, at a cost of 22,500 gp. If you have cast _create greater demiplane_ multiple times to enlarge the demiplane, each casting's area requires its own _[[rangoric-srd/spells/Permanency|permanency]]_ spell.
