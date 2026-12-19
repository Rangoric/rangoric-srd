---
srd-type: "spell"
section: "Spells"
school: "Transmutation"
descriptor:
  - "See text"
level:
  - "Occ 5"
  - "Sor/Wiz 5"
  - "Sum 5"
components:
  - "V"
  - "S"
  - "M"
casting-time: "10 minutes"
range: "Close (25 ft. + 5 ft./2 levels)"
target: "One Large siege engine"
duration: "10 minute/level"
defense: "Fortitude (harmless, object)"
spell-resistance: "Yes (harmless/object)"
tags: [school/transmutation]
status: draft
pi-review: 2026-11-06
cards:
  - id: spell-energy-siege-shot
    base: spell
    name: "Energy Siege Shot"
    tags: [spell-level/occultist-5, spell-level/sorcerer-wizard-5, spell-level/summoner-5, school/transmutation]
    action-type: full
    action-rounds: 100
---

# Energy Siege Shot

_Transmutation \[Variable\]_

- **Level**: Occ 5, Sor/Wiz 5, Sum 5
- **Components**: V, S, M (a ball of pitch)
- **Casting Time**: 10 minutes
- **Range**: Close (25 ft. + 5 ft./2 levels)
- **Target**: One Large [[rangoric-srd/rules/Siege Engines|siege engine]]
- **Duration**: 10 minute/level
- **Defense**: Fortitude (harmless, object)
- **Spell Resistance**: Yes (harmless/object)

This spell transforms any ammunition fired by the target ranged siege engine into ammunition made of pure energy. When casting the spell, the caster picks a one of the following energy types: acid, cold, electricity, fire, sonic, or force. The ammunition within the siege weapon now deals that type of energy damage on a hit, though the amount of damage dealt by the ammunition does not change, nor does it change any of the other effects of the ammunition. Unlike other forms of energy damage, this energy damage does full damage to objects. Based on the type of energy the caster chose while casting, the ammunition also gains one of the following effects.

_Acid_: The ammunition deals half its damage in a splash to all creatures and unattended objects within 15 feet of the target hit by the siege engine. The splash attacks Reflex, and a miss halves its damage. The DC of the splash is the same as the DC of the spell.

_Cold_: The ammunition creates an ice sheen within a 20-foot-radius burst around the target of the siege engine's attack. That sheen lasts 1d6 rounds. Creatures within the ice sheen are entangled. Any creature within the area of the ice sheen at the start of its turn takes 2d6 cold damage.

_Electricity_: Creatures hit by the siege engine attack or within 15 feet of the attack are staggered for 1 round.

_Fire_: Creatures and wood objects within 15 feet of the attack may catch on fire.

_Sonic_: Creatures hit by the attack or within 20 feet of the attack are attacked against Fortitude, and deafened for one hour on a hit. The DC of this effect is the same as the spell DC.

_Force_: No extra effect.
