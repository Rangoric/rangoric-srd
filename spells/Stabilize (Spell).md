---
srd-type: "spell"
section: "Spells"
school: "Conjuration"
subschool: "Healing"
level:
  - "Clr 0"
  - "Drd 0"
  - "Adept 0"
  - "Hun 0"
  - "Inq 0"
  - "Med 0"
  - "Occ 0"
  - "Psy 0"
  - "Sha 0"
  - "Spi 0"
  - "Wit 0"
components:
  - "V"
  - "S"
casting-time: "1 standard action"
range: "Close (25 ft. + 5 ft./2 levels)"
target: "One living creature"
duration: "Instantaneous"
defense: "Will (harmless)"
spell-resistance: "Yes (harmless)"
tags: [school/conjuration, subschool/healing]
status: draft
pi-review: 2026-11-01
cards:
  - id: spell-stabilize
    base: spell
    name: "Stabilize"
    tags: [spell-level/adept-0, spell-level/cleric-0, spell-level/druid-0, spell-level/hunter-0, spell-level/inquisitor-0, spell-level/medium-0, spell-level/occultist-0, spell-level/psychic-0, spell-level/shaman-0, spell-level/spiritualist-0, spell-level/witch-0, school/conjuration, subschool/healing, cantrip]
    action-type: standard
    target-prerequisites:
      - query: query-is-dying
        minimum: 1
    apply:
      - add-card: stable
        deck: penalties
---

# Stabilize

_Conjuration (Healing)_

- **Level**: Clr 0, Drd 0, Adept 0, Hun 0, Inq 0, Med 0, Occ 0, Psy 0, Sha 0, Spi 0, Wit 0
- **Components**: V, S
- **Casting Time**: 1 standard action
- **Range**: Close (25 ft. + 5 ft./2 levels)
- **Target**: One living creature
- **Duration**: Instantaneous
- **Defense**: Will (harmless)
- **Spell Resistance**: Yes (harmless)

Upon casting this spell, you target a living creature that has –1 or fewer hit points. That creature is automatically stabilized and does not lose any further hit points. If the creature later takes damage, it continues dying normally.
