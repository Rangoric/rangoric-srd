---
srd-type: "spell"
section: "Spells"
school: "Necromancy"
descriptor:
  - "Poison"
level:
  - "Apl 4"
  - "Clr 6"
  - "Drd 6"
  - "Hun 4"
  - "Rgr 4"
  - "Wit 6"
components:
  - "V"
  - "S"
  - "M"
casting-time: "1 standard action"
range: "Close (25 ft. + 5 ft./2 levels)"
target: "One creature or one dose of poison; see text"
duration: "10 * caster level minute(s)"
spell-resistance: "No"
tags: [school/necromancy, poison]
status: draft
pi-review: 2026-11-06
cards:
  - id: spell-overwhelming-poison
    base: spell
    name: "Overwhelming Poison"
    tags: [spell-level/antipaladin-4, spell-level/cleric-6, spell-level/druid-6, spell-level/hunter-4, spell-level/ranger-4, spell-level/witch-6, school/necromancy, poison]
    action-type: standard
---

# Overwhelming Poison

_Necromancy \[Poison\]_

- **Level**: Apl 4, Clr 6, Drd 6, Hun 4, Rgr 4, Wit 6
- **Components**: V, S, M (an adder's fang)
- **Casting Time**: 1 standard action
- **Range**: Close (25 ft. + 5 ft./2 levels)
- **Target**: One creature or one dose of poison; see text
- **Duration**: 10 \* caster level minute(s)
- **Spell Resistance**: No

This spell increases the virulence of the targeted dose of poison, making the poison more difficult to resist. The poison is unaffected by _[[rangoric-srd/spells/Delay Poison|delay poison]]_, and the DC to remove it with _[[rangoric-srd/spells/Neutralize Poison|neutralize poison]]_ is increased by 5. Additionally, the poison uses its own attack bonus or _overwhelming_ poison's attack bonus, whichever is higher. If cast on a creature that is currently suffering from exposure to one or more doses of poison, the spell applies to one of the doses of your choice, or a random dose of poison affecting the target if you don't know what poisons are afflicting the target. If cast on a creature that is venomous, this spell affects the first dose of poison that creature delivers before the end of the spell's duration.
