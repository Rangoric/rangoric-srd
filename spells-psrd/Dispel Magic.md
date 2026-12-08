---
system: "path srd 3.5"
srd-type: "spell"
section: "Spell"
summary: "Cancels one magical spell or effect."
school: "Abjuration"
level:
  - "Antipaladin 3"
  - "Arcanist 3"
  - "Bard 3"
  - "Cleric 3"
  - "Druid 4"
  - "Hunter 4"
  - "Hunter 4"
  - "Hunter 4"
  - "Inquisitor 3"
  - "Magus 3"
  - "Oracle 3"
  - "Paladin 3"
  - "Shaman 3"
  - "Skald 3"
  - "Sorcerer 3"
  - "Summoner 3"
  - "Warpriest 3"
  - "Witch 3"
  - "Wizard 3"
components:
  - "V"
  - "S"
target-or-area: "one spellcaster, creature, or object"
saving-throw: "none"
spell-resistance: "no"
casting-time: "1 standard action"
range: "medium (100 ft. + 10 ft./level)"
duration: "instantaneous"
tags: [srd, srd/spell]
---

# Dispel Magic

- **School**: Abjuration
- **Level**: Antipaladin: 3; Arcanist: 3; Bard: 3; Cleric: 3; Druid: 4; Hunter: 4; Hunter: 4; Hunter: 4; Inquisitor: 3; Magus: 3; Oracle: 3; Paladin: 3; Shaman: 3; Skald: 3; Sorcerer: 3; Summoner: 3; Warpriest: 3; Witch: 3; Wizard: 3
- **Casting time**: 1 standard action
- **Components**: V, S
- **Range**: medium (100 ft. + 10 ft./level)
- **Target or area**: one spellcaster, creature, or object
- **Duration**: instantaneous
- **Saving throw**: none
- **Spell resistance**: no

You can use _dispel magic_ to end one ongoing spell that has been cast on a creature or object, to temporarily suppress the magical abilities of a magic item, or to counter another spellcaster's spell. A dispelled spell ends as if its duration had expired. Some spells, as detailed in their descriptions, can't be defeated by _dispel magic_. _Dispel magic_ can dispel (but not counter) spell-like effects just as it does spells. The effect of a spell with an instantaneous duration can't be dispelled, because the magical effect is already over before the _dispel magic_ can take effect.

You choose to use _dispel magic_ in one of two ways: a targeted dispel or a counterspell.

_Targeted Dispel_: One object, creature, or spell is the target of the _dispel magic_ spell. You make one dispel check (1d20 + your caster level) and compare that to the spell with highest caster level (DC = 11 + the spell's caster level). If successful, that spell ends. If not, compare the same result to the spell with the next highest caster level. Repeat this process until you have dispelled one spell affecting the target, or you have failed to dispel every spell.

For example, a 7th-level caster casts _dispel magic_, targeting a creature affected by _[[path srd 3.5/spells/Stoneskin|stoneskin]]_ (caster level 12th) and _[[path srd 3.5/spells/Fly (Spell)|fly]]_ (caster level 6th). The caster level check results in a 19. This check is not high enough to end the _[[path srd 3.5/spells/Stoneskin|stoneskin]]_ (which would have required a 23 or higher), but it is high enough to end the _[[path srd 3.5/spells/Fly (Spell)|fly]]_ (which only required a 17). Had the dispel check resulted in a 23 or higher, the _[[path srd 3.5/spells/Stoneskin|stoneskin]]_ would have been dispelled, leaving the _[[path srd 3.5/spells/Fly (Spell)|fly]]_ intact. Had the dispel check been a 16 or less, no spells would have been affected.

You can also use a targeted dispel to specifically end one spell affecting the target or one spell affecting an area (such as a _[[path srd 3.5/spells/Wall Of Fire|wall of fire]]_). You must name the specific spell effect to be targeted in this way. If your caster level check is equal to or higher than the DC of that spell, it ends. No other spells or effects on the target are dispelled if your check is not high enough to end the targeted effect.

If you target an object or creature that is the effect of an ongoing spell (such as a monster summoned by _summon monster_), you make a dispel check to end the spell that conjured the object or creature.

If the object that you target is a magic item, you make a dispel check against the item's caster level (DC = 11 + the item's caster level). If you succeed, all the item's magical properties are suppressed for 1d4 rounds, after which the item recovers its magical properties. A suppressed item becomes nonmagical for the duration of the effect. An interdimensional opening (such as a _[[path srd 3.5/items/wondrous-items/Bag of Holding|bag of holding]]_) is temporarily closed. A magic item's physical properties are unchanged: A suppressed magic sword is still a sword (a masterwork sword, in fact). Artifacts and deities are unaffected by mortal magic such as this.

You automatically succeed on your dispel check against any spell that you cast yourself.

_Counterspell_: When _dispel magic_ is used in this way, the spell targets a spellcaster and is cast as a counterspell. Unlike a true counterspell, however, _dispel magic_ may not work; you must make a dispel check to counter the other spellcaster's spell.
