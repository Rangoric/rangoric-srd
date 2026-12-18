---
srd-type: "class-option"
section: "Class Options"
option-type: "focus-power"
class: ["Occultist"]
implement-school: "Abjuration"
level: 1
ability-type: "Su"
tags: [option-type/focus-power, ability-type/su]
status: draft
pi-review: 2026-11-17
cards:
  - id: focus-power-aegis
    name: "Aegis (Focus Power)"
    tags: [option-type/focus-power, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: abjuration-implements
        count: 1
        as-of: levels
---

# Aegis

_A focus power of [[rangoric-srd/class-options/implement-schools/Abjuration Implements|abjuration implements]], for the [[rangoric-srd/classes/Occultist|occultist]] (Su)._

As a standard action, you can expend 1 point of mental focus and touch a suit of armor or a shield to grant it an enhancement bonus. The bonus is equal to 1 + 1 for every 6 occultist levels you possess (to a maximum bonus of +4 at 18th level). Enhancement bonuses gained via this ability stack with those of the armor or shield, to a maximum total enhancement bonus of +5. You can also imbue the armor or shield with any one [[rangoric-srd/magic-items/Magic Armor and Weapons#Magic Armor and Shield Special Ability Descriptions|armor or shield special ability]] that has an equivalent enhancement bonus less than or equal to your maximum bonus granted by this ability by reducing the granted enhancement bonus by the appropriate amount. The item must have an enhancement bonus of at least +1 (from the item itself or from aegis) to gain an armor or shield special ability. In either case, these bonuses last for 1 minute.
