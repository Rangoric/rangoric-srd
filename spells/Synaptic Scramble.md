---
srd-type: "spell"
section: "Spells"
school: "Enchantment"
subschool: "Compulsion"
descriptor:
  - "Mind-Affecting"
level:
  - "Mes 3"
  - "Psy 4"
components:
  - "V"
  - "S"
casting-time: "1 standard action"
range: "Medium (100 ft. + 10 ft./level)"
target: "One creature"
duration: "1 round/level"
defense: "Will"
spell-resistance: "Yes"
tags: [school/enchantment, subschool/compulsion, mind-affecting]
status: draft
pi-review: 2026-11-16
cards:
  - id: spell-synaptic-scramble
    base: spell
    name: "Synaptic Scramble"
    tags: [spell-level/mesmerist-3, spell-level/psychic-4, school/enchantment, subschool/compulsion, mind-affecting]
    action-type: standard
---

# Synaptic Scramble

_Enchantment (Compulsion) \[Mind-Affecting\]_

- **Level**: Mes 3, Psy 4
- **Components**: V, S
- **Casting Time**: 1 standard action
- **Range**: Medium (100 ft. + 10 ft./level)
- **Target**: One creature
- **Duration**: 1 round/level
- **Defense**: Will
- **Spell Resistance**: Yes

You scramble the synaptic connections of your target, causing it to lose the ability to coherently communicate and to take unintended actions when it meant to perform others. The target cannot effectively communicate while under the spell's influence, and thus cannot engage in acts like speaking, attempting [[rangoric-srd/skills/Deception|Deception]] checks to pass secret messages, writing, or using telepathy, although the spell doesn't prevent verbalizations made for purposes other than communication, such as command words or the verbal component of spellcasting. The target's mind is too scrambled to take full actions or longer actions, as the target's attention inevitably wanders before the action completes. Whenever the target attempts to take a move action or a standard action, roll on the following table instead. If the result on the table is an action that the target cannot take, the target takes no action instead.

| d%     | Action                                                                                     |
| ------ | ------------------------------------------------------------------------------------------ |
| 1-20   | Move action (must use move action to move)                                                 |
| 21-40  | Other move action (perform a move action other than moving)                                |
| 41-60  | Attack action (spend a standard action on the attack action, attacking once with a weapon) |
| 61-80  | Other standard action (perform a standard action that isn't the attack action)             |
| 81-100 | Desired action (perform whatever standard or move action the creature desires to perform)  |
