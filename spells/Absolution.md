---
srd-type: "spell"
section: "Spells"
school: "Abjuration"
level:
  - "Clr 4"
  - "Pal 4"
components:
  - "V"
  - "S"
  - "M"
casting-time: "1 round"
range: "Touch"
target: "Living creature touched"
duration: "Instantaneous"
spell-resistance: "No"
tags: [school/abjuration]
status: draft
pi-review: 2026-11-06
cards:
  - id: spell-absolution
    base: spell
    name: "Absolution"
    tags: [spell-level/cleric-4, spell-level/paladin-4, school/abjuration]
    action-type: full
    action-rounds: 1
---

# Absolution

_Abjuration_

- **Level**: Clr 4, Pal 4
- **Components**: V, S, M (a vial of holy water)
- **Casting Time**: 1 round
- **Range**: Touch
- **Target**: Living creature touched
- **Duration**: Instantaneous
- **Spell Resistance**: No

You purge impure thoughts from the target's mind and fill him with exultant relief at the forgiveness of his sins. _Absolution_ ends all charm or compulsion effects affecting the target (including harmless compulsions, such as heroism) as per _[[rangoric-srd/spells/Break Enchantment|break enchantment]]_. If the target was forced to perform any actions contrary to his alignment, monk vows, paladin oath, or similar code of conduct by that charm or compulsion effect, that action doesn't cause him to lose access to class abilities, including divine spellcasting. Unlike an _[[rangoric-srd/spells/Atonement|atonement]]_ spell, _absolution_ can't reverse alignment change or the effects of willing transgressions, induce a creature to change its alignment, or restore class abilities lost because of misdeeds performed in the past. _Absolution_ automatically works if the caster and the target share the same alignment or the same patron deity. If they don't, but their alignments are within one step of each other, _absolution_ has a 5% chance of success per caster level. If neither of these is true, the spell automatically fails. If using the honor subsystem, casting _absolution_ also eliminates the honor loss for events and actions committed by the target while he was affected by a charm or compulsion effect that the spell ended.
