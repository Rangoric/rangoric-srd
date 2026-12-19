---
srd-type: "spell"
section: "Spells"
school: "Conjuration"
subschool: "Healing"
descriptor:
  - "Poison"
  - "Ruse"
level:
  - "Clr 4"
  - "Drd 5"
  - "Hun 5"
  - "Occ 4"
  - "Wit 5"
components:
  - "V"
  - "S"
casting-time: "1 standard action"
range: "Close (25 ft. + 5 ft./2 levels)"
target: "One creature"
duration: "Instantaneous, then 1 hour or until triggered plus 6 rounds; see text"
defense: "Will partial, then Fortitude (see text)"
spell-resistance: "Yes"
tags: [school/conjuration, subschool/healing, poison, ruse]
status: draft
pi-review: 2026-11-06
cards:
  - id: spell-poisonous-balm
    base: spell
    name: "Poisonous Balm"
    tags: [spell-level/cleric-4, spell-level/druid-5, spell-level/hunter-5, spell-level/occultist-4, spell-level/witch-5, school/conjuration, subschool/healing, poison, ruse]
    action-type: standard
---

# Poisonous Balm

_Conjuration (Healing) \[Poison, Ruse\]_

- **Level**: Clr 4, Drd 5, Hun 5, Occ 4, Wit 5
- **Components**: V, S
- **Casting Time**: 1 standard action
- **Range**: Close (25 ft. + 5 ft./2 levels)
- **Target**: One creature
- **Duration**: Instantaneous, then 1 hour or until triggered plus 6 rounds; see text
- **Defense**: Will partial, then Fortitude (see text)
- **Spell Resistance**: Yes

You mend the target's injuries, curing 3d8 hit points + 1 point per caster level (maximum +15) as _[[rangoric-srd/spells/Cure Serious Wounds|cure serious wounds]]_, but leaving its body laced with a subtle toxin that remains inert until you activate it. If a target decides to let the spell attack its Will and the attack misses, it is healed for half (as _[[rangoric-srd/spells/Cure Serious Wounds|cure serious wounds]]_) and negates the toxin. Otherwise, you can activate the toxin by concentrating on the spell as a standard action, at which point the victim takes 1d3 points of Strength damage per round for 6 rounds. Once the poison is active, the poison attacks the target’s Fortitude each round, and a miss negates that round's damage and ends the affliction. If you don't trigger the poison for 1 hour, the spell ends and leaves the target unharmed. _[[rangoric-srd/spells/Detect Poison|Detect poison]]_ reveals an inert _poisonous balm_ only if the caster succeeds at a caster level check against a DC equal to 15 + your caster level. Attempts to identify _poisonous balm_ with a skill check incorrectly identify it as _[[rangoric-srd/spells/Cure Serious Wounds|cure serious wounds]]_. A fooled viewer mistakes _poisonous balm_'s aura as the lingering aura of an instantaneous effect.
