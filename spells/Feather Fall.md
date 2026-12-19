---
srd-type: "spell"
section: "Spells"
school: "Transmutation"
level:
  - "Blr 1"
  - "Brd 1"
  - "Mag 1"
  - "Occ 1"
  - "Psy 1"
  - "Skd 1"
  - "Sor/Wiz 1"
  - "Spi 1"
  - "Sum 1"
components:
  - "V"
casting-time: "1 immediate action"
range: "Close (25 ft. + 5 ft./2 levels)"
targets: "One Medium or smaller freefalling object or creature/level, no two of which may be more than 20 ft. apart"
duration: "Until landing or 1 round/level"
defense: "Will (harmless) or Will (object)"
spell-resistance: "Yes (object)"
tags: [school/transmutation]
status: draft
pi-review: scanned 2026-10-15
cards:
  - id: feather-falling # feather fall's effect on a falling creature, until it lands
    name: "Feather Falling"
    tags: [buff, unique]
    on: No Falling Damage
    type: base
    magnitude: 1
  - id: spell-feather-fall
    base: spell
    name: "Feather Fall"
    tags: [spell-level/bard-1, spell-level/bloodrager-1, spell-level/magus-1, spell-level/occultist-1, spell-level/psychic-1, spell-level/skald-1, spell-level/sorcerer-wizard-1, spell-level/spiritualist-1, spell-level/summoner-1, school/transmutation]
    action-type: immediate
---

# Feather Fall

_Transmutation_

- **Level**: Blr 1, Brd 1, Mag 1, Occ 1, Psy 1, Skd 1, Sor/Wiz 1, Spi 1, Sum 1
- **Components**: V
- **Casting Time**: 1 immediate action
- **Range**: Close (25 ft. + 5 ft./2 levels)
- **Targets**: One Medium or smaller freefalling object or creature/level, no two of which may be more than 20 ft. apart
- **Duration**: Until landing or 1 round/level
- **Defense**: Will (harmless) or Will (object)
- **Spell Resistance**: Yes (object)

The affected creatures or objects fall slowly. Feather fall instantly changes the rate at which the targets fall to a mere 60 feet per round (equivalent to the end of a fall from a few feet), and the subjects take no damage upon landing while the spell is in effect. When the spell duration expires, a normal rate of falling resumes.

The spell affects one or more Medium or smaller creatures (including gear and carried objects up to each creature’s maximum load) or objects, or the equivalent in larger creatures: a Large creature or object counts as two Medium creatures or objects, a Huge creature or object counts as four Medium creatures or objects, and so forth.

This spell has no special effect on ranged weapons unless they are falling quite a distance. If the spell is cast on a falling item, the object does half normal damage based on its weight, with no bonus for the height of the drop.

Feather fall works only upon free-falling objects. It does not affect a sword blow or a charging or flying creature.
