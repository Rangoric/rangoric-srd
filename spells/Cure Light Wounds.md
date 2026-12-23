---
srd-type: "spell"
section: "Spells"
school: "Conjuration"
subschool: "Healing"
level:
  - "Adept 1"
  - "Alc 1"
  - "Apo 1"
  - "Brd 1"
  - "Clr 1"
  - "Drd 1"
  - "Fhn 1"
  - "Healing 1"
  - "Hun 1"
  - "Inq 1"
  - "Msl 1"
  - "Occ 1"
  - "Pal 1"
  - "Rgr 2"
  - "Sha 1"
  - "Skd 1"
  - "Spi 1"
  - "Tot 1"
  - "Wit 1"
components:
  - "V"
  - "S"
casting-time: "1 standard action"
range: "Touch"
target: "Creature touched"
duration: "Instantaneous"
defense: "Will half (harmless); see text"
spell-resistance: "Yes (harmless); see text"
tags: [school/conjuration, subschool/healing]
status: draft
pi-review: scanned 2026-10-15
cards:
  - id: spell-cure-light-wounds
    base: spell
    name: "Cure Light Wounds"
    tags: [spell-level/adept-1, spell-level/alchemist-1, spell-level/apothecary-1, spell-level/bard-1, spell-level/cleric-1, spell-level/druid-1, spell-level/faerie-hunter-1, spell-level/hunter-1, spell-level/inquisitor-1, spell-level/mortal-slayer-1, spell-level/occultist-1, spell-level/paladin-1, spell-level/ranger-2, spell-level/shaman-1, spell-level/skald-1, spell-level/spiritualist-1, spell-level/totem-mage-1, spell-level/witch-1, school/conjuration, subschool/healing]
    action-type: standard
    do:
      - id: cure
        roll: 1
        die-sides: 8
        add-query: query-cure-light-wounds-bonus
    apply:
      - heal: cure
    target-prerequisites:
      - query: query-channel-undead # it heals the living; its harm to undead is a later issue
        maximum: 0
  - id: query-cure-light-wounds-bonus # +1 per caster level, at most +5
    name: "Cure Light Wounds Bonus"
    tags: [query]
    params: [caster-level]
    steps:
      - add: $caster-level
      - at-most: 5
---

# Cure Light Wounds

_Conjuration (Healing)_

- **Level**: Adept 1, Alc 1, Apo 1, Brd 1, Clr 1, Drd 1, Fhn 1, Healing 1, Hun 1, Inq 1, Msl 1, Occ 1, Pal 1, Rgr 2, Sha 1, Skd 1, Spi 1, Tot 1, Wit 1
- **Components**: V, S
- **Casting Time**: 1 standard action
- **Range**: Touch
- **Target**: Creature touched
- **Duration**: Instantaneous
- **Defense**: Will half (harmless); see text
- **Spell Resistance**: Yes (harmless); see text

When laying your hand upon a living creature, you channel positive energy that cures 1d8 points of damage +1 point per caster level (maximum +5).

Since undead are powered by negative energy, this spell deals damage to them instead of curing their wounds. An undead creature can apply spell resistance, and the spell attacks its Will; a miss halves the damage.
